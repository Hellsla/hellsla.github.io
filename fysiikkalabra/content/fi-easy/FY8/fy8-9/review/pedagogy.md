VERDICT: FAIL
CONTENT-HASH: bcd70ed5029abf27

## Blocking
- inquiry.json:376 (`siirto`) — the new transfer task has no `mistakes`, so a typical wrong answer (missing ln 2, ratio taken as the number of half-lives, linear decay) gets no repairing feedback; CLAUDE.md "Lesson form" 5 and docs/inquiry.md require it for the transfer task. Fix: current: no `mistakes` key; add after `hints`:
  `"mistakes": [{"value": 10.8, "feedback": "Laskit $T_{1/2}\\ln(A_0/A)$. Jaa tulos vielä luvulla $\\ln 2$. Silloin saat, montako puoliintumisaikaa suhde $6{,}00$ vastaa."}, {"value": 36.1, "feedback": "Suhde $A_0/A = 6{,}00$ ei kerro, montako puoliintumisaikaa kuluu. Jokainen puoliintumisaika puolittaa aktiivisuuden. Määrälle $n$ pätee siis $2^n = 6{,}00$."}, {"value": 10.0, "feedback": "Oletit, että aktiivisuus pienenee tasaisesti. Jokaisessa puoliintumisajassa häviää puolet *jäljellä olevasta*. Alkuperäisestä määrästä ei häviä joka kerta puolta."}]` (escape backslashes as in the file).

## Polish
- lesson.md:130 — $\ln$ käytetään ennen kuin se selitetään, ja $e$:llä on kaksi nimeä ilman yhteyttä. Nyt: ”Luku $e \approx 2{,}718$ on luonnollisen logaritmin kantaluku. Laskimessa se on $e^x$. Tässä se ei ole alkeisvaraus.” Ehdotus: ”Luvun $e \approx 2{,}718$ nimi on Neperin luku. Tässä $e$ ei ole alkeisvaraus. Laskimessa on painike $e^x$. Merkintä $\ln$ tarkoittaa luonnollista logaritmia, ja laskimessa on sille painike. Luonnollinen logaritmi kertoo, mihin potenssiin luku $e$ pitää korottaa, jotta saadaan annettu luku.” Poista seuraavasta kappaleesta lauseet ”Merkintä $\ln$ … annettu luku.”
- inquiry.json siirto, vihje 3 — Nyt: ”Tarkista suuruusluokka: $4 < 6 < 8$.” Ehdotus: ”Arvioi ensin karkeasti: $4 < 6 < 8$.”
- lesson.md:162 — Nyt: ”Kuinka pian aktiivisuus on $100\,\text{MBq}$?” Ehdotus: ”Kuinka pitkän ajan kuluttua aktiivisuus on enää $100\,\text{MBq}$?”

## Checked
- Path and opening question: predictions, three controlled experiments that can refute them, conclusion, theory; the question is answered.
- New symbols, e and N-from-mass paragraphs follow their formulas and are followable; page form unchanged, no new figure needed.
- Decay-law figure without the 3/4 mark is legible; its description matches.
- Iodine stop box prepares the time calculation; answer hidden until opened.
- siirto: situation first, question last, three progressive hints, complete solution (15,5 h checked).
- Criteria edits are observable and match the questions; Etsi virhe now in the core path.
- Phone and 1280 px captures: nothing clipped; hash unchanged at end.
