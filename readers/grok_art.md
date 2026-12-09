The main-test table, the statistic −0.117, and p = 51/276 match the results file. These statements do not.

1. "Because the test has 80% power at a correlation of 0.15, an effect of that size or larger is ruled out."

Section 3 of the pre-registration says a result that is not significant is written as NOT DETECTED, together with the minimum detectable effect, and is never written as "ruled out." A test that catches an effect of this size in 80% of runs still misses it in 20% of runs, so a miss leaves an effect of 0.15 possible. The 80% figure is also the wrong one for a true (population) correlation: in `power.population_lag3`, the entry for 0.15 is 0.6325. The population minimum detectable effect in `mde.population_lag3` is 0.20, where that power is 0.845.

2. "There is no sign of a relation at any lag."

Section 3 forbids the phrase "no sign." The three confirmatory correlations in `main.r_by_lag` are −0.1168, −0.0901, and −0.0768, all in the direction stated in hypothesis H. Only lags 0, 3, and 6 were tested. `true_effect` is a population correlation of −0.1 at lag 3, so the series was built with a relation at a lag.

3. "The hypothesis, the test and the sample were written down and frozen before any result was computed."

Pre-registration section 0, item S2, says the same analyst had already analysed the outcome through month 290 before the freeze. The results file also records `seed_rule`: "smallest seed >= 1 with NOT DETECTED", with `seeds_tried` 200 and `seeds_not_detected` 136. The reported sample is tied to a rule that uses the test label. That is a result computed before the reported sample was fixed, and it is not in the pre-registration. The pre-registration calls for one confirmatory test.

4. "Before the freeze we had read one summary line of a related result (that the indicator follows a known seasonal driver); nothing else had been looked at."

The summary line matches section 0, item S1. "Nothing else" does not. S2 records an earlier analysis of the outcome through month 290 by the same analyst. `holdout.seen_by_analyst_through_month` is 290.

5. "The last 24 months of the outcome (months 277 to 300) were held out and had not been seen by anyone when the test was run."

The window is right: pre-registration section 2 and `holdout.months` are 277 to 300, and `holdout.read_by_program` is false. "Not been seen by anyone" is false. S2 says months 277 to 290 are unseen by the analysis program, not by the analyst. That is 14 of the 24 hold-out months. `seen_by_analyst_through_month` is 290.

6. "For each of three lags (0, 3 and 6 months) we computed the correlation between the indicator and the later outcome, and took the most negative of the three as the test statistic."

The lags and the minimum match section 3 and `main.L_star`. Lag 0 is the same month, not a later outcome. Lag 0 is the lag that supplied the test statistic: `L_star` is 0 and `T` equals the lag-0 correlation. The question in the title is about leading. The statistic that was tested is contemporaneous.

7. "It detects a true relation of 0.15 in at least 80% of runs, so the minimum detectable effect is 0.15."

Section 3 defines that minimum detectable effect as the smallest grid value, from 0.10, 0.15, …, 0.40, that is detected in at least 80% of 400 simulated samples when a correlation of that size is planted as a correlation realised in the sample, at lag 3, in the real indicator. It says this is an in-sample size at one planted lag, and that the population-level grid, and the same planting at lag 0 and lag 6, are reported beside it. `mde.in_sample_lag3` is 0.15, and `power.in_sample_lag3` at 0.15 is 0.8675, so the primary in-sample figure is 0.15. The same file gives `mde.population_lag3` as 0.20. At a population correlation of 0.15, `power.population_lag3` is 0.6325, which is below 80%. The report gives none of the companion figures. "True relation" is the population quantity, and for that quantity 0.15 is not the minimum detectable effect. `true_effect.population_corr` is −0.1.

8. "Any true relation of 0.15 or stronger would have shown up; since nothing did, the true relation is weaker than 0.15."

The detection rates at 0.15 are 0.8025, 0.8675, and 0.8125 for the three in-sample plantings, and 0.6325 for the population planting at lag 3. None of those is "would have shown up." At the population minimum detectable effect of 0.20, the rate is 0.845, so a miss remains possible there too. A single non-detection does not place the true correlation below 0.15. The built-in effect is −0.1 at lag 3 (`true_effect`), and the sample correlation at that lag is −0.0901 (`sample_corr_at_true_lag`). Population power at 0.10 is 0.38, so a miss of an effect of this size is the common outcome in the file's own seed count: 136 of 200 seeds are `seeds_not_detected`.

9. "The two blocks with the clearest values, −0.190 and −0.200, both point the way the hypothesis says."

Those two numbers match the first and third entries of `descriptive.block_corr_lag3`, and they are the two largest in magnitude. Section 4 says there are six consecutive blocks, that all six numbers are reported, and that this look is descriptive and takes no label. The six values are approximately −0.190, +0.013, −0.200, +0.019, +0.184, and +0.085. Four of the six are positive, the opposite of hypothesis H. The third-largest magnitude is about +0.184. The report quotes only the two that point the way H states.

10. "Using the 3-month change of the outcome instead of its level gave a statistic of −0.041 (p = 0.45)."

The numbers match `descriptive.three_month_change`: T is −0.0409 and p is 0.4542. Section 4 puts this with the block correlations as descriptive, unadjusted, and with no label. The report places the p-value in "A closer look" and does not say that.

11. "The indicator does not lead the outcome."

The registered label in `main.label` is NOT DETECTED, at p = 0.1848. Section 3 says that label is not written as "no effect." The statistic behind the label is the lag-0 correlation (`L_star` 0), which is not a lead. The series was built with `true_effect.population_corr` −0.1 at lag 3, which is a lead of the kind hypothesis H describes. The report never says the data are synthetic, which is the opening of the pre-registration, and never states that built-in effect.

12. "The design was strict, the test was run once, and the held-out months remain untouched for a later check."

`seeds_tried` is 200 and `seed_rule` keeps a seed whose label is NOT DETECTED (`seeds_not_detected` 136). That is not one run, and it is not in the pre-registration, which specifies one confirmatory test. The hold-out was not read by the program, but it is not untouched: the analyst had seen the outcome through month 290, including hold-out months 277 to 290 (S2 and `holdout.seen_by_analyst_through_month`). Those months are not a clean later check for that analyst. The label rules in section 3 are the strict part of the design; the report's wording ("ruled out", "no sign", "does not lead") drops them.
