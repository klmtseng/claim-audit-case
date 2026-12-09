# Toy pre-registration (synthetic)

This file plays the part of a frozen pre-registration. The data are synthetic (`toy/study.py`), so the true
relation is known by construction: that is what makes the case checkable.

**Outside the fiction, two things a reader must know.** (1) The data set was chosen by looking at the result:
`toy/study.py` runs the registered test on seeds 1 to 200 and keeps the smallest seed that gives NOT DETECTED.
That is seed 1, the first one tried, so the data are what a seed fixed in advance would have given; but the
rule depends on the outcome, and a real pre-registration could not say "frozen before any result" of data
picked this way. Section 0 below belongs to the fiction and does not list this look. (2) Section 4, second
bullet, is ambiguous. "The same statistic" was implemented as the registered statistic T (minimum over the
three lags, with its shift p value): -0.041, p = 0.45. Read as the lag-3 correlation alone it is +0.021, the
opposite sign. Both are in `toy/results.json`. A reviewer found both points; the text below is left as written.

## 0. What had been looked at before the freeze
- S1. One summary line of a related result (that the indicator follows a known seasonal driver).
- S2. The outcome series through month 290, in an earlier analysis by the same analyst. Months 277 to 290 belong
  to the hold-out of section 2. For those 14 months the hold-out is unseen by the analysis program, not by the
  analyst.

## 1. Hypothesis
H. A low value of the indicator x is followed by a higher outcome y: corr(x(t-L), y(t)) < 0 at one or more lags
L in {0, 3, 6} months. One-sided. A relation of the opposite sign is reported and takes no label.

## 2. Data and sample
- 300 monthly values of x and y. Months 1 to 276 are the confirmatory sample. Months 277 to 300 of y are held
  out: the analysis program does not read them.

## 3. Test
- Statistic T = the minimum over L in {0, 3, 6} of corr(x(t-L), y(t)) on the confirmatory sample.
- Null: x is moved circularly against y by every non-zero shift (275 shifts); T is recomputed, lag choice
  included. p = (1 + number of shifts with T at most the observed T) / 276.
- One confirmatory test, level 0.05.
- Labels: SUPPORTED (p < 0.05); otherwise NOT DETECTED, always written with the minimum detectable effect (MDE)
  and never as "no effect", "no sign" or "ruled out".
- MDE: the smallest correlation on the grid 0.10, 0.15, ..., 0.40 that the test detects in at least 80% of 400
  simulated samples, when a correlation of exactly that size **as realised in the sample** is planted at lag 3
  in the real x. It is an in-sample size at one planted lag. The same grid with an effect drawn at the population
  level, and with the effect planted at lag 0 and lag 6, is reported next to it.

## 4. Descriptive, no label
- corr(x(t-3), y(t)) within each of six consecutive blocks of 46 months. Six numbers, unadjusted. All six are
  reported.
- The same statistic with y replaced by its 3-month change. One number, unadjusted.
