VERDICT: PASS
CONTENT-HASH: 0c8c913c783c4600

## Blocking

## Polish
- lesson.md (Annihilaatiofotonin energia) — "noin 150 000-kertainen näkyvän valon fotoniin" fits only violet light (3,3 eV); tarkistus-2's check uses 2 eV (2,6·10⁵) — say "violetin valon" or use one value.
- inquiry.json (tarkistus-3 model and criteria) — "annosnopeus pienenee etäisyyden neliön mukaan" holds for a point source far from the body — add "pistemäisestä lähteestä" or "likimain".
- lesson.md:19 — rontgen aria-label "Luihin osuvat fotonit pysähtyvät" contradicts HVL 1,1 cm in the text — "vaimenevat luussa enemmän".
- lesson.md (Sädehoito) — "jarruttaa ne röntgensäteilyksi" reads as electrons turning into X-rays — "jarruttaa ne kohtiossa, jolloin syntyy röntgensäteilyä".

## Checked
- Round-1 fixes: lesson.md:17 now names annihilation as a source of gamma photons, which matches the PET figure ($\gamma + \gamma$), the sim and kertaus. siirto answer 772 MBq: I get 772,0. The reason given for three significant figures (300 MBq and 110 min have three, the clock times are exact) follows house rule P7, and lesson-answers.py agrees.
- siirto tolerance band 757–787 MBq: hint 3's $2^{1{,}36}$ (770) is inside it. The mistakes 116,6, 304,8 and 600 fall outside it and each one's feedback is right.
- One script recomputed the other numbers: worked example $n_\text{A} = 2{,}353$, $n_\text{B} = 4{,}198$, ratio 3,59 → 3,6. 511 keV ($8{,}187 \cdot 10^{-14}$ J). $1{,}24 \cdot 10^{20}$ Hz and its mistakes ($10^{17}$, $7{,}71 \cdot 10^{38}$). 0,054, 1/8 and 1/4.
- Tc-99m 6,3 % after a day. Am-241 1,6 % in ten years. 25 kGy heats water 6,0 K. TOF 6,0 cm and 4,5 cm. CT ×80. Lead HVL ratio 15. Tumour dose 5 · 0,40 Gy.
- Interpret table: HVLs from XCOM, 20 cm transmissions 0,05, 1,6 and 3,3 % (from the unrounded HVLs), HVL ratios about 7 and 2.
- Kontrasti graph is to scale (½ at 3,4 cm and 1,1 cm, ¼ at 2,2 cm).
- Sim: no change since round 1 (git log), when I checked it in the browser. simState at N = 10, 20, 50 and 200 gives 18, 4,0, 1,4 and 0 cm, which match lesson-answers.py, ennuste-2, the johtopäätös and sim-spec. koe-1 locks kohde and ilmaisu and varies only N.
- Every choice item has exactly one correct option, and the distractors' feedback is right. Exit ticket and tarkistus-3 agree with the theory.
- Doses (STUK, ICRP 128), the 20 mSv limit, oikeutus, optimointi and fractionation are right. The content stays within FY8's central contents.
