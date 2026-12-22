VERDICT: PASS
CONTENT-HASH: 72062d1c3147c380

## Blocking

## Polish
- lessons/FY3/fy3-3/sim.js scene() — the gas space's cool-to-warm tint is a colour code, not a property of the gas (pred-3 has the "lämpö on ainetta" option). It is faint and fair (C), but a half-sentence in the sim's `model` box ("taustan väri vain havainnollistaa lämpötilaa") would rule out reading it as something added to the gas.
- lessons/FY3/fy3-3/sim.js / inquiry.json simulaatio.model — the piston is now drawn as a real piston on a rod. Pushing a real piston in does work on the gas and warms it, but here T is a slider and stays fixed. This is the same model as before and exp-2 locks T (C). If the box is edited anyway, "lämpötila pidetään vakiona" in the volume case would make it explicit.

## Checked
- `git diff origin/main` on sim.js: only the drawing changed (scene(), grect()). step(), the pressure window, pMeas/pRef, pTheory, simState, the adapter, controls and label texts are byte-identical, so every inquiry number and experiment key holds as in the last PASS.
- Speed streaks: length is v·0,085 s (5,9 / 10,2 / 14,4 px at 100 / 300 / 600 K), which is proportional to v ∝ √T. They point back along each particle's velocity, are clipped to the gas space, and are all the same length, matching the model assumption that every particle has the same speed.
- Thermometer: ticks at 100, 200 … 600 K match level = th·(T−100)/500, the labels are 100 K and 600 K, and the liquid reaches the right tick.
- Piston: its left face is the wall at x = right. The effective box (W − 2R) is unchanged, and the empty tube behind the piston holds no particles.
- Browser run (preview, T = 600 K, V = 2,0 dm³): settling is shown until 1,5 s, then pRel is 89–116 around pTheory 100 and vRel is 1,414. Particles fill the whole box within about 1,5 s. The left-crowded `extra-600K-2dm3` captures show this short spread-out moment while the readout still says settling, so they do not mislead.
- One script recomputed every inquiry and lesson number against the text: ΔT 20, pred-1 ratio 2,00 and √2 = 1,41, worked example k = 0,37 and θ₀ = −270 °C, check value 136,6 kPa, virhe 128 kPa (+6,8 %), siirto 121,7 → 122 kPa (mistakes 404 and 83,8), check-2 −273 °C (theory values 50/100/150 consistent), 1,035 and −23,15 °C. All agree.
- Mallin rajat, absolute zero and the p ∝ T condition (thin gas, constant V and n) are stated in the lesson. There is no change since the last PASS.
- Hash was the same at start and end.
