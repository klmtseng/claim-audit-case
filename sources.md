# Prior work: what was opened and how far it was read

Reading levels: FULL = full text read; PAGE = the page or abstract page only; 2ND = seen only in a search
result or quoted inside another source. Opened in December 2026. "Not found" below always means: not found
under the searches listed at the end of this file, not "does not exist".

## Reading a non-significant result as absence
- Altman DG, Bland JM. Absence of evidence is not evidence of absence. BMJ 1995;311:485.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC2550545/ (PAGE; a short note)
- Hoenig JM, Heisey DM. The Abuse of Power: The Pervasive Fallacy of Power Calculations for Data Analysis.
  The American Statistician 2001.
  https://www.zoology.ubc.ca/~bio501/R/readings/hoenig%20%26%20heisey%202001%20am%20stat%20-%20fallacy%20of%20power%20calculations%20for%20data%20analysis.pdf (FULL)
- Lakens D. Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses. 2017.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC5502906/ (FULL)
- Lakens D. Improving Your Statistical Inferences, ch. 8 (sample size justification).
  https://lakens.github.io/statistical_inferences/08-samplesizejustification.html (PAGE)

## Selective reporting, and comparing a registration with a report
- COMPare. https://www.bennett.ox.ac.uk/trialstracker/compare/ (PAGE)
- CONSORT 2025 statement. https://pmc.ncbi.nlm.nih.gov/articles/PMC11996237/ (FULL, searched for the items on
  prespecified outcomes)
- Registered Reports, Cambridge University Press.
  https://www.cambridge.org/core/services/open-research/registered-reports (PAGE)
- Cummins, Clarke, Hussey, Elson. RegCheck. https://arxiv.org/abs/2601.13330 (PAGE)

## Machine checks of research write-ups
- Lin, Yeh. meta-pipe. https://arxiv.org/abs/2606.28363 (FULL for the abstract and supplement S4, which lists
  overclaim patterns that include claiming no effect from underpowered studies; the abstract says the
  pipeline, built for systematic reviews, has no validation data)
- Alfaqeeh et al. https://arxiv.org/abs/2610.38691 (PAGE; claim-to-evidence checker, one direction)
- Abuah C. Tacet. https://arxiv.org/abs/2608.27451 (PARTLY FULL: sections 1-3, the declarations part of 4, 5.1-5.2, 7.3-7.4,
  8, 9.2, 9.5, 10, 11.1-11.2 read; the rest and the appendices searched by keyword; notes in `article/tacet_reading.md`. A typed
  language for statistical claims with metatheory partly checked in Lean 4)
- statcheck. https://pmc.ncbi.nlm.nih.gov/articles/PMC7540394/ (PAGE)
- Quarto inline code. https://quarto.org/docs/computations/inline-code.html (PAGE)

## Whether a formalisation says what was meant
- Heiser, Murray, Klein. It's Time for Trustworthy Systems.
  https://www.trustworthy.systems/publications/nicta_full_text/5778.pdf (FULL)
- Ball, Kupferman. Vacuity in Testing. https://www.cs.huji.ac.il/~ornak/publications/tap08.pdf (FULL)
- Blanchette, Nipkow. Nitpick. https://www21.in.tum.de/~nipkow/pubs/itp10.pdf (FULL)
- Zhang et al. Beyond Compilation. https://arxiv.org/abs/2606.31002 (FULL, PDF)
- Poiroux et al. Reliable Evaluation and Benchmarks for Statement Autoformalization.
  https://arxiv.org/abs/2406.07222 (FULL, PDF)
- Wei, Zheng, Fang, Lu. Hypothesis-Disciplined Multi-Agent Automated Formalization.
  https://arxiv.org/abs/2606.20642 (FULL, PDF; source of the term "hypothesis laundering")
- DeDeo, Duede. A correspondence problem for mathematical proof. https://arxiv.org/abs/2603.13680 (FULL, PDF)
- Firsching et al. Formal Conjectures. https://arxiv.org/abs/2605.13171 (FULL, PDF)

## Not found under our searches
- A statement, in a proof assistant, of the inference "80% power and no detection, hence the effect is below
  the MDE", refuted by a counter-model.
- An audit of an AI-written report that starts from the pre-registered list of what the authors had already
  seen and looks for what the report leaves out. (Whether such an audit exists for promised descriptive
  numbers was not searched separately; COMPare does the equivalent for trial outcomes.)
- A type tag that separates an in-sample effect size from a population one and records where a simulated
  effect was planted.

## Not read (blocked or failed)
- Boutron et al., JAMA 2010 (spin in trials with non-significant primary outcomes): the PubMed page returned a
  cookie wall; known to us 2ND only and not cited for any figure.
- https://peerj.com/articles/14963 : blocked by bot protection; not read.

## Search strings used (web search, 9 December 2026)
1. absence of evidence is not evidence of absence (positive control: it returned the expected paper)
2. The abuse of power: the pervasive fallacy of power calculations for data analysis Hoenig Heisey
3. equivalence testing two one-sided tests smallest effect size of interest Lakens tutorial
4. LLM-generated research reports overclaiming null results "absence of evidence" non-significant interpreted as no effect AI scientist
5. formal verification Lean proof statistical inference fallacy non-significant result does not imply no effect counterexample
6. automated check statistical reporting errors statcheck p-value inconsistencies; machine-checkable rules for reporting nonsignificant results
7. selective outcome reporting comparison of registered protocol with published report COMPare trials switching outcomes
8. spin in reporting non-significant results abstracts conclusions "no difference" randomized trials Boutron
9. Registered Reports Stage 2 deviations from approved protocol disclose; preregistration deviations reporting template
10. automatically compare preregistration with published paper tool large language model discrepancies hypotheses
11. sensitivity power analysis reporting guidelines minimal detectable effect must be reported with assumptions simulation-based power analysis reporting
12. type system to prevent statistical errors in-sample versus out-of-sample, confirmatory versus exploratory, programming language statistical analysis type checking
13. Tea language for statistical analysis Tisane constraint-based statistical analysis assumptions programming language
14. AI research agents selective reporting of results omitted analyses preregistered hypotheses unreported evaluation of reports completeness
15. Quarto knitr inline code computed values reproducible reporting literate programming Xie dynamic documents
16. linter or automated detection of unsupported conclusions "no effect" from non-significant p-value in scientific text natural language processing
17. Lakens sample size justification Collabra Psychology 2022 smallest effect size of interest sensitivity power analysis
18. Altman Bland 1995 BMJ Statistics notes absence of evidence is not evidence of absence full text
19. CONSORT 2025 statement updated guideline randomised trials outcomes pre-specified changes reported

An earlier search on whether a formalisation is faithful to what was meant (the last section above) used a
separate set of queries that was not logged.
