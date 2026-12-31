# Improvement report: Generative AI and organizational structure

| | |
|---|---|
| Study | Generative AI and Organizational Structure in the Knowledge Economy |
| Authors | Fasheng Xu, Jing Hou, Wei Chen and Karen Xie, 2025 |
| Version used | arXiv 2506.00532 version 2, 24 March 2026, https://arxiv.org/abs/2506.00532v2 |
| Census score before | 2 of 6: a theoretical model stated in full, with no number of its own; no code published |
| Census score after | 6 of 6 since 31 December 2026: a model written from the paper that needs no data and gives the authors' results on their printed settings gets level 6. Before that date: 5 of 6: our code, run on the printed parameters, gives the authors' curves in Figure 2, the figure of the main output, which is itself in words. Marks "our code", "parameters as printed", "matched on the authors' figure" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6 (searches, plan, code, checks, report; a second agent on the same model repeated the checks and corrected the report), under the census project's improvement protocol |
| Cost | 3.14 dollars at API list prices: 1.56 for the searches, the code and its checks and 1.58 for the second check and this repository |

## 1. Summary
The paper solves a model of a firm and draws its main result in a figure, but gives no code. This work adds Python code that solves the
model numerically from the printed parameters and gives that figure. The main result is in words: when AI automates tasks of entry-level
workers, firms ask more knowledge of the workers they hire (Proposition 1). So the match is with Figure 2, which draws it.

All 22 readings of Figure 2 agree, but this is an easy match in two ways. Only 15 of the 22 test much. And the curves also follow from a formula
printed in Proposition 1, so agreement was expected once the parameters were known. The score says that anyone can now run the calculation
behind the figure. It does not say that the model is right.

## 2. What the authors published
The paper and, on arXiv, its text source with finished figure files. No code. Places searched on 23 December 2026: the arXiv sources of
versions 1 and 2 (text and figures only); the first author's web site and GitHub account (nothing for this paper); GitHub (two searches, nothing);
Harvard Dataverse, openICPSR, Zenodo and Dryad through DataCite (nothing); Zenodo (one unrelated record); Hugging Face (nothing); Crossref (the
preprint only); one web search (the paper only). OSF was searched on 22 December (nothing). The paper's SSRN page was not opened. The authors
were not contacted.

## 3. What was improved
- `improved/code/model.py` solves the firm's problem by numerical search, from the profit functions printed in the paper (Equations 1 and 2, pages 10
  and 12) and the rule that workers must know at least what AI can do (page 11). It does not use the authors' solutions, which stand beside it as a second opinion.
- `improved/code/run_figures.py` draws Figures 2a, 2b and 3a with the printed parameters.
- `improved/code/read_figures.py` reads the authors' curves. Their figures are vector drawings, so the points come from the file and not from a picture.
- `improved/code/checks.py` tests the code, tests Proposition 1, and compares.
- `improved/code/second_check.py` holds the tests of the second agent. It changes no result.

## 4. How it was checked
The implementing agent ran every check. A second agent ran everything again with the same results, checked the order of the work in the
file times and the log, and added the tests marked "second check". The authors' curves were read and saved, then the match rule was written,
and only then the model code. No line of the model changed after its first run.

**The main output.** The rule: the rise in knowledge asked of workers within 4 percent of the authors' rise, or within 0.001 where it is below 0.025.

| Figure 2 | Authors' figure | This code |
|---|---|---|
| Knowledge before AI (the start of the authors' axis) | 0.65 | 0.6500 |
| AI errs in 40 percent of its tasks, AI can do half the tasks | 0.7143 | 0.7143 |
| The same, AI can do 90 percent | 0.9000 | 0.9000 |
| AI errs in 10 percent, AI can do half the tasks | 0.8228 | 0.8228 |
| The same, AI can do 80 percent | 0.9789 | 0.9789 |
| Share of tasks from which workers must know just what AI can do (Figure 2a) | 0.7517 | 0.7517 |
| Share of tasks from which workers know everything (Figure 2b) | 0.8328 | 0.8333 |

- All 22 readings pass, and the largest gap in the level is below 0.00001.
- **Seven of the 22 test little.** Two are at the start of the curve, where almost nothing has changed. Three are where knowledge is simply the share of tasks
  AI can do. Two are at the upper limit of one. The last five test the level before AI and little else (second check).
- **The figure also follows from a printed formula** (Proposition 1, page 13). A point worked out by hand from it before the run had
  already agreed. The numerical search does not use it.
- The rule can fail. With any one parameter off by 10 percent, between 5 and 20 of the 22 readings miss. It is not fine: with one parameter off by 2
  percent, at most 6 miss, and none when it is the wage or the knowledge premium (second check).
- The figure cannot tell the wage and the knowledge premium apart. Only their ratio matters for knowledge, so halving both gives the same curves (second check).
- A closer test: at all 1,000 points stored in the drawing of each panel, the largest gap in the level is below 0.000001 (second check).
- Another solver, written for the second check, shares no code with the model. It adds up the firm's wage bill from the number of workers and experts.
  It gives the same values at all 22 readings and at the 14 of Figure 3a.
- Every parameter is printed in the caption of its figure (pages 14 and 16). None was read off a figure (second check).

**Proposition 1 at other values.** This does not lean on the figure.
- Of 2,000 random sets of parameters, adopting AI could pay in 1,748. Knowledge asked of workers rose in all 1,748. It never fell when AI could do
  more (1,720 cases) and never rose when AI erred more (1,697 cases).
- A contrast that should fail did: when AI errs so often that adopting it does not pay, and it covers few tasks, knowledge asked of workers falls (2,000 of 2,000).
- With the other solver and wider ranges, 20,000 further sets: adopting AI paid in 8,212, and knowledge rose in all of them (second check).

**Tests of the code.** The numerical search and the authors' formulas (Lemma 1, Lemma 2, Proposition 1) agree within 0.000001.

**Figure 3a** (workers per expert), set to be reported and not to decide: 14 of 14 readings agree, and the turning point is 0.3603 against 0.3605.

## 5. What it does not do
- It does not prove Proposition 1. The paper does that by algebra. The code shows it at work for the values tried.
- The agreement says that the figure, the formula and the model fit together, not that the model describes real firms.
- It says nothing about how large the effect is. The parameters are illustrations, with no source in the paper, and no data are used.
- It does not cover Figure 3b, Figure 5, the other three ways of using AI, or the extensions in the appendix.
- It is not the authors' code.

## 6. Choices the paper does not state
How the problem is solved (a numerical search), what is compared (the rise in knowledge, not its level), and the ranges of the random sets.
All are in `improved/out/choices.tsv`. None changes a parameter of the paper.

## 7. How to get the data
None is needed. The parameters are in the captions of Figures 2 and 3. The figure files are in the paper's arXiv source,
https://arxiv.org/src/2506.00532v2. They are not copied here. The values read off them are in `improved/out/figure_readings.tsv`.

## 8. How to run it
Python 3.11 with `requirements.txt`. From the folder `improved/`, under a minute in all:

    pip install -r requirements.txt
    python3 code/run_figures.py
    python3 code/checks.py
    python3 code/second_check.py

`code/read_figures.py` needs the authors' figure files. The readings are included, so the other scripts run without them. With the folder of
those files as an argument, `second_check.py` repeats the test at the 1,000 points.

## 9. Files
The authors published no code. `improved/code/` holds the programs. `improved/out/` holds the figure readings, the choices, the results, the checks of both
agents and the drawing. `improved/inputs/SOURCES.tsv` has the address of the paper's source.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 5 of 6, does not change.

## Note of 31 December 2026: the level of the study

Some levels of the census changed on this date, after a second assessment of its studies. Nothing in the code or the results of this repository changed. The level with this improvement went from 5 to 6: a model written from the paper that needs no data and gives the authors' results on their printed settings now gets level 6. The match is still an easy one, for the two reasons in section 1.

31 December 2026: as published 2 of 6, unchanged; with this improvement 5 to 6 of 6.
