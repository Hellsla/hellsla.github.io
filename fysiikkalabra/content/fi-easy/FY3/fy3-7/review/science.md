VERDICT: PASS
CONTENT-HASH: 5ba9c840c98e91de

## Blocking

## Polish
- inquiry.json simulaatio.model — "Kuva ei ole mittakaavassa, sillä höyryn tilavuus on noin 1700-kertainen … Siksi vesi kiehuu 100 °C:ssa": the "Siksi" now follows the volume sentence, so the text reads as if the 1700× volume made the water boil at 100 °C. The reason is the constant 101 kPa pressure under the piston. — Move "Siksi vesi kiehuu 100 °C:ssa" straight after the piston and pressure sentences, or write "Koska paine pysyy 101 kPa:ssa, vesi kiehuu 100 °C:ssa".
- sim.js:794 (comment) — "the energy breaks the bonds between particles" goes against the guardrail wording. Students never see it. — Write "changes the interactions between particles and raises their interaction energy".
- lesson-answers.py — It computes only the retrieval item. The numbers in pred-1 and pred-2 (1130/565 s, 83.5/167 s, ratio 6.8), siirto (188 W, mistakes 27.8 and 11 300), check-2 (0.597 kg, mistakes 0.677 and 4.04) and check-3 (2260 J + 264 J) are not computed there. — Add them. All of them are correct, see Checked. The unused `g` can go.
- sim-spec.md — The spec names the reset button "Nollaa", but sim.js labels it "Alusta". — Make the two match.

## Checked
- I recomputed every number in one script. Example: r = Pt/Δm = 2.34 MJ/kg, 3.7 % above the table value, 133 g at the table value, and the loss direction is right. Ratios: r/s = 6.77, r/(c·100 K) = 5.39, and s/c = 79.7 K (the "0 → 80 °C" claim).
- Siirto, check-2 and check-3: the answers, the mistake values and the reasonableness checks are all right (0.54 kg check, 7.5× time ratio, total 2.52 kJ, about 9.6×).
- pred-1, pred-2, pred-3, virhe and check-c2 each have exactly one correct option. Every distractor's feedback names the right physics. The microscopic model matches the guardrail wording, and the text says the molecules stay intact.
- Constant-pressure, pure-substance condition: stated in the theory, the formula section, the summary, the contribution and the sim model. The pV work share is about 7.5 %, so "pieni osa" holds. The 1700× volume ratio is right.
- Saturated vapour, relative humidity and dew point: qualitative, inside the scope addition (B 321). The table values match the MAFY tables. The boiling condition p_sat = p_ext is stated correctly.
- Phase diagram (schematic): the melting curve has a negative slope, as it should for water. The mountain point lies at a lower T on the liquid–gas curve. The triple point is placed correctly.
- Heating curve figure: the ice and steam segments are about 2.0× steeper than the water segment, which matches the c values. The aria label says the plateaus are not to scale.
- sim.js: stages() follows the lesson's piecewise model. tMelt = sm/P and tBoil = rm/P. The piston keeps p = 101 kPa, and c_p of steam is used. The limits are stated in the model box. The 1280 px capture shows 167 s and 1130 s at m = 0.50 kg and P = 1000 W.
- exp-1 locks m and varies P, and exp-2 locks P and varies m. Both measure the simState keys tMelt and tBoil. The slider steps reach 0.25 kg and 2000 W.
- pred-1 option figures: the solid line is 2000 W and the dashed line is 1000 W. The four graphs show rising, half, same and double, matching the four options.
