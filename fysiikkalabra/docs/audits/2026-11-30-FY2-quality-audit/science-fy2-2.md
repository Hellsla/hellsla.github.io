VERDICT: PASS
CONTENT-HASH: acfff69f3560b15f

Audit, science, fy2-2 *Energian muuntuminen ja yksikkö joule* (fi), full review, round 1. Packet: `content/fi/FY2/fy2-2/review/packet-science.md`. Report only; no content changed.

## Blocking
(none)

## Polish
- **Minor**: lesson.md, *Kaava* (the paragraph before the `tikapuut` figure); inquiry `ennuste-1`, `johtopaatos`. A litre of petrol (`$32\,\text{MJ}$`, the fuel's heating value) is compared with a day's food (`$10\,\text{MJ}$`, label energy) as "kemiallista energiaa", but the guardrail sentence on food and fuel is missing. The answer (about 3×) does not change. Fix: add one clause the first time the comparison is made, e.g. "ruoan ravintoarvomerkintä kuvaa elimistön hyödynnettävissä olevaa energiaa, polttoaineen lämpöarvo palamisessa vapautuvaa energiaa".
- **Minor**: inquiry `tarkistus-1`, third option's feedback. It says "akun kemiallinen energia pienenee yhtä paljon kuin lämpöenergia kasvaa", but the correct option's feedback names light and sound as well. Fix: "… yhtä paljon kuin valon, äänen ja lämpöenergian määrä yhteensä kasvaa (lopulta kaikki lämpöenergiaa)".
- **Minor**: the glossary term **joule** as shown for this lesson. It defines the joule by "1 J = 1 N·m … voiman tekemä työ", but the FY2 scope note leaves out force and work. The lesson itself correctly introduces the joule by lifting an apple (`$0{,}1\,\text{kg}$`, 1 m ≈ 0,98 J). Fix: show an FY2 wording, or check that the tooltip does not present the force definition as FY2 content.

## Checked
- I recomputed every number in one script, with my own data and not lesson-answers.py: the worked example 450 − 110 = 340 kJ (the significant-figure argument is right), the chain 100 − 34 = 66 MJ, the transfer task 360 − 9 − 300 = 51 GJ, lightning 1000 MJ : 10 MJ = 100, check 2 7,3×, the exit ticket 12 − 3 = 9 kJ.
- One hour of sunlight on the Earth (S·πR²·3600 = 6,25·10²⁰ J ≈ 620 EJ) is about humankind's yearly use in 2023 (≈620 EJ). The "thousand years" distractor works out to 41 days ("noin 40 vrk"). All right.
- I checked the sim's OBJ values against physics: green photon hc/λ = 3,6·10⁻¹⁹ J; U-235 fission 8,2·10¹³ J/kg; OL3 1600 MW·24 h = 138 TJ; Finnish electricity 80 TWh/a = 790 TJ/d; M9 earthquake 10^(1,5M+4,8) ≈ 2·10¹⁸ J; TNT 4,184 GJ; Chicxulub, Sun 3,8·10²⁶ W. All plausible, and they are labelled as source or estimate.
- `tikapuut` is drawn to scale (33,2 px per decade): 10 MJ, 1,6 GJ and 140 TJ fall at x = 328, 402, 566 as drawn.
- `sailyminen` is to scale: the 200 : 600 kJ branch widths are about 1 : 3, matching the caption.
- Muscle efficiency of about 24–25 % (example, figure, pysähdy) is a realistic and consistent value.
- `koe-1` and `koe-2`: `simState` gives `E_MJ` (10, 32) and `E_EJ` (625, 620) for the chosen objects. With a lookup experiment, no variables need to be controlled.
- Every choice item has exactly one correct option, and every distractor's feedback is physically right.
- Scope: no E_k/E_p formulas, no force or work, no chain-efficiency product (the chain task only subtracts). "Lämpöenergia" is used as MAOL uses it in FY2.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | Every number recomputes and both figures are to scale; the only gaps are the missing food/fuel distinction and one feedback that leaves out light and sound (C level, no wrong picture). |
| 6 Experimental reasoning (physics: models, uncertainty) | 4 | The sim's values are rounded orders of magnitude, each with a source or an "arvio" ring, and are called model values in the conclusion. The chain table is labelled as a model. Uncertainty is shown only as "pyöristetty suuruusluokka". |

Critical 0 · Major 0 · Minor 3
