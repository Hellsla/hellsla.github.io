VERDICT: PASS
CONTENT-HASH: cf7b1ed5b2d296a8

## Blocking

## Polish
- lesson.md:329 — "lääketieteessä käytetty … elektronisäteily … energia ei riitä muuttamaan ytimiä" is true for Co-60 and for sterilisation (≤ 10 MeV electrons, ≤ 7,5 MeV X-rays). Radiotherapy accelerators above about 10 MV do activate a little of the head and the room (photoneutrons), but the patient's activation is negligible. Optionally narrow it to "tavallisessa steriloinnissa ja röntgenkuvauksessa".
- lesson.md:270 — "Yhtälö koskee vain fotonisäteilyä": the unscattered neutrons in a narrow beam also fall off exponentially, and the table gives neutrons "ei kantamaa". Suggest "koskee fotonisäteilyä; alfa- ja beetahiukkasilla on kantama".
- inquiry.json:64 (ennuste-1, correct option) — the alpha source's 9 counts behind aluminium, with a mean of 4, is about a 2 % Poisson tail. "Satunnaisvaihtelun rajoissa" is defensible, but "lähellä taustan tasoa" would be safer.

## Checked
- One script recomputed every number from the task data with my own formulas and set them beside lesson-answers.py. All of these agree: 60 keV/12,6 eV = 4762 → enintään 4,7·10³ (rounded down); Am-241 1,6·10⁵ ion pairs; 4,0 MeV gives 1,2·10⁵; (1/2)³ = 12,5 %; the example's d = 23,77 → 24 mm with the 6,25 % / 3,1 % bracket; siirto 5,57 % and its mistakes 84,7 / 94,4 / 12,0; visible light 1,72–3,26 eV; green light 2,48 eV; Pb half-value thickness at 60 keV is 0,122 mm.
- The half-value table (Pb 5,5, Fe 12, Al 34, concrete 39, water 81 mm) matches the NIST XCOM interpolation, and concrete/lead ≈ 7,1 matches "noin seitsemän kertaa".
- The figures' pixels match their numbers. The energy axis is 50 px per decade, with 12,6 eV, 60 keV and 662 keV in the right places. In the attenuation graph the points at 5,5/11/16,5 mm are at 1/2, 1/4, 1/8, and at 25 mm Al is 0,60 and Pb 0,043. In the tarkistus-2 graph, 800 → 400 at 12 mm and → 200 at 24 mm.
- The simulation's model matches the lesson: the beta range 1,1 g/cm² (Katz–Penfold for 2,28 MeV) is about 4 mm of Al; μ = 6,6 cm²/g; and the gamma half-value thicknesses match the table. Its limits are stated: no energy loss of alpha in air, every photon is counted, no dead time.
- The quoted model values (koe 1: 5/550/577; koe 2: 9/4/535; koe 3: 590/332/175/89/57) are equal to the seeded generator's output. Each experiment's setup locks the material and n (or the source and material) and varies only one parameter. `simState.pulssit` exists.
- The two predictions, Etsi virhe and tarkistus-1 each have exactly one correct option. Every distractor's feedback names the right mechanism.
- Photon interactions: the dominance ranges are right (water: photoelectric below 0,03 MeV, Compton 0,03–25 MeV; lead: photoelectric to 0,5 MeV, Compton 0,5–5 MeV), and so is the pair-production threshold of 1,022 MeV.
- GM tube: the pulse is the same size for every type and energy; gamma efficiency is low; the background is subtracted. This agrees with the model answer of tarkistus-3.
- Biology: direct and indirect (radical) action, the double-strand break, alpha inside and outside the body, and radon as the largest source in Finland. These are consistent with the summary and the exit ticket.
