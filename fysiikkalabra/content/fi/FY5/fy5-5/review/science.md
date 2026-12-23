VERDICT: FAIL
CONTENT-HASH: e4eb7d06118007be

## Blocking
- content/fi/FY5/fy5-5/inquiry.json:247 — A (4, false rounding reason): the Kuu-koe solution says "$2{,}72$, kolme merkitsevää numeroa kuten etäisyydessä ja kiertoajassa", but neither datum has three: r = 384 400 km has at least four and T = 27,32 vrk has four. The limiting data would allow 2,724 mm/s². The answer 2,72 itself is right. — Write as the siirto solution already does: "$2{,}72\,\text{mm/s}^2$ kolmen merkitsevän numeron tarkkuudella, mikä riittää vertailuun; lähtöarvojen neljällä numerolla tulos olisi $2{,}724\,\text{mm/s}^2$." The English inquiry.json has the same sentence ("three significant figures as in the distance and the period"); correct every language version.

## Polish
- content/fi/FY5/fy5-5/inquiry.json, koe-2 solution, "Vastaus" — "Kaksi merkitsevää numeroa riittää, koska lukemat on pyöristetty kolmeen numeroon" does not explain two figures. — E.g. "4,01 poikkeaa neljästä vain lukemien pyöristyksen vuoksi".
- assets/sims/fy5/fy5-5/sim.js `picture()` — at r = 2,0 m the centres are 80 px apart, but a force arrow can be 107 px (m₁ = m₂ = 8 t), so its head lies past the other boulder's centre. — Limit the arrow by the distance too, same scale for both.
- assets/sims/fy5/fy5-5/sim.js `record()` — after Koe 2's "Aseta alkutila" the graph already holds a point at r = 4 m that the student did not choose (visible in the 390 px capture; its value is right). — Clear the points once the initial state is set.

## Checked
- Previous blocking item fixed: the howto now says each red arrow starts at the centre of the boulder it acts on, as drawn.
- Lesson text, table, worked example, inquiry.json and exit ticket recomputed with my own formulas: every numerical answer agrees.
- Table: Mars and Earth differ in the last digit from the rounded masses; the text says why.
- Sim code: F₁ = F₂, a₁ = γm₂/r², a₂ = γm₁/r²; captured readouts at r = 4 m and 3 m match mine.
- Koe 1 isolates m₂, Koe 2 isolates r; "enintään 0,3 mm minuutissa" is 0,300 mm.
- Predictions, checks, Etsi virhe: one correct option each, feedback physics right.
- Mistake values, hints and the siirto result (2642 km) right.
- Figures: forces act on the right bodies, towards each other, equal; graph points on the curve.
- Conditions stated: point or spherically symmetric bodies, centre distance, no air resistance, rotation neglected.
