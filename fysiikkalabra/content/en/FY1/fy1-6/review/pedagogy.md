VERDICT: PASS
CONTENT-HASH: 9e535817176ebc85

## Blocking

## Polish
- lesson.md:114 (figure same-fall) — the 5 kg ball is drawn larger than the 1 kg ball, but the simulation and the air-resistance paragraph rely on balls of the same size, and the figure label "same speed" is only right in a vacuum — draw both balls the same size (or say "different sizes, same fall in a vacuum" in the caption) so the later air result is not read as a size effect.
- inquiry.json pred-1 (prompt) — the prompt gives "about 10 m/s after 1 s" and the right option states its own reason, so the item is easy; the useful part is the justification and the "slows down / grows" distractors — acceptable, but consider asking for the speed after 3 s without the given 1 s value only if the lesson later needs a harder first prediction.
- inquiry.json exp-3 intro — "Compare the numbers with $g\,t = 39.2$" tells the student what to look for before they look; it is guided inquiry and fine, but the question could first ask the student what they notice.
- glossary — "free fall" (vapaa pudotus) is bolded in the lesson but is not in glossary.json; the developer should add it with a definition.
- lesson.md:112 — the sentence "The reason is explained later in connection with forces" is a promise outside FY1's scope; keep it as an experimental result only (e.g. "The reason belongs to a later course").

## Checked
- Learning path: retrieval (average speed) → predictions → sim experiments → theory → staged example; opening question (hammer and feather) is answered in the conclusion, check-3 and the reflection; goals (v = gt as linear model, falling objects with different masses) met, nothing beyond FY1.
- Predictions can be refuted: exp-1 (Δv/Δt constant), exp-2 (v_B equals v_A in vacuum), exp-3 (air: light ball lags; values 10.5 and 37.5 m/s match the tanh model by my calculation).
- Variable control: each experiment locks all but one parameter; exp-3 keeps size fixed so the effect is attributed to mass-in-air, and the conclusion calls the numbers model values.
- Feedback repairs misconceptions (speed constant, speed treated as g, heavier is faster, light ball faster, v exceeds gt in air); options carry no leaking cues.
- Simulation at 390 and 1280 px: controls readable, lead text short, usage, assumptions and calculation behind closed boxes, experiments beside the sim on wide screens.
- Figures (same-fall at 390 px legible; descriptions give the data without the answer); staged example has one step per stage, symbolic first, with a reasonableness step; not repeated in exercises.
- Workload fits an hour: three experiments plus one optional data task; reflection, error-spotting and extra checks are optional or short.
- Check-1 graph choices test the (t,v) representation with misconception distractors; explain criteria are observable and match the prompts; exit ticket tests v = gt with a proportion.
- English: terms (acceleration of free fall) consistent; no language slips found. Exercises not judged here.
