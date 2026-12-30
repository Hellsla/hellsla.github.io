VERDICT: PASS

# Science review: slide deck fy1-5

## Blocking
None.

## Polish
- Slide 15 (`vertailu`): "etäisyys Maasta vaihtelee vuoden aikana jopa noin 1 AU" can be read as the whole yearly range, which is larger (up to about 1 AU on each side of the distance from the Sun). Use the chapter's exact sentence: "etäisyys Maasta poikkeaa etäisyydestä Auringosta vuoden mittaan jopa noin 1 AU".
- Slide 14 (`voyager`): the dish is on the side away from the Sun and the Earth. Voyager's antenna points to the Earth, and the title picture shows it so. Mirror the probe.
- Slide 8 (`graph`): the label s₀ touches the orange line. Move it, for example to the left of the axis or further up. The triangle has only 2 s and 6 m; label them Δt = 2 s and Δs = 6 m as in the chapter, so that v = Δs/Δt = 3 m/s can be read from it.
- Slide 14: the solution is split into a) and b), but the example has no such parts. The reason for rounding to tenths (s₀ is given to tenths) is missing; add it to the notes.
- Slide 9: the slide says "kärryä", but the simulation shows a toy car. Changing s₀ or v also clears the graph, so two lines are never visible together; the notes could tell the teacher to have the first line sketched before the change.

## Checked
- Recomputed: 18 m; −8,0 m, −2,0 m/s and 2,0 m/s; 14 m; 72 km/h = 20 m/s; 90 km/h = 25 m/s; 10 m and 14 m, distances 4,0 m and 8,0 m.
- Voyager 2: 2922 days; v = 0,00886017 AU/vrk; s = 144,889 AU → 144,9 AU = 2,168·10¹⁰ km; 142,56 AU on 15.2.2026, difference 0,49 AU from the unrounded value (0,45 AU from the slide's 142,6 AU), both "noin 0,5 AU". Notes: 3,24 AU per year, 26 AU in eight years; the Sun's gravity shortens the distance by about 0,07 AU, so "vajaat 0,1 AU" holds.
- The source values (119,0 AU; 15,341 km/s; 143,05 AU) were compared with the chapter only, not with the original sources.
- Figures, from the code and the screenshots: `motion` has equal intervals; `graph` has two parallel lines of 3 m/s from 0 and 5 m, with the triangle (2 s; 6 m)–(4 s; 12 m); `walker` and `s0` have the right points; axes, units and scales are right. `voyager` says it is not to scale.
- Slide 9 against sim.js and its interface texts: the model is s = s₀ + vt, and both controls named in the notes exist (s₀ 0–10 m, v 0,5–5,0 m/s). Code and opening view only; the simulation was not run.
- Definitions, the model's condition, signs, speed as |v|, slope, proportionality only when s₀ = 0 and the MAFY name note agree with the chapter.
- The examples are the chapter's worked example, its Pysähdy questions and its misconception. None is a chapter exercise (the closest, the cart with s₀ = 8,0 m and the probe at 40,0 AU, have other data and questions).
