VERDICT: FAIL
CONTENT-HASH: 5c257695a35ae951

## Blocking
- glossary.json:4797 (fluoresenssi, shown with this lesson) — A, definitions and consistency: "Osa absorboidun fotonin energiasta muuttuu lämmöksi" breaks the guardrail heat-into (FY3–FY9: never "muuttuu lämmöksi"). It also disagrees with the lesson's own summary ("osa energiasta muuttuu sisäenergiaksi") and with the transfer task ("jää väriaineeseen sisäenergiaksi") — fix: "Osa absorboidun fotonin energiasta muuttuu aineen sisäenergiaksi, joka siirtyy lämpönä ympäristöön, joten …".

## Polish
- lesson.md:222 — "luovuttaa osan energiasta pienin askelin lämpönä molekyylin värähtelyihin" mixes up heat and internal energy (the energy goes into the vibrations as internal energy and leaves to the surroundings as heat) — "osa energiasta muuttuu pienin askelin molekyylin värähtelyjen energiaksi eli sisäenergiaksi, joka siirtyy lämpönä ympäristöön". The siirto solution's "lähetetyn fotonin energian ja lämmön summa" could use the same words.
- inquiry.json ennuste-2, third distractor's feedback — "Muut aallonpituudet kulkevat kaasun läpi heikkenemättä" is not true for photons below 91 nm, which ionise the atom, and the prompt's light does contain ultraviolet — add "(paitsi alle $91\,\text{nm}$:n fotonit, jotka ionisoivat atomin)" or drop "heikkenemättä".
- inquiry.json simulaatio.howto — "Ultravioletti- ja infrapunaviivat on piirretty harmaina" holds only in emission: in absorption, sim.js draws every line dark (INKC) — say "emissiossa".
- lesson.md:194 caption — many flame colours (Sr, Ca, B) come mostly from molecules in the flame, not from free atoms. A C-level simplification; "atomit tai molekyylit" would make it exact. The alt text says "Yhdeksän liekkiä" but lists eight colours.

## Checked
- One script recomputed every number: Balmer 656,5/486,3/434,2/410,3 nm (gaps 170/52/24), 7→2 397 nm, Lyman 122–94 nm, ionisation 91 nm, kertaus 1,91/3,02 eV, pysähdys 1 (653/500/365 nm ↔ 1,9/2,5/3,4 eV), worked example 1,9375 eV → 1,94, virhe 1,05·10⁻²⁵ "m" / 656 nm, siirto 0,7221 eV and mistakes 9,92/3,06/2,34/−0,722, check 2 2,271 eV, 3,638·10⁻¹⁹ J, 0,440. All agree.
- Worked example and the numeric solutions are symbolic first, with conversions and sig-fig reasons right.
- Spectra figure to scale (x = λ − 148). Levels figure to scale (22,0 px/eV). Fluorescence figure: 3,40/2,38 eV within a few px. The option graph opt-loivenee has spacing ratios 1 : 0,30 : 0,14, as the physics gives.
- Lamp spectrum lines 405/436/546/≈578 nm agree with the NIST table and the mercury answer. Each distractor is really wrong.
- sim.js: E_n, hc = 1240,0 eV nm, region bounds 380/750, IR arrow beyond 900 nm (all na ≥ 3 lines are 1094–4052 nm). syncNy forbids ny ≤ na. simState has dE and lam.
- Koe 1 and koe 2 lock tila and na and vary ny only. The initial values are valid.
- Exactly one correct option in kertaus, ennuste-1, ennuste-2, tunnista, virhe and tarkistus-1. The feedback physics is right.
- Absorption mechanism (re-emission in random directions, population of n = 2 in the solar atmosphere) and the ionisation exception in the misconception are right.
- Greenhouse box: 15 µm ↔ 0,083 eV, range 0,08–0,5 eV.
- Exit ticket: three lines of 1,0/2,0/3,0 eV. Anti-Stokes is stated as an exception.
- Scope: within FY8, E_n given as data, no Schrödinger equation.
