VERDICT: FAIL
CONTENT-HASH: 711b4f11cf87ef06

## Blocking
- inquiry.json:376 (`siirto`) — the new transfer task has no `mistakes`, so a typical wrong answer (missing ln 2, ratio taken as the number of half-lives, linear decay) gets no repairing feedback; CLAUDE.md "Lesson form" 5 and docs/inquiry.md require it for the transfer task. Fix: current: no `mistakes` key; add after `hints`:
  `"mistakes": [{"value": 10.8, "feedback": "Laskit $T_{1/2}\\ln(A_0/A)$. Jaa vielä luvulla $\\ln 2$: se kertoo, montako puoliintumisaikaa suhde $6{,}00$ vastaa."}, {"value": 36.1, "feedback": "Suhde $A_0/A = 6{,}00$ ei ole puoliintumisaikojen määrä. Jokainen puoliintumisaika puolittaa aktiivisuuden, joten määrä $n$ toteuttaa yhtälön $2^n = 6{,}00$."}, {"value": 10.0, "feedback": "Oletit, että aktiivisuus pienenee tasaisesti. Jokaisessa puoliintumisajassa häviää puolet *jäljellä olevasta*, ei puolta alkuperäisestä."}]` (escape backslashes as in the file).

## Polish
- inquiry.json siirto, vihje 3 — ”suuruusluokka” on väärä sana rajojen arvioinnille. Nyt: ”Tarkista suuruusluokka: $4 < 6 < 8$, joten …”. Ehdotus: ”Arvioi ensin karkeasti: $4 < 6 < 8$, joten …”.
- lesson.md:162 — Nyt: ”Kuinka pian aktiivisuus on $100\,\text{MBq}$?” Ehdotus: ”Kuinka pitkän ajan kuluttua aktiivisuus on laskenut arvoon $100\,\text{MBq}$?”
- lesson.md:65 — $N$:llä ei ole yksikköä, joka erottaisi merkitykset. Nyt: ”Yksikkö kertoo, kummasta on kyse:”. Ehdotus: ”$A$:n ja $\lambda$:n merkityksen näkee yksiköstä:”.

## Checked
- Path and opening question: predictions, three controlled experiments that can refute them, conclusion, theory; the question is answered.
- New symbols, e and N-from-mass paragraphs follow their formulas and are followable; page form unchanged, no new figure needed.
- Decay-law figure without the 3/4 mark is legible; its description matches.
- Iodine stop box prepares the time calculation; answer hidden until opened.
- siirto: situation first, question last, three progressive hints, complete solution (15,5 h checked).
- Criteria edits are observable and match the questions; Etsi virhe now in the core path.
- Phone and 1280 px captures: nothing clipped; hash unchanged at end.
