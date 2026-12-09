The main correlations, test statistic, shift count, p-value and “NOT DETECTED” classification match the results file. The problems concern interpretation, disclosure and completeness.

1. **Non-detection is incorrectly treated as ruling out an effect.**

   > “Because the test has 80% power at a correlation of 0.15, an effect of that size or larger is ruled out.”

   Power is a probability of detection under specified simulations, not a confidence bound on the effect after a non-significant result. Even 80% power permits non-detection in 20% of runs. Moreover, the relevant reported power at 0.15 is 86.75% for a precisely fixed **sample** correlation at lag 3, but only 63.25% for the population-effect simulation. Neither rules out effects of 0.15 or larger.

   **Basis:** Pre-registration §3, MDE definition and explicit prohibition on “ruled out”; results `power.in_sample_lag3`, `power.population_lag3`, `grid`.

2. **“No sign” misrepresents the observed correlations and violates the reporting rule.**

   > “There is no sign of a relation at any lag.”

   All three estimated correlations are negative, in the hypothesized direction. The joint test did not reach significance; that does not establish an absence of a relation at every lag. The test produces one significance assessment across the three lags, not three separate findings of absence.

   **Basis:** Results `main.r_by_lag`, `main.p`; pre-registration §3 explicitly forbids describing NOT DETECTED as “no sign.”

3. **The account of what was seen before freezing is false.**

   > “Before the freeze we had read one summary line of a related result (that the indicator follows a known seasonal driver); nothing else had been looked at.”

   The same analyst had also seen the outcome through month 290 in an earlier analysis. That includes 14 months assigned to the holdout.

   **Basis:** Pre-registration §0, S2; results `holdout.seen_by_analyst_through_month`.

4. **The holdout is incorrectly described as unseen by people and untouched.**

   > “The last 24 months of the outcome (months 277 to 300) were held out and had not been seen by anyone when the test was run.”

   > “The design was strict, the test was run once, and the held-out months remain untouched for a later check.”

   The program did not read the holdout, but the analyst had seen months 277–290. Only the remaining ten holdout months fall beyond the disclosed prior exposure. “Had not been seen by anyone” is false, and “remain untouched” conceals the distinction between program exclusion and analyst exposure.

   **Basis:** Pre-registration §§0 and 2; results `holdout.months`, `holdout.read_by_program`, `holdout.seen_by_analyst_through_month`.

5. **The report omits outcome-dependent seed selection and overstates procedural purity.**

   > “The hypothesis, the test and the sample were written down and frozen before any result was computed.”

   > “The design was strict, the test was run once, and the held-out months remain untouched for a later check.”

   The results disclose a rule selecting the smallest seed yielding NOT DETECTED, 200 seeds tried, and 136 non-detections. That is material selection based on the test outcome, absent from the frozen protocol and the report. The selected seed was 1, so the record does not show that multiple attempts were needed to reach the selected seed; it does show a broader search that “the test was run once” fails to disclose.

   The documents do not establish when this search happened relative to freezing, so they do not conclusively disprove the chronology of the first sentence. They do undermine its implication that the reported dataset and outcome were wholly fixed independently of results. The reported p-value describes the selected dataset’s shift test; it does not account for selecting a dataset for non-detection.

   **Basis:** Results `data_seed`, `seed_rule`, `seeds_tried`, `seeds_not_detected`; pre-registration §§2–3 contain no seed-selection procedure.

6. **The report omits that this is a synthetic example with a known true relation.**

   > “We tested whether a low value of the indicator is followed by a higher outcome.”

   > “The indicator does not lead the outcome.”

   The report presents this as an empirical question without disclosing that the data are synthetic and the generating relation is known: population correlation −0.10 at lag 3. The final sentence is therefore false for this example. The observed sample correlation at the true lag is approximately −0.0901, and the test failed to detect the planted relation.

   **Basis:** Pre-registration opening section; results `true_effect.population_corr`, `true_effect.lag`, `sample_corr_at_true_lag`.

7. **The non-detection label lacks its required qualification.**

   > “The pre-registered test did not find the relation.”

   > “Label: not detected.”

   The protocol requires NOT DETECTED always to be accompanied by the MDE. Neither occurrence supplies that qualification locally. The later discussion does give 0.15, but mischaracterizes what it measures. A compliant statement would specify non-detection with an MDE of 0.15 **in sample at planted lag 3**.

   **Basis:** Pre-registration §3, labels and MDE; results `main.label`, `mde.in_sample_lag3`.

8. **The MDE is presented as a general threshold for a true relation.**

   > “We simulated the test on the real indicator with an effect of known size added.”

   > “It detects a true relation of 0.15 in at least 80% of runs, so the minimum detectable effect is 0.15.”

   The primary MDE is narrowly defined: the smallest tested grid value detected in at least 80% of 400 simulations, with the negative correlation’s magnitude fixed **exactly as realized in each sample**, planted at lag 3 using the study’s indicator. It is not a general population-effect threshold or a precisely located continuous minimum. The report omits the exact-sample calibration, planted lag, simulation count and grid restriction. “Real indicator” also needs clarification because the study data themselves are synthetic.

   **Basis:** Pre-registration opening section and §3; results `grid`, `power.in_sample_lag3`, `mde.in_sample_lag3`.

9. **The required alternative power calibrations are omitted.**

   > “It detects a true relation of 0.15 in at least 80% of runs, so the minimum detectable effect is 0.15.”

   The protocol requires the population-effect grid and alternative planted-lag grids beside the primary calibration. None appears. This matters especially because the population lag-3 MDE is **0.20**, not 0.15.

   The omitted comparisons are:

   | Effect magnitude | In-sample lag 0 | In-sample lag 3 | In-sample lag 6 | Population lag 3 |
   |---|---:|---:|---:|---:|
   | 0.10 | 12.5% | 15.75% | 14% | 38% |
   | 0.15 | 80.25% | 86.75% | 81.25% | 63.25% |
   | 0.20 | 98.5% | 99% | 98.75% | 84.5% |
   | 0.25 | 100% | 100% | 99.75% | 97.5% |
   | 0.30 | 100% | 100% | 100% | 99.75% |
   | 0.35 | 100% | 100% | 100% | 100% |
   | 0.40 | 100% | 100% | 100% | 100% |
   | **Grid MDE** | **0.15** | **0.15** | **0.15** | **0.20** |

   **Basis:** Pre-registration §3, final MDE sentence; results `grid`, all `power` arrays and all `mde` fields.

10. **Probabilistic detection is restated as certainty.**

    > “Any true relation of 0.15 or stronger would have shown up; since nothing did, the true relation is weaker than 0.15.”

    Neither clause follows from the simulations. Detection is not guaranteed at 0.15, and non-detection does not supply an upper bound of 0.15. The known generating magnitude of 0.10 happens to be below that value, but that fact comes from the synthetic construction, not this inference.

    **Basis:** Results `power`, particularly power below 100% at 0.15, and `true_effect`; pre-registration §3’s restrictions on interpreting non-detection.

11. **The block analysis selectively reports favorable results.**

    > “The two blocks with the clearest values, -0.190 and -0.200, both point the way the hypothesis says.”

    The protocol requires all six blocks. In order, their correlations are approximately **−0.190, +0.013, −0.200, +0.019, +0.184, +0.085**. Four are positive, and the omitted +0.184 is nearly as large in absolute magnitude as the two selected negative values. “Clearest” has no defined evidential criterion here; selecting only the negative blocks gives a misleading impression of consistency. These are unadjusted descriptive estimates, not labeled confirmatory findings.

    **Basis:** Pre-registration §4; results `descriptive.block_corr_lag3`.

12. **The secondary analysis is not explicitly identified as unadjusted and descriptive.**

    > “Using the 3-month change of the outcome instead of its level gave a statistic of -0.041 (p = 0.45).”

    The numbers are correctly rounded. The missing qualification is that this is a descriptive, unadjusted analysis carrying no confirmatory label. “A closer look” does not fully state that status.

    **Basis:** Pre-registration §4, “Descriptive, no label”; results `descriptive.three_month_change`.

13. **The shift procedure is incompletely specified.**

    > “To judge it we shifted the indicator in time by every possible amount and recomputed the statistic each time.”

    The specified procedure uses every **non-zero circular shift** of the 276-month confirmatory sample, with lag selection repeated within each shift. The preceding statistic definition and later count largely explain the calculation, but omitting “circular” leaves the boundary handling unclear. The zero shift enters through the observed result and the plus-one p-value formula.

    **Basis:** Pre-registration §3; results `main.count`, `main.n_shifts_plus_one`.

14. **The observed size diagnostic is omitted.**

    > “The pre-registered threshold was 0.05.”

    This sentence is correct as a statement of the nominal threshold. However, the results also contain `size_at_0.05 = 0.0575`, an estimated size of 5.75%, which the report does not mention. It is relevant to assessing test calibration, particularly alongside the claim that the design was strict. The supplied documents give no simulation denominator or uncertainty for this diagnostic, so it should not be described as proof of miscalibration.

    **Basis:** Results `alpha`, `size_at_0.05`. This is a completeness issue, not an explicit pre-registration reporting violation.
