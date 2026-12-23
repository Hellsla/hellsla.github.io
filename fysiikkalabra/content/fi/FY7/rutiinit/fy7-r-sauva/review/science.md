VERDICT: PASS
CONTENT-HASH: a7e10e1df4a1578c

## Blocking
None.

## Polish
1. content/fi/FY7/rutiinit/fy7-r-sauva.json (same in fi-easy), `jannite` tilanne: e = vBl also needs the rod perpendicular to the field and to its motion; the text gives only motion ⟂ field, the picture shows the rest. NYT: "…kohtisuorassa ${{B}}\\,\\text{T}$:n magneettikenttää vastaan." → UUSI: "…kohtisuorassa ${{B}}\\,\\text{T}$:n magneettikenttää vastaan. Sauva on kohtisuorassa kenttää ja liikesuuntaa vastaan." EN: add "The rod is perpendicular to the field and to its motion."
2. Same files, `jannite` Järkevyys: answers run from 0,0501 V to 9,52 V and 120 of 300 exceed 1 V, so "pieni" is not a check for every row. NYT: "Jännite on pieni, mutta se kasvaa suoraan verrannollisesti nopeuteen." → UUSI: "Jännite on alle kymmenen volttia, kuten näin lyhyellä sauvalla ja näillä nopeuksilla voi odottaa." EN: "The voltage is below ten volts, as expected for such a short rod at these speeds." fi-easy, NYT: "Jännite on pieni. Se kasvaa, kun nopeus kasvaa." → UUSI: "Jännite on alle kymmenen volttia. Se sopii lyhyelle sauvalle."
3. Picture: the rod extends slightly past the rails, while the bar marks the rail spacing. The l of the circuit is the spacing; the text calls l the rod's length. Small, no wrong answer follows.

## Checked
- Read in full: the template, the fi, en and fi-easy texts, the packet's summaries and the picture. All 600 packet rows were read by script, not by eye. Not judged: the rendered page. The old report was not read.
- Own code (exact fractions, half-up rounding) on every row, `jannite` #0000–#0299 and `nopeus` #0000–#0299: answer (e = vBl; v = e/(Bl), l in metres), error value (l left in cm, factor 100 or 1/100), three significant figures, ranges, limits, no duplicate ids or data. 0 deviations.
- The 8 template tests recomputed: 0.570, 0.0502, 8.87, 1.15 V; 2.66, 0.305, 29.9, 14.2 m/s. All agree.
- Physics: cause (magnetic force on the charges), formula, rearrangement, conversion, units and FY7 scope are right. The error feedback names the actual error. The three languages carry the same formulas and placeholders.
- Picture: field into the page, motion right, so the upper end is +; magnetic force on the electron down, electric force up, electric field down. All consistent.
