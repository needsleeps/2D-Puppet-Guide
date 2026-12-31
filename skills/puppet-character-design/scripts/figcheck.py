"""Measure full-body pictures on a plain light background (or with alpha). Reads only.
python figcheck.py a.png b.png [--bg r,g,b] [--sheet out.png]
Per picture: edge strength in four bands (head 0-15 %, chest 15-32, hip 32-50, below) and their share of the head,
hair-coloured share of the shoulder-to-elbow band, share of dark (L<60) and light (L>170) pixels, main colours.
--sheet: picture, black shape, grey picture and a 320 px high copy side by side, for the three tests.
Bands are fractions of the figure height including ears. Hair = blonde range only (also catches gold and warm skin).
Good for comparing pictures made the same way, not as absolute values."""
import argparse, numpy as np, cv2
def load(f, bg):
    i = cv2.imdecode(np.fromfile(f, np.uint8), -1)
    if i is None: raise SystemExit('cannot read ' + f)
    if i.ndim == 2: i = cv2.cvtColor(i, cv2.COLOR_GRAY2BGR)
    c = i[..., :3]
    if i.shape[2] == 4 and i[..., 3].min() < 128:
        m = i[..., 3] > 128; c = np.where(m[..., None], c, 255).astype(np.uint8)
    else:
        b = np.float32(bg[::-1]) if bg else np.median(np.vstack([c[:8].reshape(-1, 3), c[:, :8].reshape(-1, 3), c[:, -8:].reshape(-1, 3)]), 0)
        m = np.abs(c.astype(np.float32) - b).max(2) > 14
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        h = np.pad(m, 1); cv2.floodFill(h, None, (0, 0), 2); m = h[1:-1, 1:-1] != 2     # fill holes that look like the background
        n, l, s, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8)); m = l == 1 + s[1:, 4].argmax() if n > 1 else m
    y, x = np.nonzero(m); s = np.s_[y.min():y.max() + 1, x.min():x.max() + 1]; c, m = c[s], m[s]
    k = 900 / len(c); z = (max(1, round(c.shape[1] * k)), 900)
    return cv2.resize(c, z, interpolation=cv2.INTER_AREA), cv2.resize(m.astype(np.uint8), z, interpolation=cv2.INTER_NEAREST) > 0
def main():
    p = argparse.ArgumentParser(); p.add_argument('files', nargs='+'); p.add_argument('--bg'); p.add_argument('--sheet'); q = p.parse_args(); rows = []
    bg = [float(v) for v in q.bg.split(',')] if q.bg else None
    for f in q.files:
        c, m = load(f, bg); L = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(np.float32)
        e = np.hypot(cv2.Sobel(L, cv2.CV_32F, 1, 0), cv2.Sobel(L, cv2.CV_32F, 0, 1)) / 4
        inn = cv2.erode(m.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        band = lambda a, b: np.s_[int(a * 900):int(b * 900)]
        E = [float(e[band(a, b)][inn[band(a, b)]].mean()) if inn[band(a, b)].any() else 0 for a, b in ((0, .15), (.15, .32), (.32, .5), (.5, 1))]
        h, s, v = [k.astype(int) for k in cv2.split(cv2.cvtColor(c, cv2.COLOR_BGR2HSV))]
        t = band(.2, .38); hair = ((h > 7) & (h < 24) & (s > 45) & (s < 150) & (v > 150))[t][m[t]].mean() * 100
        px = c[m].astype(np.float32)[::7]; _, lb, ce = cv2.kmeans(px, 6, None, (3, 20, 1.), 2, cv2.KMEANS_PP_CENTERS); w = np.bincount(lb[:, 0], minlength=6) / len(lb)
        print(f.replace('\\', '/').split('/')[-1])
        print('  edges head %.1f chest %.1f hip %.1f below %.1f | of head: chest %.2f (aim .80) below %.2f (aim .55)' % (*E, E[1] / E[0], E[3] / E[0]))
        print('  hair colour over the torso band %.0f %% (aim 30) | L<60 %.1f %%  L>170 %.0f %%' % (hair, (L[m] < 60).mean() * 100, (L[m] > 170).mean() * 100))
        print('  colours ' + '  '.join('#%02x%02x%02x %d%%' % (*[int(k) for k in ce[j][::-1]], round(w[j] * 100)) for j in w.argsort()[::-1]))
        if q.sheet:
            g = cv2.cvtColor(L.astype(np.uint8), cv2.COLOR_GRAY2BGR); g[~m] = 255; b = np.where(m[..., None], 0, 255).astype(np.uint8).repeat(3, 2)
            t = cv2.resize(c, (round(c.shape[1] * 320 / 900), 320), interpolation=cv2.INTER_AREA); u = np.full((900, t.shape[1] + 20, 3), 255, np.uint8); u[290:610, 10:10 + t.shape[1]] = t
            rows.append(np.hstack([c, b, g, u]))
    if rows:
        W = max(r.shape[1] for r in rows); o = np.vstack([cv2.copyMakeBorder(r, 0, 10, 0, W - r.shape[1], cv2.BORDER_CONSTANT, value=(255,) * 3) for r in rows]); cv2.imencode('.png', o)[1].tofile(q.sheet)
if __name__ == '__main__': main()
