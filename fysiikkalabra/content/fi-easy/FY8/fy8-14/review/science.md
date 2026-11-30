VERDICT: FAIL
CONTENT-HASH: 6f06cd478fb28f45

## Blocking
- lesson.md:17 — (B, definition / internal consistency) "Nimi kertoo vain, mistä fotoni syntyi … Gammafotoni syntyy ytimen siirtymässä." The same lesson then calls the annihilation photons gamma: the PET figure ($e^+ + e^- \rightarrow \gamma + \gamma$), the sim's label $\gamma\!:\ 511\,\text{keV}$, and kertaus ("potilaasta tulevalta gammasäteilyltä" in PET). Annihilation is not a nuclear transition, so by the lesson's own definition these photons are not gamma. — Fix: "Gammafotoni syntyy ytimen siirtymässä tai hiukkasen ja antihiukkasen annihilaatiossa."

## Polish
- lesson.md:256 — "noin $150\,000$-kertainen näkyvän valon fotoniin verrattuna" holds only for a violet photon of about $3{,}3\,\text{eV}$. tarkistus-2's check uses $2\,\text{eV}$, which gives $2{,}6 \cdot 10^5$. — Say "violetin valon fotoniin", or use "noin $200\,000$-kertainen" in both places.
- inquiry.json:308 (siirto) — the solution says $300\,\text{MBq}$ has "kahden tai kolmen" significant figures and answers with two. Under the house rule (trailing zeros of a given value count) it has three, which gives $772\,\text{MBq}$; both answers are inside the tolerance. — Pick one rule and justify it.
- inquiry.json:370, 373 (tarkistus-3 model and criterion) — "annosnopeus pienenee etäisyyden neliön mukaan" holds for a point source; next to the patient's body it does not. — Add "kun etäisyys on suuri kehon kokoon verrattuna" or "pistemäisestä lähteestä".
- lesson.md:19 (rontgen aria-label) — "Luihin osuvat fotonit pysähtyvät" goes against the text: with a half-value thickness of $1{,}1\,\text{cm}$, many photons pass through bone. — Say "Luut vaimentavat fotoneja enemmän".
- lesson.md (Sädehoito) — "jarruttaa ne röntgensäteilyksi" reads as if the electrons turn into X-rays. — Say "jarruttaa ne kohtiossa, jolloin syntyy röntgensäteilyä".

## Checked
- One script recomputed, with its own formulas, every number of the text and inquiry: example $3{,}59 \to 3{,}6$; $E_\gamma = 511\,\text{keV}$; $f = 1{,}24 \cdot 10^{20}\,\text{Hz}$ and both mistake values; siirto $772\,\text{MBq}$ and its mistake values; Tc-99m $6{,}3\,\%$ left after a day; Am-241 $1{,}6\,\%$ in 10 a; sterilisation $6{,}0\,\text{K}$; time of flight $6{,}0\,\text{cm}$ and $4{,}5\,\text{cm}$; CT ratio 80; $\tfrac{1}{8}$; virhe $0{,}054$.
- Interpret table: half-value thicknesses from XCOM (water and cortical bone) and the 20 cm transmissions $0{,}05$, $1{,}6$ and $3{,}3\,\%$; the ratios about 7 and about 2. Lead $3{,}9\,\text{mm}$ and $0{,}26\,\text{mm}$.
- The kontrasti graph is to scale (half at 3,4 cm and 1,1 cm, quarter at 2,2 cm, 0,196 at 8 cm).
- Sim in a browser: simState at N = 10, 20, 50, 200 is (14, 19) 18,4 cm 10 %; 4,0 cm 5 %; 1,4 cm 26 %; 0 cm 25,5 %, identical to lesson-answers.py and to the ennuste-2 and johtopäätös texts. koe-1 locks kohde and ilmaisu; the slider step of 10 reaches every value asked.
- "Kymmeniä" holds beyond seed 73: over 60 other seeds the median distance is 1,2 cm at N = 50, and 97 % of runs are within 1,5 cm at N = 150.
- The tumour's tracer concentration is about 44 times the body's ("monikymmenkertainen"). The model box states the limits: no attenuation, scatter, randoms, positron range or time of flight.
- Ennuste 1–3, kertaus, rontgen, virhe and tarkistus-1: exactly one correct option each; the distractors' feedback is right.
- Doses (STUK and ICRP 128 orders of magnitude), the $20\,\text{mSv}$ limit, justification and optimisation, and the radiotherapy fractions.
- Scope: within FY8's central content (applications of ionising radiation).
