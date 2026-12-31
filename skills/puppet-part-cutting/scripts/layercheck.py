"""Check cut layers for common faults. Reads only; writes a contact sheet on green if --sheet is given.
python layercheck.py layers/b_o_navy_u.png layers/b_o_navy_aL.png [--key green|blue|none] [--sheet out.png]
Columns: smear = half-transparent pixels left after eroding by 7 px, rows = where in the picture height most of them lie.
A planned fade gives smear too: our bodices fade out at 93-98 % and hold about 400,000. Sheer cloth also counts.
spill = pixels whose key channel exceeds both others by 12, specks = loose islands under 60 px,
sides = canvas sides the solid picture touches (a step shows there in motion),
fringe = edge pixels much lighter or darker than the solid colour next to them.
Numbers are for comparing before and after and for finding the layer to look at. They do not judge beauty."""
import sys, argparse, numpy as np, cv2
def check(f, key):
    i = cv2.imdecode(np.fromfile(f, np.uint8), -1)
    if i is None or i.ndim != 3 or i.shape[2] != 4: return None, None
    a = i[..., 3]; c = i[..., :3].astype(np.int16); B, G, R = c[..., 0], c[..., 1], c[..., 2]
    half = ((a >= 18) & (a <= 225)).astype(np.uint8)
    e = cv2.erode(half, np.ones((7, 7), np.uint8)); smear = int(e.sum())
    y = np.nonzero(e)[0]; where = '-' if smear < 200 else '%d-%d%%' % tuple(np.percentile(y, (10, 90)) * 100 / len(a))
    k = {'green': G - np.maximum(R, B), 'blue': B - np.maximum(R, G)}.get(key)
    spill = int(((k > 12) & (a > 40)).sum()) if k is not None else 0
    n, _, st, _ = cv2.connectedComponentsWithStats((a > 40).astype(np.uint8), connectivity=8)
    specks = int((st[1:, 4] < 60).sum())
    s = a > 200
    sides = ''.join(m for m, e in (('T', s[0]), ('B', s[-1]), ('L', s[:, 0]), ('R', s[:, -1])) if e.sum() > 12) or '-'
    w = cv2.GaussianBlur((a > 235).astype(np.float32), (0, 0), 3) + 1e-4
    l = c @ np.float32([.11, .59, .3]); near = cv2.GaussianBlur((l * (a > 235)).astype(np.float32), (0, 0), 3) / w
    fringe = int(((a > 18) & (a < 200) & (w > .05) & (np.abs(l - near) > 60)).sum())
    return (smear, where, spill, specks, sides, fringe), i
def main():
    p = argparse.ArgumentParser(); p.add_argument('files', nargs='+'); p.add_argument('--key', default='green', choices=['green', 'blue', 'none']); p.add_argument('--sheet')
    q = p.parse_args(); T = []
    print(f"{'layer':32}{'smear':>8}{'rows':>9}{'spill':>8}{'specks':>8}{'sides':>7}{'fringe':>8}")
    for f in q.files:
        r, i = check(f, q.key); n = f.replace('\\', '/').split('/')[-1]
        if r is None: print(f'{n:32} not a picture with alpha'); continue
        print(f'{n:32}{r[0]:8}{r[1]:>9}{r[2]:8}{r[3]:8}{r[4]:>7}{r[5]:8}')
        if q.sheet:
            a = i[..., 3:].astype(np.float32) / 255; v = i[..., :3] * a + np.float32([0, 220, 0]) * (1 - a)
            h = 700; v = cv2.resize(v.astype(np.uint8), (max(1, int(v.shape[1] * h / v.shape[0])), h), interpolation=cv2.INTER_AREA)
            cv2.putText(v, n, (6, 20), 0, .5, (0, 0, 0), 1); T.append(v)
    if q.sheet and T: cv2.imencode('.png', np.hstack(T))[1].tofile(q.sheet)
if __name__ == '__main__': main()
