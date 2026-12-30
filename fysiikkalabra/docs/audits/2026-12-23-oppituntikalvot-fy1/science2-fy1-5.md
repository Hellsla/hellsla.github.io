VERDICT: FAIL

# Science review 2: slide deck fy1-5 (all 16 slides read as images)

## Must fix
1. **Slide 15 `vertailu`, figure `kalvo/compare`: the picture contradicts the slide's numbers.** The solid Earth, from which the line "Maasta" starts, is between the Sun and the probe, so the distance from the Earth looks shorter than the distance from the Sun. The text says the opposite: 143,05 AU from the Earth, 142,6 AU from the Sun. The left edge of the Earth's orbit is also cut off (centre x = 90, radius 90), the two dashed lines nearly coincide, and "ei mittakaavassa" is missing although the other two Voyager figures have it. Proposed geometry:
   - Sun at (110, 210); orbit radius 80.
   - Solid Earth on the far side at (53, 153); its blue line runs to the probe at about (505, 200), above the Sun. Pale Earth (another time of year) at (110, 290).
   - Label "Maasta" (blue) above its line at about (330, 146); "Auringosta" below the black line at about (330, 246).
   - Add "ei mittakaavassa" (MUTED, size 30) at about (330, 395).
   - Aria-label: "Aurinko, Maan rata ja Voyager 2 -luotain. Maa on radallaan kauempana luotaimesta kuin Aurinko, joten etäisyys Maasta on suurempi kuin etäisyys Auringosta. Ei mittakaavassa."
2. **Slide 4 `pysahdy-verr`: the condition is missing (type B).** The answer 18 m holds only at constant velocity; the chapter's question says so, the slide dropped it. Replace the last sentence of the question with: "Kuinka pitkän matkan se kulkee $9\,\text{s}$:ssa samalla nopeudella?"

## Polish
3. Slide 5 `malli`, figure `kalvo/up-down`: the axes have the numbers 2 and 4 but no units. Remove the numbers (the figure is qualitative), or label the axes "s (m)" and "t (s)". The letter v of both "v > 0" and "v < 0" lies on the vertical grid line t = 4; removing the grid or moving the labels to the right (about t = 5) fixes it.
4. Slide 6 `pysahdy-suunta`: the chapter's "Paikka pienenee tasaisesti" is missing; only the straight line in the figure shows it. Proposed: "Paikka pienenee tasaisesti: se on $12\,\text{m}$ hetkellä $0\,\text{s}$ ja $4{,}0\,\text{m}$ hetkellä $4{,}0\,\text{s}$. Mikä on suoran kulmakerroin ja mikä vauhti?"
5. Slide 14 `ratk1`: the middle of the time row has no unit. Proposed: "$t = 8\cdot365\,\text{vrk} + 2\,\text{vrk} = 2922\,\text{vrk}$". Time and speed cannot have the same unit, so the heading should be "Aika ja nopeus yhteensopiviin yksiköihin".

## Checked
- Recomputed: 18 m; −8,0 m, −2,0 m/s, 2,0 m/s; 14 m; 20 m/s; 25 m/s; 10 m and 14 m, distances 4,0 m and 8,0 m.
- Voyager 2: 2922 vrk; 0,0088602 AU/vrk; 144,889 → 144,9 AU = 2,168·10¹⁰ km; 142,56 AU on 15.2.2026; difference about 0,5 AU; 3,2 AU per year (notes). Source values were compared with the chapter only.
- Figures without error: `title`, `motion` (equal intervals), `three-six` (0, 6 and 18 m to scale), `walker`, `s0`, `graph` (3 m/s, parallel, triangle 2 s and 6 m), `speed` (: 3,6 and · 3,6 the right way), `car90`, `voyager-q`, `voyager` (dish towards the Sun, not to scale stated).
- Slide 9: opening view of the simulation only; it was not run. Text, signs, |v|, slope and proportionality only when s₀ = 0 agree with the chapter.
- No other overlapping or cut-off labels.

## Delta re-check

**PASS** (the verdict above was for the version before the fixes). New renders of slides 4, 5, 6, 14 and 15 read as images, with the deck and figure source.

1. Slide 15 `compare`: fixed. The Earth is on the far side of the Sun, so the distance from the Earth is the longer one, as in the text (143,05 AU > 142,6 AU). The orbit is whole, the lines are apart, "ei mittakaavassa" is shown and the aria-label agrees.
2. Slide 4: fixed ("samalla nopeudella").
3. Slide 5 `up-down`: fixed; units on both axes, labels clear of the grid line.
4. Slide 6: fixed ("Paikka pienenee tasaisesti").
5. Slide 14: **not applied** (polish, does not block). The time row still lacks the unit in the middle and the heading still says "samoihin yksiköihin"; the wording proposed in finding 5 stands.

The changes broke nothing: no new errors, overlaps or cut-off labels on these slides.
