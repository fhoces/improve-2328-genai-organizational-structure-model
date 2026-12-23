# Code for the worker-automation model of "Generative AI and Organizational Structure in the Knowledge Economy"

Xu, Hou, Chen and Xie, arXiv 2506.00532 version 2. The authors published no code. This is new Python code written from the paper. It is
not the authors' code. See [`../IMPROVEMENT-REPORT.md`](../IMPROVEMENT-REPORT.md).

| File | What it does |
|---|---|
| `code/read_figures.py` | reads the authors' curves from the vector figures in the paper's arXiv source (run before the model was written) |
| `code/model.py` | the model: a numerical search that uses only Equations 1 and 2 and the constraint, and the paper's own formulas beside it |
| `code/run_figures.py` | Figures 2a, 2b and 3a, into `out/fig*.tsv` and `out/figures.png` |
| `code/checks.py` | the comparison under the match rule, the test of Proposition 1, the tests of the code, into `out/checks.txt` and `out/comparison.tsv` |
| `code/second_check.py` | tests of the second agent: another solver, how much the readings of Figure 2 test, Proposition 1 at further values, into `out/second_check.txt` |

Run from this folder, a few seconds in all:

    pip install -r requirements.txt
    python3 code/run_figures.py
    python3 code/checks.py
    python3 code/second_check.py

No data are needed. To read the figures again, download https://arxiv.org/src/2506.00532v2, unpack it, and run
`python3 code/read_figures.py <that folder>/figure`. With the same folder as an argument, `code/second_check.py` also compares the 1,000 points
stored in the drawing of each panel of Figure 2.

Parameters are in `P2` and `P3` at the top of `code/run_figures.py`. Choices the paper does not settle are in `out/choices.tsv`.
