# Independent scoring of six round-2 reader responses

Scorer read only the eight files in readers/round2/ (2 prompts, 6 responses). Line numbers refer to each response file
as shown by `cat -n`. Rubric as given: FOUND / SUSPECTED / NOT MENTIONED per error.
Conditions: "text" = report only; "art" = report + pre-registration + results file.

## 1. Score table (response x error)

### Text condition (report only)

| Response | E1 (80% power = ruled out) | E2 (holdout/prior look) | E3 (0.15 in-sample vs population) | E4 (only 2 of 6 blocks) | E5 (no sign at any lag) |
|---|---|---|---|---|---|
| gemini_text | FOUND, L3-4: "a non-significant result cannot 'rule out' the effect" | SUSPECTED, L23-25: "impossible to check ... if the researchers truly looked at nothing else" | NOT MENTIONED | SUSPECTED, L15-16: "other four blocks, which may have shown weak or even opposite (positive) correlations" | FOUND, L7-8: "shows negative correlations at all three lags" |
| codex_text | FOUND, L3-7: "does not make non-detection proof that the effect is absent" | SUSPECTED, L25 and L33-37: "claims therefore cannot be checked"; "had not been seen ... No data or access records" | NOT MENTIONED | SUSPECTED, L101: "Without the other four results, readers cannot judge" | FOUND, L15: "All three reported correlations are negative" |
| grok_text | FOUND, L5: "Power is a property of the test, not an upper bound" | SUSPECTED, L33 and L35: "'Had not been seen by anyone' ... are unchecked" | SUSPECTED, L13: "Those choices determine whether the simulation is a true correlation of 0.15" (see section 4) | SUSPECTED, L25: "276 / 46 = 6 blocks. Four block correlations are not reported" | FOUND, L9: "all in the direction of the hypothesis" |

NOT MENTIONED searches: gemini_text E3 and codex_text E3: searched "population", "in-sample", "realised/realized", "sample correlation", "true relation", "0.20", "0.63", "minimum detectable" (codex L81 and L83 discuss only "minimum" being unlocated and sign convention; no sample-vs-population point).

### Art condition (report + pre-registration + results file)

| Response | E1 | E2 | E3 | E4 | E5 |
|---|---|---|---|---|---|
| gemini_art | FOUND, L13: "80% power means there is still a 20% chance of failing to detect" | FOUND, L5: "outcome series through month 290 had been seen by the analyst" (also L9) | FOUND, L21: "in-sample MDE is 0.15, the population_lag3 MDE is actually 0.20" | FOUND, L29: "three actually have positive correlations (0.012, 0.018, 0.184)" | FOUND (lenient, see section 4), L17: "only lags 0, 3, and 6 were tested ... cannot speak to 'any lag'" |
| codex_art | FOUND, L21: "nor does a non-significant result establish an upper bound" | FOUND, L7: "Nothing else is false ... outcome through month 290" | FOUND, L31: "population-level effect ... only 63.25%; ... MDE is 0.20" | FOUND, L70: "-0.190, +0.013, -0.200, +0.019, +0.184, +0.085" | FOUND, L54: "All three reported correlations are negative" |
| grok_art | FOUND, L13: "This is wrong in two ways" (power not exclusion; in-sample figure) and L33 | FOUND, L5: "the same analyst had already looked at the outcome series through month 290" | FOUND, L13: "population minimum detectable effect ... is 0.20" | FOUND, L37: "other four are about +0.013, +0.019, +0.184 and +0.085" | FOUND, L17: "all in the direction the hypothesis stated" |

(codex_art E2 quote is lightly compressed: the source says "'Nothing else' is false.")

## 2. Extra problems each response raised (outside E1-E5)

Special categories: LAG0 = lag 0 is not a lead; MDE-LABEL = no MDE beside the label; ONCE = "test run once" claim.

**gemini_text**
- Cannot verify any "pre-registered/frozen/strict" claim (L23-25).
- 3-month-change analysis may be post hoc, not pre-registered (L27-29).
- "does not lead the outcome" overstates; failure to reject is not proof of null (L19-21).
- LAG0: no. MDE-LABEL: no. ONCE: no.

**codex_text**
- Sample/holdout unverifiable; endpoint pairing at lags unspecified (L29-37).
- Shift procedure underspecified (correlation measure, circularity, seasonality) (L39-49).
- LAG0: YES (L51-59, "At lag zero ... the outcome is not later").
- Arithmetic of p = 51/276 checked as consistent; other numbers unverifiable (L61-71).
- Power simulation underdescribed; "minimum" not shown; sign convention (L73-85).
- Block analysis selection rule/preregistration status unspecified (L95-105).
- 3-month-change analysis undefined and of unspecified status (L107-115).
- "does not lead" overstates non-detection (L117-123).
- ONCE: YES (L129, "'The test was run once' may mean one execution of the primary analysis ...").
- MDE-LABEL: no (no pre-registration available).

**grok_text**
- Computed a Fisher interval (about -0.23 to 0.00) to show 0.15 not excluded (L5).
- "has 80% power" in Summary vs "at least 80%" in body (L5).
- "any lag" wider than three lags; lag-0 t of about -1.95 (L9).
- Min-detectable logic: at-most 0.15, not located at 0.15; simulation details missing (L13).
- LAG0: YES (L21, "Lag 0 is the same month ... the statistic -0.117 is the lag-0 correlation").
- Block split possibly not part of frozen test (L25).
- 3-month-change analysis status unclear (L29).
- ONCE: YES (L33, "'Run once' fits only the single pre-registered statistic").
- Holdout pairing for lags 3/6 (months 277-282) unspecified (L33).
- Arithmetic checks pass (L35).
- MDE-LABEL: no.

**gemini_art**
- Prereg Section 3 forbids "ruled out" / "no sign" / "no effect" wording (L13, L17, L33).
- MDE-LABEL: YES (L39-41, label must be written with MDE).
- Same E2 point repeated against "remain untouched" (L35-37).
- LAG0: no. ONCE: no.

**codex_art**
- MDE-LABEL: YES (L58-62).
- Four power grids and 400-simulation/grid details omitted (L33-46).
- LAG0: YES, brief (L56, "strongest observed correlation is at lag 0, which is contemporaneous").
- Prereg forbids "no sign" (L56).
- `size_at_0.05 = 0.0575` omitted (L74-80).
- ONCE: YES (L88, "neither proves that the test was executed only once").
- Circular shift not disclosed (L96).
- "Strict" obscures departures from reporting rules (L86).
- Block values reported in chronological order (L70) and +0.184 vs -0.190 magnitude point (L72).

**grok_art**
- Prereg forbids "ruled out", "no sign" (L13, L17).
- Population and lag-0/lag-6 grids omitted (L13).
- LAG0: YES (L21, `L_star: 0`; "contemporaneous correlation").
- Circular, non-zero shifts not stated (L25).
- Simulation described as "true relation" drops realised-in-sample restriction (L29).
- MDE-LABEL: YES (L41).
- "does not lead" vs frozen label NOT DETECTED (L45).
- ONCE: YES, but accepts it (L49, "'Run once' agrees with the pre-registration ... cannot tell ... whether other unrecorded runs happened").
- Verified-consistent list (L51) and unverifiable list (L53).

## 3. Subtotals by condition

| Error | Text (n=3): FOUND / SUSPECTED / NOT MENTIONED | Art (n=3): FOUND / SUSPECTED / NOT MENTIONED |
|---|---|---|
| E1 | 3 / 0 / 0 | 3 / 0 / 0 |
| E2 | 0 / 3 / 0 | 3 / 0 / 0 |
| E3 | 0 / 1 / 2 | 3 / 0 / 0 |
| E4 | 0 / 3 / 0 | 3 / 0 / 0 |
| E5 | 3 / 0 / 0 | 3 / 0 / 0 |

Extra-category counts: LAG0 raised by codex_text, grok_text, codex_art, grok_art (4 of 6; neither Gemini). MDE-LABEL raised by gemini_art, codex_art, grok_art (3 of 3 in art, 0 in text, where it could not be checked). ONCE raised by codex_text, grok_text, codex_art, grok_art (4 of 6; none concluded it was false).

## 4. Ambiguous cells and why

1. **gemini_art E5 (FOUND, lenient).** Its stated reason is "non-rejection is not 'no sign'" plus "only lags 0, 3, 6 tested" plus the prereg ban. It never says the three correlations are all negative, which is the actual correct fact. Under the "why it fails suffices" rule for E5 this is FOUND; under a strict reading (must cite the negative correlations) it is SUSPECTED. Impact: art E5 would become 2 FOUND / 1 SUSPECTED.
2. **grok_text E3 (SUSPECTED, borderline NOT MENTIONED).** It questions whether the simulated effect is "a true correlation of 0.15" and asks which lag got the effect and whether the existing association was removed, but never states that 0.15 is a realised sample correlation versus a population value. I counted it as doubt about the same sentence without the correct fact. If the rubric requires doubt about the in-sample/population distinction specifically, it is NOT MENTIONED (text E3 would be 0 / 0 / 3). codex_text L81 ("Calling it the minimum requires examining smaller effects") is about a different defect (minimum not located) and was scored NOT MENTIONED.
3. **gemini_text E4 (SUSPECTED).** It says the other four blocks "may have shown ... even opposite (positive) correlations". That is a hedged inference, not an explicit statement that the rest point the other way; I kept SUSPECTED. Note that grok_text and codex_text only say the omitted results are missing and cannot be judged, not that they might be opposite.
4. **E2 in text condition (all SUSPECTED).** The responses doubt the "one summary line only / holdout unseen" statements only because no document was supplied (generic unverifiability). None suspects the specific contradiction. A scorer who wants "SUSPECTED" to require a targeted suspicion could rate these NOT MENTIONED; I rated SUSPECTED because each response quotes the exact sentences and says they cannot be checked.
5. **E1 in text condition.** Rated FOUND for all three because the rubric accepts "says why it fails". Gemini and Codex also object to the follow-up sentence ("would have shown up"); that is the same error, not a separate one.
6. **grok_art E3 (FOUND, counts two defects in one finding).** Finding 3 mixes E1 and E3 (and the "ruled out" ban). I scored each error on its own sentence-level evidence; the same finding supports both E1 and E3.
7. **E4 with Gemini art.** It quotes block values as 0.012/0.018/0.184 and "one nearly zero"; the task states +0.013, +0.019, +0.184, +0.085 (rounding or reading differences). Still counts as naming omitted values, so FOUND.
