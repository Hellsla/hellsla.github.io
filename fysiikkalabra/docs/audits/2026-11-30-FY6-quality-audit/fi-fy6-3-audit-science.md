VERDICT: PASS
CONTENT-HASH: ae1f462eff7c92a8

## Blocking

## Polish
- inquiry.json:hook — Minor (B). "sama sähkövirta kulkee jatkojohdon kuparijohtimissa ja paahtimen lämmityslangassa" holds only if the toaster's filaments are in series; the hero and text say "lämmityslangat" (plural), and parallel elements each carry part of the cord's current. — Fix: "jatkojohdon kuparijohtimien läpi kulkee koko paahtimen virta" or "sama virta kulkee jatkojohdossa ja paahtimen lämmityslangoissa yhteensä".
- inquiry.json:tarkistus-2 solution — Minor. "$0{,}86\,\text{V} : 0{,}040\,\text{A} \approx 22\,\Omega$" is 21,5 Ω (recomputed); the check reads as if the point lay on the line. — Fix: write $\approx 21{,}5\,\Omega$ ("lähes saman arvon" already covers it).
- lesson.md:Resistiivisyys, last paragraph — Minor (C bordering B). "resistanssi on suuri, ja juuri lanka lämpenee" leaves the step "same current, so more energy turns into internal energy where R is larger" implicit (Joulen laki is fy6-6). — Fix (optional): add "koska sama virta kulkee molempien läpi" before the conclusion.

## Checked
- Recomputed in one script: lamp model R(1,5 V) = 8,26 Ω, I = 0,182 A; R(3,0 V) = 12,0 Ω, I = 0,250 A; ratio 1,38 — prediction 1 options and feedback right, exactly one correct.
- Tangent slope at 3,0 V: dU/dI = 26,7 Ω → the error item's "27 Ω" is what the model gives; correct option 12 Ω.
- Worked example l = RA/ρ = 4,8 m, 2,5 Ω per metre; siirto 0,408 Ω (0,204 Ω, 4,08·10⁻⁴ Ω mistakes), 4,1 V at 10 A; exit ticket 150 Ω and quarter.
- Koe 3/4: 2,50/5,00 Ω, 0,600/0,300 A; 5,00/2,50/1,25 Ω; sim sliders reach these values; locks isolate L and A; simState gives I.
- tarkistus-2 figure points (figures.py): least-squares line through origin 22,0 Ω; answer 22 ± 5 % right; origin justified physically.
- Figure "curves" to scale: resistor line slope 9,98 Ω, lamp curve passes (0,105 A; 0,5 V) and ends (0,250 A; 3,0 V); grid 0,05 A / 0,5 V as captioned.
- Figure "wire": lengths 1:2, diameters 24:34 ≈ 1:√2, so area 1:2 — to scale.
- Measuring circuit: ammeter in series, voltmeter across R only; conventional current + → −; sim dots run the same way.
- Resistivity table within rounding of standard values; NiCr/Cu = 65 ("yli 60-kertainen").
- Ohm's law stated with its condition (constant temperature) everywhere: theory, summary, glossary, misconception, sim model box; lamp's R = U : I defined at every point.

## Scores
- Dimension 1 (physics accuracy): 5 — every number recomputed agrees; laws carry their conditions; model and sim match.
- Dimension 6, physics consistency: 5 — theory, summary, inquiry feedback, sim boxes and exit ticket say the same.
- Findings: Critical 0, Major 0, Minor 3.
