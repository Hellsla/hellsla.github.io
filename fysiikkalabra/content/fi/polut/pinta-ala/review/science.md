VERDICT: PASS
CONTENT-HASH: aed13b1f449e045e

## Blocking
None (no A or B findings).

## Polish
Optional; both concern only `content/fi-easy/polut/pinta-ala/page.json`.

1. `model`, last paragraph: "kertyy" drops the "muuttuu" that fi and en have. Position changes, it does not accumulate, and the parts below the axis lower the total.
   Now: "Silloin pinta-ala kertoo, paljonko tätä toista suuretta kertyy yhteensä."
   Replace: "Silloin pinta-ala kertoo, paljonko tämä toinen suure muuttuu tai kasvaa yhteensä."
2. `criteria`, item 5: fi and en state the condition, fi-easy only says that it was told, so the student cannot check it.
   Now: "d: kerroit, milloin pinta-alalla on merkitys. Käytit esimerkkinä ainakin yhtä neljästä tehtävästä."
   Replace: "d: pinta-alalla on merkitys, kun pystyakselin suure kertoo, paljonko toinen suure muuttuu, kun vaaka-akselilla mennään yksi yksikkö. Käytit esimerkkinä ainakin yhtä neljästä tehtävästä."

## Checked
- Recomputed from the figure: 12 l/min · 5.0 min = 60 l; -4.0 l/min · 10 min = -40 l; net +20 l; sum of absolute values 100 l = 1.0 · 10^2 l. All match, also in significant figures.
- Figure code, its text equivalent and its English label: 12 l/min for 0–5 min, -4 l/min for 5–15 min; axes, units and sign agree with the task.
- Physics of the model answer: area as net change, total versus net (distance and displacement), slope of a position graph as velocity, N = J/m for a force in the direction of motion. The area under x(t) is judged by how the quantities are related, not by the unit alone. This is right for the level.
- The rate rule fits all four cards: work, displacement, energy, charge. Values from the chapters' solutions, recomputed: 190 J, 22.5 m, 780 kJ, 4.0 Ah. Headings and framing fit; in card 2 the motion keeps one direction, so distance equals the area.
- Criteria ask only what the questions ask.
- Language parity fi / en / fi-easy: same numbers, units, signs and physics, apart from the two polish items.
- Captures viewed: sivu-fi-1280, sivu-en-390, malli-fi-1280. The other captures were not opened; those languages were judged from their texts.

## Delta (from 1f0bb40dc5ad9f69)
No A or B findings. Judged from the diff; captures viewed: sivu-fi-1280, sivu-en-390, sivu-fi-easy-1280.
- Question d (fi, en, fi-easy): "think of another graph" makes clear that x(t) is not the tank graph; task and answer unchanged.
- fi-easy intro: volume flow as the water that flows per minute is right and fits the unit l/min.
- fi-easy criterion d now states the condition (polish item 2 above is done); it agrees with the model answer and the fi and en criteria.
- fi model d: only semicolons changed; the four rates are the same.
- Figure: the "0" stands at the level of the t-axis, between -4 and 4, so the scale is right. Height 310 clips nothing; data unchanged: 12 * 5 = 60 l, -4 * 10 = -40 l, net +20 l.
