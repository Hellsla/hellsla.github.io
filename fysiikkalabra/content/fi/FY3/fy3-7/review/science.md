VERDICT: PASS
CONTENT-HASH: 8c7802a262788fc7

## Blocking

## Polish
- lesson.md:209 (heating-curve) — the melting plateau is drawn about 0,3 times the water-warming run, though the real ratio is 334 : 419. Only the aria-label says the horizontal lengths are not to scale, so a sighted student does not see it — draw the 0 °C plateau about 0,8 times the water run, or add "kaavakuva" to the visible text.
- lessons/FY3/fy3-7/sim.js:758 — the code comment says "the energy breaks the bonds between particles". Students never see it, but it goes against the guardrail wording the lesson uses everywhere else — use "changes the interactions between particles and raises their interaction energy".
- lesson.md:195 — "Vakiopaineessa lämpötila ei muutu olomuodon muutoksen aikana" leaves out "puhtaan aineen". Ydinajatus, Tiivistelmä and Yleinen virhekäsitys all state it, so this is C — for the same wording everywhere, add "puhtaan aineen".
- inquiry.json pred-2 — the options and feedback say both "noin 84 s" and "83,5"; the sim shows 84 s — use one form.

## Checked
- Recomputed every number in one script with my own formulas: retrieval 16 760 J and 21 s (P/Q 0,048), sim plateaus 1130/565/84/167 s, r/s = 6,77, worked example 2,34 MJ/kg (+3,7 %, 133 g), 334 kJ ≈ 4190·80, Etsi virhe 66,8 kJ, siirto 188 W (mistakes 27,8 and 11 300), check-2 0,597 kg (mistakes 0,677 and 4,04, check 0,54 kg), check-3 264 J and 2,5 kJ (ratio 9,6, "lähes kymmenen"). All match.
- Magnitudes: steam volume about 1600–1700 times the water's (C); pV work about 7,5 % of r ("pieni osa" is right); r/(c·100 K) = 5,4.
- Heating curve slopes: ice and steam drawn 2,0 times steeper than water, matching c ratios 2,0 and 2,1. Phase diagram: the solid–liquid line slopes negative (right for water), and the mountain boiling point sits below 100 °C.
- sim.js implements the lesson's piecewise model (c_jää, s, c_vesi, r, c_p of steam, Q = Pt). The piston at 101 kPa and the open-pot and rigid-vessel limits are stated in `model`. Durations are labelled as model values.
- Experiments: exp-1 locks m = 0,5 and varies P; exp-2 locks P = 1000 and varies m. Both start values are reachable with the slider steps, and simState carries tMelt and tBoil (checked in the exp-2 capture).
- Predictions: exactly one option is right in each. Every distractor's feedback names the actual mechanism (losses, thermometer lag and P/t confusion are repaired correctly).
- Micro model: interaction energy rises and intramolecular bonds stay intact. Theory, summary, checks, exit ticket and the conclusion's model answer all say this the same way.
- Guardrail conditions: "puhtaan aineen, vakiopaineessa" is stated where the constant temperature is taught. Condensation releases energy (the steam-burn item).
- Worked example: solved symbolically before substituting, conversions given, 3 significant figures justified, and the reasonableness check names the right direction of the systematic error.
- Scope: within FY3 "olomuodon muutokset" and the slot's experiment; no FY4 content.
