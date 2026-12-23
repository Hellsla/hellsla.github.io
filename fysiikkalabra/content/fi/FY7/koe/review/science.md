VERDICT: PASS
CONTENT-HASH: 3e087ddfac7f308a

## Blocking
None.

## Polish
1. solutions.md, fy7-k6 d: the same list names the transformers' own losses, and with them B loses 177 kW, about 1,5 % of 12 MW. NYT: "Nämä eivät kuitenkaan muuta suuruusluokkaa: vaihtoehdossa A häviö on $14\,\%$ ja B:ssä alle prosentin." -> UUSI: "Nämä eivät kuitenkaan muuta johtopäätöstä: vaihtoehdossa A häviö on $14\,\%$ ja B:ssä muuntajien häviötkin mukaan lukien vain noin $1{,}5\,\%$."
2. solutions.md, fy7-k2 d: the magnetic force is perpendicular to both vectors for every angle; the condition belongs to the circle. NYT: "on kohtisuorassa sekä nopeutta että kenttää vastaan, kun nopeus on kohtisuorassa kenttään." -> UUSI: "on aina kohtisuorassa sekä nopeutta että kenttää vastaan. Tässä myös nopeus on kohtisuorassa kenttää vastaan."

## Checked
Full read (earlier round, hash 2688139b580d7a43): tasks.json (k1–k7), solutions.md, answers.py, figures.py and the packet's scope and exam brief.

Computed with my own script, from the task data:
- k1: d 0,08 V, h 12 cm and 3 m, i 73,7°. Others by reasoning: one correct option each.
- k2: r² and error bars; slope 1,797·10⁻⁵ m²/V, 1,74·10¹¹ C/kg (1,72 from the two read points); extreme slopes by a scan, 1,690 and 1,859·10⁻⁵, so 1,68–1,85 and ±0,084·10¹¹.
- k3: 0,30 V, 0,50 A, 0,060 N, 0,15 W on both sides; current direction by Lenz and by force on charges.
- k4: 40 Hz, 12,4 V, 0,0516 T, 2788, 3,72 A.
- k5: 3,327, 3,347, 3,321 µm; ±27, 12, 6 nm; mean 3,33 µm; k_max 6; 73,4°.
- k6: 600 A, 1,728 MW, 14,4 %; 109 A, 57,1 kW, 0,48 %; 500 turns; 334 000 €, 8,98 a; with transformer losses 310 000 €, 9,7 a.
- k7: b 2,758·10⁻³ m·K (2,75 read), 4,8 %, 3,3–3,5 %, 9,47 µm, 5269 K, 0,78 µm, 1,32–0,97 µm.
All word parts judged against their rubrics.

Figures k1-flux, k2-graph, k4-sin and k7-graph viewed as rendered SVG: correct. Page layout and other languages not reviewed.

Delta f60eb315eb..HEAD, every changed line:
- k1 c (I₁, I₂ and r defined), k1 e (air drag, my earlier point: fixed), k2 b (6,6 cm), k5 d, k6 d (loss falls relatively more than power): correct.
- k3 text (rails in the plane of the paper, one above the other): field, direction and all answers still hold.
- k4-sin description (zeros and peaks at 6,25, 12,5, 18,75, 25 ms) and the moved k7-graph label: correct.
