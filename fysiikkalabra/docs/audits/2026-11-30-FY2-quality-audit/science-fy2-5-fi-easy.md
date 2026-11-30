VERDICT: PASS
CONTENT-HASH: 9508e2e27287c169

Audit, science, fy2-5 *Polttoaineet ja lämpöarvo E = Hm* (fi-easy, selkeä suomi), full review, round 1. Packet: `content/fi-easy/FY2/fy2-5/review/packet-science.md`. Report only; no content changed.

## Blocking
(none)

## Polish
- **Minor (inherited from fi)**: lesson.md, *Kosteus ja polttoaineen laatu*. "MAFY-taulukossa kuivan puun lämpöarvo on `$16{,}2\,\text{MJ/kg}$`" gives no moisture content, while the exercise L2-05 table gives `$19{,}0\,\text{MJ/kg}$` at 0 %. Fix: as in the fi report. Explain "kuiva" in plain words, since S2 readers take it literally.
- **Minor (inherited from fi)**: inquiry `ennuste-1`. "Mittaukset kumoavat tämän" and "Mittausten mukaan" refer to statistical table values. Fix: "Taulukon arvot kumoavat tämän".
- **Minor (inherited from fi)**: the hero picture and its description ("bensiinin liekki on selvästi suurempi") link the size of the flame to energy. Fix: as in the fi report.
- **Minor (inherited from fi)**: "kemiallinen energia muuntuu lämmöksi" (*Esimerkki*, *Yleinen virhekäsitys*, `kertaus`) differs from fy2-2's "muuttuu lämpöenergiaksi, joka siirtyy lämpönä". Choose one wording across FY2.

## Checked
- The plain-Finnish version keeps the physics. A script compared every number in lesson.md, inquiry.json, exit-ticket.json, exercises.json and solutions.md with fi, and none differs.
- The correct-option flags, numeric answers, tolerances and mistake values in inquiry.json and exercises.json are identical to fi.
- Simplified sentences that I checked for meaning:
  - Chemical energy is "varastoitunut aineen rakenteeseen eli siihen, miten atomit ovat liittyneet toisiinsa molekyyleiksi". This is more exact than fi.
  - The net heating value is explained step by step (flue-gas vapour condenses and releases heat; the net value leaves this out). Correct.
  - Wet wood: "Syitä on kaksi" (water does not burn; evaporating it uses energy). Correct.
  - The food/fuel sentence keeps the guardrail meaning: "energiaa, jonka elimistö pystyy hyödyntämään … joka vapautuu palamisessa".
- `ennuste-2` is reworded ("kun molemmat ilmoitetaan energiana yhtä kilogrammaa kohti"); the question and its single correct answer are unchanged.
- The worked example (90 MJ = 25 kWh, two figures for the stated reason), the transfer task 6,3 MJ, check 2 12 kWh and the exit ticket 75 MJ all recompute.
- `meta.json` `key_concepts`: polttoaine, kemiallinen energia and lämpöarvo are defined correctly and consistently with the lesson.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | A faithful simplification with identical numbers and options; the definition of chemical energy is even clearer. Only the fi Minor items are inherited. |
| 6 Experimental reasoning (physics) | 4 | As in fi. |

Critical 0 · Major 0 · Minor 4
