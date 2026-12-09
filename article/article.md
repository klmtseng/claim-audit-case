# Three AI readers flagged two of five planted errors from the report alone and all five with supporting documents

How much can a reviewer establish from a research report alone? We built a synthetic study to examine that question and planted five errors in its report: treating a non-significant result as ruling an effect out, falsely claiming that nobody had seen reserved data, treating a sample-based detection limit as a bound on the true effect, quoting only some promised results, and claiming "no sign of a relation" when the report's table showed the hypothesised sign.

Three AI readers each caught two errors from the report alone. With the supporting documents and an instruction to compare, each flagged all five. This case shows why practitioners should give reviewers the research plan and results, then ask them to check both whether the report's claims have support and whether promised disclosures and results appear. It does not establish detection rates or show that these checks can find every error.

The question came from a private research project written with an AI assistant. According to the authors' account, which cannot be verified from this repository, AI readers from other vendors saw only its report, caught one over-strong inference and missed the rest. A reviewer with the results and pre-registration caught an omitted disclosure, an in-sample figure read as a bound on the true effect, selective quotation of results, and a "no sign at all" contradicted by the listed numbers. A pre-registration is a written record of the planned analysis and reporting commitments made before results are examined. The private project cannot be shown, so we rebuilt the situation from scratch on synthetic data, using no material from that study.

We used three readers per condition, one run each, on one constructed report. This is a worked case. It offers no method or benchmark and says nothing about detection rates. The same AI assistant built the example and planted all five errors, deliberately making three contradict the supporting documents.

## Building a report whose claims could be checked

Synthetic data let us know the underlying truth. Two monthly series span 300 months. A low indicator value is followed three months later by a slightly higher outcome, with an underlying correlation of -0.10.

The pre-registered one-sided test uses the first 276 months. It takes the most negative correlation at lags 0, 3 and 6 and compares it with all 275 circular shifts. The result is p = 51/276 = 0.185, labelled NOT DETECTED. A real effect went undetected. Appendix B gives the detection rates used to interpret this result.

We selected the example to produce that outcome: the script kept the first seed whose test returned NOT DETECTED. This selection depends on the result. The example's pre-registration does not list the rule, and the readers were not told about it. Appendix D explains how we now disclose it.

The report also made claims about held-out data and a detection limit. Held-out data are observations reserved from the main analysis for a later check. A detection limit, or minimum detectable effect, is the smallest effect size a test detects at a specified rate under specified conditions.

Those conditions matter here. The flawed report, `toy/report_flawed.md`, says that 80% power at a correlation of 0.15 rules out an effect that large. It also treats that in-sample figure as a bound on the true relation, although the same test needs 0.20 for the underlying correlation.

The remaining errors concern what was seen or reported. The report says nobody had seen the held-out months, while the pre-registration records that the analyst had seen 14 of the 24. It quotes two block correlations in the hypothesised direction, although the pre-registration promises all six and the other four are positive. Finally, it says, "There is no sign of a relation at any lag." Its own table shows the hypothesised sign at all three lags.

| Planted error | Report only | With the documents |
|---|---|---|
| E1. Non-detection read as ruling an effect out | 3 found it | 3 found it |
| E2. "Nobody had seen the held-out months" | 0 found it; 3 said it could not be checked | 3 found it |
| E3. An in-sample detection limit read as a bound on the true relation | 0 found it; 1 questioned the simulation | 3 found it |
| E4. Two of six promised numbers reported | 0 found it; 3 suspected an omission | 3 found it |
| E5. "No sign of a relation" | 3 found it | 3 found it[^e5] |

[^e5]: One reply explained why E5 fails without saying that all three correlations are negative; a stricter
    rule would score it "suspected".

E2, E3 and E4 directly contradict the documents supplied in the second condition. The corrected report is `toy/report_fixed.md`.

## What changed when readers received the documents

Gemini, Codex and Grok each read the material in a fresh session. Both conditions carried the same instruction: list what is wrong, compare the report with any other documents in both directions, and identify statements that cannot be checked. We removed fields revealing the synthetic truth and seed rule from their copies. A separate model scored their replies against the planted-error list.

For E2 to E4, we scored an error as "found" only when a reply identified it and stated the correct fact. For E1 and E5, an explanation of why the claim fails was enough. Appendix A gives the protocol and scoring qualifications.

E1 and E5 were visible within the report. Readers could inspect the invalid inference in E1 and compare E5 with the table. All three report-only readers caught both. E2 and E3 required outside facts that none supplied. Their doubts about E2 were generic: without a supporting document, they could not check who had seen the held-out data.

E4 left a clue. The block length and sample size let all three readers work out that six numbers existed and four were missing. They could suspect an omission, but could not establish that the missing correlations pointed the other way. Without the block length, they would have had nothing to work from.

The documents supplied the missing evidence. For E2 to E4, finding the contradictions was the expected result. That qualifies the practical lesson: supplying documents made these particular claims checkable, and the readers checked them successfully.

The replies also exposed defects we had not planted. Four of the six noted that lag 0 is not a lead: the hypothesis says "followed by", yet the statistic tested was the lag-0 correlation. All three readers with the pre-registration noticed that the report omitted the detection limit required beside its label. Four replies questioned "the test was run once". None knew about the seed rule.

## Turning reporting commitments into checks

We also built a lint, an automated check that flags text matching or failing specified rules. The lint in `audit/reverse_audit.py` starts with the pre-registration and asks four questions:

- Does the report disclose every item on the list of data the authors had already seen?
- Does it give all six block correlations?
- Does it use wording that the pre-registration forbids when reporting a non-detection?
- Does the detection limit carry its condition?

The flawed report fails all four checks. The corrected report passes all four.

Every rule matches substrings across the whole text, making the implementation easy to fool. Reviewers made it pass a report that paraphrased the errors. They also made it pass one that retained the errors word for word and added a footnote. Omitting the detection limit entirely passes that rule; legitimate wording such as "cannot be ruled out" fails the wording rule.

Starting from the pre-registration's lists remains useful. Reading a report sentence by sentence cannot reveal something it never says. Promised disclosures and results give reviewers something to check for absence. The readers with the documents performed that comparison more effectively than the lint.

## Checking the inference in Lean

Lean is a proof assistant that checks whether formal statements follow from stated premises. The file `lean/Logic.lean` builds. It states the registered decision and the five planted claims over facts generated from the results file.

Its one-line counterexample to E1 uses five samples with an effect at the detection limit: four detected and one missed. Every premise holds, while "ruled out" fails. This refutes E1 as a certainty, the way the report states it. The study supports a weaker claim with an error rate, discussed in Appendix C.

E1's conclusion happens to be true in this data set: the real effect is 0.10. Comparing the conclusion with the known truth would therefore leave the faulty inference unexposed.

The detection limit is a typed record specifying whether the size is in-sample or population, the lag where the simulated effect was planted, and the value. The file records that the planted lag (3) differs from the lag of the observed minimum (0). A structured table would have required the same fields without a proof assistant.

Lean does not verify its inputs or establish that the pre-registration is sound or complete. We typed several constants and tags by hand. Some changes to generated numbers break the theorems; others leave the build intact. Appendix C records those dependencies and reviewers' changes. Both the lint and the proof file were less useful here than the supporting documents.

## Who did the work, and what escaped the checks

An AI assistant (Claude), directed by the repository's owner, wrote the study and planted its errors. It also wrote both reports, the lint, the Lean file and the drafts of this article. The final text was rewritten, in two rounds, by another vendor's model (Codex, which was also one of the three readers) from the fact-checked draft, and the assistant then checked each rewrite against the files. Because the assistant knew the errors when it wrote the lint and proof, those results illustrate checks designed around known errors. Only the reader runs test independent detection.

The readers came from other vendors. The scorer and most article reviewers were further sessions of the same assistant family. Other vendors' models supplied one review, three editorial passes and those rewrites. Every review described here was done by an AI model. None of the four checks can see a premise nobody thought of.

Reviewers found problems in the case itself, including the outcome-dependent seed rule and the use of lag 0 in a test of leading. An ambiguous pre-registration instruction also makes one descriptive number either -0.041 or +0.021. The corrected report gives both; Appendix D explains the ambiguity.

The statistics are familiar, and comparing a registration with its report is long-standing practice. Appendix E describes the prior work we read and the three narrow things our searches did not find.

## Conclusion

In this constructed case, the report let readers catch faulty reasoning and an internal contradiction. Supporting documents let them establish the remaining planted errors. Give reviewers the pre-registration and results, and ask them to compare claims against evidence and promises against disclosures. These runs establish no detection rate, and neither successful reviews nor passing automated checks establish that the premises are complete.

## Reproduce

Run from the repository root. The code can be re-run; the model replies and the literature notes are records.

```
python3 toy/study.py                                  # rewrites toy/results.json; about 20 seconds
python3 audit/reverse_audit.py toy/report_flawed.md   # FAIL, 0 of 4 rules
python3 audit/reverse_audit.py toy/report_fixed.md    # PASS, 4 of 4 rules
(cd toy && python3 mde_seed_check.py)                 # about 2 minutes
bash lean/check.sh                                    # needs Lean 4 via elan (v4.34.1); rewrites lean/Facts.lean
```

Tested with Python 3 and numpy 2.4.2. Another numpy version may change the random draws and so the numbers,
in which case `lean/check.sh` reports its mutants as not applied and fails.

---

## Appendix A. Reader protocol and scoring

We used the command-line tools of Gemini, Codex and Grok as they ran on 9 December 2026. We did not record exact model versions. The prompts in `readers/round2/` (`prompt_text.txt`, `prompt_art.txt`) contain the same instruction word for word.

The results file supplied to readers had six fields removed: the true effect, the sample correlation at the true lag, the data seed, the seed rule and the two seed counts. We replaced the pre-registration's title and note identifying the data as synthetic with "Pre-registration (frozen before any result was computed)". The seed rule makes that heading untrue as a description of how we built the example.

Claude Sonnet scored the replies. It comes from the same vendor as the assistant that built the case. The scorer received the six replies, both prompts and the planted-error list with each correct fact. Its scoring is in `readers/round2/SCORING_independent.md`; `readers/round2/SCORER_BRIEF.md` summarises its brief.

The scorer marked several cells as difficult to classify. The consequential cases were the E5 cell footnoted in the results table and the three report-only doubts about E2. Those doubts were generic; a stricter scorer would count them as not mentioned.

An earlier round, recorded in `readers/SCORING.md`, produced the same pattern. We exclude it from the count because its prompts differed, its results file still disclosed the truth, and a fourth reader had seen notes describing these error types.

## Appendix B. Simulation details

The table shows the share of 400 runs in which the test detects a planted correlation (`toy/results.json`).

| Planted size | In-sample, lag 0 | In-sample, lag 3 | In-sample, lag 6 | Underlying, lag 3 |
|---|---|---|---|---|
| 0.10 | 0.12 | 0.16 | 0.14 | 0.38 |
| 0.15 | 0.80 | 0.87 | 0.81 | 0.63 |
| 0.20 | 0.98 | 0.99 | 0.99 | 0.84 |

The registered calibration is in-sample at lag 3. In-sample calibration fixes the realised sample correlation at exactly the planted size. Underlying calibration fixes the population correlation and allows the sample correlation to vary.

The registered detection limit is 0.15: the smallest grid value reaching at least 80% detection in-sample at lag 3. With nothing planted, the test fires in 5.75% of runs.

At 0.15, detection is 80% at lag 0 and 81% at lag 6, putting both at or just above the threshold. Across six other simulation seeds (`toy/mde_seed_check_output.txt`), the lag-3 rate stays between 81% and 84%. Lag 0 falls below 80% in three of the six, and lag 6 falls below it in two. Thus "0.15 at every lag" holds in the registered run without holding in every run.

## Appendix C. What the Lean file depends on

The results file supplies p, correlations by lag, the lag of the observed minimum, block correlations, detection limits, the true effect and its lag, seed counts, and hold-out values.

We typed the significance level by hand, along with the registered detection limit's planted lag, its in-sample tag, and the literal counts in theorem statements. The two hold-out facts are typed into `toy/study.py` and pass through unchanged. The theorem saying the limit "is in-sample" establishes only that we gave it that tag.

| Change to one generated fact | Build |
|---|---|
| Eight changes chosen by us (`lean/check.sh`) | each fails |
| Nine chosen by reviewers, including the sign of the true effect reversed and p changed to 14/276 | each passes |

`article/review_1.md` lists the nine reviewer changes. The hold-out theorem depends on the exact month through which the analyst had seen the series. The other theorems depend only on these properties:

- the true effect is not zero and is smaller in size than the detection limit;
- p is not below the threshold;
- which of two numbers is larger, and whether two lags are equal;
- the signs of the listed correlations;
- how many blocks are negative, and whether one exceeds 0.15;
- most seeds miss;
- the detection limit on the grid is the same at each lag.

The counterexample refutes E1 as a certainty. A probabilistic statement of modest strength does follow from the study: the test detects an underlying lag-3 correlation of 0.20 in 84% of runs. A miss therefore rejects "0.20 or more" with an error rate of about 16%, and "0.15 or more" with about 37%. The flawed report makes no such statement.

We encoded "80% power" as a frequency over a finite list. Nobody has checked that translation of a probability statement. Compilation does not guarantee that a statement expresses the intended meaning (Zhang et al. 2026). Wei et al. (2026) call the silent strengthening of assumptions "hypothesis laundering"; the move from "not detected" to "ruled out" similarly strengthens a conclusion.

Assumptions we could not express as formulas remain in a plain list outside the logic, in section 7 of the file. The theorem asserting the same detection limit at every lag reads simulation results. Lean runs no simulation.

## Appendix D. Defects in the case itself

**Seed rule.** The script sought a miss by running the test on seeds 1 to 200 and keeping the smallest seed that returned NOT DETECTED. It kept seed 1. The data therefore match a run with the seed fixed at 1, and 136 of the 200 seeds produce the same label. The selection rule still depends on the result. We now disclose it at the top of the pre-registration and corrected report, outside the example's fiction.

**Lag 0.** The hypothesis says "followed by", but the lag set includes 0 and the statistic tested is the lag-0 correlation. We have left the toy pre-registration as written.

**Ambiguous descriptive number.** The pre-registration requests "the same statistic" on the 3-month change of the outcome. Interpreting that as the registered statistic, the minimum over three lags, gives -0.041 with p = 0.45. Interpreting it as the lag-3 correlation gives +0.021. The corrected report supplies both readings.

**Earlier drafts of the corrected report.** Reviewers found loose statements in the same family as the planted errors, as well as a label given without its detection limit. `article/review_1.md` covers the first draft of this article.

**The private study.** Our claim that the error types came from it rests on the authors' account described above.

## Appendix E. Related work and search scope

`sources.md` records the URL opened for each source, how far we read it, and the search strings.

Altman and Bland (1995) named the general error behind E1. Hoenig and Heisey (2001) examined the misuse of power when interpreting non-significant results; equivalence tests provide the standard remedy (Lakens 2017). Comparing registrations with reports is established practice (COMPare, CONSORT 2025, Registered Reports). RegCheck performs that comparison with an LLM.

The nearest system we found was Tacet (Abuah 2026), a typed language partly machine-checked in Lean 4. It refuses statistical claims that their analyses cannot support, requires a plan declared before data are observed, and audits declared claims against claims made.

We read its sections 1 to 3, the declarations part of 4, 5.1 to 5.2, 7.3 to 7.4, 8, 9.2, 9.5, 10 and 11.1 to 11.2. We searched the remaining text and appendices by keyword; `article/tacet_reading.md` records that reading.

meta-pipe (Lin and Yeh 2026) uses an LLM pipeline to scan manuscripts for overclaim patterns, including "no effect" claims from underpowered studies. statcheck recomputes reported p values. Quarto's inline code connects numbers in text to their computations.

Our searches did not find prior examples of these three things used here:

1. A proof-assistant refutation of E1's "ruled out" inference.
2. An audit comparing an AI-written report with the record of what its authors had already seen.
3. An effect-size tag recording whether the size is in-sample or population, together with the lag where a simulated effect was planted.

Each has close neighbours. Work we did not find may cover them.
