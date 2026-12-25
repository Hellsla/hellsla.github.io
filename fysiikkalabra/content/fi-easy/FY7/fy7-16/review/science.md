VERDICT: FAIL
CONTENT-HASH: 13c5e2651b725bc0

## Blocking
- **A** inquiry.json:285, `johtopaatos-koko`, criterion 3 — "Totesin, että käämien välin on oltava pieni verrattuna käämien kokoon" asks for something the prompt does not ask: it asks only how the transmitter's size affects the voltage at 20 mm and why. A complete answer loses the criterion (guardrails: a criterion asks only what the task asks; the same fault was fixed in fy7-2 and fy7-3, B 1069) — add to the prompt, for example: "Päättele lopuksi: kuinka suuri käämien väli saa olla käämien kokoon verrattuna, jotta lataus toimii hyvin?" The Finnish and English versions have the same mismatch.

## Polish

## Checked
- Flux recomputed with a Neumann integral of my own: e₀ = 4,404 / 1,957 / 0,869 / 0,445 V at 3 / 10 / 20 / 30 mm; 19,7 % left at 20 mm, half at about 9 mm.
- Transmitter radius at 20 mm: 0,285 / 0,869 / 1,21 / 1,25 / 1,23 V (10/20/30/35/40 mm); at 3 mm the 20 mm coil is best, as the feedback says.
- Transfer task 0,775 mT and its mistake values; charging data 47,3 % and 80 % more, source given.
- Fibre: 16 dB → 50 µW; 9,0 dB → 13 %; 6,0 dB → 25 %; 100 km → 1,6 %; half at 16,7 km; 4,9 µs/km.
- Induction hob: steel against aluminium explained by ferromagnetism, thin layer and resistance, at the same coil current; limited to ordinary hobs.
- Simulation code: elliptic-integral flux, equal flux steps, field direction agrees with × and •; limits (open receiver, no ferrite, constant current) stated; experiments isolate one parameter.
- Figures viewed: charger, hob (eddy current opposite to the coil's), attenuation graph (35 % and 16 % at 25 km).
- Choices: one correct option each; the other criteria match their prompts.
