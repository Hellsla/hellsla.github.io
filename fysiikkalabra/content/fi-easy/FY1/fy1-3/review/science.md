VERDICT: PASS
CONTENT-HASH: dfd0545b233d86f9

## Blocking

## Polish
- inquiry.json:283 and :291 — the hint and the solution now quote $0{,}085\,\text{s}$. The experiment table prints the value with `toPrecision(3)` as $0{,}0850$, so the student reads "0,0850" in the table, while the sim readout shows 0,085. The value and the ratio are unchanged, and the sentence "vaikka taulukko näyttää kolme numeroa" still describes the table correctly. A student may still wonder why the hint and the table differ — consider "Riveiltä 0,525 s ja 0,0850 s" in the hint, or keep 0,085 and say that the table shows it as 0,0850.
- lesson.md:121 — "Hajonta on sama asia kuin satunnaisvirheen suuruus" (C, carried over from the earlier reports) — "Hajonta kertoo satunnaisvirheen suuruudesta".

## Checked
- Diff: in exp-3's hint 3 and solution, 0,0850 s became 0,085 s. No other number, symbol or unit changed.
- I recomputed the half-ranges from the sim's fixed deviate series, T = 2,40 s, n = 40, rounded to 0,01 s (independent script). At δ_sat = 0,05 s the readings run 2,32…2,49 s, so the half-range is 0,085 s. At 0,30 s they run 1,92…2,97 s, so the half-range is 0,525 s. k = 6,176 ≈ 6,2, which matches the answer 6.2, lesson-answers.py and the solution.
- Tolerance 0,03 (relative) accepts 6,01…6,39. The mistake value 6 (the ratio of the random errors) falls outside it and gets its own feedback, and that feedback's reason (rounding to hundredths) is right.
- The two-significant-figure answer is justified: 0,085 s comes from readings rounded to 0,01 s, so it is uncertain in its second figure.
- simState.puoli = (tmax − tmin)/2 is the measured key at those initial values. n and sys are locked, so only sat varies.
- Hash dfd0545b233d86f9 (`--lang fi-easy`) was the same at the start and at the end.
