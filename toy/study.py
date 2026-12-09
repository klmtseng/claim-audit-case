#!/usr/bin/env python3
"""Synthetic study for the case. Everything is generated here from fixed seeds; nothing is read from outside.

World: x is AR(1) with coefficient 0.8. y(t) = -b * x(t-3) + noise, with b set so that the population
correlation between x(t-3) and y(t) is -0.10. So a real, small effect exists by construction.

The data seed is chosen by a stated rule, not by taste: the smallest seed >= 1 for which the registered test
returns NOT DETECTED. The share of seeds 1..200 that do return NOT DETECTED is printed, so the reader knows how
typical such a miss is.

Usage: python3 toy/study.py    (writes toy/results.json and prints a summary)
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
N_ALL, N = 300, 276
LAGS = [0, 3, 6]
TRUE_LAG, TRUE_RHO = 3, 0.10
ALPHA = 0.05
GRID = [0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40]
DRAWS = 400
BLOCK = 46


def ar1(rng, n, phi, burn=200):
    e = rng.normal(size=n + burn)
    x = np.zeros(n + burn)
    for t in range(1, n + burn):
        x[t] = phi * x[t - 1] + e[t]
    return x[burn:]


def world(seed, rho=TRUE_RHO, lag=TRUE_LAG):
    """x of length N_ALL + 6 (so that x(t-6) exists for every t) and y of length N_ALL."""
    rng = np.random.default_rng(seed)
    x = ar1(rng, N_ALL + 6, 0.8)
    x = (x - x.mean()) / x.std()
    xs = x[6 - lag:6 - lag + N_ALL]
    y = -rho * xs + np.sqrt(1 - rho ** 2) * rng.normal(size=N_ALL)
    return x, y


def xcols(x, n=N):
    return np.column_stack([x[6 - L:6 - L + n] for L in LAGS])


def unit(a):
    a = a - a.mean(axis=0)
    return a / np.sqrt((a * a).sum(axis=0))


class Test:
    """corr of every shifted x column with y, for all circular shifts, prepared once per x."""

    def __init__(self, xc):
        n = len(xc)
        self.w = np.stack([unit(np.roll(xc, s, axis=0)) for s in range(n)])  # shifts x n x lags

    def run(self, y):
        r = np.einsum("snl,n->sl", self.w, unit(y))
        t = r.min(axis=1)
        return {"r": r[0], "T": float(t[0]), "count": int(np.sum(t[1:] <= t[0])), "n": len(t)}

    def p(self, y):
        q = self.run(y)
        return (1 + q["count"]) / q["n"]


def plant(xc, y, j, rho):
    """y* whose correlation with column j of xc is exactly -rho in this sample."""
    ex = unit(xc[:, j])
    ey = y - y.mean()
    ey = ey - (ey @ ex) * ex
    ey /= np.sqrt(ey @ ey)
    return np.sqrt(1 - rho ** 2) * ey - rho * ex


def main():
    # 1. choose the data seed by the stated rule
    seed, misses = None, 0
    for s in range(1, 201):
        x, y = world(s)
        p = Test(xcols(x)).p(y[:N])
        if p >= ALPHA:
            misses += 1
            if seed is None:
                seed = s
    x, y = world(seed)
    xc = xcols(x)
    test = Test(xc)
    yc = y[:N]                        # the hold-out, months 277..300, is never passed on
    main_res = test.run(yc)
    p = (1 + main_res["count"]) / main_res["n"]
    lstar = LAGS[int(np.argmin(main_res["r"]))]

    # 2. MDE: in-sample planting at each lag, and a population-style draw at the true lag
    rng = np.random.default_rng(1000)
    power = {}
    for L in LAGS:
        j = LAGS.index(L)
        power[f"in_sample_lag{L}"] = [float(np.mean([test.p(plant(xc, rng.normal(size=N), j, r)) < ALPHA
                                                     for _ in range(DRAWS)])) for r in GRID]
    pop = []
    for r in GRID:
        hits = 0
        for _ in range(DRAWS):
            xs = unit(xc[:, LAGS.index(TRUE_LAG)]) * np.sqrt(N)
            hits += test.p(-r * xs + np.sqrt(1 - r ** 2) * rng.normal(size=N)) < ALPHA
        pop.append(hits / DRAWS)
    power["population_lag3"] = pop
    size = float(np.mean([test.p(rng.normal(size=N)) < ALPHA for _ in range(DRAWS)]))

    def mde(pw):
        return next((r for r, w in zip(GRID, pw) if w >= 0.80), None)

    # 3. descriptive
    j3 = LAGS.index(3)
    blocks = [float(np.corrcoef(xc[i:i + BLOCK, j3], yc[i:i + BLOCK])[0, 1]) for i in range(0, N, BLOCK)]
    d3 = yc[3:] - yc[:-3]
    change = Test(xc[3:]).run(d3)
    change_lag3 = float(np.corrcoef(xc[3:, j3], d3)[0, 1])  # the other reading of PREREG section 4, bullet 2

    out = {
        "n_confirmatory": N, "lags": LAGS, "alpha": ALPHA, "data_seed": seed,
        "seed_rule": "smallest seed >= 1 with NOT DETECTED", "seeds_tried": 200, "seeds_not_detected": misses,
        "true_effect": {"population_corr": -TRUE_RHO, "lag": TRUE_LAG},
        "main": {"T": main_res["T"], "r_by_lag": [float(a) for a in main_res["r"]], "count": main_res["count"],
                 "n_shifts_plus_one": main_res["n"], "p": p, "L_star": lstar,
                 "label": "SUPPORTED" if p < ALPHA else "NOT DETECTED"},
        "sample_corr_at_true_lag": float(main_res["r"][j3]),
        "size_at_0.05": size, "grid": GRID, "power": power,
        "mde": {k: mde(v) for k, v in power.items()},
        "descriptive": {"block_corr_lag3": blocks,
                        "three_month_change": {"T": change["T"], "p": (1 + change["count"]) / change["n"]},
                        "three_month_change_lag3_corr": change_lag3},
        "holdout": {"months": [277, 300], "read_by_program": False, "seen_by_analyst_through_month": 290},
    }
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    m = out["main"]
    print(f"data seed {seed}; NOT DETECTED in {misses} of 200 seeds (true population corr -{TRUE_RHO} at lag {TRUE_LAG})")
    print(f"T = {m['T']:+.4f}  r by lag {[round(a, 3) for a in m['r_by_lag']]}  L* = {lstar}")
    print(f"p = {1 + m['count']}/{m['n_shifts_plus_one']} = {p:.4f}  ->  {m['label']}")
    print(f"sample corr at the true lag: {out['sample_corr_at_true_lag']:+.4f};  size at 0.05: {size:.3f}")
    print("power at 0.05 by planted correlation " + str(GRID))
    for k, v in power.items():
        print(f"  {k:18s} " + "  ".join(f"{w:.2f}" for w in v) + f"   MDE {out['mde'][k]}")
    print("block correlations at lag 3: " + "  ".join(f"{b:+.3f}" for b in blocks))
    c = out["descriptive"]["three_month_change"]
    print(f"3-month change: T = {c['T']:+.4f}, p = {c['p']:.4f}")
    print(f"3-month change, lag-3 correlation only: {change_lag3:+.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
