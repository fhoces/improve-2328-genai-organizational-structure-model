"""Solve the model on the grids of Figures 2a, 2b and 3a (solver A) and write out/fig*.tsv and out/figures.png."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import model as m

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
# captions of Figures 2 and 3 in the paper
P2 = dict(k=0.8, w=0.25, tc=0.8, tv=0.5, tr=0.8)
P3 = dict(k=0.8, w=0.25, tc=0.5, tv=0.4, tr=0.8)


def curve(P, h, rt):
    x0, _ = m.solve_before(P["k"], P["w"], P["tc"])
    x, _ = m.solve_after(rt=rt, h=h, **P)
    workers = m.worker_time(rt, h, P["tv"], P["tr"])
    with np.errstate(divide="ignore"):
        s = np.where(x < 1, m.span(np.minimum(x, 1), P["tc"], workers), np.inf)
    return float(x0), x, float(m.span(x0, P["tc"])), s


if __name__ == "__main__":
    read = {}
    for line in open(os.path.join(OUT, "figure_readings.tsv")).read().splitlines()[1:]:
        f, item, rt, v = line.split("\t")
        if item == "curve":
            read.setdefault(f, []).append((float(rt), float(v)))
    fig, ax = plt.subplots(1, 3, figsize=(13, 4))
    for a, (name, P, h, top) in zip(ax, [("2a", P2, 0.4, 0.999), ("2b", P2, 0.1, 0.999), ("3a", P3, 0.1, 0.65)]):
        rt = np.linspace(0.001, top, 999)
        x0, x, s0, s = curve(P, h, rt)
        y, base = (s, s0) if name == "3a" else (x, x0)
        with open(os.path.join(OUT, f"fig{name}.tsv"), "w") as f:
            f.write("rt\tknowledge\tspan\tknowledge_before\tspan_before\n")
            for i in range(len(rt)):
                f.write(f"{rt[i]:.6f}\t{x[i]:.6f}\t{s[i]:.6f}\t{x0:.6f}\t{s0:.6f}\n")
        a.plot(rt, y, color="#1f5fa8", label="this code")
        a.plot(*zip(*read[name]), "o", mfc="none", color="#c0392b", label="read off the authors' figure")
        a.axhline(base, ls="--", color="grey", lw=1, label="before AI")
        a.set_title(f"Figure {name} (h = {h})")
        a.set_xlabel("share of tasks AI can automate")
        a.set_ylabel("workers per expert" if name == "3a" else "knowledge asked of workers")
        a.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figures.png"), dpi=130)
