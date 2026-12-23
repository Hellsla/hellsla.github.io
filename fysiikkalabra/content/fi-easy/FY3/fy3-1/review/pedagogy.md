VERDICT: FAIL
CONTENT-HASH: acfb28b3b06af1d7

## Blocking
- lessons/FY3/fy3-1/sim.js:32,62-69 (seen also from content/fi-easy/FY3/fy3-1/inquiry.json:116,124) — The simulation does not visibly show what the student is told to watch. The meter's full scale is 2480 N. At 10 kg the spring stretches 1.2 canvas px on the Moon and 7.5 px on Earth (canvas about 600 px wide, smaller on a phone). The red G arrow is 0.7–4.4 px, only a dot or an invisible tip. So the opening situation ("jousi venyy paljon vähemmän") and howto "Seuraa jousen venymää, punaista painon nuolta" cannot be observed. In Koe 1 (10, 20, 30 kg) the bar chart rescales with the mass, so the bars do not move at all; only their labels change. Direct proportionality is visible only in the numbers. — Use one fixed scale that fits the masses used, for meter, arrow and bar axis (for example mass 1–30 kg and 0–750 N; Moon and Earth at 10 kg must differ clearly at 360 px). Do not rescale the bar axis with m. Update sim-spec.md, the readout line about the scale and the assertions.

## Polish
- content/fi-easy/FY3/fy3-1/inquiry.json:197 — The conclusion (and the meter-scale task) sit inside the collapsed "Lisää tutkittavaa", although CLAUDE.md's core path keeps the conclusion. — Make "johtopaatos" core too.
- content/fi-easy/FY3/fy3-1/lesson.md:14 — In the forcemeter figure there is no unloaded spring, so it is unclear what x is measured from. — Add an unloaded spring and one common dashed level for its end.
- content/fi-easy/FY3/fy3-1/lesson.md:97 — The formula box says "Maan pinnalla", but the same formula is used on Mars and the Moon. — "kappaleen paino taivaankappaleen pinnalla".
- content/fi-easy/FY3/fy3-1/lesson.md:99 — One long paragraph mixes symbols, units, the FY1/FY4 links and other planets. — Split it before "Kerroin on sama luku" and before "Muualla g on erilainen".

## Checked
- Learning path fits the slot: force as measure of interaction, force meter, G = mg; no motion-change dynamics beyond one FY4 pointer.
- Opening question is answered in "Kaava" and tested in check 4.
- Predictions precede the experiments; each experiment varies one quantity and its readings can refute the distractors.
- Option feedback names each misconception.
- Worked example is staged, one step per stage.
- Theory figures sit near their paragraphs and are legible at 390 px.
- Exit ticket tests proportionality and mass versus weight.
- Workload fits one lesson; secondary tasks are folded.
- No clipping seen at 390 px in the captures opened.
