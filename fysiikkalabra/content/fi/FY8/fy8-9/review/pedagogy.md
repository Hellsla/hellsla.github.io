VERDICT: PASS
CONTENT-HASH: 9fad561987b74e60

## Blocking
(none)

## Polish
- inquiry.json siirto, vihje 3 — ”suuruusluokka” on väärä sana rajojen arvioinnille. Nyt: ”Tarkista suuruusluokka: $4 < 6 < 8$, joten …”. Ehdotus: ”Arvioi ensin karkeasti: $4 < 6 < 8$, joten …”.
- lesson.md:162 — Nyt: ”Kuinka pian aktiivisuus on $100\,\text{MBq}$?” Ehdotus: ”Kuinka pitkän ajan kuluttua aktiivisuus on laskenut arvoon $100\,\text{MBq}$?”
- lesson.md:65 — $N$:llä ei ole yksikköä, joka erottaisi merkitykset. Nyt: ”Yksikkö kertoo, kummasta on kyse:”. Ehdotus: ”$A$:n ja $\lambda$:n merkityksen näkee yksiköstä:”.

## Checked
- Recheck of the fix only: `siirto` now has three `mistakes` (10,8 missing ln 2; 36,1 ratio taken as number of half-lives; 10,0 linear decay).
- Each value is distinct from the others and from 15,5 h; each feedback names the error and repairs it without stating the answer.
- The rest of the lesson stands as judged in the previous round (path, predictions and experiments, figures, core tasks, captures).
- 10,8 feedback now states ln 6,00 / ln 2 ≈ 2,58 against ln 6,00 ≈ 1,79: names the error, repairs it, leaves the last multiplication to the student.
- Hash the same at the start and the end.
