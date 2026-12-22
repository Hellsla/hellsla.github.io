VERDICT: PASS
CONTENT-HASH: 5c257695a35ae951

## Blocking

## Polish
- lesson.md:222 — "luovuttaa osan energiasta … lämpönä molekyylin värähtelyihin" treats heat as what goes into the vibrations. — "muuttuu värähtelyjen energiaksi eli sisäenergiaksi, joka siirtyy lämpönä ympäristöön". The same applies to the siirto solution's "Periaate" ("lämmön summa").
- inquiry.json ennuste-2, third distractor's feedback — "kulkevat kaasun läpi heikkenemättä" fails below 91 nm, where photons ionise the atom, and the prompt's light contains UV. — drop "heikkenemättä".
- inquiry.json simulaatio.howto — "UV- ja IR-viivat harmaina" holds only in emission. In absorption, every line is dark. — say "emissiossa".
- lesson.md:194 — some flame colours (Sr, Ca) come from molecules (a C-level simplification). The alt text says nine flames but lists eight colours.

## Checked
- Round 1 blocker fixed: the glossary entry fluoresenssi now says "aineen sisäenergiaksi, joka siirtyy lämpönä ympäristöön". It agrees with the summary, siirto and the exit ticket.
- One script recomputed every number. Balmer 656,5/486,3/434,2/410,3 nm (gaps 170/52/24), 7→2 at 397 nm. Lyman 122–94 nm, ionisation at 91 nm, 10,2 eV. kertaus 1,91/3,02 eV. The pysähdys boxes give 1,9/2,48/3,4 eV and −2,6 eV.
- Worked example 1,9375 → 1,94 eV. virhe 1,05·10⁻²⁵ and 656 nm. siirto 0,722 eV, mistakes 9,92/3,06/2,34/−0,722. Check 2: 2,271 eV, 3,638·10⁻¹⁹ J, 0,440. All agree with the lesson.
- Solutions are symbolic first, with eV conversions by substitution and correct sig-fig reasons.
- The spectra and levels figures are to scale. The fluorescence figure's 3,40/2,38 eV match 365/520 nm. The mercury lines fit the identification task.
- sim.js: E_n, hc = 1240,0 eV·nm, visible 380/750 nm, n_y ≤ n_a blocked. simState carries dE and lam. Screenshots show 1,89 eV/656 nm and 10,20 eV/122 nm.
- koe-1 and koe-2 lock tila and n_a and vary only n_y. The initial values are valid.
- Exactly one correct option in each choice item. Each distractor is wrong and its feedback is right.
- Absorption mechanism, the population of n = 2 in the solar atmosphere, the ionisation exception, the greenhouse box (15 µm ↔ 0,083 eV) and the exit ticket (1,0/2,0/3,0 eV, anti-Stokes as an exception) are right.
- Scope: within FY8, E_n given as data.
