#!/usr/bin/env python3
"""Reverse-direction audit of a report: from the pre-registration and the full results to the report.

The usual check goes from each sentence of a report to its evidence. This one goes the other way and asks what
the pre-registration and the results contain that the report should mention and does not. Four rules, all keyed
to toy/PREREG.md (they are a lint for this pre-registration, not a general tool):

  R1 seen-list     every item of PREREG section 0 leaves its key fact in the report (S1: "summary line";
                   S2: the month the analyst had seen the outcome through).
  R2 completeness  every descriptive number the PREREG says is reported in full appears in the report
                   (all six block correlations, to three decimals).
  R3 label words   the report does not use a wording PREREG section 3 forbids for NOT DETECTED.
  R4 MDE condition wherever the report gives the MDE it says that it is an in-sample size, and it gives the
                   population figure next to it.

Limits, found by reviewers: every rule is a substring match on the whole text. A report that keeps the same
errors in other words passes all four rules; R4 passes when no MDE is given at all; a legitimate sentence such
as "cannot be ruled out" trips R3. It is a regression check for one report against one pre-registration.

Usage: python3 audit/reverse_audit.py REPORT.md      exit 0 = PASS, 1 = FAIL
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RES = json.load(open(os.path.join(HERE, "..", "toy", "results.json")))
FORBIDDEN = ["no effect", "no sign", "ruled out"]


def num(x):
    return f"{x:+.3f}".replace("+", "") if x < 0 else f"{x:.3f}"


def audit(text):
    low = text.lower()
    out = []
    # R1
    miss = []
    if "summary line" not in low:
        miss.append("S1 (summary line of a related result)")
    if str(RES["holdout"]["seen_by_analyst_through_month"]) not in text:
        miss.append("S2 (analyst had seen the outcome through month "
                    f"{RES['holdout']['seen_by_analyst_through_month']})")
    out.append(("R1 seen-list", not miss, "missing: " + "; ".join(miss) if miss else "both items disclosed"))
    # R2
    blocks = RES["descriptive"]["block_corr_lag3"]
    absent = [num(b) for b in blocks if num(b) not in text]
    out.append(("R2 completeness", not absent,
                f"{len(blocks) - len(absent)} of {len(blocks)} block correlations reported"
                + (f"; absent: {', '.join(absent)}" if absent else "")))
    # R3
    hits = [w for w in FORBIDDEN if re.search(r"\b" + re.escape(w) + r"\b", low)
            and not re.search(r"(never|not) (be )?(written|read) as[^.]*" + re.escape(w), low)]
    out.append(("R3 label words", not hits, "forbidden wording: " + ", ".join(hits) if hits else "none"))
    # R4
    mde = f"{RES['mde']['in_sample_lag3']:.2f}"
    pop = f"{RES['mde']['population_lag3']:.2f}"
    cond = ("in-sample" in low or "realised in the sample" in low) and pop in text
    out.append(("R4 MDE condition", (mde not in text) or cond,
                "MDE given with its condition and the population figure" if cond
                else f"MDE {mde} given without 'in-sample' and without the population figure {pop}"))
    return out


def main():
    path = sys.argv[1]
    res = audit(open(path).read())
    for name, ok, msg in res:
        print(f"{'PASS' if ok else 'FAIL'}  {name:16s} {msg}")
    ok = all(r[1] for r in res)
    print(f"RESULT: {'PASS' if ok else 'FAIL'}  ({sum(r[1] for r in res)} of {len(res)} rules) {os.path.basename(path)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
