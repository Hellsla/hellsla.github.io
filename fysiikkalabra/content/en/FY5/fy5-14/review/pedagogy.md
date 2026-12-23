VERDICT: PASS
CONTENT-HASH: 372398d3398bb343

## Blocking
None.

## Polish
1. content/en/FY5/fy5-14/lesson.md:384 — the closed-pipe spacing is stated without its reason, and the chapter otherwise says "tube", not "pipe" — "In a tube closed at one end only the odd multiples of the fundamental sound, so the spacing is twice the fundamental frequency." (and "tube open at both ends")
2. content/en/FY5/fy5-14/lesson.md:384 — the paragraph is now about 160 words — start a new paragraph at "In the spectrum of an instrument".
3. content/en/FY5/fy5-14/inquiry.json:212 (johtopaatos) — the prompt says before koe-2 is run that the two cases differ, part of prediction 2 — "Compare the frequencies for a moving source and a moving listener at the same speed. Are they the same? Explain."
4. lessons/FY5/fy5-14/figures.py:254 (spektri-tehtava) — the y-axis label "height" reads as pitch in the task that asks for pitch — label it "strength" (alt text too; approved-figure rules apply).

## Checked
- Delta: the FFT paragraph now gives peak spacing = fundamental for a string or open pipe and twice it for a pipe closed at one end; correct and followable from the standing-wave prerequisite.
- Removing "and the spacing of the peaks" from the third misconception avoids contradicting the closed-pipe case; the point (lowest, not strongest, peak) remains.
- Theory example, FFT task feedback and self-assessment use string-like harmonic spectra; no contradiction with the new sentences.
- No answer disclosed earlier than before; figures, inquiry sequence and workload unchanged.
