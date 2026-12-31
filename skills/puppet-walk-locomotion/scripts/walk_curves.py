"""One front-view walk cycle as numbers. Plain Python, no packages.

python walk_curves.py elegant|playful [--fps 60] [--cycle 1.05] [--format table|csv|json]
python walk_curves.py --selftest

Units: MiraZ units (45 = 1 cm, 7571 = body height). x: + = screen right.
up: + = body higher than at its lowest moment. Angles in degrees, + = right side high.
A = foot on the screen right (stands in the first half), B = foot on the left.
Start values for a first try, not a finished walk. See references/walk-front-numbers.md.
"""
import argparse, json, math

PRESET = {
    "elegant": dict(cycle=1.05, bob=130, pelvis=84, head=28, chest=45, roll=5.5, hand=60, lift=300, big=1.10),
    "playful": dict(cycle=.93, bob=108, pelvis=105, head=105, chest=105, roll=6.0, hand=115, lift=450, big=1.27),
}
TAU = 2 * math.pi
flat = lambda p: math.tanh(1.6 * math.sin(TAU * p)) / math.tanh(1.6)   # rests on each leg


def lift(p, rise):
    """0..1 over one half cycle: slow up, then a fall that lands at full speed."""
    if p >= .5:
        return 0.
    u = p * 2
    if u < rise:
        v = u / rise
        return v * v * (3 - 2 * v)
    v = (u - rise) / (1 - rise)
    return 1 - v * v


def row(kind, t, cycle=None):
    k = PRESET[kind]
    T = cycle or k["cycle"]
    p = (t / T) % 1
    late = lambda s: ((t - s) / T) % 1
    if kind == "elegant":
        u = (p * 2) % 1                                    # 0 = touch-down
        w = u - .105 * math.sin(math.pi * u)
        up = k["bob"] * (.5 - .5 * math.cos(TAU * w))
        side = flat
    else:
        up = k["bob"] * (.5 + .5 * math.cos(2 * TAU * p))  # lowest at the far sides
        side = lambda q: math.sin(TAU * q)
    rise = .65 if kind == "elegant" else .70
    B, A = lift(p, rise), lift((p + .5) % 1, rise)
    s, r, h = side(p), side(late(.11)), side(late(.22))
    # elegant: arm of the side whose leg is behind comes forward, to the middle. playful: both follow the trunk
    ha, hb = (-k["hand"] * h,) * 2 if kind == "elegant" else (k["hand"] * h,) * 2
    size = lambda own, other: 1 + (k["big"] - 1) * (.5 + .5 * (other - own))
    a, b = size(A, B), size(B, A)
    return dict(t=round(t, 4), up=up, pelvis_x=k["pelvis"] * s, chest_x=k["chest"] * s, head_x=k["head"] * s,
                hip_roll=k["roll"] * r, shoulder_roll=-.5 * k["roll"] * r, hand_A_x=ha, hand_B_x=hb,
                lift_A=k["lift"] * A, lift_B=k["lift"] * B, size_A=a, size_B=b, front="A" if a >= b else "B")


def selftest():
    for kind, k in PRESET.items():
        T, n = k["cycle"], 6000
        R = [row(kind, T * i / n) for i in range(n + 1)]
        num = [c for c in R[0] if c not in ("t", "front")]
        for c in num:
            v = [r[c] for r in R]
            assert abs(v[0] - v[-1]) < 1e-6, (kind, c, "loop open")
            assert max(abs(a - b) for a, b in zip(v, v[1:])) < .02 * (max(v) - min(v) + 1e-9), (kind, c, "jump")
        assert all(min(r["lift_A"], r["lift_B"]) == 0 for r in R), "both feet up"
        up = [r["up"] for r in R[:n // 2]]
        assert abs(max(up) - k["bob"]) < .5 and min(up) < .5
        if kind == "elegant":
            assert abs(up.index(max(up)) / len(up) - .6) < .01 and up[0] == min(up)
        else:
            lo = up.index(min(up)) / n
            assert abs(lo - .25) < .01                      # lowest = furthest to a side
        for a, b in zip(R, R[1:]):                          # order may only change at equal size
            if a["front"] != b["front"]:
                assert abs(a["size_A"] - a["size_B"]) < .01, (kind, "order swap at unequal size")
        st = [r for r in R if r["lift_B"] > .5 * k["lift"]]
        assert all(r["pelvis_x"] > 0 for r in st), "weight not over the standing foot"
        print(kind, "ok")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("kind", nargs="?", choices=PRESET, default="elegant")
    a.add_argument("--fps", type=float, default=0, help="0 = 16 rows per cycle")
    a.add_argument("--cycle", type=float)
    a.add_argument("--format", choices=("table", "csv", "json"), default="table")
    a.add_argument("--selftest", action="store_true")
    o = a.parse_args()
    if o.selftest:
        selftest()
        raise SystemExit
    T = o.cycle or PRESET[o.kind]["cycle"]
    n = max(2, round(T * o.fps)) if o.fps else 16
    R = [{c: (round(v, 3) if isinstance(v, float) else v) for c, v in row(o.kind, T * i / n, T).items()} for i in range(n)]
    if o.format == "json":
        print(json.dumps(R))
    else:
        cols = list(R[0])
        sep = "," if o.format == "csv" else " "
        w = 0 if o.format == "csv" else 13
        print(sep.join(c.rjust(w) for c in cols))
        for r in R:
            print(sep.join(str(r[c]).rjust(w) for c in cols))
