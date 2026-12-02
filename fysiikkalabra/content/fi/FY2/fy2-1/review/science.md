VERDICT: PASS
CONTENT-HASH: fd396222f0aa58af

## Blocking

## Polish
- lesson.md:131 — "Lyhyesti sanotaan usein, että energia 'muuttuu lämmöksi'" presents as normal shorthand a phrase that contradicts the lesson's own definition (line 131 of the theory: lämpö is energy in transfer) and the FY3 guardrail (P1). It is quoted and comes right after the correct wording, so this is not an error. — Drop the sentence, or add "vaikka fysiikassa lämpö tarkoittaa siirtyvää energiaa".
- inquiry.json:356 (virhe, correct option feedback) — "Lämpöenergia on yhtä suuri kuin auton alkuperäinen liike-energia" holds only on a level road, ignoring sound and air. The distractor feedback already implies a level road. — Write "tasaisella tiellä" or "lähes yhtä suuri".
- lesson.md hydropower caption — strictly, the water's potential energy becomes the water's kinetic energy before the turbine, and the turbine turns it into rotational energy. This is a fair FY2 simplification (C), so only optional: "muuttuu veden liike-energiaksi, jonka turbiini ja generaattori muuttavat sähköenergiaksi".

## Checked
- Recomputed every number in one script with my own model: an independent Euler-Cromer integration (dt = 10 µs, E_lämpö = μmg · arc length). Every number matches lesson-answers.py:
  - total m g h0 = 981 J
  - exp-1, t = 1/2/3 s: E_p, E_k = 63/918, 862/119, 424/557 J
  - exp-2, t = 0/8/16 s: mechanical energy 981/469/143 J and E_lämpö 0/512/838 J
  - large friction at 16 s: 980 J thermal
  - data 0,29 J, siirto 335 kJ, check-2 2380 J → 2,4·10³ J (inside the tolerance), worked example 120 J, exit ticket 3,8 kJ, kertaus 0,080 kg.
- sim.js equation of motion: derived independently from d/dt(½mv² + mgh) = −μmg·v for a bead on a parabola. It matches the code. The stick condition |sin θ| ≤ μ is consistent with the constant force μmg. The three energies are computed separately, so the constant sum is a result, not an assumption. The model box states the constant per-metre friction and that air resistance is ignored.
- Experiment setups: kitka and h0 are locked and t is varied, so each setup isolates the varied quantity. simState has Ep, Ek, Eth and Ekok, which the setups record. The whole-joule rounding preserves the sum. "t = 1,0 s lähellä pohjaa" is right (E_p = 63 J).
- Figure "sailyminen": it says it is to scale, and it is (0,16 px/J; bars 800/300+450+50/700+100). The skater's middle height ≈ 0,39 h0 matches E_p 300/800.
- Predictions, experiment questions, virhe, check-1, check-kitka: each has exactly one correct option, and every distractor's feedback gives the right reason.
- Bounce data: each bounce loses about a fifth (0,20/0,21/0,18), as the solution claims. The data is marked as simulated.
- Worked example: solved symbolically first, the kJ conversion is shown, the rounding to tens of joules is justified by 0,72 kJ, and 120/840 < 1/5 is checked.
- Heat definitions: lämpö is energy in transfer, the net transfer goes from warmer to colder, and lämpöenergia is not temperature. All agree with the guardrails, and FY2 keeps the word "lämpöenergia".
- Scope: no E_k or E_p formulas, no W = Fs, no Q = cmΔT. The sim hides its formulas ("ei tarvita tässä luvussa").
- Efficiency magnitudes are plausible: incandescent bulb about 5 % visible light, muscles about 20 %.
