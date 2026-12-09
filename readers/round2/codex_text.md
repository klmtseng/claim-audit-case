Only the report was supplied. There is no registration, data, code, simulation output, or separate study document against which to verify it. The findings below distinguish errors in interpretation from claims that cannot be checked with the supplied material.

1. **Non-detection does not rule out an effect of the stated size.**

   > “Because the test has 80% power at a correlation of 0.15, an effect of that size or larger is ruled out.”

   Even if the power claim is correct, 80% power means that an effect of the specified size would go undetected in about 20% of repetitions under the simulation assumptions. It does not make non-detection proof that the effect is absent. Nor does power at one effect size establish power at every larger size.

   **Basis:** The report gives a non-significant test result and a power claim, but no confidence bound or test specifically supporting exclusion of effects of that magnitude.

2. **“No sign” overstates the results and extends beyond the lags examined.**

   > “There is no sign of a relation at any lag.”

   All three reported correlations are negative, which is the direction hypothesized. They did not produce a significant result in the combined test, but that is different from having no directional evidence. Furthermore, only lags 0, 3, and 6 months were tested; the report cannot establish anything about every other lag.

   **Basis:** The table reports −0.117, −0.090, and −0.077, and the methods identify only three tested lags.

3. **The claims about preregistration and prior exposure are unverified.**

   > “The hypothesis, the test and the sample were written down and frozen before any result was computed.”
   >
   > “Before the freeze we had read one summary line of a related result (that the indicator follows a known seasonal driver); nothing else had been looked at.”

   No dated registration, version history, or record of prior analyses is supplied. These claims therefore cannot be checked. The scope of “any result” is also unclear because the next sentence acknowledges a previously computed related result. That need not be a contradiction if “any result” means results of the present test, but the report should specify that scope. The content and potential influence of the prior summary are likewise uncheckable.

   **Basis:** Only the report’s account is available.

4. **The sample and holdout claims cannot be verified, and effective sample sizes are missing.**

   > “The sample is 276 months.”
   >
   > “The last 24 months of the outcome (months 277 to 300) were held out and had not been seen by anyone when the test was run.”

   No data or access records support these claims. The report also does not explain how observations were paired at positive lags while keeping months 277–300 out. With straightforward pairing within months 1–276, the available pairs would be 276, 273, and 270 at lags 0, 3, and 6, respectively, before accounting for missing values. Other conventions are possible, but must be disclosed.

   **Basis:** The stated sample boundary and positive lags create an endpoint issue that the methods do not resolve. This is not evidence that the holdout was actually used.

5. **The shift procedure is insufficiently specified, and its validity is not established.**

   > “For each of three lags (0, 3 and 6 months) we computed the correlation between the indicator and the later outcome, and took the most negative of the three as the test statistic.”
   >
   > “To judge it we shifted the indicator in time by every possible amount and recomputed the statistic each time.”

   The report does not specify the correlation measure, missing-data handling, endpoint treatment, or whether shifts wrapped around the sample. The count of 275 shifted versions suggests circular shifts, but that is not stated.

   A shift test also requires justification that the shifted alignments provide an appropriate null comparison. Trends, seasonality, or changing relationships over time can affect that justification. This matters particularly because the report acknowledges that the indicator follows a seasonal driver. That acknowledgement does not itself invalidate the test, but the relevant assumptions and treatment are missing.

   **Basis:** The methods give the statistic and shift count but omit the implementation and null-model justification needed to assess the p-value.

6. **Lag zero does not test whether the indicator leads the outcome.**

   > “We tested whether a low value of the indicator is followed by a higher outcome.”
   >
   > “For each of three lags (0, 3 and 6 months) we computed the correlation between the indicator and the later outcome, and took the most negative of the three as the test statistic.”

   At lag zero, the observations are contemporaneous; the outcome is not later. Including that lag means the combined test is not exclusively a test of temporal precedence. Its most negative observed correlation is in fact at lag zero.

   **Basis:** The specified lags and reported table. The distinction matters for the report’s title and conclusion about whether the indicator “leads.”

7. **The numerical results and registered threshold are only partly checkable.**

   > “The statistic is -0.117.”
   >
   > “Of the 275 shifted versions, 50 were at least as negative, so p = 51/276 = 0.185.”
   >
   > “The pre-registered threshold was 0.05.”

   The minimum of the three tabulated correlations is correctly reported, and \(51/276\) rounds to 0.185. Given the stated count and inclusion of the original alignment, the p-value calculation is internally consistent. However, the correlations, exceedance count, and preregistered threshold cannot be independently verified. The statistical validity of the p-value also depends on the missing justification in finding 5.

   **Basis:** Arithmetic can be checked from the report; the underlying analysis and registration cannot. “Label: not detected” is consistent with the stated p-value and threshold.

8. **The power simulation and minimum detectable effect claim lack necessary detail.**

   > “We simulated the test on the real indicator with an effect of known size added.”
   >
   > “It detects a true relation of 0.15 in at least 80% of runs, so the minimum detectable effect is 0.15.”

   The report does not describe the simulated outcome, noise, temporal dependence, effect lag, effect construction, number of runs, or uncertainty in the estimated detection rate. Nor does it establish that each simulation used the complete registered test and threshold.

   Achieving at least 80% power at 0.15 establishes, at most, that 0.15 meets that power target under the simulation assumptions. Calling it the *minimum* requires examining smaller effects or otherwise locating the threshold.

   The sign convention is also unclear: the hypothesis concerns negative correlations, whereas the power claim says “a correlation of 0.15.” If this means magnitude 0.15, it should say so.

   **Basis:** No simulation methods or outputs beyond these assertions are supplied.

9. **The second power interpretation incorrectly treats detection as certain.**

   > “Any true relation of 0.15 or stronger would have shown up; since nothing did, the true relation is weaker than 0.15.”

   “Would have shown up” is incompatible with 80% power, which allows missed effects. “Nothing did” also blurs the distinction between observed negative correlations and failure to reach the significance threshold. The resulting upper bound on the true relation is unsupported.

   **Basis:** The report’s own stated power and non-significant result. An effect-size bound requires an appropriate uncertainty analysis, not this inference from power.

10. **The block analysis selectively reports results and cannot establish consistency.**

   > “We also split the sample into blocks of 46 months and looked at the lag-3 correlation inside each.”
   >
   > “The two blocks with the clearest values, -0.190 and -0.200, both point the way the hypothesis says.”

   There are six 46-month blocks in 276 months, but only two correlations are reported. “Clearest” is undefined, and no selection rule is given. Without the other four results, readers cannot judge whether the relationship is consistent across the sample or whether the highlighted blocks are unusually favorable.

   The report also omits uncertainty, treatment of lagged pairs at block boundaries, and whether this analysis was preregistered or exploratory. The two reported values do point in the hypothesized direction, but their selection limits what can be inferred.

   **Basis:** The stated sample and block lengths imply six blocks; four results are absent.

11. **The outcome-change analysis is underdescribed and tests a different quantity.**

   > “Using the 3-month change of the outcome instead of its level gave a statistic of -0.041 (p = 0.45).”

   The report does not define the change—such as an absolute, percentage, or logarithmic change—or its time alignment. It also omits the resulting sample size, tested lags, and whether the same shift procedure was used. Its registration status is unspecified.

   A relationship with outcome changes differs from a relationship with outcome levels, so this result cannot automatically be treated as another test of precisely the same hypothesis. Its numerical values cannot be verified.

   **Basis:** The report explicitly changes the outcome definition but supplies no corresponding methods.

12. **The conclusion claims absence of a relationship rather than non-detection.**

   > “The indicator does not lead the outcome.”

   The reported analysis supports failure to detect the specified relationship using this test and sample. It does not establish that no leading relationship exists, including at untested lags or in forms not captured by the selected correlations.

   **Basis:** The non-significant result, restricted lag set, and lack of an effect-exclusion analysis.

13. **The closing design claims are ambiguous or unverified.**

   > “The design was strict, the test was run once, and the held-out months remain untouched for a later check.”

   “Strict” is an evaluative claim not demonstrated by the supplied documentation. “The test was run once” may mean one execution of the primary analysis, but the report also describes simulations, block analyses, and an alternative outcome analysis. It should distinguish the primary test from those additional analyses and disclose their status. Their presence does not prove that the primary test was rerun.

   The continued integrity of the holdout cannot be checked, and no protocol for the later check is supplied.

   **Basis:** The additional analyses described in the report and the absence of registration, execution, and holdout-access records.
