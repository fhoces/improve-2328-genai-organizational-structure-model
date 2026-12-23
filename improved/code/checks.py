"""Tests of the code, the comparison with the authors' figures, and Proposition 1 at other parameter values.

The match rule (M1 to M4) was written in the plan before the first run. Writes out/checks.txt and out/comparison.tsv.
"""
import os
import numpy as np
import model as m
from run_figures import P2, P3, OUT, curve

lines, verdict = [], {}


def say(s):
    print(s)
    lines.append(s)


R = {}
for line in open(os.path.join(OUT, "figure_readings.tsv")).read().splitlines()[1:]:
    f, item, rt, v = line.split("\t")
    R.setdefault((f, item), []).append((float(rt) if rt else None, float(v)))
comp = ["figure\tvalue_of_rt\tauthors\tthis_code\tcompared_as\tdifference\tverdict"]

# M1, M2: the rise in knowledge asked of workers
for key, fig, h in (("M1", "2a", 0.4), ("M2", "2b", 0.1)):
    rt, au = map(np.array, zip(*R[(fig, "curve")]))
    x0, x, _, _ = curve(P2, h, rt)
    ra, rc = au - 0.65, x - x0
    ok = np.where(ra < 0.025, abs(rc - ra) <= 0.001, abs(rc / ra - 1) <= 0.04)
    for i in range(len(rt)):
        d = f"{rc[i]-ra[i]:+.5f}" if ra[i] < 0.025 else f"{100*(rc[i]/ra[i]-1):+.2f}%"
        comp.append(f"{fig}\t{rt[i]}\t{au[i]:.5f}\t{x[i]:.5f}\trise above {x0:.5f}\t{d}\t{'ok' if ok[i] else 'MISS'}")
    verdict[key] = ok.all()
    say(f"{key} Figure {fig}: {ok.sum()} of {len(ok)} points hold; largest gap in the level {abs(x-au).max():.5f}; at rt = 0.5 this code {x[5]:.4f}, authors {au[5]:.4f}, before AI {x0:.4f}")

# M3: the two vertical lines, found on solver A
rt = np.linspace(0.001, 0.999, 99801)
_, xa, _, _ = curve(P2, 0.4, rt)
_, xb, _, _ = curve(P2, 0.1, rt)
floor = rt[np.argmax(xa - rt < 1e-6)]
one = rt[np.argmax(xb > 1 - 1e-6)]
oks = []
for name, mine, fig in (("floor binds", floor, "2a"), ("knowledge reaches 1", one, "2b")):
    a = R[(fig, "vertical_line")][0][1]
    oks.append(abs(mine / a - 1) <= 0.04)
    say(f"M3 Figure {fig}, {name}: this code {mine:.4f}, authors {a:.4f}, {100*(mine/a-1):+.2f}%")
verdict["M3"] = all(oks)

# M4: Proposition 1 at 2,000 random sets inside the paper's limits
rng = np.random.default_rng(2328)
n = 2000
k, w = rng.uniform(0.05, 2, n), rng.uniform(0.02, 1, n)
tc = rng.uniform(0.02, 0.98, n) * 2 * k / (k + 2 * w)
tv, tr = rng.uniform(0.02, 0.98, n), rng.uniform(0.02, 0.98, n)
while (bad := tv + tr <= 1).any():
    tv[bad], tr[bad] = rng.uniform(0.02, 0.98, bad.sum()), rng.uniform(0.02, 0.98, bad.sum())
rt = rng.uniform(0.02, 0.98, n)
ht = m.threshold_h(k, w, tc, tv, tr, rt)
some = ~np.isnan(ht)
h = rng.uniform(0.001, 0.98, n) * np.where(some, ht, 0)
x0, p0 = m.solve_before(k, w, tc)
x1, p1 = m.solve_after(k, w, tc, tv, tr, rt, h)
use = some & (p1 > p0)
up = (x1 > x0 + 1e-6)[use]
x2, p2 = m.solve_after(k, w, tc, tv, tr, np.minimum(rt + 0.01, 0.999), h)
x3, p3 = m.solve_after(k, w, tc, tv, tr, rt, np.minimum(h + 0.01, 0.999))
u2, u3 = use & (p2 > p0), use & (p3 > p0)
mono_r, mono_h = (x2 >= x1 - 1e-6)[u2], (x3 <= x1 + 1e-6)[u3]
say(f"M4 random sets: {n}; adoption can pay at some error rate in {some.sum()}; tested {use.sum()}")
say(f"M4 knowledge above the level before AI: {up.sum()} of {up.size}; smallest rise {(x1-x0)[use].min():.6f}")
say(f"M4 does not fall when AI can do more: {mono_r.sum()} of {mono_r.size}; does not rise with the error rate: {mono_h.sum()} of {mono_h.size}")
rc = rng.uniform(0.05, 0.95, n) * x0
hc = (1 - tv) / tr + rng.uniform(0.02, 0.98, n) * (1 - (1 - tv) / tr)
xc, pc = m.solve_after(k, w, tc, tv, tr, rc, hc)
con = (xc < x0 - 1e-9) & (pc < p0)
say(f"M4 contrast, error rate above (1 - tv)/tr and few tasks: knowledge below the level before AI and adoption does not pay: {con.sum()} of {n}")
verdict["M4"] = up.all() and mono_r.all() and mono_h.all() and con.all()

# tests of the code: solver A against the authors' formulas
d0 = abs(x0 - m.b_x0(k, w, tc)).max()
d1 = abs(x1 - m.b_xt(k, w, tc, tv, tr, rt, h))[use].max()
bh = m.b_ht(k, w, tc, tv, tr, rt)
d2 = abs(ht - bh)[some].max()
say(f"T1 solver A against Lemma 1, Proposition 1, Lemma 2: largest gaps {d0:.1e}, {d1:.1e}, {d2:.1e}; where no error rate pays, the formula of Lemma 2 is at most {np.max(bh[~some]) if (~some).any() else float('nan'):.4f}")
verdict["T1"] = d0 < 1e-5 and d1 < 1e-5 and d2 < 1e-4 and (some.all() or bh[~some].max() <= 1e-4)

# beside the rule: Figure 3a
rt, au = map(np.array, zip(*R[("3a", "curve")]))
_, _, s0, s = curve(P3, 0.1, rt)
ok3 = abs(s / au - 1) <= 0.04
for i in range(len(rt)):
    comp.append(f"3a\t{rt[i]}\t{au[i]:.5f}\t{s[i]:.5f}\tlevel\t{100*(s[i]/au[i]-1):+.2f}%\t{'ok' if ok3[i] else 'MISS'}")
g = np.linspace(0.001, 0.649, 6481)
_, _, _, sg = curve(P3, 0.1, g)
say(f"Beside the rule, Figure 3a: {ok3.sum()} of {len(ok3)} points within 4%, largest gap {100*abs(s/au-1).max():.2f}%; dashed line {s0:.4f} against {R[('3a','no_ai_line')][0][1]:.4f}; "
    f"turning point {g[np.argmin(sg)]:.4f} against {R[('3a','vertical_line')][0][1]:.4f}")

# beside the rule, added after the first run: how much the two panels of Figure 2 test
for name in P2:
    for by in (0.9, 1.1):
        Q = dict(P2, **{name: P2[name] * by})
        miss = []
        for fig, hh in (("2a", 0.4), ("2b", 0.1)):
            r, a = map(np.array, zip(*R[(fig, "curve")]))
            z0, z, _, _ = curve(Q, hh, r)
            ra, rc_ = a - 0.65, z - z0
            miss.append(int((~np.where(ra < 0.025, abs(rc_ - ra) <= 0.001, abs(rc_ / ra - 1) <= 0.04)).sum()))
        say(f"Beside the rule, {name} times {by}: points that would miss, 2a {miss[0]} of 11, 2b {miss[1]} of 11; knowledge before AI {z0:.4f}")

for key, v in verdict.items():
    say(f"{key}: {'passed' if v else 'FAILED'}")
say("Match rule (M1 to M4): " + ("holds" if all(verdict[q] for q in ("M1", "M2", "M3", "M4")) else "DOES NOT HOLD"))
open(os.path.join(OUT, "checks.txt"), "w").write("\n".join(lines) + "\n")
open(os.path.join(OUT, "comparison.tsv"), "w").write("\n".join(comp) + "\n")
