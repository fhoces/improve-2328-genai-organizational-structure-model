"""Second check, by an agent that did not write the model. It imports nothing from the other scripts and changes no result.

1. Another solver: costs added up from head counts, golden-section search, no numpy, none of the authors' formulas.
2. How much the 22 readings of Figure 2 test.
3. Proposition 1 at 20,000 other random sets, over wider ranges and up to the edges.
4. Only with a folder of the authors' figure files (argument 1; needs PyMuPDF): every point stored in the drawing of Figure 2.
Writes out/second_check.txt.
"""
import math, os, random, sys

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
FIG2, FIG3 = (0.8, 0.25, 0.8, 0.5, 0.8), (0.8, 0.25, 0.5, 0.4, 0.8)   # k, w, tc, tv, tr: captions, pages 14 and 16
H = {"2a": 0.4, "2b": 0.1}
lines, good = [], []


def say(s, ok=None):
    if ok is not None:
        good.append(ok)
        s += ": agrees" if ok else ": DOES NOT AGREE"
    print(s)
    lines.append(s)


def cost(x, k, w, tc, tv=0.0, tr=0.0, rt=0.0, h=0.0):
    """Wage bill per unit of time, workers, experts (pages 9 to 12)."""
    workers = (1 - rt) + rt * tv + rt * h * tr      # own tasks, checking AI, redoing its errors
    experts = (1 - x) * tc                          # share of tasks a worker cannot solve, times the talk each needs
    return workers * (w + k * x * x / 2) + experts * (w + k / 2), workers, experts


def cheapest(lo, f):
    a, b, g = lo, 1.0, (math.sqrt(5) - 1) / 2
    for _ in range(120):
        c, d = b - g * (b - a), a + g * (b - a)
        a, b = (a, d) if f(c) <= f(d) else (c, b)
    return min((lo, 1.0, (a + b) / 2), key=f)


def before(k, w, tc):
    return cheapest(0.0, lambda x: cost(x, k, w, tc)[0])


def after(k, w, tc, tv, tr, rt, h):
    return cheapest(rt, lambda x: cost(x, k, w, tc, tv, tr, rt, h)[0])


R = {}
for line in open(os.path.join(OUT, "figure_readings.tsv")).read().splitlines()[1:]:
    f, item, rt, v = line.split("\t")
    if item == "curve":
        R.setdefault(f, []).append((float(rt), float(v)))

# 1
x0 = before(*FIG2[:3])
c0 = cost(x0, *FIG2[:3])[0]
say(f"1. Before AI: {x0:.4f}, the start of the authors' axis is 0.65", abs(x0 - 0.65) < 1e-5)
for f in H:
    mine = [after(*FIG2, rt, H[f]) for rt, _ in R[f]]
    gap = max(abs(a - v) for a, (_, v) in zip(mine, R[f]))
    say(f"1. Figure {f}: at rt = 0.5 {mine[5]:.4f} against {R[f][5][1]:.4f}; largest gap in the level at 11 readings {gap:.6f}", gap < 1e-4)
    say(f"1. Figure {f}: adopting AI lowers cost at all 11", all(cost(a, *FIG2, rt, H[f])[0] < c0 for a, (rt, _) in zip(mine, R[f])))
gap = max(abs((lambda c: c[1] / c[2])(cost(after(*FIG3, rt, 0.1), *FIG3, rt, 0.1)) - v) for rt, v in R["3a"])
say(f"1. Figure 3a: largest gap in workers per expert at 14 readings {gap:.6f}", gap < 1e-4)


# 2: the rule of the plan, at other parameter values
def passes(P):
    z = before(*P[:3])
    out = {}
    for f in H:
        for rt, v in R[f]:
            mine, theirs = after(*P, rt, H[f]) - z, v - 0.65
            out[f, rt] = abs(mine - theirs) <= 0.001 if theirs < 0.025 else abs(mine / theirs - 1) <= 0.04
    return out


names = ("k", "w", "tc", "tv", "tr")
for by in (0.10, 0.05, 0.02):
    res = {(n, s): passes([p * (1 + s * by) if n == m else p for m, p in zip(names, FIG2)]) for n in names for s in (-1, 1)}
    miss = {key: sum(not v for v in r.values()) for key, r in res.items()}
    never = [p for p in res["k", 1] if all(r[p] for r in res.values())]
    shape = [p for p in res["k", 1] if all(res[n, s][p] for n in ("tv", "tr") for s in (-1, 1))]
    say(f"2. One parameter off by {100*by:.0f} percent: readings that miss, of 22: " + ", ".join(f"{n}{'+' if s > 0 else '-'} {miss[n, s]}" for n, s in miss))
    say(f"2.    readings that miss for none of the ten moves: {len(never)} ({', '.join(f'{f} at {r}' for f, r in never) or 'none'}); for no move of tv or tr: {len(shape)} ({', '.join(f'{f} at {r}' for f, r in shape)})")
same = passes((0.4, 0.125, 0.8, 0.5, 0.8))
say(f"2. k and w both halved: {sum(not v for v in same.values())} of 22 miss (only the ratio of w to k matters for knowledge)")

# 3
rnd = random.Random(99)
n = pay = up = 0
while n < 20000:
    k, w = 10 ** rnd.uniform(-2, 2), 10 ** rnd.uniform(-3, 2)
    tc = rnd.random() * 2 * k / (k + 2 * w)
    tv, tr, rt, h = (rnd.random() for _ in range(4))
    if tv + tr <= 1:
        continue
    n += 1
    a, b = before(k, w, tc), after(k, w, tc, tv, tr, rt, h)
    if cost(b, k, w, tc, tv, tr, rt, h)[0] < cost(a, k, w, tc)[0] * (1 - 1e-10):
        pay += 1
        up += b > a
say(f"3. Random sets {n}, adopting AI pays in {pay}, knowledge asked of workers is higher in {up}", up == pay and pay > 0)

# 4
if len(sys.argv) > 1:
    import fitz
    for f, name, top in (("2a", "fig-w-auto-largeh.pdf", 1.00), ("2b", "fig-w-auto-smallh.pdf", 1.05)):
        dr = fitz.open(os.path.join(sys.argv[1], name))[0].get_drawings()
        ticks = [d["rect"] for d in dr if d["type"] == "s" and len(d["items"]) == 1 and d["color"][0] < 0.2]
        l, r = min(t.x0 for t in ticks), max(t.x1 for t in ticks)
        t, b = min(t.y0 for t in ticks), max(t.y1 for t in ticks)
        red = max((d for d in dr if d["color"] == (1.0, 0.0, 0.0)), key=lambda d: len(d["items"]))
        pts = [red["items"][0][1]] + [i[2] for i in red["items"]]
        gap = max(abs(after(*FIG2, min(max((p.x - l) / (r - l), 1e-9), 1), H[f]) - (0.65 + (b - p.y) / (b - t) * (top - 0.65))) for p in pts)
        say(f"4. Figure {f}: largest gap in the level at the {len(pts)} points stored in the drawing {gap:.6f}", gap < 1e-3)
say("Second check: " + ("all agree" if all(good) else "SOMETHING DOES NOT AGREE"))
open(os.path.join(OUT, "second_check.txt"), "w").write("\n".join(lines) + "\n")
