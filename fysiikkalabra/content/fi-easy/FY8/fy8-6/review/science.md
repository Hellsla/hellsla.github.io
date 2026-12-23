VERDICT: PASS
CONTENT-HASH: b9627e0914017471

## Blocking

## Polish
- lesson.md, Kynnysjännitteen määrittäminen — "sillä tavalla tulos ei toistu" is stronger than the reason given (the eye's sensitivity varies); the Finnish text says the line method is "toistettavampi" — write "tulos toistuu huonommin".
- inquiry.json `virhe`, the right option's feedback — "Tämän luvun mittauksissa" and "kaikilla LEDeillä noin 0,1 V": the table is the simulation's data, as its source note says, and the differences are 0,06–0,12 V — write "Tämän luvun aineistossa … 0,06–0,12 V pienempi".
- inquiry.json `simulaatio` `model` and the `koe-2` solution — "kuten oikeissa LEDeissä" is unconditional — write "kuten monissa oikeissa LEDeissä".

## Checked
- Every passage of lesson.md and inquiry.json that differs from the Finnish page was read; the rest is identical and was read there. Not read again: sim.js and lesson-answers.py; the git diff shows no change in them since the last PASS.
- New since the last PASS: the points of the group's graph (`ryhma`, check 2) and a word joiner in "Graphical Analysis Pro -ohjelma". No number changed.
- `ryhma` graph (viewed on the Finnish page, same drawing code): the line is the least-squares line of the new points and passes (4,6; 1,80) and (7,0; 2,80), as the solution says: h = 6,675 · 10⁻³⁴ J s.
- Six-LED fit recomputed: 4,054 · 10⁻¹⁵ V s, −0,050 V, 6,494 · 10⁻³⁴ J s.
- Feedback currents recomputed: 17,8, 13,9, 11,1 and 0,11 mA at 2,20 V; 0,19, 6,73 and 28,89 mA for the red LED; U_k = 1,880 V.
- Worked example 6,5148 · 10⁻³⁴ J s; transfer 953,8 nm.
- The easy explanations of energy band, energy gap, hole and spectrum are right for this level.
- One right option in each choice.
- Hash the same at start and end.
