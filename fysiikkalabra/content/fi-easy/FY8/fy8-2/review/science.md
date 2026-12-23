VERDICT: PASS
CONTENT-HASH: 9f33648b04a57cd6

## Blocking

## Polish
- lesson.md, figure fluorescence — the label "lämpöä" for energy that the text says goes to the molecule's vibrations — "sisäenergiaa".
- sim.js `seen[S.mode]` — the absorption strip mixes lines from n_a = 1 and n_a > 1, a spectrum no single gas gives — clear it when n_a changes, or say so in howto.
- lesson.md Tiivistelmä — "Kaasun läpi kulkenut valkoinen valo" leaves out the condition stated in the theory — add "lähdettä viileämmän".

## Checked
- One script with my own formulas: Balmer 656,5/486,3/434,2/410,3 nm, 7→2 at 397 nm, 2→1 at 121,6 nm; neon 1,9375 eV; siirto 0,7221 eV; tarkistus-2 2,271 eV; CO₂ 0,083 eV. All agree.
- The changes since the last PASS are right: ennuste-2's feedback now limits "kulkevat läpi" to wavelengths above the ionisation limit 91 nm; vibrations and internal energy are no longer called heat in the text.
- pysähdy boxes: 1,90/2,48/3,40 eV; the 2,4 eV photon neither excites nor ionises.
- Each choice item has exactly one correct option and correct feedback; the mercury identification fits the table.
- Spectra figure is to scale (1 unit = 1 nm).
- sim.js: E_n = −13,6/n², λ = hc/ΔE; koe-1 and koe-2 lock tila and n_a; the model's limits are stated.
- Worked example is symbolic first; conversions, rounding and the check are sound.
- Scope within FY8.
