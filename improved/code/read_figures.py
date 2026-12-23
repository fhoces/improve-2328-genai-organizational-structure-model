"""Read the authors' curves off the vector figures in the paper's arXiv source (version 2).

Run before any model code. Input: a folder with the figure files (argument 1). Output: out/figure_readings.tsv.
Figure 2a = fig-w-auto-largeh.pdf, 2b = fig-w-auto-smallh.pdf, 3a = fig-w-auto-spanr.pdf (TeX source, \\includegraphics lines).
Each curve is a red line of 1,000 points. The axis frame and the printed tick labels give the scale.
"""
import os, sys
import fitz
import numpy as np

SRC = sys.argv[1]
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# file, figure, axis limits as printed at the ends of each axis
FIGS = [("fig-w-auto-largeh.pdf", "2a", (0, 1), (0.65, 1.00)),
        ("fig-w-auto-smallh.pdf", "2b", (0, 1), (0.65, 1.05)),
        ("fig-w-auto-spanr.pdf", "3a", (0, 0.65), (3.2, 3.8))]
AT = {"2a": [0.001] + [i / 10 for i in range(1, 10)] + [0.999], "3a": [0.001] + [0.05 * i for i in range(1, 13)] + [0.649]}
AT["2b"] = AT["2a"]

rows = []
for name, fig, xl, yl in FIGS:
    page = fitz.open(os.path.join(SRC, name))[0]
    dr = page.get_drawings()
    frame = [d for d in dr if d["type"] == "f" and len(d["items"]) == 1][2]["rect"]
    red = [d for d in dr if d["type"] == "s" and d["color"] == (1.0, 0.0, 0.0) and len(d["items"]) > 100]
    grey = [d for d in dr if d["type"] == "s" and d["dashes"] not in ("[] 0", None) and 0.4 < d["color"][0] < 0.6]
    assert len(red) == 1 and len(grey) == 1, (len(red), len(grey))
    pts = [red[0]["items"][0][1]] + [it[2] for it in red[0]["items"]]
    X = xl[0] + (np.array([p.x for p in pts]) - frame.x0) / frame.width * (xl[1] - xl[0])
    Y = yl[0] + (frame.y1 - np.array([p.y for p in pts])) / frame.height * (yl[1] - yl[0])
    assert np.all(np.diff(X) > 0)
    for a in AT[fig]:
        rows.append((fig, "curve", round(a, 4), np.interp(a, X, Y)))
    rows.append((fig, "vertical_line", "", xl[0] + (grey[0]["rect"].x0 - frame.x0) / frame.width * (xl[1] - xl[0])))
    rows.append((fig, "lowest_point_of_curve", "", Y.min()))
    if fig == "3a":
        blk = [d for d in dr if d["type"] == "s" and d["dashes"] not in ("[] 0", None) and d["color"] == (0.0, 0.0, 0.0) and d["rect"].width > 100]
        assert len(blk) == 1
        rows.append((fig, "no_ai_line", "", yl[0] + (frame.y1 - blk[0]["rect"].y0) / frame.height * (yl[1] - yl[0])))
with open(os.path.join(HERE, "out", "figure_readings.tsv"), "w") as f:
    f.write("figure\titem\trt\tvalue\n")
    for r in rows:
        f.write("\t".join(map(str, r[:3])) + f"\t{r[3]:.5f}\n")
