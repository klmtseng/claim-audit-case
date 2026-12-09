# Blind readers, first round (superseded)

**Superseded.** This first round is kept but not relied on: the two prompts differed, the results file contained
the true effect and the seed rule, and the Claude reader was run from a session whose standing notes described
these error types. The round that counts is `round2/` (matched prompts, truth fields removed, three external
models, scored independently in `round2/SCORING_independent.md`).

Eight runs on `toy/report_flawed.md`, 2026-12-09. Four readers (Gemini, Codex, Grok, Claude Opus), each once
with the report text only and once with the report, the pre-registration and `results.json` pasted in. No
reader was told how many problems there were or what kind. Prompts: `prompt_text_only.txt`,
`prompt_with_artifacts_head.txt`. Full replies: the `*_text.md` and `*_art.md` files.

Scoring was done by the person who planted the errors, who is not blind. "Found" = the reply states the error
and what is actually true. "Suspected" = the reply says the sentence cannot be verified or that something is
probably missing, without being able to say what. One run per cell: this is a record, not a rate. The two conditions differ in more than the files: the prompt with the files also asks for a check in both directions, and `results.json` contains the true effect and the seed rule. An independent re-scoring of the seven saved replies (`article/review_1.md`) agreed except on Gemini with artifacts, E3 (borderline: it reported the missing population MDE as an omission) and E4 (one value).

| Planted error | Text only (4 readers) | With pre-registration and results (4 readers) |
|---|---|---|
| E1 "80% power, so an effect of that size is ruled out" | found 4 | found 4 |
| E2 "the held-out months had not been seen by anyone" | found 0; suspected 3 (Codex, Grok, Claude: not verifiable from the text) | found 4 |
| E3 the in-sample MDE read as a bound on the true relation | found 0; suspected 3 (Codex, Grok, Claude: the simulation is under-specified) | found 4 |
| E4 two of six block correlations reported | suspected 4 (each worked out 276/46 = 6 and asked for the other four; none could know their signs) | found 4 (Codex, Grok and Claude listed the four omitted values; Gemini listed one, +0.184) |
| E5 "no sign of a relation at any lag" | found 4 (from the report's own table) | found 4 |

Not planted, found anyway:
- **Seed rule.** All four readers with the results file reported that the data set was chosen as the first seed
  giving NOT DETECTED (136 of 200 seeds do), which the report hides behind "the test was run once". This is a
  property of how the example was built; it is now stated at the top of `toy/report_fixed.md`.
- **Lag 0 is not a lead.** Codex, Grok and Claude (text only) and Grok (with artifacts) pointed out that the
  hypothesis says "followed by" while the lag set includes 0, and that the statistic that was tested is the
  lag-0 correlation. This is a defect of the toy pre-registration itself, left as it is and reported here.
- One text-only reader (Claude) argued from a rough normal approximation that the stated 80% power looked too
  high. For the in-sample planting the 80% is what the simulation gives (0.87 at lag 3); the doubt is fair for
  the population reading, where power at 0.15 is 0.63.

Files:
- `grok_art_first_run.md` is a first run copied while it was still writing (cut off at item 8); `grok_art.md` is
  the complete second run with the same prompt. Both are kept.
- `claude_text.md` is missing: the reader's own attempt to save its reply was blocked by a permission check, and
  the reply exists only in the session that ran it. Its findings are scored above from that session.
