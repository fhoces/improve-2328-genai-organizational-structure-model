# Improvement of "Generative AI and Organizational Structure in the Knowledge Economy" (Xu, Hou, Chen and Xie)

arXiv 2506.00532, version 2, 24 March 2026.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the
paper, that solves its model of a firm with the printed parameters and compares the curves with the authors' figures. The match is an easy one: the
main figure also follows from a formula printed in the paper, and 7 of its 22 readings test little (section 4 of the report). Everything is in
`improved/`. It holds none of the authors' materials.

## Where to get the original materials

- **The paper**: https://arxiv.org/abs/2506.00532v2.
- **The authors' code**: none was found. Section 2 of the report lists the places searched.
- **The authors' figures** (only to repeat the reading of their curves): the source archive at https://arxiv.org/src/2506.00532v2. Unpack it
  yourself in `improved/inputs/src_v2/`.
- **Inputs**: none. The model uses no data.

## Running

Python 3.11 with numpy, matplotlib and, for the reading of the figures only, PyMuPDF (versions in `improved/requirements.txt`). From `improved/`:

    pip install -r requirements.txt
    python3 code/run_figures.py      # Figures 2a, 2b and 3a, a few seconds
    python3 code/checks.py           # tests and comparison; ends with "Match rule (M1 to M4): holds"
    python3 code/second_check.py     # tests of the second agent; ends with "all agree"
