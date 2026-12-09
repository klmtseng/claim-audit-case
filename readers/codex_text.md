The report supports a narrow conclusion: **the reported test did not reject its null hypothesis at the 0.05 threshold.** It does not establish that there is no relation or that effects of magnitude 0.15 or larger are excluded.

Below, I distinguish errors from claims that cannot be assessed using the report alone. Missing information is not proof that the underlying work was done incorrectly.

1. **“Because the test has 80% power at a correlation of 0.15, an effect of that size or larger is ruled out.”**

   This inference is wrong. A test with 80% power fails to reject in 20% of repetitions under the particular effect and assumptions used to calculate that power. Non-rejection therefore does not rule out that effect. Excluding effects requires an appropriate confidence bound, equivalence test, or other explicit inferential procedure.

   **Basis:** The definition of statistical power; the report provides no such exclusion analysis.

2. **“There is no sign of a relation at any lag.”**

   This overstates both the results and their scope. All three reported correlations are negative, which is the hypothesized direction, although the combined test is not significant. Only lags 0, 3, and 6 are reported, so “any lag” also suggests broader coverage than the report provides.

   **Basis:** The correlation table and the stated three-lag testing procedure. Descriptive evidence in a direction is distinct from statistically significant evidence.

3. **“The hypothesis, the test and the sample were written down and frozen before any result was computed.”**

   This needs a scope clarification. The next sentence says a related result was read before the freeze, so “any result” cannot literally mean any relevant result. It could mean any result from this particular test, which would be consistent. The claimed registration timing is also not independently assessable without a dated record.

   **Basis:** The report’s own disclosure of prior knowledge. That disclosure does **not**, by itself, invalidate the preregistration.

4. **“Before the freeze we had read one summary line of a related result (that the indicator follows a known seasonal driver); nothing else had been looked at.”**

   The implications of this prior information are left unexplained. It could have informed the hypothesis or lag choices. It also raises a question about shared seasonality: if the outcome follows the same driver, an association might reflect that common pattern. The report does not say whether the outcome does so or how seasonality was handled.

   **Basis:** The disclosed seasonal association and the absence of a description of seasonal controls or treatment. This is an unresolved issue, not evidence that confounding actually occurred.

5. **“The sample is 276 months.”**  
   **“For each of three lags (0, 3 and 6 months) we computed the correlation between the indicator and the later outcome, and took the most negative of the three as the test statistic.”**

   These statements omit the actual paired sample sizes and boundary rules. With data restricted to months 1–276, ordinary pairing gives 276, 273, and 270 pairs at these lags, unless a common window or another convention is used. Pairing all 276 indicator months with later outcomes at positive lags would require outcomes beyond month 276. Also, lag 0 measures a contemporaneous association, not an association with a *later* outcome.

   **Basis:** The stated sample length and lag definitions. Different boundary choices affect both interpretation and calibration.

6. **“The last 24 months of the outcome (months 277 to 300) were held out and had not been seen by anyone when the test was run.”**

   This is a claim about data access that cannot be verified from the text. More importantly, the missing lag-boundary and preprocessing details prevent checking whether those months were excluded from every analysis step. The report does not establish that leakage happened, but it does not document its prevention.

   **Basis:** Positive lags can cross the training/holdout boundary, and preprocessing can also use held-out information unless restricted.

7. **“To judge it we shifted the indicator in time by every possible amount and recomputed the statistic each time.”**

   The shift procedure and its justification are incomplete. The count of 275 shifted versions suggests circular shifts of a 276-month series, but wrapping is not specified. Nor is the null hypothesis under which these shifts are valid. Time shifts are not automatically a valid reference distribution for arbitrary seasonal, trending, or otherwise nonstationary series; validity requires suitable invariance assumptions or a defensible calibration.

   **Basis:** The reported shift count, the time-series setting, and the disclosed seasonality. Recomputing the minimum across all three lags on each shift does appropriately incorporate that particular lag search, **if** the shift procedure itself is valid.

8. **“Of the 275 shifted versions, 50 were at least as negative, so p = 51/276 = 0.185.”**

   The arithmetic is correct to rounding. Counting the observed arrangement alongside the 275 alternatives can also be appropriate. What remains unsupported is whether this fraction is a calibrated p-value for the scientific null being tested, because the shift assumptions and implementation are missing.

   **Basis:** \(51/276 \approx 0.1848\), together with the limitations in finding 7. There is no demonstrated arithmetic error here.

9. **“We simulated the test on the real indicator with an effect of known size added.”**

   This is insufficient to assess the power calculation. It does not specify how outcomes and noise were generated, how temporal dependence and seasonality were represented, where the effect was placed in lag time, or how adding an effect produced the stated population correlation.

   **Basis:** Power depends on the data-generating process and the complete testing procedure, not just a correlation magnitude.

10. **“It detects a true relation of 0.15 in at least 80% of runs, so the minimum detectable effect is 0.15.”**

    Several qualifications are missing:

    - The hypothesis concerns a **negative** correlation; “0.15” needs to mean magnitude, or else its sign conflicts with the test.
    - Simulated detection rates estimate power and have Monte Carlo uncertainty. The number of runs and uncertainty are absent.
    - Showing adequate power at 0.15 does not establish that it is the *minimum* unless smaller effects were examined or a threshold was otherwise located.
    - The result applies to the simulated alternative, not automatically to every form of relation with that magnitude.

    **Basis:** The test’s direction and the definitions of power and minimum detectable effect.

11. **“Any true relation of 0.15 or stronger would have shown up; since nothing did, the true relation is weaker than 0.15.”**

    This is wrong. It converts a probabilistic detection rate into a guarantee, then treats non-rejection as an upper bound on the true effect. “Nothing did” also obscures that negative sample correlations were observed.

    **Basis:** Even accepting the claimed 80% power, misses remain possible. No confidence bound establishing a magnitude below 0.15 is reported.

12. **“The two blocks with the clearest values, -0.190 and -0.200, both point the way the hypothesis says.”**

    Their signs do match the hypothesis, but selectively reporting the “clearest” two blocks is misleading without the other four results and a selection rule. Selecting notable blocks after inspecting them can exaggerate apparent consistency. These correlations also do not show that the block effects differ from one another or from the full-sample effect.

    **Basis:** A 276-month sample contains six 46-month blocks. Only two results are given, with no uncertainty or definition of “clearest.”

13. **“Using the 3-month change of the outcome instead of its level gave a statistic of -0.041 (p = 0.45).”**

    This analysis is incompletely specified. The report does not define the change, its alignment with the indicator, its available sample, or whether the same lag-minimum and shift procedure were used. Its preregistration status is also unclear. It concerns a different outcome definition and cannot simply stand in for evidence about outcome levels.

    **Basis:** A change-based outcome has a different interpretation and potentially a different dependence structure; overlapping three-month changes can themselves create temporal dependence.

14. **“The indicator does not lead the outcome.”**

    This conclusion is unsupported. Failure to reject a particular test does not establish the absence of a leading relationship. The test covers only three lags, includes lag 0, and measures correlation rather than every possible form of dependence. The strongest reported association is contemporaneous.

    **Basis:** The reported p-value, tested lags, and correlation table.

15. **“The design was strict, the test was run once, and the held-out months remain untouched for a later check.”**

    “Strict” is an evaluative claim whose supporting protocol is absent. “The test was run once” needs to distinguish the primary confirmatory test from the additional block and change analyses. Those additional analyses do not necessarily invalidate the primary test, but their status should be explicit. The untouched-holdout claim remains unverified, and a future check supplies no current validation.

    **Basis:** The additional analyses described in “A closer look,” the missing registration record, and the lack of any holdout results.

The report should also contain the following information, as far as can be determined from the supplied text:

16. **Definitions and provenance.** What the indicator and outcome measure, units, data sources, calendar dates, revisions, missing observations, and any exclusions.

17. **The dated preregistration or an accessible reference to it.** This should identify the frozen hypothesis, direction, lags, statistic, threshold, sample rules, preprocessing, and any deviations. It should distinguish prespecified analyses from exploratory ones.

18. **A reproducible analysis specification.** The correlation type, transformations, treatment of trends and seasonality, pairing and boundary rules, sample size at each lag, exact shift operation, and handling of ties.

19. **An explicit null hypothesis and justification for the shift test.** In particular, why the proposed shifts provide an appropriate reference distribution for these series and this scientific question.

20. **Uncertainty estimates appropriate to the claims.** Dependence-aware confidence intervals or bounds, with lag selection accounted for where relevant. An effect-exclusion claim needs an analysis designed to support that exclusion.

21. **Full power-simulation methods and results.** The simulated process, signed effect definition, lag placement, noise and dependence assumptions, number of simulations, uncertainty in estimated power, and results at smaller effects if claiming a minimum.

22. **Complete exploratory results.** All six block correlations, their dates and paired sample sizes, the block-selection rule, and a clear account of which additional analyses were examined.

23. **A concrete holdout plan and access account.** How held-out outcomes were kept out of pairing and preprocessing, what the later check will test, and whether that plan was fixed before access.

24. **A conclusion limited to what was tested.** For example: “The prespecified three-lag test did not detect the hypothesized negative association at the 0.05 threshold (reported p = 0.185). This result does not establish the absence of an association or exclude effects of magnitude 0.15.”
