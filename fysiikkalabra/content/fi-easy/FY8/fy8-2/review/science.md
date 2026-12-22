VERDICT: PASS
CONTENT-HASH: dc87c18276f02dd9

## Blocking

## Polish
- lesson.md:210 — "luovuttaa osan energiasta lämpönä … molekyylin värähtelyihin" calls energy going into the molecule's vibrations heat — "siirtyy pienin askelin molekyylin värähtelyihin eli sisäenergiaksi, joka siirtyy lämpönä ympäristöön".
- inquiry.json siirto solution — "lämmön summa", "lämmittää väriainetta" — write "sisäenergian" as in the prompt.
- sim.js `seen[S.mode]` — the absorption strip mixes lines from n_a = 1 (cold gas) and n_a > 1 (hot gas), giving a spectrum no single gas produces — clear it when n_a changes in absorption mode, or say so in howto.
- lesson.md:185 — the energy zero is "elektroni on irronnut atomista" — add "ja on levossa" (C, optional).
- lesson.md:351 — the Tiivistelmä leaves out "lähdettä viileämmän", the condition stated at :116.

## Checked
- The round-1 blocking item is fixed: the glossary entry `fluoresenssi` now says "muuttuu aineen sisäenergiaksi, joka siirtyy lämpönä ympäristöön".
- I recomputed all numbers in one script (hc = 1239,997 eV nm). Balmer lines 656,5/486,3/434,2/410,3 nm, gaps 170/52/24 nm, 7→2 at 397 nm. Lyman lines 121,6–93,8 nm. The sim's IR lines (1094–4052 nm) all lie above 900 nm, as the calc box says.
- Worked example: 3,1039·10⁻¹⁹ J, 1,9375 eV, rounded to 1,94 eV with 3 significant figures. The check against Hα (1,89 eV) is valid.
- pysähdy items: 1,90/2,48/3,40 eV, so 653 and 365 nm are absorbed. The 2,4 eV photon is neither absorbed nor ionising.
- These match my values: kertaus 1,91/3,02 eV; virhe 1,05·10⁻²⁵ m and 656 nm; siirto 0,7221 eV with mistakes 9,92/3,06/2,34/−0,722; tarkistus-2 2,271 eV with mistakes 3,64/0,440.
- Each choice item has exactly one correct option, and every distractor's feedback is physically right.
- Figures: in the spectra figure 1 px = 1 nm. Fluorescence 3,40/2,38 eV. Levels figure 122 nm. CO₂ at 15 µm is 0,083 eV.
- sim.js: E_n = −13,6/n² and λ = hc/ΔE with the lesson's constants; ny ≤ na is disabled; the UV/IR limits are 380/750 nm. simState gives dE and lam. koe-1 and koe-2 lock tila and n_a and vary n_y. The screenshots show 1,89 eV/656 nm and 10,20 eV/122 nm.
- The sim's limits are stated: one atom, brightness not modelled, and n_a > 1 means hot gas.
- The exit ticket and the model answers agree with the theory. The content is within FY8 scope.
