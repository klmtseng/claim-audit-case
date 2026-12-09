The report’s main numbers match the results file. Several of its claims do not. The serious problems are the hold-out disclosure, the power claim, and selective reporting of the block correlations.

1. “Before the freeze we had read one summary line of a related result (that the indicator follows a known seasonal driver); nothing else had been looked at.”

The first clause matches pre-registration item S1. The second clause is false. Section 0 also lists S2: the same analyst had already looked at the outcome series through month 290. That includes the whole confirmatory outcome (months 1–276) and 14 months of the hold-out. The results file records the same fact: `seen_by_analyst_through_month` is 290.

2. “The last 24 months of the outcome (months 277 to 300) were held out and had not been seen by anyone when the test was run.”

The dates and the 24-month length match the pre-registration. “Had not been seen by anyone” does not. The pre-registration says months 277–290 were unseen by the analysis program, not by the analyst. The results file has `read_by_program: false` and `seen_by_analyst_through_month: 290`. Months 291–300 are not described as seen. Months 277–290 are.

3. “Because the test has 80% power at a correlation of 0.15, an effect of that size or larger is ruled out.”

This is wrong in two ways. The pre-registration forbids writing a non-detection as “ruled out.” It also defines the 0.15 figure as an in-sample correlation planted in the real indicator, not as a population correlation that the test has 80% power to catch. In the results file, the in-sample detection rates at 0.15 are 0.8025, 0.8675 and 0.8125 for lags 0, 3 and 6. The population rate at lag 3 is 0.6325. The population minimum detectable effect on that same grid is 0.20, where the rate is 0.845. A test that misses a 0.15 effect about one time in five, or about 37% of the time in the population simulation, has not ruled that effect out. The pre-registration also required the population grid, and the lag-0 and lag-6 grids, to be reported beside the in-sample lag-3 result. None of those appear.

4. “There is no sign of a relation at any lag.”

The pre-registration forbids “no sign.” The three confirmatory correlations are −0.117, −0.090 and −0.077, all in the direction the hypothesis stated. Only lags 0, 3 and 6 were tested, so “any lag” is wider than the test. The six block correlations also take both signs.

5. “For each of three lags (0, 3 and 6 months) we computed the correlation between the indicator and the later outcome, and took the most negative of the three as the test statistic.”

The lags and the minimum match the pre-registration and the results file. “Later outcome” does not fit lag 0, which is the same month. The results file has `L_star: 0`, so the statistic that entered the test, −0.117, is the contemporaneous correlation. The two actual leads are the weaker ones, −0.090 and −0.077.

6. “To judge it we shifted the indicator in time by every possible amount and recomputed the statistic each time.”

The count is repaired in the next section: 275 shifts, plus the observed alignment, gives the denominator 276. What is missing here is the procedure that was frozen. The pre-registration says the indicator is moved circularly, and only by every non-zero shift. A circular shift and a ordinary time shift are not the same null.

7. “We simulated the test on the real indicator with an effect of known size added. It detects a true relation of 0.15 in at least 80% of runs, so the minimum detectable effect is 0.15.”

The in-sample part of this is supported. At a planted in-sample correlation of 0.10, detection is 0.125, 0.1575 and 0.14, all below 80%. At 0.15, all three in-sample rates are at least 80%, and the file’s in-sample minimum detectable effects are 0.15. Calling that a “true relation” drops the restriction the pre-registration states: the planted value is a correlation realised in the sample, at one lag, and the population version must be reported next to it. Against a population correlation of 0.15 at lag 3, detection is 0.6325, and the population minimum detectable effect is 0.20.

8. “Any true relation of 0.15 or stronger would have shown up; since nothing did, the true relation is weaker than 0.15.”

A minimum detectable effect is a power benchmark, not an upper bound. Under the in-sample simulations, a correlation of 0.15 is missed about 13% of the time at lag 3 and about 20% at lag 0. Under the population simulation it is missed about 37% of the time. The point estimates also did show negative correlations; they did not cross 0.05. The pre-registration says a NOT DETECTED result is never to be written as “no effect” or “ruled out.”

9. “The two blocks with the clearest values, −0.190 and −0.200, both point the way the hypothesis says.”

Those two rounded values match the results file, −0.19036 and −0.20012. The pre-registration says all six block correlations are reported, unadjusted. The other four are about +0.013, +0.019, +0.184 and +0.085. Four of the six point against the hypothesis. The +0.184 block is almost as large in magnitude as −0.190, so it is not the case that the two negative blocks are the two clearest. The sentence reports only the two that agree with the hypothesis.

10. “Label: not detected.”

The label value matches the results file: p = 51/276 = 0.18478, which the report rounds to 0.185, above 0.05. The frozen rule says NOT DETECTED is always written with the minimum detectable effect. This line has none, and the effect given elsewhere is missing the in-sample and population qualifiers above.

11. “The indicator does not lead the outcome.”

The frozen label is NOT DETECTED, not a finding of no lead. The test covered lags 0, 3 and 6 only. The statistic it judged is the lag-0 correlation. The lag-3 and lag-6 correlations are negative and smaller. Nothing in the results file supports changing “not detected” into “does not lead.”

12. “The design was strict, the test was run once, and the held-out months remain untouched for a later check.”

“Run once” agrees with the pre-registration and with the single confirmatory result in the file. I cannot tell from these documents whether other unrecorded runs happened. “Remain untouched” conflicts with finding 2: the analyst had seen the outcome through month 290, so 14 of the 24 hold-out months had already been seen. “Strict” is the report’s own description. The same sentence omits the prior look that the pre-registration disclosed.

These statements are consistent with the documents. The confirmatory sample is 276 months. The table rounds the three correlations correctly. The statistic −0.117 is the minimum, from 50 of 275 shifts, and p = 51/276. The threshold 0.05 and the three-month-change result, −0.041 with p = 0.45, match the file. The blocks are 46 months, and six of them make 276.

I cannot check the following from this material. The documents assert, but do not independently show, that the freeze happened before any result of this test was computed. They do not show that the seasonal-driver summary is itself correct. They show that one confirmatory result was recorded, not that no other analysis was run.
