#!/usr/bin/env python3
"""Turn a tracked swing into spring numbers, and show what a spring setting will look like.

No extra packages. All times in seconds, positions in any unit (use percent of face width).

  python springfit.py fit track.csv [stop_time]
      track.csv: time,root,tip   one line per frame, a header line is allowed.
      root = the place where the part is fastened (hair tie, waist, neck bow), tip = its free end.
      Prints lag, gain, the peaks after the stop, swing time T and damping z.
  python springfit.py sim T z [tau] [move_time]
      Root moves 100 units in move_time (default 0.4) and stops. tau = how late the tip gets the message.
      Prints the peaks beside the root and the time until the part is calm.
  python springfit.py table
      Damping z against overshoot.
"""
import csv
import math
import sys


def z_from_ratio(r):
    """Damping from the size of one peak divided by the one before it (opposite sides)."""
    r = min(max(abs(r), 1e-6), .999)
    d = -math.log(r)
    return d / math.sqrt(math.pi ** 2 + d * d)


def ratio_from_z(z):
    return math.exp(-math.pi * z / math.sqrt(1 - z * z)) if z < 1 else 0.0


def peaks(t, v, floor):
    """Local extremes that swing at least `floor` away from the extreme before them."""
    out = []
    for i in range(1, len(v) - 1):
        if (v[i] - v[i - 1]) * (v[i + 1] - v[i]) <= 0 and v[i] != v[i - 1]:
            if out and (v[i] - out[-1][1]) * (1 if out[-1][2] < 0 else -1) < 0:
                if (v[i] - out[-1][1]) * out[-1][2] > 0:
                    out[-1] = (t[i], v[i], out[-1][2])
                continue
            if out and abs(v[i] - out[-1][1]) < floor:
                continue
            s = 1 if v[i] > v[i - 1] else -1
            out.append((t[i], v[i], s))
    return out


def fit(path, stop=None):
    rows = []
    with open(path, encoding='utf-8-sig', newline='') as f:
        for r in csv.reader(f):
            try:
                rows.append([float(x) for x in r[:3]])
            except ValueError:
                continue
    if len(rows) < 10:
        sys.exit('need at least 10 frames with time,root,tip')
    t, root, tip = (list(c) for c in zip(*rows))
    dt = (t[-1] - t[0]) / (len(t) - 1)
    span = max(root) - min(root)
    gain = (max(tip) - min(tip)) / span if span else 0
    # lag: compare speeds, not places; positive = the tip is late
    a = [root[i + 1] - root[i] for i in range(len(root) - 1)]
    b = [tip[i + 1] - tip[i] for i in range(len(tip) - 1)]
    best = (-9, 0)
    for k in range(-5, int(.6 / dt) + 1):
        p = [(a[i], b[i + k]) for i in range(len(a)) if 0 <= i + k < len(b)]
        if len(p) < 8:
            continue
        n = math.sqrt(sum(x * x for x, _ in p) * sum(y * y for _, y in p)) or 1
        c = sum(x * y for x, y in p) / n
        best = max(best, (c, k))
    print(f'frames {len(t)}, step {dt:.3f} s, root travel {span:.1f}, tip/root gain {gain:.2f}')
    print(f'lag of the tip {best[1] * dt:.2f} s (match {best[0]:.2f}; below .7 do not trust it)')
    if stop is None:  # last frame where the root is still more than 5 % of its travel away from its final place
        end = root[-max(3, len(root) // 10):]
        end = sum(end) / len(end)
        stop = t[min(len(t) - 1, max((i for i, x in enumerate(root) if abs(x - end) > .05 * span), default=0) + 1)]
    rel = [y - x for x, y in zip(root, tip)]
    rel = [sum(rel[max(0, i - 1):i + 2]) / len(rel[max(0, i - 1):i + 2]) for i in range(len(rel))]  # calm the reading noise
    tail = rel[-max(3, len(rel) // 12):]
    rest = sum(tail) / len(tail)
    i0 = max(0, next((i for i, x in enumerate(t) if x >= stop - .15), 0))
    v = [x - rest for x in rel[i0:]]
    big = max(map(abs, v)) or 1
    pk = [(p, y) for p, y, _ in peaks(t[i0:], v, .06 * big) if abs(y) > .06 * big]
    print(f'root stops at about {stop:.2f} s; rest offset {rest:.1f} (needs a quiet end of the clip)')
    if not pk:
        print('no swing after the stop: fastened, over-damped, or too coarse to see')
        return
    print('peaks after the stop:', '  '.join(f'{p - stop:+.2f} s {y:+.1f}' for p, y in pk))
    free = [q for q in pk if q[0] >= stop]  # before the stop the root still pushes, so those peaks say nothing about the spring
    if len(free) > 1:
        pk = free
        half = [(q[0] - p[0]) for p, q in zip(pk, pk[1:])]
        zs = [z_from_ratio(q[1] / p[1]) for p, q in zip(pk, pk[1:]) if p[1]]
        print('swing time T for each pair:', ', '.join(f'{2 * h:.2f}' for h in half))
        print('damping z for each pair:   ', ', '.join(f'{z:.2f}' for z in zs))
        if len(zs) > 1 and zs[-1] > zs[0] + .1:
            print('z grows as the swing gets small: use a two-stage damping (see references/spring-numbers.md)')
        if min(half) < 3 * dt:
            print('WARNING: half swings of under 3 frames, step the clip finer')
    else:
        print('fewer than two free peaks: T cannot be read; try z .6 to .8')


def sim(T, z, tau=0.0, move=.4):
    h, w = 1 / 600, 2 * math.pi / T
    x = v = 0.0
    n = int(6 / h)
    root = lambda s: 0 if s <= 0 else 100 if s >= move else 100 * (lambda u: u * u * (3 - 2 * u))(s / move)
    t, rel = [], []
    for i in range(n):
        s = i * h
        v += (w * w * (root(s - tau) - x) - 2 * z * w * v) * h
        x += v * h
        t.append(s)
        rel.append(x - root(s))
    big = max(map(abs, rel))
    calm = max((s for s, y in zip(t, rel) if abs(y) > .05 * big), default=0)
    pk = [(p, y) for p, y, _ in peaks(t, rel, .5) if abs(y) > 1]
    print(f'T {T} s, z {z}, tau {tau} s, root moves 100 in {move} s')
    print('beside the root:', '  '.join(f'{p:.2f} s {y:+.0f}' for p, y in pk[:6]))
    print(f'calm (under 5 % of the peak) {calm:.2f} s after the start; each peak is {100 * ratio_from_z(z):.0f} % of the one before')


def main():
    a = sys.argv[1:]
    if a[:1] == ['fit'] and len(a) > 1:
        fit(a[1], float(a[2]) if len(a) > 2 else None)
    elif a[:1] == ['sim'] and len(a) > 2:
        sim(*map(float, a[1:5]))
    elif a[:1] == ['table']:
        for z in (.1, .15, .2, .25, .3, .35, .4, .5, .6, .7, .8):
            r = ratio_from_z(z)
            print(f'z {z:.2f}: next peak {100 * r:3.0f} %, the one after {100 * r * r:3.0f} %')
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
