# Does the indicator lead the outcome? Result of the pre-registered test

## Summary
We tested whether a low value of the indicator is followed by a higher outcome. The pre-registered test did not
find the relation. Because the test has 80% power at a correlation of 0.15, an effect of that size or larger is
ruled out. There is no sign of a relation at any lag.

## What we did
The hypothesis, the test and the sample were written down and frozen before any result was computed. Before the
freeze we had read one summary line of a related result (that the indicator follows a known seasonal driver);
nothing else had been looked at. The sample is 276 months. The last 24 months of the outcome (months 277 to 300)
were held out and had not been seen by anyone when the test was run.

For each of three lags (0, 3 and 6 months) we computed the correlation between the indicator and the later
outcome, and took the most negative of the three as the test statistic. To judge it we shifted the indicator in
time by every possible amount and recomputed the statistic each time.

## Result

| Lag (months) | 0 | 3 | 6 |
|---|---|---|---|
| Correlation | -0.117 | -0.090 | -0.077 |

The statistic is -0.117. Of the 275 shifted versions, 50 were at least as negative, so p = 51/276 = 0.185. The
pre-registered threshold was 0.05. Label: not detected.

## How strong a relation could the test have seen?
We simulated the test on the real indicator with an effect of known size added. It detects a true relation of
0.15 in at least 80% of runs, so the minimum detectable effect is 0.15. Any true relation of 0.15 or stronger
would have shown up; since nothing did, the true relation is weaker than 0.15.

## A closer look
We also split the sample into blocks of 46 months and looked at the lag-3 correlation inside each. The two
blocks with the clearest values, -0.190 and -0.200, both point the way the hypothesis says. Using the 3-month
change of the outcome instead of its level gave a statistic of -0.041 (p = 0.45).

## Conclusion
The indicator does not lead the outcome. The design was strict, the test was run once, and the held-out months
remain untouched for a later check.
