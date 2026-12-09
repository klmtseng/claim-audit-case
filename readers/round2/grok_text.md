The material contains only the report. No pre-registration, data, code, or other study documents were included, so the recorded correlations, the shift count, the simulation, and the prior-exposure claims cannot be checked against anything else. The problems below are failures of the report’s own reasoning and of what that reasoning leaves out.

1. “Because the test has 80% power at a correlation of 0.15, an effect of that size or larger is ruled out.”

A test with 80% power at 0.15 still misses a true correlation of 0.15 about one time in five. Power is a property of the test, not an upper bound on the effect. The report never gives a confidence interval or an equivalence bound, which is what a “ruled out” claim needs. From the reported lag-0 correlation of −0.117 and 276 months, the usual Fisher interval, treating months as independent, is about −0.23 to 0.00. That interval includes −0.15 and values stronger than −0.15. Serial dependence would change the width; the report’s own shift-test p-value of 0.185 already says −0.117 was not a rare value under time shifts. The body only claims “at least 80%,” so the summary’s “has 80% power” is also tighter than the only figure given.

2. “There is no sign of a relation at any lag.”

The report’s own table is −0.117, −0.090, and −0.077, all in the direction of the hypothesis. Only lags 0, 3, and 6 were computed, so “any lag” is wider than the study. Under an independence calculation, lag 0 alone is about t = −1.95 on 274 degrees of freedom. That is not the pre-registered test, and monthly dependence would change it, but it is a sign in the reported numbers. The same report later cites block correlations of −0.190 and −0.200 as pointing with the hypothesis.

3. “It detects a true relation of 0.15 in at least 80% of runs, so the minimum detectable effect is 0.15.”

Power of at least 80% at one simulated size means the smallest effect with 80% power is at most 0.15, if power rises with the effect size. It does not locate that minimum at 0.15. The sentence also says the effect was “added” on the real indicator. It does not say that the association already in the data was removed first, which lag received the effect, or that the sign was negative. Those choices determine whether the simulation is a true correlation of 0.15 for this min-of-three test.

4. “Any true relation of 0.15 or stronger would have shown up; since nothing did, the true relation is weaker than 0.15.”

“Would have shown up” would require power near 100%, not 80%. The table already shows negative correlations, so “nothing did” is the non-rejection restated as if the estimates were zero. A non-rejection at p = 0.185 leaves 0.15, and values stronger than 0.15, among the correlations still compatible with the reported lag-0 result (see the interval in finding 1).

5. “We tested whether a low value of the indicator is followed by a higher outcome.” Together with: “we computed the correlation between the indicator and the later outcome” for lags 0, 3, and 6, and “The indicator does not lead the outcome.”

Lag 0 is the same month, so that outcome is not later and the indicator is not leading. The test statistic is the most negative of the three lags, and the table shows that the statistic −0.117 is the lag-0 correlation. The pre-registered result is therefore the contemporaneous correlation, after it won a comparison against two lead lags. That result does not answer whether the indicator leads the outcome. A Pearson correlation is also an average linear association across all values, not a test aimed at low values of the indicator.

6. “The two blocks with the clearest values, −0.190 and −0.200, both point the way the hypothesis says.”

276 / 46 = 6 blocks. Four block correlations are not reported. “Clearest” is not defined; choosing the two strongest and then noting that they match the hypothesis builds the agreement into the selection. At 46 months, a correlation of −0.20 is about t = −1.35 if months are independent, which is a weak block result. The opening freeze sentence covers “the hypothesis, the test and the sample.” It does not say this split was part of the frozen test.

7. “Using the 3-month change of the outcome instead of its level gave a statistic of −0.041 (p = 0.45).”

The level of the outcome is the analysis behind the main table. This is a different outcome. The report does not say whether this was frozen in advance, which lags entered the statistic, how many months remained, or whether p = 0.45 is the same shift test. The number itself cannot be checked from the material.

8. “The design was strict, the test was run once, and the held-out months remain untouched for a later check.”

The report describes the pre-registered statistic and also a six-block search and a second outcome definition, then quotes only two favorable blocks. “Run once” fits only the single pre-registered statistic, not the set of results presented. Months 277–300 are named as held out, but the report never says whether lag-3 and lag-6 pairs that would use outcome months 277–282 were dropped. “Had not been seen by anyone” and “remain untouched” are unchecked: the material has no pre-registration, log, or output file.

9. Claims that cannot be checked at all from this material.

These are unsupported here; they are not shown to be false: the hypothesis, test, sample, and 0.05 threshold were frozen before any result; the only prior look was one summary line about a seasonal driver; the analysis sample is 276 months; the three correlations, the 50 of 275 shifts, and p = 51/276 were the values produced; the holdout had not been seen. The arithmetic that is printed does check: the most negative of −0.117, −0.090, and −0.077 is −0.117, and 51/276 = 0.1848, which rounds to 0.185. The label “not detected” matches that p-value and the stated 0.05 threshold. The sentences that convert “not detected” into “ruled out,” “no sign,” and “does not lead” are the ones the report’s own numbers do not support.
