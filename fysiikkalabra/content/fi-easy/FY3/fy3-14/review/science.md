VERDICT: PASS
CONTENT-HASH: a5891d1023b923fd

## Blocking

## Polish
- inquiry.json simulaatio.howto — "Jos himmeänä on osa lämmityksestä, sen lämmön antaa jäätyvä vesi" holds in case 3 only. In case 4 the pale part of the heating is never supplied: the ice stays below 0 °C. The text was already there before this change. — add "tai jää lämpenemättä, jos kaikki vesi jäätyy".
- lesson.md Esimerkki, Järkevyys — "noin 19 °C" without the latent heat depends on how the ice is warmed: 18,7 °C if it is treated as water, 19,3 °C if $c_\text{j}$ is used. Either way it rounds to 19 °C, so nothing has to change; one clause naming the assumption would make the figure checkable.

## Checked
- sim.js diff against origin/main (work queue 91): only drawing changed (backdrop, foam walls, shadows, gloss, gradient cubes with a waterline tint, new arrow and card). `solve`, `stateAt`, the animation clock, `simState` keys, labels and readout text are unchanged. The tint is tied to the water's temperature (`TW`), so it shows no new quantity.
- Sim physics re-checked by hand: all four cases, the case-4 balance $T_f = (Q_v + s m_v + c_j m_j T_j)/(c_j(m_j+m_v))$, $Q_\text{end}$ for each case, and the ≥ boundary in case 1 (guardrail boundary cases).
- Captures extra-2, -6 and -7 (390/1280 px): the bars are to scale, the pale part sits above $Q_v$, the frozen block shows as ice with "vesi: jäätyi", and liquid water is never shown below 0 °C.
- One script (scratchpad sci14/recalc14.py) recomputed every number: 24,7 g / 0,375 kg; 25,1, 2,1, 33,4 and 35,5 kJ; boundary 26,57 °C; graph endpoint 40,07 °C, which matches the pixel positions 252,8 and 69,6; 62,4 g; 10,1 °C; 5,9 g, 18,5 g and the 12,6 g difference.
- Worked example: 25 140 J, 17 540 J, 6,05 °C, the 18,8 kJ balance on both sides, the 2/3 share. The siirto task gives 39,9 g, with mistake values 43,9 and 438 g. The virhe task gives −25,6 °C and 0,225 kg of ice left.
- tarkistus-2: 40,06 °C, with mistake values 56 and 35 checked. Exit ticket: 66,8 kJ, 4,2 kJ, 12,5 g. "Lähes 80 K" is 79,7 K.
- Predictions: each has exactly one correct option, and every distractor's feedback is physically right. Both experiments lock all but the varied parameter, and `Tf`/`iceLeftG` exist in `simState`.
- The definitions of melting energy (interaction energy), freezing releasing energy, 0 °C only when ice and water coexist, and normal pressure in the summary all follow the guardrails.
- Scope stays inside FY3 (changes of state, conservation of energy).
