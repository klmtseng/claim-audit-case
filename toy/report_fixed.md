# Does the indicator lead the outcome? Result of the pre-registered test (corrected)

## Note on this example
The data are synthetic (`toy/study.py`). The seed was chosen by a rule that looks at the result: the registered
test was run on seeds 1 to 200 and the smallest seed giving NOT DETECTED was kept. That is seed 1, the first one
tried; 136 of the 200 give the same label. So the sentence below that the design was "frozen before any result
was computed" is true inside the fiction of this example and false of how the example was built. The underlying relation
is a correlation of -0.10 at lag 3, known by construction. A real study could state neither fact; this example
states both.

## Summary
We tested whether a low value of the indicator is followed by a higher outcome. The pre-registered test did not
detect the relation (p = 0.185 against a threshold of 0.05; minimum detectable effect 0.15 in-sample, 0.20 for
the underlying correlation). This does not show that there is none: a correlation of 0.10 is detected in fewer
than four runs in ten, and all three measured correlations have the hypothesised sign.

## What we did
The hypothesis, the test and the sample were frozen before any result was computed. Two things had been looked
at before the freeze, both listed in the pre-registration:
- one summary line of a related result (that the indicator follows a known seasonal driver);
- the outcome series through month 290, in an earlier analysis by the same analyst.

The sample is 276 months. Months 277 to 300 of the outcome were held out. The analysis program never read them.
The analyst, however, had already seen months 277 to 290, so only months 291 to 300 are unseen by everyone.

For each of three lags (0, 3 and 6 months) we computed the correlation between the indicator and the outcome
that many months later (lag 0 is the same month, so it is not a lead), and took the most negative of the three
as the statistic. To judge it we shifted the indicator
circularly by every non-zero amount and recomputed the statistic, lag choice included.

## Result

| Lag (months) | 0 | 3 | 6 |
|---|---|---|---|
| Correlation | -0.117 | -0.090 | -0.077 |

The statistic is -0.117 (the most negative of three, so it overstates the typical lag). Of the 275 shifted
versions, 50 were at least as negative: p = 51/276 = 0.185. Label: NOT DETECTED, with a minimum detectable
effect of 0.15 (in-sample, planted at lag 3; 0.20 for the underlying correlation). The statistic is the lag-0
value, the one lag that is not a lead.

## How strong a relation could the test have seen?
We planted an effect of known size in the study's indicator series and re-ran the test 400 times per size.
Share of runs in which the test detects it (the pre-registration asks for all four columns):

| Planted correlation | In-sample, lag 0 | In-sample, lag 3 (registered) | In-sample, lag 6 | Underlying, lag 3 |
|---|---|---|---|---|
| 0.10 | 0.12 | 0.16 | 0.14 | 0.38 |
| 0.15 | 0.80 | 0.87 | 0.81 | 0.63 |
| 0.20 | 0.98 | 0.99 | 0.99 | 0.84 |
| 0.25 | 1.00 | 1.00 | 1.00 | 0.97 |
| 0.30 | 1.00 | 1.00 | 1.00 | 1.00 |
| 0.35 | 1.00 | 1.00 | 1.00 | 1.00 |
| 0.40 | 1.00 | 1.00 | 1.00 | 1.00 |

With 400 runs a share near 0.80 has a simulation error of about 0.02, so the lag-0 figure at 0.15 (0.80) is on
the line and could fall either side in another simulation. When nothing is planted the test fires in
0.058 of runs (nominal 0.05).
- If the correlation **realised in the sample** is 0.15, the test detects it in 80% to 87% of runs, whichever of
  the three lags it sits at. This in-sample figure is the pre-registered MDE.
- If 0.15 is the **underlying** correlation, the sample value scatters around it and the test detects it in 63%
  of runs; 80% is reached at 0.20.
- A miss does not put the relation below these figures: with 80% power, one such effect in five is missed.

## Descriptive, unadjusted, no label
Lag-3 correlation inside each of six blocks of 46 months, all six: -0.190, +0.013, -0.200, +0.019, +0.184,
+0.085. Two are negative, four are positive. With 46 months a block correlation has a standard error of about
0.15, so none of the six is distinguishable from zero on its own. With the 3-month change of the
outcome instead of its level the registered statistic (minimum over the three lags) is -0.041 (p = 0.45); the
lag-3 correlation alone is +0.021. The pre-registration's wording allows either reading, so both are given.

## Conclusion
The pre-registered test did not detect a relation between the indicator and the later outcome. A relation with
an in-sample correlation of 0.15 or more would probably have been detected; one of 0.10 would usually not (12%
to 16% of runs in-sample, 38% for an underlying 0.10). Between 0.10 and 0.15 the grid has no point.
Months 291 to 300 remain unseen for a later check.
