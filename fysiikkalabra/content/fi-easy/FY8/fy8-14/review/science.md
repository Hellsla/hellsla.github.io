VERDICT: FAIL
CONTENT-HASH: 6f06cd478fb28f45

## Blocking
- lesson.md:17 — (B, definition/consistency) "Nimi kertoo vain, mistä fotoni syntyi … Gammafotoni syntyy ytimen siirtymässä", yet the PET figure ($\gamma + \gamma$), the sim label and kertaus call the annihilation photons gamma; annihilation is no nuclear transition — add "tai hiukkasen ja antihiukkasen annihilaatiossa".

## Polish
- lesson.md:256 — "150 000-kertainen näkyvän valon fotoniin" fits only violet light (3,3 eV); tarkistus-2 uses 2 eV (2,6·10⁵) — say "violetin valon" or use one value.
- inquiry.json:308 — siirto: "kahden tai kolmen merkitsevän numeron" for 300 MBq; by the house rule three (772 MBq) — choose and justify one.
- inquiry.json:370, 373 — "annosnopeus pienenee etäisyyden neliön mukaan" holds for a point source — add the condition.
- lesson.md:19 — rontgen aria "Luihin osuvat fotonit pysähtyvät" contradicts HVL 1,1 cm — "vaimentavat enemmän".
- lesson.md (Sädehoito) — "jarruttaa ne röntgensäteilyksi" reads as electrons turning into X-rays — "jarruttaa ne kohtiossa, jolloin syntyy röntgensäteilyä".

## Checked
- One script recomputed every number: example 3,59→3,6; 511 keV; 1,24·10²⁰ Hz and mistakes; siirto 772 MBq and mistakes; Tc-99m 6,3 %; Am-241 1,6 %; 6,0 K; TOF 6,0 and 4,5 cm; CT ×80; 1/8; 0,054.
- Interpret table: XCOM HVLs (water, cortical bone), 20 cm transmissions 0,05/1,6/3,3 %, ratios ≈7 and ≈2; lead 3,9 and 0,26 mm.
- Kontrasti graph to scale (½ at 3,4 and 1,1 cm, ¼ at 2,2 cm).
- Sim in browser: simState at N = 10/20/50/200 equals lesson-answers.py and the ennuste-2/johtopäätös texts; koe-1 locks kohde and ilmaisu; slider reaches every asked N.
- "Kymmeniä" robust: over 60 other seeds median 1,2 cm at N = 50, 97 % within 1,5 cm at N = 150.
- Tumour concentration ≈44× body ("monikymmenkertainen"); model box states its limits.
- Every choice item: exactly one correct, distractor feedback right.
- Doses (STUK/ICRP 128), 20 mSv limit, oikeutus/optimointi, fractionation; scope within FY8.
