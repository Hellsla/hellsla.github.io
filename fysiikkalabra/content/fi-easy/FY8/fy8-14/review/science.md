VERDICT: FAIL
CONTENT-HASH: fb7bad5fb1395bb6

## Blocking
- inquiry.json:88 (ennuste-2, the correct option's feedback): **A**. The sentence says "Suurillakin $N$:n arvoilla kasvaimen kautta kulki vain noin kolmasosa janoista" and then cites "(kun $N$ oli $10$ ja $20$, $30\,\%$ ja $20\,\%$)". Those are the smallest values of N, and $20\,\%$ is not a third, so the evidence contradicts the claim it is given for. The model values at large N are $32\,\%$ ($N = 200$) and $28\,\%$ ($N = 1000$), checked in the running sim and in lesson-answers.py. In the same feedback, "Kun niitä oli $50$, etäisyys oli enää $1{,}0\,\text{cm}$" implies a further decrease, but $N = 20$ already gave $1{,}0\,\text{cm}$. Both look left over from the numbers before the tie-break change. — Fix: change the parenthesis to "(kun $N$ oli $200$, $32\,\%$)". Write the 50 case as "Kun niitä oli $50$, etäisyys oli yhä $1{,}0\,\text{cm}$".

## Polish
- inquiry.json:191 (johtopäätös model answer): the same "etäisyys oli enää $1{,}0\,\text{cm}$" for $N = 50$. Use "yhä" or "edelleen".
- lesson.md:256: "noin $150\,000$-kertainen näkyvän valon fotoniin verrattuna" holds only for violet light (about $3{,}3\,\text{eV}$). tarkistus-2 uses $2\,\text{eV}$ and gets $2{,}6 \cdot 10^5$. Name the photon ("violetin valon") or write "yli $150\,000$-kertainen".
- inquiry.json simulaatio `calc`: with two tumours, the reading *kasvaimen kautta kulkevia viivoja* counts lines near the first tumour only. That is harmless for koe-1 (one tumour), but the box could say so.
- inquiry.json tarkistus-3 model: "Jokaisessa fluori-18:n hajoamisessa syntyy kaksi fotonia". About 3 % of decays are electron capture, so "lähes jokaisessa" would be exact. This is level C, not required.

## Checked
- One Python script recomputed the numbers from the data with my own formulas: HVLs from the NIST μ/ρ values (30, 60 and 100 keV: tissue 1,85 / 3,37 / 4,06 cm, bone 0,271 / 1,15 / 1,95 cm), transmission through 20 cm (0,05 / 1,6 / 3,3 %) and the HVL ratios (about 7 and about 2).
- Worked example: ratio $3{,}59$, solved symbolically as $2^{n_B-n_A}$. Pysähdy answers 80×, 6,0 cm (Δx = cΔt/2) and 1/8. The contrast figure's curves and markers are to scale.
- $E_\gamma = m_ec^2 = 8{,}187\cdot10^{-14}\,\text{J} = 511\,\text{keV}$. tarkistus-2 gives $1{,}2355\cdot10^{20}\,\text{Hz}$; its distractors ($1{,}24\cdot10^{17}$, $7{,}71\cdot10^{38}$) match their stated errors.
- siirto gives $772\,\text{MBq}$; its mistakes 116,6, 600 and 304,8 match their stated errors. Tc-99m 6,3 % after 24 h, Am-241 −1,6 % in 10 years, sterilisation 6,0 K, five beams 2,0 Gy, lead HVLs 0,26 / 3,9 mm (×15), time-of-flight 4,5 cm.
- Sim run in Playwright (fi-easy preview): `simState` virhe/osuus at N = 10, 20, 50, 200 and 1000 equal lesson-answers.py (4,1/30, 1,0/20, 1,0/30, 0/32, 0/28,4). koe-1's initial state and locked parameters isolate N.
- The new tie-break rule (pixel nearest the centre of gravity) is the same in sim.js and lesson-answers.py, and the event order is identical. The model box's limits are stated, including "monikymmenkertainen" (computed about 30–44×).
- Every prediction, the kertaus, interpret, virhe and tarkistus-1 have exactly one correct option, and the distractors' feedback is right.
- Dose table and STUK/ICRP magnitudes (FDG 5,7 mSv, bone scan 2,9 mSv), the 20 mSv/a dose limit, the three principles and the exit ticket agree with the theory.
