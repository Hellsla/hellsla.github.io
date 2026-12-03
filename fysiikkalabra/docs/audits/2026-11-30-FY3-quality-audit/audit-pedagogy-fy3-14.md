VERDICT: PASS
CONTENT-HASH: 1c5432d0afe46711
Mode: audit (full)

## Blocking
none

## Findings (Critical / Major / Minor)
Critical 0, Major 0, Minor 6.

- Minor, sim (capture fy3-14-sim-390): in the initial state, which is the scenario of ennuste-1, the readout "Lopputila: T = 0,0 °C, jäätä jäljellä 24,7 g" and the bars (25,1 kJ against 33,4 kJ) are already visible before the student presses Sekoita. Nothing in koe-1 requires acting before the answer is on screen. Prediction feedback is still gated on commitment, so it is not blocking. Fix: show the final-state line and the comparison bars only after Sekoita (or start with an empty readout).
- Minor, inquiry.json check-c2 (core, not optional) + lesson.md case 3: "cold ice freezes part of the water at 0 °C" is taught in one sentence and no guided activity visits it. koe-2 uses water at 25 °C, where no water freezes, and a worked example covers only the all-melts case. The check therefore first meets the idea. Fix: add one case-3 row to koe-2 (e.g. 0,10 kg water at 2 °C, ice at −30 °C), or make check-c2 optional.
- Minor, lesson.md Esimerkki step 3: the step goes from the two Q values straight to the combined T formula. The balance Q_luovutettu = Q_vastaanotettu is not derived symbolically in the example, though CLAUDE.md asks for it in every Kaava step. Fix: add "c_v m_v (T_v − T) = … + c_v m_j T", then the solved T.
- Minor, exit-ticket.json question 1: this is a recall of Q = sm from fy3-7, so it does not test this lesson's core idea (comparing the quantities of heat). Question 2 does. Fix: replace question 1 with "Tapauksen valinta: mitä lämpömääriä vertaat ennen lämpötilan laskemista?".
- Minor, lesson.md "Yleinen virhekäsitys" (about 190 words, three ideas in one paragraph) and Esimerkki step 7 Järkevyys (about 150 words): over the 120-word, one-idea-per-paragraph rule. Fix: split one paragraph per misconception, and the check separate from the energy balance.
- Minor, Finnish in the solution of tarkistus-2: "(yhtäsuuruudessa T = 0 °C)" is unclear. Fix: "kun lopputila on yli 0 °C". The siirto solution's "vaikuttaa vain kolmannen numeron tuhansien paikkaan" is also clumsy. Fix: "muuttaa tulosta vain kolmannessa merkitsevässä numerossa".

## Checked
- Path: the prerequisite (Q = cm ΔT, Q = sm, balance) leads to the opening question, which is answered with numbers (334 kJ against 4,19 kJ/K, about 80 K); the slot goal "sulaako kaikki jää" is met with the case comparison.
- ennuste-1 is refutable by koe-1; all four options carry the specific misconception and cite numbers I recomputed (25,1 kJ, 33,4 kJ, 24,7 g; 12,6 g in ennuste-2).
- Variable control is clean in koe-1 and koe-2; the numeric task in koe-1 asks for a bracket by search followed by a calculation, which teaches finding a threshold.
- Etsi virhe (the result of −26 °C that cannot occur) is a good error-spotting task; its numbers check out.
- The siirto task (unknown mass on both sides of the balance) differs from the worked example, and its hints are progressive.
- The 4-option checks have real distractors (supercooling, averaging).
- The worked example has seven stages; the staging and the energy-balance check are good.
- The wide and 390 px captures show the sim readable; the slider labels sit slightly oddly beside the Sekoita button (visual, not judged here).

## Scores
- 2 Conceptual clarity: 4. The energy comparison is explained and used; case 3 is thin.
- 3 Pedagogical effectiveness: 4. A good refutable prediction; the sim shows the result before acting.
- 4 Exercise/check quality (lesson tasks only): 4. Strong error-spotting and transfer; the exit ticket's first question is only recall.
- 5 YO readiness: 4. Multi-step reasoning with a case decision; graph skills are thin.
- 6 Experimental reasoning: 4. Model values are labelled and variables controlled; no uncertainty discussion (an acceptable limit for a calorimetry model).
