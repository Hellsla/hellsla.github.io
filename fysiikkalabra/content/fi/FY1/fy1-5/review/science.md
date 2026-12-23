VERDICT: PASS
CONTENT-HASH: ac590c308e91f948

## Blocking
None

## Polish
- inquiry.json:258 (aineisto, correct option's feedback) — the task says to read the speed from the fitted line, but the feedback takes Δs = 1,9 m from the raw points at 1,0 s and 5,0 s. Read two points of the line instead: about 0,9 m and 2,9 m, Δs = 2,0 m, v ≈ 0,5 m/s (least squares 0,49 m/s, 0,44 m).
- inquiry.json:266 — "pienenee tasaisesti" is not true of 0,90, 0,75, 0,63, 0,63, 0,56 (the drops shrink); write "pienenee rivi riviltä" or "pienenee koko ajan".
- lesson.md:30 — "paikka s on sama kuin kuljettu matka" holds when v > 0, which is said only later; add "positiiviseen suuntaan".

## Checked
- All numbers recomputed in one script with own formulas; they match lesson-answers.py.
- Voyager 2: 2922 d, 0,0088602 AU/d, 25,89 AU, 144,9 AU = 2,17·10^10 km; 15 Feb 2026: 2659 d, 142,6 AU.
- Gravity, integrated over 2018–2026: slowing 0,087 km/s, distance 0,08 AU under the model; the text's "noin 0,1 km/s" and "vajaat 0,1 AU" hold.
- JPL's 143,05 AU as a distance from the Earth: in mid-February the Earth is on the far side, about +0,6 AU, so it agrees with the model. The page itself was not opened.
- Siirto 390 m (mistakes 1092, 270); tarkistus-2 3,0 m/s and 4,0 m; Etsi virhe 23 m; exit 30 km and 10 m.
- Experiments: s : t = 2,0 m/s with s0 = 0; 5,0 and 3,5 with s0 = 6,0 m; Δs : t constant; s0 and v locked.
- Sim code is s = s0 + vt; track, graph, slope triangle and arrow are to scale; the positive-direction limit is stated.
- Graph figure (3 m/s, s0 = 5 m, triangle 2 s / 6 m), directions figure, equal intervals of the motion picture and hero, four option figures.
- Every choice has exactly one correct option; distractors and feedback are right.
