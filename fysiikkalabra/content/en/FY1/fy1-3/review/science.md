VERDICT: PASS
CONTENT-HASH: 766a543942e63ef2

## Blocking

## Polish
- lesson.md:182 — (carried from the previous round) `x = x_reading − Δx_sys` assumes the error is the same size over the whole range (a constant offset); a short clause would stop a student from correcting a 60 °C reading with an ice-point offset alone.

## Checked
- Delta: inquiry.json pred (systematic error + repeats). The new prompt asks for the direction. Exactly one option is correct ("Above the true time, and the difference stays permanently"). "At the true time" and "ever further above" are really wrong, and their feedback says why. "Nowhere…" is wrong, and its feedback (the mean stabilises) is right.
- The correct option's feedback: the offset stays at about 0.30 s, and the mean settles near 2.70 s with the true time at 2.40 s. This matches the exp-2 model values I verified earlier (mean 2.6995 s at n = 40).
- "partly cancel" in the mean-approaches feedback is more accurate than before (the mean of 40 results is −0.0005 s off, not exactly 0).
- lesson.md: the new subheadings (Error estimate, Rounding, Uncertainty of a reading, Relative uncertainty, Correcting a systematic error) and the paragraph split change no number, symbol or claim. The rewording "an estimate of the measurement uncertainty" for Δx follows the guardrail better (error vs uncertainty; always positive; not a strict limit; half-range is a cautious estimate for the mean).
- The relative-uncertainty definition ε = Δx / x̄ · 100 % is unchanged and consistent with the reworded lead-in.
- The figures in the diff are teacher-approved; no figure number changed.
- Hash 766a543942e63ef2 (--lang en) is the same at start and end.
