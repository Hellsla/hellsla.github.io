AUDIT (visual, full; also NOTES.md §12 S2) fy1-5 fi-easy. CONTENT-HASH: 1d7c1d40a93f5836 (captures current)

## Findings
No Critical, no Major.
- [Minor] lesson.md "Nopeus kuvaajasta": "Suoran kulmakerroin on nopeus" — the S2 rule asks for a difficult word explained where it first appears; "kulmakerroin" (and "origo" in "kulkee origon kautta", Suoraan verrannollisuus) have no plain explanation in the lesson text (only in the recap and Pysähdy ja mieti answer). Fix: "Suoran kulmakerroin eli jyrkkyys on nopeus" and "origon eli pisteen $(0, 0)$ kautta".
- [Minor] Esimerkki, vaihe 4 (example-390-1): "Saadaan $v = 15{,}341 \cdot \tfrac{1}{149\,597\,870{,}7}\,\text{AU} : \left(\tfrac{1}{86\,400}\,\text{vrk}\right)$" — colon division of two stacked fractions is hard to read for an S2 student and tiny at 390 px. Fix: $v = 15{,}341\,\tfrac{\text{km}}{\text{s}} \cdot \tfrac{1\,\text{AU}}{149\,597\,870{,}7\,\text{km}} \cdot \tfrac{86\,400\,\text{s}}{1\,\text{vrk}}$.
- [Minor] Esimerkki, vaihe 7 (example-390-2): "Ero $0{,}5\,\text{AU}$ on tätä pienempi. … Tarkemmin tämä vertailu ei mallia testaa." — stiff, and the step carries six blocks including the Earth-distance reasoning; heavy for S2. Fix: "Tämä vertailu ei voi testata mallia tätä tarkemmin." and put the comparison in its own closing paragraph.
- [Minor] Photo "city-highway-light-trails" (theory-390-1, theory-1280): follows the motion figure but is not explained by the paragraph next to it; at 1280 it stands beside "Suoraan verrannollisuus". Fix: place it right after the Ydinajatus paragraph or drop it.
- [Minor] sim-390: the Käynnistä/Alusta buttons touch the bottom edge of the canvas panel without a gap. Fix in the shared simulation component (small top margin).

## Checked
contact-1; sim-390; fig-3-390 and fig-4-390 (same graphs as en: units on axes, slope triangle, Δs = 6 m consistent); stage-selita-390-1 and -3 (theory, units, Pysähdy ja mieti boxes), example-390 via contact-1; Luvun tärkeät käsitteet read from the built page (4 concepts, plain sentences: good). Case endings after number+unit correct ("$3\,\text{s}$:ssa", "$1\,\text{AU}$:n"). Not opened individually: tutki/tarkista 390 stages and 1280 opened states (deterministic layout check).

## Scores
- illustrations 5: identical to en; clean, to scale, palette consistent.
- typography 4: decimal comma, upright units and `\cdot` consistent; colon-division chain awkward.
- Finnish 4: simple and fluent S2 register; a few unexplained terms and one stiff sentence.
- accessibility 4: Finnish alt texts and descriptions present; sim buttons cramped, no overflow.
