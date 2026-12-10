# claim-audit-case

A small, fully synthetic case study: a pre-registered test that does not detect an effect, a short report of it
that contains five planted errors, and a record of what four kinds of check did with each error. The study,
the reports, the lint, the Lean file and the article were written by an AI assistant (Claude) working under
the direction of the repository's owner; the errors were planted by that assistant.

- `toy/` the pre-registration, the simulation, the results, the flawed and the corrected report
- `lean/` the reasoning in Lean 4 (facts generated from `toy/results.json`), with mutation controls
- `audit/` the reverse-direction audit (from the pre-registration and the full results to the report)
- `readers/` what blind readers found, with and without access to the result files
- `article/` the write-up (`article.md`), an early review of it, and reading notes on the nearest prior work
- `sources.md` prior work, with the URL opened and the reading level

## Result

| Planted error | Report only | With the documents |
|---|---|---|
| E1. Non-detection read as ruling an effect out | 3 found it | 3 found it |
| E2. "Nobody had seen the held-out months" | 0 found it; 3 said it could not be checked | 3 found it |
| E3. An in-sample detection limit read as a bound on the true relation | 0 found it; 1 questioned the simulation | 3 found it |
| E4. Two of six promised numbers reported | 0 found it; 3 suspected an omission | 3 found it |
| E5. "No sign of a relation" | 3 found it | 3 found it (one without stating the correct fact) |

Three AI readers per condition, one run each, on one constructed report. This is a worked case, not a
benchmark. The practical lesson: give a reviewer the pre-registration and the results along with the report,
and ask for a comparison in both directions.

The full write-up, with scope, limits and appendices, is `article/article.md`.

## Reproduce

```
python3 toy/study.py
python3 audit/reverse_audit.py toy/report_flawed.md
python3 audit/reverse_audit.py toy/report_fixed.md
bash lean/check.sh        # needs Lean 4 via elan (v4.34.1)
```

## License

Code (`toy/*.py`, `audit/*.py`, `lean/*`) is under the MIT License (`LICENSE`). The article, the reports and the
other text are under Creative Commons Attribution 4.0 International
(https://creativecommons.org/licenses/by/4.0/). The reader replies in `readers/` are outputs of third-party AI
models, kept as a record of the runs.
