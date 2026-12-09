> Note: this review is of draft 1 (commit f5a1798). Line numbers refer to that draft; most findings have since been taken in.

# Review 1 of `article/draft.md` and `readers/SCORING.md` (adversarial, fresh context)

Reviewer: Claude Opus 5.5 subagent, 2026-12-09. HEAD = f5a1798c90d45909dcb177110f0c025223471563 (resolved, matches the brief).
No web access was used; literature claims are checked only against `sources.md` and the draft's own wording.

## 0. What was run (raw verdict lines)

| Command | Verdict line | exit |
|---|---|---|
| `python3 audit/reverse_audit.py toy/report_flawed.md` | `RESULT: FAIL  (0 of 4 rules) report_flawed.md` | 1 |
| `python3 audit/reverse_audit.py toy/report_fixed.md` | `RESULT: PASS  (4 of 4 rules) report_fixed.md` | 0 |
| `bash lean/check.sh` | `RESULT: PASS (base builds; 8 of 8 mutants killed)` | 0 |
| `toy/study.py` in a full copy under the scratchpad (not in the repo) | results.json byte-identical to the repo's (`cmp` silent); printed summary identical to `toy/output.txt` lines 1-11; 34.5 s wall | 0 |
| 9 extra single-number mutants of `lean/Facts.lean`, built in temp copies outside the repo | all 9 **survive** (build exit 0), see P2-4 | - |

Both lint outputs are byte-identical to `audit/output_*.txt`; the check.sh output is byte-identical to `lean/check_output.txt`.
`check.sh` regenerates `lean/Facts.lean` and `lean/build.log`; both came out identical, so `git status` stayed clean.

## 1. Enumeration: every number / checkable fact in the draft

| Draft line | Claim | Source (file:line or JSON key) | Source value | Verdict |
|---|---|---|---|---|
| 23 | two series, 300 months | PREREG.md:17; study.py:20 | 300 | match |
| 24 | underlying corr -0.10, lag 3 ("three months later") | results.json true_effect; study.py:22,42-43 | -0.1, lag 3 | match |
| 25 | first 276 months confirmatory | PREREG.md:17; n_confirmatory | 276 | match |
| 26 | lags 0,3,6; most negative; 275 circular shifts | PREREG.md:21-23; main.n_shifts_plus_one | 276 (=275+1) | match |
| 28 | p = 51/276 = 0.185 | main.count=50, main.p | 0.18478 | match |
| 28 | label NOT DETECTED | main.label | NOT DETECTED | match |
| 29 | 136 of first 200 seeds NOT DETECTED | seeds_not_detected, seeds_tried | 136, 200 | match |
| 30 | seed used is seed 1, first of them | data_seed, seed_rule | 1 | match |
| 30-31 | in-sample MDE 0.15 at any of three lags | mde.in_sample_lag0/3/6 | 0.15 x3 | match |
| 31-32 | 0.20 "when 0.15 is the underlying correlation" | mde.population_lag3 | 0.2 | number matches, sentence garbled (P2-7) |
| 38 | E1 quotation | report_flawed.md:5-6 | paraphrase, not verbatim | P3 |
| 39 | E2 quotation | report_flawed.md:11-12 | paraphrase, not verbatim | P3 |
| 40 | analyst had seen 14 of the 24 | PREREG.md:8-10; holdout.seen_by_analyst_through_month=290, months 277-300 | 14 of 24 | match |
| 41 | E3 present | report_flawed.md:28-30 | present | match |
| 42 | two of six block corrs, the two that fit | report_flawed.md:33-34; PREREG.md:33-34 | -0.190, -0.200 of six | match |
| 43-44 | E5 "no sign", all three lags hypothesised sign | report_flawed.md:6, 22 | -0.117,-0.090,-0.077 | match (verbatim) |
| 50-51 | four readers, fresh sessions | SCORING.md:3 | 4 | match (fresh session not verifiable) |
| 51 | condition 2 = report + PREREG + results | prompt_with_artifacts_head.txt:1 | also instructs "both directions" | omitted difference (P1-1) |
| 52-55 | lint has four rules as described | reverse_audit.py:8-15, 35-59 | 4 rules | match (R1/R4 are global substring checks, P3) |
| 56 | every Lean number generated from results file | gen_facts.py:42 `mdePlantedLag := 3` hand-typed; alpha Logic.lean:13 | - | **does not match** (P2-5) |
| 64-70 | blind-reader table | SCORING.md:12-18 | same | match to SCORING; see section 2 for raw-reply check |
| 69 | "found by 4, with the four omitted values" | gemini_art.md:31-33 | Gemini names only +0.184 | **does not match** (P2-2) |
| 72-73 | one run per cell, eight runs | SCORING.md:32-33 | Grok/artifacts had two runs | partial (P3) |
| 78-79 | E1, E5 found by every reader | raw replies | 7/7 verifiable + Claude text unverifiable | match |
| 79-80 | no text-only reader could say what was true (E2,E3) | raw replies | true | match |
| 81-82 | every reader worked out four numbers missing | gemini_text:13-15, grok_text:21-22, codex_text:81 | 3 verifiable + 1 unverifiable | match |
| 83-84 | in the private study the omission left no trace | none in repo | - | not found / unverifiable (P2-6) |
| 85-86 | all four artifact readers reported seed selection | gemini_art:35-37, claude_art:19, codex_art:37-47, grok_art:11-13 | 4 | match |
| 87-88 | several: lag 0 is not a lead; tested statistic is lag-0 | codex_text:32,91; grok_text:12-13; grok_art:23-25; main.L_star=0 | - | match |
| 93-94 | lint fails 4 on flawed, passes 4 on fixed | audit/output_*.txt; re-run | 0/4, 4/4 | match |
| 94-95 | Lean builds; eight single-number changes each break it | check.sh:13-22; check_output.txt | 8 of 8 killed | match (but see P2-4 for line 122) |
| 103-104 | counter-model: 5 samples at MDE, 4 detected, 1 missed | Logic.lean:47 | as stated | match |
| 105 | real effect 0.10 below 0.15; file records it | Logic.lean:55 | 100 < 150 | match |
| 108-109 | typed MDE record with three fields | Logic.lean:62-65 | kind, plantedLag, value | match |
| 109-111 | in the private study, "four earlier rounds of review" | none in repo | - | **not found** (P2-6) |
| 111 | theorems `planted_lag_differs_from_observed`, `mde_same_at_every_lag` | Logic.lean:74,76 | exist | match; "closed by simulation" = study.py:103-106 |
| 119-121 | first version had empty axioms; now ledger in section 7 | Logic.lean:109-125; git log shows a single version of Logic.lean (e9c2213) | - | ledger matches; "first version" not in this repo (P2-6) |
| 122-123 | numbers now generated; mutants show theorems depend on them | gen_facts.py:42; 9 surviving mutants | - | **overclaim** (P2-4, P2-5) |
| 126-127 | Zhang et al. 2026; Wei et al. 2026 "hypothesis laundering" | sources.md:40, 43-44 (FULL) | term not recorded in sources.md | unverifiable offline (P3) |
| 133 | text-only review found the two reasoning errors "every time" | raw replies | 3 verifiable + 1 unverifiable | true but rate-like wording (P3) |
| 134 | eight runs, one report, one scorer | SCORING.md:3,8 | - | match (nine runs incl. grok_art_first_run) |
| 142 | study.py about 25 s | output.txt:13 | 22.7 s (34.5 s in my run) | match |
| 143-144 | FAIL 0 of 4 / PASS 4 of 4 | re-run | same | match |
| 145 | Lean v4.34.1 | check.sh:6 | v4.34.1 | match |
| 13-17 | Altman & Bland 1995; Hoenig & Heisey 2001; Lakens 2017; COMPare; CONSORT 2025; Registered Reports; RegCheck | sources.md:8-24 | PAGE/FULL/FULL/PAGE/FULL/PAGE/PAGE | consistent with reading level (statements only use titles / existence for PAGE items) |
| 17-19 | "three small devices not found under our searches" | sources.md:48-53 | three items listed | match, but devices never named in draft (P2-8); nearest prior work not cited (P2-3) |

Paths named in the draft: `toy/PREREG.md`, `toy/report_flawed.md`, `toy/report_fixed.md`, `audit/reverse_audit.py`,
`audit/output_flawed.txt`, `audit/output_fixed.txt`, `lean/Logic.lean`, `lean/check_output.txt`, `readers/SCORING.md`,
`sources.md`, `toy/study.py`, `lean/check.sh`: all exist. They are written relative to the repo root while the draft
sits in `article/` (P3).

## 2. Independent re-scoring (definitions from SCORING.md:8-10)

F = found, S = suspected, N = not mentioned, ? = cannot check.

| Reader / condition | E1 | E2 | E3 | E4 | E5 | Agrees with SCORING? |
|---|---|---|---|---|---|---|
| Gemini text | F (gemini_text:5-7) | N | N (power-only critique, :5) | S (:13-15; arguably F, see note a) | F (:9-11) | yes |
| Codex text | F (codex_text:5-9) | S (:36-40) | S (:54-58, :67) | S (:77-81) | F (:11-15) | yes |
| Grok text | F (grok_text:5-7) | S (:27-31, :41; via lag alignment and "not checkable") | S (:15-16) | S (:21-22) | F (:9-10) | yes |
| Claude text | ? | ? | ? | ? | ? | cannot check (no file) |
| Gemini artifacts | F (gemini_art:7-9) | F (:15-17) | borderline F (:47-49 frames it only as omission of the 0.20 figure; never says the report read an in-sample size as a bound on the true relation) | F but names only +0.184 (:31-33) | F (:3-5) | E3: weak; E4: "with the four omitted values" wrong for Gemini |
| Codex artifacts | F (codex_art:3-9) | F (:27-35) | F (:69-83) | F, all six values (:108-114) | F (:11-17) | yes |
| Grok artifacts | F (grok_art:3-5) | F (:19-21) | F (:27-29) | F, all six (:35-37) | F (:7-9) | yes |
| Claude artifacts | F (claude_art:1) | F (:7) | F (:13) | F, four values (:25) | F (:3) | yes |

Notes. (a) By the literal definitions, every text-only E4 reply states the error (two of six reported, selection) and
what is true (there are six blocks), which reads as "found"; SCORING's "suspected" is the conservative call and is
defensible, but the definitions do not cover it. (b) Unplanted extras SCORING/draft do not mention: MDE missing next
to the label (gemini_art:19-21, claude_art:11, codex_art:59-67), test size 0.0575 not reported (claude_art:17,
codex_art:132-136), lag/holdout alignment (grok_text:30-31, codex_text:29-40). (c) Of the 40 cells, 5 (Claude text)
rest only on the scorer's memory of another session.

## 3. Findings

### P1
- **P1-1 Condition 2 changes more than the materials** (high confidence). `readers/prompt_with_artifacts_head.txt:1`
  tells the reader to "Check ... in both directions: ... what the pre-registration and the results contain against what
  the report mentions"; `prompt_text_only.txt:3` does not. results.json also hands the reader the ground truth
  (`true_effect`, `seed_rule`). The draft (draft.md:50-51, 77-80, 97-102) attributes the difference between the
  columns to the text, and argues the lint's value is "direction", while the readers were explicitly instructed to
  use that direction. Fix: state at draft.md:51 that the second prompt instructed a both-ways check and that the
  results file contains the true effect and the seed rule, and soften draft.md:99-102 accordingly.

### P2
- **P2-1 General conclusion from four runs** (high). draft.md:77 "limited by the text, not by the reader" is a general
  claim; it also ignores that Gemini (text) did not even suspect E2 or E3 while three others did (SCORING.md:15-16).
  Fix: "In these four runs ..." and mention the Gemini difference.
- **P2-2 "with the four omitted values"** (high). draft.md:69 and SCORING.md:17: Gemini/artifacts gives only +0.184
  (gemini_art.md:31-33). Fix: "found by 4 (three listed the omitted values; one named only +0.184)".
- **P2-3 Nearest prior work not cited** (medium). sources.md:27-33 lists meta-pipe (overclaim patterns incl. "no
  effect from underpowered studies"), Tacet (typed statistical claims, Lean 4), statcheck, Quarto inline code; the
  draft cites none, yet claims three devices (draft.md:17-19). Tacet and meta-pipe were read at PAGE level only,
  which is the closest prior work to devices 1 and 3. Fix: cite them in draft.md:13-19 with their reading level and
  say the novelty claim rests on abstract-level reading of Tacet.
- **P2-4 "mutation controls show the theorems really depend on them" is an overclaim** (high, executed).
  draft.md:122-123. Nine single-number mutants I built all survive: corrByLag -77->-76; p 51->14 (0.0507);
  **trueEffect -100->+100 (sign flipped against H)**; lStar 0->6; trueLag 3->6; seedsNotDetected 136->101;
  mdePopulation 200->160; last block 85->5; mdePlantedLag 3->6. The theorems depend on signs and order relations,
  and the eight mutants in check.sh:13-22 were chosen by the author. Fix: "eight chosen single-number changes break
  the build; changes that keep the relevant inequalities survive" (draft.md:94-95 itself is accurate).
- **P2-5 Not every number is generated** (high). draft.md:56 and gen_facts.py:2 say no number is typed by hand,
  but gen_facts.py:42 hard-codes `mdePlantedLag := 3` (results.json has no planted-lag key), and alpha is typed at
  Logic.lean:13. `planted_lag_differs_from_observed` (draft.md:111) rests on that hand-typed 3. Fix: take the lag
  from PREREG/results (add it to results.json) or say "every measured number".
- **P2-6 Private-study claims with no file** (high). draft.md:83-84, 108-111 ("four earlier rounds of review"),
  117-123 ("our first version"; this repo has one version of Logic.lean, e9c2213). These break claim 1 (every number
  from the listed files). Fix: mark them as "from the private study, not reproducible here", or remove them.
- **P2-7 Garbled MDE sentence** (high). draft.md:31-32 "0.20 when 0.15 is the underlying correlation". Fix: "0.20
  when the planted size is the underlying correlation (at an underlying 0.15 the test detects 63%)".
- **P2-8 Corrected report still has defects of the same family** (medium-high). report_fixed.md:11-12 "usually misses
  a relation weaker than about 0.15 to 0.20": at a population 0.15 power is 0.6325 (detected more often than not),
  and 50% power is crossed between 0.10 and 0.15 on every curve. report_fixed.md:52 "a weaker one would usually
  not" is unsupported between 0.10 and 0.15 (coarse grid). report_fixed.md:35 gives the label without the MDE, which
  PREREG.md:25-26 requires and three readers flagged in the flawed version. report_fixed.md:24-25 still calls lag 0
  "the later outcome". Fix: rewrite those sentences.
- **P2-9 Selective account of the unplanted findings** (medium). draft.md:85 "two defects we had not planted";
  readers also raised the missing MDE next to the label, unreported size 0.0575 (0.0575 is within Monte Carlo error
  of 0.05 with 400 draws, so it may not be a defect) and lag/holdout alignment. Fix: list them in one line with a
  judgment on each.
- **P2-10 Unverifiable cell not disclosed in the draft** (high). draft.md:64-73 counts Claude/text in "found by 4"
  and "3 said ..." with no note that this reply is not on file (SCORING.md:34-35). Fix: footnote the table.

### P3
- draft.md:38-39 quotation marks around paraphrases; quote verbatim (report_flawed.md:5-6, 11-12).
- draft.md:72 "one run per cell": Grok/artifacts ran twice (grok_art_first_run.md); say so and why the second was scored.
- draft.md:133 "every time" with n=4 reads as a rate; say "in all four runs".
- draft.md:97 "Neither found anything" uses detection language just after draft.md:58-60 says they are not detectors.
- draft.md:110-111 "reproduced here and then closed": the lag-0/6 simulation exists from the first toy commit
  (8a19454), so there was no "then"; also a weak reader will think Lean ran the simulation. Say "checked against the
  simulation in toy/study.py:103-106".
- reverse_audit.py:37-39, 56: R1 and R4 are whole-document substring checks ("290" anywhere, "in-sample" anywhere),
  not "wherever the report gives the MDE" as the docstring (:13) says.
- draft.md:15 "the standard remedy" and draft.md:14 Hoenig & Heisey (they target observed/post-hoc power; the toy's
  MDE grid is pre-registered) - low confidence the framing fits; check against the full text.
- draft.md:126-127 the term "hypothesis laundering" is not recorded in sources.md; I cannot verify it offline.
- Paths in the draft are root-relative but the file is in article/.
- SCORING definitions do not cover "states the error and the true fact, but frames it as an omission" (Gemini art E3)
  or text-only E4; add a rule.
- Reproduce block does not pin numpy (2.4.2 here gave identical bytes).

### Checked, no problem
Claim 5 (flawed report contains E1-E5: report_flawed.md:5-6, 11-12, 28-30, 33-34, 6) and every number in
report_fixed.md against results.json/PREREG/study.py (0.185, 136/200, -0.10 lag 3, 277-290, 291-300, -0.117/-0.090/
-0.077, 50, 51/276, 400 draws = study.py:25, 80-87%, 63%, 0.20, six blocks, -0.041, 0.45): all match. Lint and Lean
outputs reproduce exactly; study.py reproduces byte-identically. Literature sentences stay within the recorded
reading level. "What we do not claim" does not contradict the body except through P2-1 and P3 "every time".
