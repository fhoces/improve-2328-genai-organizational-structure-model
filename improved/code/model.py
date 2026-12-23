"""The firm of Xu, Hou, Chen and Xie (arXiv 2506.00532, version 2).

Solver A searches numerically on the profit functions (Equations 1 and 2) and the constraint r_t <= x <= 1.
It uses none of the authors' solutions. Solver B holds the authors' formulas, for comparison.
All arguments may be numpy arrays of one shape.
"""
import numpy as np


# ---- the model as printed ----
def worker_time(rt, h, tv, tr):
    """Workers needed per unit of time, the bracket of Equation 2."""
    return (1 - rt) + (tv + h * tr) * rt


def profit_before(x, k, w, tc):
    """Equation 1."""
    return 1 - (w + 0.5 * k * x**2) - (w + 0.5 * k) * (1 - x) * tc


def profit_after(x, k, w, tc, tv, tr, rt, h):
    """Equation 2."""
    return 1 - (w + 0.5 * k * x**2) * worker_time(rt, h, tv, tr) - (w + 0.5 * k) * (1 - x) * tc


# ---- solver A: numerical search ----
def argmax(f, lo, hi, points=41, rounds=16):
    """Best x between lo and hi: evaluate a grid, zoom on the cells beside the best point, repeat."""
    lo, hi = np.broadcast_arrays(np.asarray(lo, float), np.asarray(hi, float))
    lo, hi = lo.copy(), hi.copy()
    u = np.linspace(0, 1, points).reshape((-1,) + (1,) * lo.ndim)
    for _ in range(rounds):
        x = lo + (hi - lo) * u
        i = np.argmax(f(x), axis=0)
        a = np.take_along_axis(x, np.maximum(i - 1, 0)[None], 0)[0]
        b = np.take_along_axis(x, np.minimum(i + 1, points - 1)[None], 0)[0]
        # stop narrowing where rounding error in f would decide
        go = (b - a) > 2e-7
        lo, hi = np.where(go, a, lo), np.where(go, b, hi)
    x = np.stack([lo, 0.5 * (lo + hi), hi])
    return np.take_along_axis(x, np.argmax(f(x), axis=0)[None], 0)[0]


def solve_before(k, w, tc):
    k, w, tc = np.broadcast_arrays(*map(lambda v: np.asarray(v, float), (k, w, tc)))
    x = argmax(lambda x: profit_before(x, k, w, tc), np.zeros(k.shape), np.ones(k.shape))
    return x, profit_before(x, k, w, tc)


def solve_after(k, w, tc, tv, tr, rt, h):
    k, w, tc, tv, tr, rt, h = np.broadcast_arrays(*map(lambda v: np.asarray(v, float), (k, w, tc, tv, tr, rt, h)))
    x = argmax(lambda x: profit_after(x, k, w, tc, tv, tr, rt, h), rt, np.ones(k.shape))
    return x, profit_after(x, k, w, tc, tv, tr, rt, h)


def threshold_h(k, w, tc, tv, tr, rt):
    """Highest error rate at which adoption still pays, by bisection on solver A's profits."""
    _, p0 = solve_before(k, w, tc)
    k, w, tc, tv, tr, rt = np.broadcast_arrays(*map(lambda v: np.asarray(v, float), (k, w, tc, tv, tr, rt)))
    lo, hi = np.zeros(k.shape), np.ones(k.shape)
    never = solve_after(k, w, tc, tv, tr, rt, lo)[1] <= p0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        ok = solve_after(k, w, tc, tv, tr, rt, mid)[1] > p0
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    return np.where(never, np.nan, lo)


def span(x, tc, workers=1.0):
    """Workers per expert: experts needed are (1 - x) tc."""
    return workers / ((1 - x) * tc)


# ---- solver B: the authors' formulas ----
def b_x0(k, w, tc):
    """Lemma 1."""
    return (k + 2 * w) * tc / (2 * k)


def b_xt(k, w, tc, tv, tr, rt, h):
    """Proposition 1."""
    return np.maximum(rt, np.minimum(1, b_x0(k, w, tc) / worker_time(rt, h, tv, tr)))


def b_ht(k, w, tc, tv, tr, rt):
    """Lemma 2, with h2a from its proof."""
    a = k + 2 * w
    h2a = (-a**2 * tc**2 + 4 * k * rt * a * tc - 4 * k * rt * (k * rt - (1 - tv) * (k * rt**2 + 2 * w))) / (4 * k * rt * tr * (k * rt**2 + 2 * w))
    return np.where(rt <= b_x0(k, w, tc), (1 - tv) / tr, h2a)
