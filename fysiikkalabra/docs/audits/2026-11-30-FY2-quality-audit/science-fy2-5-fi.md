VERDICT: PASS
CONTENT-HASH: ccbcb98865437f9c

Audit, science, fy2-5 *Polttoaineet ja lämpöarvo E = Hm* (fi), full review, round 1. Packet: `content/fi/FY2/fy2-5/review/packet-science.md`. Report only; no content changed.

## Blocking
(none)

## Polish
- **Minor (B, low impact)**: lesson.md, *Kosteus ja polttoaineen laatu*. The lesson says "MAFY-taulukossa kuivan puun lämpöarvo on `$16{,}2\,\text{MJ/kg}$`" without the moisture content. The exercise set's L2-05 table gives `$19{,}0\,\text{MJ/kg}$` at 0 % and `$16{,}9\,\text{MJ/kg}$` at 10 %, so a student who compares the two sees a contradiction: MAFY's "kuiva" is not water-free wood. Fix: "MAFY-taulukon 'kuivan' puun (ei täysin vedettömän) lämpöarvo on …", or name the moisture.
- **Minor**: inquiry `ennuste-1`, the feedback of the first two options: "Mittaukset kumoavat tämän" and "Mittausten mukaan". The evidence is a table of rounded typical statistical values (`source: statistics`), not measurements the student made. Fix: "Taulukkoarvot kumoavat tämän" / "Taulukon mukaan".
- **Minor**: lesson.md hero `aria-label`, and the picture itself. "bensiinin liekki on selvästi suurempi kuin puun" makes the size of the flame stand for the energy. But the chapter itself teaches (`tarkistus-1`, last option) that the burning rate relates to power, and that the heating value is neither temperature nor rate. Fix: show the difference with something that scales with energy (for example the bars of the `energia` figure), or drop the flame comparison from the description.
- **Minor (consistency between chapters)**: lesson.md *Esimerkki* (Periaate), *Yleinen virhekäsitys*; inquiry `kertaus`. These say "kemiallinen energia muuntuu lämmöksi", while fy2-2 uses MAOL's FY2 wording "muuttuu lämpöenergiaksi, joka siirtyy lämpönä". This is not an error in FY2, but the two chapters should use one wording.
- **Minor**: `lessons/FY2/fy2-5/lesson-answers.py`. The keys `lippu_E` ("q2") and `lippu_H` ("q3: 1500 kJ per 0,100 kg") refer to exit-ticket questions that do not exist (exit-ticket.json has one question). Fix: remove `lippu_H` and correct the comment.

## Checked
- I recomputed every number in one script: 43 : 15 = 2,87; 3,0 kg petrol 129 → 130 MJ; 250 g pellets 4,25 → 4,3 MJ; the worked example 90 MJ = 25 kWh; the transfer task 0,60·46·0,230 = 6,35 → 6,3 MJ (the mistakes 10,6, 4,2 and 6350 are right); check 2 43 : 3,6 = 11,9 → 12 kWh (mistake 154,8); check 3 170 / 430 MJ, 2,5×; exit ticket 75 MJ. All match.
- Heating values against their sources: natural gas IPCC 48,0, coal 25,8, diesel 43,0 and petrol 44,3 (E10 lower) MJ/kg; milled peat 9–11 and firewood 13–15 GJ/t. Calling them "tehollinen" (net) values, with the condensation of flue-gas vapour left out, is right.
- Figures are to scale: `lampoarvot` at 6,8 px per MJ/kg (48 → 326,4; 10 → 68) and `energia` at 6,4 px per MJ (15 → 96; 43 → 275).
- Food: the guardrail sentence on food and fuel is used word for word. The table values (potato 300, rye bread 1000, chocolate 2200, butter 3000 kJ/100 g) are realistic.
- The moisture mechanism is right: water does not burn, and evaporating it uses part of the energy.
- Every choice item has exactly one correct option, and the distractors' feedback is right. `ennuste-2` and `check-c3` reject the reasoning "same unit, same quantity" without claiming that chocolate's heating value is small.
- The efficiency in the example and the transfer task points to *Hyötysuhde*, which is consistent.
- Scope: E = Hm and P = E/t from earlier chapters; no Q = cmΔT, no chain efficiencies.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | Every number recomputes and the figures are to scale; the food/fuel distinction is exact. One unstated moisture condition (MAFY "kuiva"), a misleading flame picture and a wording difference between chapters. |
| 6 Experimental reasoning (physics: models, uncertainty) | 4 | The data are sourced (Tilastokeskus, IPCC, Fineli) and rounded, and the model table is labelled; the feedback calls the statistical values "mittaukset". |

Critical 0 · Major 0 · Minor 5
