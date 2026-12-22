VERDICT: PASS

Science review, round 3, TSC Lesson 9 · Data Lab (packet `lesson-09/packet.md`). I judged the source at commit c6acde72 (`jaksot/transatlantic/lessons/lesson-09.json`, sha1 acbbbfd1…; nobody changed it during the review) and its round-2 diff. I opened all 29 captures: after-1280-01…11 and after-390-01…18. One script recomputed every number again. Note for the developer: the packet body still quotes the round-2 text (for example "Wheel A | Wheel B" and the old Sources sentence). Only its ROUND 3 header line was updated. The source and the captures show the fixed text, so I judged those.

## Round-2 findings
- Major 1, **[taulukko] practice-data (Table 3)**: fixed. The headings now read "Wheel A (s) | Wheel B (s)" at both widths (after-1280-06, after-390-09/10). The rendered lead says "The times are in seconds, and the data is made up for this course". Sources now reads "the figures, Table 1, Table 3 and the exercises" (after-1280-11, after-390-17).
- Minor 1, **[taulukko] data-table**: fixed. The headings now read "Foil cup (K) | Wool cup (K)", and the stacked layout at 390 px repeats the unit on each row (after-390-04/05).
- Minor 2, **[teksti] do-table**: fixed. It now says "from your test plan (or from Table 3)".

## New text in the diff
- **[lista] do-par** item 3 adds "(the rule of this lesson; the difference of the means being larger than the range is a quick check)". This is correct for the lesson's data. With equal ranges $r$, the intervals stop overlapping exactly when $|\Delta\bar x| > r$. That holds for Table 1 ($2.5 > 1.5$ K), Table 3 ($0.72 > 0.6$ s) and Ex2 ($0.5 < 0.8$ and $0.7$ s). When the ranges differ, the check is a safe (sufficient) test if "the range" means the larger one. Calling it a "quick check" beside the interval rule leaves no wrong picture (C). This is not a finding.

## Blocking
None.

## Polish
None new.

## Checked, correct
- **Table 3:** sums 31.6 and 28.0 s; means 6.32 ≈ 6.3 and 5.6 s; ranges 0.6 s; uncertainties 0.3 s. The intervals 6.0–6.6 s and 5.3–5.9 s do not overlap, so this is a clean "differ" case.
- **Table 1:** 48.5 and 36.0; 9.7 and 7.2; 1.5; 0.75 → ±0.8 K. The intervals 8.9–10.5 and 6.4–8.0 K agree with the vocabulary row, unc-2, compare, Figure 2 (gap 1.0 K) and the example paragraph.
- **Exercises:** Ex1 5.0 ± 0.2 s. Ex2 8.5 ± 0.4 and 8.0 ± 0.4 s; the intervals overlap. Ex3 61.5 and 51.8 °C, both drops 9.7 K. Ex4 9.72 and 7.22 K. Ex6 2.0 and 1.25 → 1.3 K/min, and about 51.5 °C at 5 min. Exit ticket 3.2 ± 0.1 s, intervals 11.6–12.6 and 11.9–12.9 s. All are unchanged and correct.
- **Figures 1 and 2** match the data, their alt texts and their captions. Fahrenheit is used only as a difference (5/9, no 32). The claims stay "suggest" and "support". The systematic-error paragraph is unchanged and correct.
