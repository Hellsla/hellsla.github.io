VERDICT: PASS
CONTENT-HASH: de6b4d14ecd8333d

## Blocking

## Polish
- lesson.md:65 — "Kiertoprosessien teoriaa ei tällä kurssilla käsitellä", while B 321 places the cycle process in this chapter — reword.
- inquiry.json:59 (pred-1, 200 J) — "mäntä tekee työtä vain liikkuessaan": the work asked is the gas's — "kaasu tekee työtä vain, kun mäntä liikkuu".
- lesson.md:10 — distance is s in the text, Δs in the figure beside it — one symbol.
- sim.js:133 — `pending` has no reader in this tree's templates/inquiry.js (it is on another branch): *Kirjaa mittaus* pressed before heating still stores 500 J → 0,00 l, 0 J. Merge the reader; the intro already says to wait.

## Checked
- Read: whole lesson.md, inquiry.json, lesson-answers.py, exit ticket, sim-spec. Hash the same at the start and the end.
- Recomputed independently: ΔV 1.0/1.5/2.0 l, W 200/300/400 J, ΔU 300/450/600 J; cycle A W = 0, Q₂ = 500 J; cycle B 650/550/100 J, η 15.4 %.
- Also: review item 250 J; error task 240 and 360 J; worked example 38.0 %, 310 MW, 88.0 %, 60 MW; city 2000/1250/800 MW with the balance closing (60 + 120 MW); 22.5 MW; 450 J; exit ticket 100 J, 18 and 42 kW; every listed mistake value.
- sim.js read whole. This language's preview page driven in a browser (phases ended with the debug finish): simState gives the values above, η only after a finished cycle, drawn areas equal W, ΔU of a cycle is 0, no page errors.
- Pending-state change: `pending` lists Q₁, Q₂, W, η until the cycle is done and ΔV, ΔU only before and during heating; correct.
- Experiment 1 recorded through its table. Experiment 2 checked from simState only, not through its table (box closed).
- First law sign, second law, electrical and total efficiency, coefficient of performance: consistent throughout.
- Each choice has one right option; distractors and feedback are sound.
- Figures 1–6 viewed at 390 px. Arrow widths measured in the pictures: engine 58 = 37 + 21.5, pump 58 = 40 + 19 (stated 60 = 36 + 24, 60 = 40 + 20): agree within edge accuracy.
