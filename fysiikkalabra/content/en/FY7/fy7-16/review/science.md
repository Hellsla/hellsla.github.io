VERDICT: PASS
CONTENT-HASH: ec085371f7ca83fb

## Blocking
None.

## Polish
- inquiry.json:175 (howto) — at 30 mm (koe-1) and R₁ = 10 mm (koe-2) no line passes through the receiver although e₀ is 0.445 V and 0.285 V. NYT: "so the number of lines passing through the receiver tells the size of the flux." -> UUSI: "so the number of lines passing through the receiver tells roughly the size of the flux. If no line passes through, the flux is small but not zero."
- inquiry.json:63 — the same feedback says half is lost by 9 mm. NYT: "The field weakens steeply once the distance becomes as large as the radius of the coil." -> UUSI: "The flux through the receiver falls steeply even at distances smaller than the radius of the coil."
- lesson.md, Summary, third item — the theory says the glass warms from the pan. NYT: "and glass, which does not conduct electricity, not at all." -> UUSI: "and glass, which does not conduct electricity, does not heat up by itself at all."

## Checked
- Read in full: lesson.md, inquiry.json, exit-ticket.json; compared with the Finnish: same numbers, conditions and correct options. Exercises not judged.
- Own Neumann integral (not the lesson's elliptic formula): Φ₀ 0.5006 µWb at 3 mm; e₀ 4.404 / 1.957 / 0.869 / 0.445 V at 3 / 10 / 20 / 30 mm; share 19.74 %; about half at 9 mm; R₁ 10–40 mm at 20 mm, largest near 35 mm. All agree.
- Sim run in the built page at z = 20 mm, R₁ = 20 mm (all eight settings in fi): simState matches these values. Current ×/• and the field arrow agree by the right-hand rule.
- Recomputed: 47.3 % and 79.7 % (charging data); 16.7 km, 1.6 %, 13 %, 35 % and 16 % (fibre); 4.9 µs/km; example 0.0502 mW; siirto 0.775 mT; check 25.1 %; mistake values.
- Figure charger: six lines and one line through the receiver match the calculated flux (6.5 and 1.28 steps). Hob: eddy current opposite to the coil's, outer lines reach the base.
- Every choice item has exactly one correct option; koe-1 and koe-2 each vary one parameter.
- Models and limits stated: ferromagnetism not required in principle, A = aL for a uniform fibre, open receiver, no ferrite in the sim.
