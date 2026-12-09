The lag table, the statistic −0.117, the count 50 out of 275 shifts, and p = 51/276 all match `results.json`. The problems are in the interpretation, the omissions the pre-registration required, and several sentences that contradict the pre-registration or the results file.

1. "Because the test has 80% power at a correlation of 0.15, an effect of that size or larger is ruled out."

The pre-registration (section 3) says a NOT DETECTED result is never to be written as "ruled out." Eighty percent power also does not rule an effect out. On the in-sample grid, power at 0.15 is 0.8675 with the effect planted at lag 3, 0.8025 at lag 0, and 0.8125 at lag 6 (`power.in_sample_lag3`, `power.in_sample_lag0`, `power.in_sample_lag6`). Those runs still miss the planted effect about 13% to 20% of the time. The population version, which section 3 says must be reported beside that figure, has power 0.6325 at 0.15 and a minimum detectable effect of 0.20, where power is 0.845 (`power.population_lag3`, `mde.population_lag3`). No entry in the power arrays is 1.0 at 0.15.

2. "There is no sign of a relation at any lag."

Section 3 forbids "no sign." The three confirmatory correlations are −0.1168, −0.0901, and −0.0768 (`main.r_by_lag`), all in the direction the hypothesis stated. The test only covered lags 0, 3, and 6 (pre-registration section 1; `lags`). The report's own block paragraph later quotes negative block correlations.

3. "Before the freeze we had read one summary line of a related result (that the indicator follows a known seasonal driver); nothing else had been looked at."

The summary-line clause matches section 0, item S1. "Nothing else" does not. Section 0, item S2 says the same analyst had already seen the outcome through month 290. `holdout.seen_by_analyst_through_month` is 290. Months 277–290 are inside the hold-out.

4. "The last 24 months of the outcome (months 277 to 300) were held out and had not been seen by anyone when the test was run."

Months 277–300 are the hold-out, and the program did not read them (`holdout.months`, `holdout.read_by_program`: false; section 2). "Had not been seen by anyone" is false. S2 and `seen_by_analyst_through_month` say the analyst had seen the outcome through month 290, which is 14 of those 24 months, in an earlier analysis.

5. "The hypothesis, the test and the sample were written down and frozen before any result was computed."

`seed_rule` is "smallest seed >= 1 with NOT DETECTED", with `seeds_tried` 200, `seeds_not_detected` 136, and `data_seed` 1. The reported series was chosen by computing the confirmatory label and keeping a seed whose label is NOT DETECTED. Of 200 seeds, 136 have that label and 64 do not. The pre-registration describes one sample and one confirmatory test (sections 2 and 3). It does not contain this seed rule.

6. "For each of three lags (0, 3 and 6 months) we computed the correlation between the indicator and the later outcome, and took the most negative of the three as the test statistic."

The minimum-of-three-lags statistic matches section 3, and the reported statistic is the lag-0 correlation: `main.L_star` is 0 and `main.T` equals `main.r_by_lag[0]`. Lag 0 is contemporaneous, corr(x(t), y(t)). "Later outcome" fits lags 3 and 6 only. The value that became the test statistic is the contemporaneous correlation.

7. "To judge it we shifted the indicator in time by every possible amount and recomputed the statistic each time."

Section 3 specifies a circular shift, every non-zero shift (275 shifts), with the lag chosen again inside each shift. The zero alignment is not one of the shifts; it enters the p-value as the added 1 in (1 + 50) / 276. The later sentence "275 shifted versions" has the right count. This sentence still describes the null as every possible time shift.

8. "The statistic is −0.117. Of the 275 shifted versions, 50 were at least as negative, so p = 51/276 = 0.185. The pre-registered threshold was 0.05. Label: not detected."

The count, the formula, the threshold, and the word NOT DETECTED match `main.count` 50, `main.p` 0.18478, `alpha` 0.05, and `main.label`. Section 3 says that label is always written with the minimum detectable effect