VERDICT: FAIL
CONTENT-HASH: dc87c18276f02dd9

## Blocking
- glossary.json `fluoresenssi` (packet line 53) — A (definition; guardrail "Energy into heat, never lämmöksi", FY3–FY9): "Osa absorboidun fotonin energiasta muuttuu lämmöksi" treats heat as a store of energy and contradicts the lesson's own summary ("muuttuu sisäenergiaksi") and the siirto task ("jää väriaineeseen sisäenergiaksi") — write "Osa absorboidun fotonin energiasta muuttuu aineen sisäenergiaksi, joka siirtyy lämpönä ympäristöön, joten …".

## Polish
- lesson.md:210 — "luovuttaa osan energiasta lämpönä pienin askelin molekyylin värähtelyihin" uses heat for energy going into the molecule's own vibrations. Better: "osa energiasta siirtyy pienin askelin molekyylin värähtelyihin eli sisäenergiaksi, joka siirtyy lämpönä ympäristöön".
- inquiry.json siirto solution — "lähetetyn fotonin energian ja lämmön summa" and "lämmittää väriainetta": use "sisäenergian" so the solution matches the prompt's wording.
- sim.js `seen[S.mode]` — in absorption mode the strip keeps lines from n_a = 1 (cold gas) together with lines from n_a > 1 (hot gas), so a student who changes n_a sees one "absorptiospektri" that no single gas gives. Clear the strip when n_a changes in absorption mode, or say in howto that the strip mixes the two.
- lesson.md:185 — the zero of energy is "elektroni on irronnut atomista"; adding "ja on levossa" would make it exact (C, optional).
- lesson.md:351 (Tiivistelmä) — "Kaasun läpi kulkenut valkoinen valo" leaves out the condition "lähdettä viileämmän" that the theory at :116 states.

## Checked
- Recomputed in one script with hc = 1239,997 eV nm: the Balmer lines 656,5/486,3/434,2/410,3 nm with gaps 170/52/24 nm, 7→2 at 397 nm; the Lyman lines 122–94 nm (10,2–13,22 eV); Paschen 6→3 at 1094 nm, so no IR line falls inside 750–900 nm, as the calc box says.
- Worked example: 3,1039·10⁻¹⁹ J and 1,9375 eV, giving 1,94 eV with 3 sig. figs; the järkevyys check against Hα 1,89 eV is valid.
- pysähdy items: 653/500/365 nm give 1,90/2,48/3,40 eV, so 653 and 365 nm go missing; the 2,4 eV photon is not absorbed. The factor-of-two item is right.
- kertaus 1,91/3,02 eV; virhe 1,05·10⁻²⁵ m, 3,028·10⁻¹⁹ J, 656 nm; siirto 0,7221 eV with the mistakes 9,92/3,06/2,34/−0,722; tarkistus-2 2,271 eV with the mistakes 3,64 and 0,440: all agree with my values.
- Exactly one correct option in each of kertaus, ennuste-1/2, tunnista, virhe and tarkistus-1. Every distractor's feedback is physically right, and the option figures match their texts.
- tunnista: the Hg/He/H/Na lines match NIST, and the figure's lines sit at 405/436/546/≈578 nm on its scale.
- Figures: in the spectra figure 1 px = 1 nm, with the lines at the right x; the levels figure and the fluorescence figure (3,40 : 2,38 eV, ratio 0,70) are to scale as their captions say; 365 nm = 3,40 eV and 520 nm = 2,38 eV.
- sim.js implements E_n = −13,6/n² and λ = hc/ΔE with the lesson's constants, has ny ≤ na disabled, and its simState gives dE and lam. The koe-1 and koe-2 setups lock tila and n_a and vary n_y; the screenshot confirms 10,20 eV and 122 nm.
- Greenhouse box: 15 µm = 0,083 eV, and the band range 0,08–0,5 eV is right; the mechanism (absorption, collisions, emission in all directions) is right.
- Exit ticket (three lines: 1,0/2,0/3,0 eV; anti-Stokes needs extra energy) and the explain model answers agree with the theory. The content stays within FY8 scope.
