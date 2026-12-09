#!/usr/bin/env python3
"""How stable is "80% power at 0.15" under the simulation seed? Same data (seed 1), same test, the in-sample
planting at each lag and the population draw at lag 3, with six other simulation seeds. 400 runs per cell.
Usage: python3 toy/mde_seed_check.py"""
import numpy as np
import study as S

x, y = S.world(1)
xc = S.xcols(x)
test = S.Test(xc)
print("simulation seed | in-sample 0.15 at lag 0, 3, 6 | population 0.15 and 0.20 at lag 3")
for seed in range(2001, 2007):
    rng = np.random.default_rng(seed)
    ins = [np.mean([test.p(S.plant(xc, rng.normal(size=S.N), j, 0.15)) < S.ALPHA for _ in range(S.DRAWS)])
           for j in range(3)]
    xs = S.unit(xc[:, 1]) * np.sqrt(S.N)
    pop = [np.mean([test.p(-r * xs + np.sqrt(1 - r ** 2) * rng.normal(size=S.N)) < S.ALPHA
                    for _ in range(S.DRAWS)]) for r in (0.15, 0.20)]
    print(f"{seed}            | " + "  ".join(f"{a:.4f}" for a in ins) + "        | " + "  ".join(f"{a:.4f}" for a in pop))
