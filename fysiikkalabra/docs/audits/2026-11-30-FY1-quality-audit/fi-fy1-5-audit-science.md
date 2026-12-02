VERDICT: PASS
CONTENT-HASH: 1814c2be4d581b22

Audit (science, full), 2026-11-30. Not a gate report; science.md is untouched.

## Blocking
(none)

## Polish
- **Minor (definition consistency)** lesson.md:51. The formula box is named "keskivauhti :: v = Δs/Δt", while the text around it says "suoran kulmakerroin on nopeus". The glossary defines nopeus as the signed rate of change of position, and |v| as vauhti. The name is the teacher's choice (docs/fy1/kaavanimet.tsv, 2026-11-12) and stays. Fix: add half a sentence near it, for example "kun kappale liikkuu positiiviseen suuntaan, nopeus on sama kuin vauhti". The exercise set (L2-08) already uses a negative velocity.
- **Minor (term)** lesson.md:106 and inquiry.json:18 say "tähtitieteellinen yksikkö", but the glossary term and fy1-2 use "astronominen yksikkö". Fix: use the glossary term.
- **Minor (significant-figure reason)** inquiry.json:314 (siirto solution): "$390\,\text{m}$, kaksi merkitsevää numeroa kuten ajassa $45\,\text{s}$". Under the house rule, a time span the task sets is exact, and 120 m and 21,6 km/h both have three figures. Fix: "kolme merkitsevää numeroa ($390\,\text{m}$) kuten alkupaikassa ja nopeudessa".

## Checked
- One script recomputes every number: 0,0088602 AU/vrk; 2922 days; 144,89 AU and 2,17·10¹⁰ km; 142,56 AU on 15.2.2026, which differs by 0,49 AU from JPL's Earth distance; about 3,2 AU per year; 72 km/h = 20 m/s and 90 km/h = 25 m/s; transfer task 390 m (mistake values 1092 and 270); s₀ = 4,0 m; exit ticket 30 km and 10 m. All match.
- The worked example's model is stated (constant v, the Sun's slowing about 0,1 km/s). The comparison with JPL correctly says the test is good only to about 1 AU, because the Earth's distance differs from the Sun's.
- sim.js implements s = s₀ + vt, and the readout shows Δs = s − s₀. simState holds s0, v, t, s and ds. koe-1 and koe-2 lock s₀ and v and vary only t, so each isolates its variable. The model box states its assumptions (no friction, full speed at once, positive direction).
- The graph figure is to scale: 68,8 px/s and 9,6 px/m; the lines are parallel at 3 m/s with s₀ = 5 m, and the triangle shows 6 m in 2 s.
- Predictions, checks and the error item each have exactly one correct option, and each distractor's feedback names the right reason (paikka vs matka, (t, v) vs (t, s)).
- The proportionality is stated with its condition (position only when s₀ = 0) in the theory, the misconception box, the summary and the conclusion.

## Scores
- 1 Physics and mathematical correctness: **4**. Correct throughout; only minor naming and significant-figure imprecisions.
- 6 Experimental reasoning and data analysis: **4**. The experiments control variables properly, and the model–observation comparison states its limit. The chapter's own data are model values only.
