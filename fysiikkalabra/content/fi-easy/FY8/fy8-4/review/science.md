VERDICT: PASS
CONTENT-HASH: 439b205dd1bdbf1c

## Blocking

## Polish
- lesson.md:80 — The caption's reason "aaltoluonne, ja siksi … pienempiä yksityiskohtia kuin valo" does not hold, because light is a wave too. The real reason is the much shorter wavelength. — Say "elektronien aallonpituus on paljon lyhyempi kuin valon" (qualitative only).
- lesson.md:195 — The paragraph sets "yhtä monta osumaa yhteensä", then the parenthesis "(jos lähde lähettää yhtä monta kvanttia sekunnissa yhtä kauan)" sets a different condition, under which the total doubles. The claim about the fraction holds either way. — Keep one condition.
- inquiry.json:116 — If the student uses *Käynnistä* before *+1000*, N becomes 1000 + k and the generator moves on, so the table no longer shows exactly the "43/1000" and "3/1000" the feedback quotes. — Have the student press *Tyhjennä* first, or write "noin".
- Compton figure (figures.py:134) — $\overline{p} = \dfrac{h}{\lambda}$ sets a vector equal to a scalar. — Write $p = \tfrac{h}{\lambda}$ beside the $\overline{p}$ arrow.

## Checked
- One Python script recomputed everything, and it agrees with lesson-answers.py: the example ($3{,}138\cdot10^{-19}\,\text{J}$, $3{,}19\cdot10^5\,\text{1/s}$, $941\,\text{m}$), $p$ at $500\,\text{nm}$ and $0{,}0711\,\text{nm}$, the Compton table ($\lambda_C = 2{,}426\,\text{pm}$), virhe, siirto ($290{,}5$, $145{,}3$, $9{,}08\,\mu\text{N}$, $29{,}6\,\text{mg}$), tarkistus-2 ($794{,}9\,\text{eV}$, a $89^\circ$ shift, mistake values), the exit ticket, and the pysähdy items.
- My own integral of the model gives one slit $4{,}27\,\%$ and two slits $0{,}27\,\%$ in the counting interval.
- The sim, run in Playwright: one slit 43/1000, two slits 3/1000, path measured 43/1000, the same for photons and electrons. This matches every feedback and model answer.
- Koe 1 and Koe 2 each isolate the varied parameter, and simState gives N, n and osuus.
- Each choice item has exactly one correct option, and every distractor's feedback is right.
- Compton figure: the momentum triangle adds up, the scattered photon's direction matches $\overline{p}'$, and the figure is marked as not to scale.
- The patterns figure has equal areas, and the buildup figure is sampled from the model.
- Scope: no de Broglie wavelength; the four photon models follow the täsmennys.
- History: Compton 1923 (Mo Kα in graphite) and Tonomura 1989 are right.
- Hash unchanged at the start and at the end.
