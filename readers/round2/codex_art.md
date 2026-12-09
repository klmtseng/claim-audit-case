The main correlations, test statistic, shift count, p-value and “NOT DETECTED” decision agree with the results file. The problems are in the interpretation, disclosure and completeness of the report.

1. **The account of prior exposure contradicts the pre-registration.**

   > “Before the freeze we had read one summary line of a related result (that the indicator follows a known seasonal driver); nothing else had been looked at.”

   “Nothing else” is false. Section 0, S2 of the pre-registration says the same analyst had already seen the outcome through month 290 in an earlier analysis. This includes both the confirmatory period and part of the hold-out. That exposure should be disclosed; it does not itself prove that the subsequent test was changed.

2. **The hold-out was not unseen by everyone.**

   > “The last 24 months of the outcome (months 277 to 300) were held out and had not been seen by anyone when the test was run.”

   Both the pre-registration and the results file say the analyst had seen outcomes through month 290. Thus 14 of the 24 held-out months had already been seen. The supported claim is that the **analysis program** did not read the hold-out.

3. **Non-detection does not rule out an effect at the power threshold.**

   > “Because the test has 80% power at a correlation of 0.15, an effect of that size or larger is ruled out.”

   > “Any true relation of 0.15 or stronger would have shown up; since nothing did, the true relation is weaker than 0.15.”

   Power of 80% allows failures to detect the specified effect in approximately 20% of runs under the relevant simulation conditions. It is not a guarantee, nor does a non-significant result establish an upper bound on the effect. No confidence bound or other exclusion analysis is supplied. The pre-registration also explicitly prohibits describing non-detection as “ruled out.”

4. **The power and MDE statements conflate realised sample correlations with population effects.**

   > “We simulated the test on the real indicator with an effect of known size added.”

   > “It detects a true relation of 0.15 in at least 80% of runs, so the minimum detectable effect is 0.15.”

   The registered primary MDE concerns a negative correlation of specified **magnitude realised exactly in the simulated sample**, planted at lag 3. It is the smallest qualifying value on a discrete grid, not an unrestricted minimum or a general population-effect threshold.

   The results give 86.75% detection at an in-sample magnitude of 0.15 at lag 3. For a population-level effect of magnitude 0.15, detection is only 63.25%; the population-level grid MDE is 0.20, with 84.5% detection. Calling both a “true relation” conceals this material distinction. The report should also clarify that 0.15 denotes magnitude: the hypothesised correlation is negative.

5. **The required power comparisons and simulation details are omitted.**

   > “It detects a true relation of 0.15 in at least 80% of runs, so the minimum detectable effect is 0.15.”

   Section 3 of the pre-registration requires the population-level grid and the other planted-lag comparisons alongside the primary result. The results file supplies all four grids, but the report presents none of them. At magnitude 0.15, the supplied comparisons are:

   | Simulation | Detection rate | Grid MDE |
   |---|---:|---:|
   | In-sample, lag 0 | 80.25% | 0.15 |
   | In-sample, lag 3 | 86.75% | 0.15 |
   | In-sample, lag 6 | 81.25% | 0.15 |
   | Population, lag 3 | 63.25% | 0.20 |

   The report also omits the registered 400 simulations and grid of 0.10 to 0.40 in steps of 0.05. These are estimated detection rates, not exact guarantees of power.

6. **The absence-of-relation conclusions exceed what the test establishes.**

   > “There is no sign of a relation at any lag.”

   > “The indicator does not lead the outcome.”

   The result establishes failure to detect the registered negative association using the combined test over lags 0, 3 and 6. It does not establish absence of a relationship, including at untested lags or in other forms. All three reported correlations are negative, although the combined result is not statistically significant.

   Moreover, the strongest observed correlation is at lag 0, which is contemporaneous rather than a temporal lead. The pre-registration explicitly forbids “no sign” language for this outcome.

7. **The decision label is missing its required qualification.**

   > “Label: not detected.”

   This decision matches the results file, but the pre-registration requires “NOT DETECTED” always to be written with the MDE. The standalone label omits that qualification. The later MDE discussion does not adequately repair this because it misrepresents what the MDE measures.

8. **The block analysis selectively reports the two negative results.**

   > “The two blocks with the clearest values, -0.190 and -0.200, both point the way the hypothesis says.”

   The pre-registration requires all six block correlations, unadjusted and descriptive. In chronological order, they are approximately:

   **−0.190, +0.013, −0.200, +0.019, +0.184, +0.085.**

   Four of six are positive, opposite to the hypothesis. The positive correlation of +0.184 is also close in magnitude to −0.190. Selecting only the negative blocks and calling them “clearest” gives a misleading account of the pattern. No uncertainty estimates or criterion for “clearest” are provided. The pre-registration also says opposite-sign relations are reported without a label.

9. **The report omits the available test-size diagnostic.**

   > “The pre-registered threshold was 0.05.”

   The nominal threshold is correctly reported, but the results file additionally gives `size_at_0.05 = 0.0575`, which the report leaves out. This is relevant to assessing calibration at the stated threshold.

   The material does not specify the diagnostic’s simulation procedure or number of runs, so it cannot establish whether the difference from 0.05 is meaningful. It should be disclosed with that limitation rather than treated as proof that the test is miscalibrated.

10. **The closing description overstates the hold-out’s integrity and leaves execution claims unverified.**

   > “The design was strict, the test was run once, and the held-out months remain untouched for a later check.”

   “Untouched” is misleading given the analyst’s prior exposure to 14 hold-out months. The material supports only that the program did not read them. “Strict” also obscures the report’s departures from the registered reporting requirements.

   The pre-registration specifies one confirmatory test, and the file contains one main result, but neither proves that the test was executed only once. No execution history is supplied.

11. **The claimed timing and implementation cannot be independently checked from these documents.**

   > “The hypothesis, the test and the sample were written down and frozen before any result was computed.”

   > “To judge it we shifted the indicator in time by every possible amount and recomputed the statistic each time.”

   The pre-registration asserts the freeze timing, and the results are consistent with the specified 275 non-zero shifts and recalculation of the minimum across lags. However, there is no timestamped history, code, raw data or full shift distribution to verify those claims independently. The report also omits that the registered shifts were **circular**, a substantive detail of the null procedure.

   The same limitation applies to independently reproducing the correlations, power simulations and three-month-change result. Their reported numerical summaries agree with the supplied JSON, but agreement with that file is not verification of the underlying calculations.
