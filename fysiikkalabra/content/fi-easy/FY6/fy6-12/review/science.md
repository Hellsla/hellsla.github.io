VERDICT: PASS
CONTENT-HASH: 96f159da1b1c4df9

## Blocking
None.

## Polish
None.

## Checked
- All numbers recomputed in one script with own formulas: figures (E = 5000 V/m, 50 V per cm, bar heights ±200 eV, V–x slope triangle on the line), pysähdy W = 1,0·10⁻⁷ J, worked example (4,806·10⁻¹⁶ J, 3,248·10⁷ m/s, 11 % of c), 5 keV → ~42 000 km/s.
- koe-1 (E 20 000/10 000/5000 V/m, t 161,6/323,2/646,4 ns, E_k 500 eV) and koe-2 (500/500/1000 eV; 309/13 262/220 km/s; ratio ≈ 43) match the model answer and feedback.
- siirto 42,0 km/s, mistakes 1,33 / 29,7 / 41 996, check 4,5·10⁴ m/s, mass ratio 2,4·10⁵; tarkistus-2 300 eV, mistakes 30 000 and 4,806·10⁻¹⁷; virhe −4,8·10⁻¹⁷ J; exit −50 eV and 4,8·10⁻¹⁶ J; kertaus 1,0·10⁻¹⁵ J.
- sim.js: E = U/d, a = |q|E/m, exact constant-acceleration steps with exact arrival time; V = E·x from the negative plate, E_p = qV signed (electron negative), equipotential labels and force/velocity directions right for each sign; simState gives U, d (cm), hiukkanen, E, tns, EkeV, EpeV, vkms at the experiments' values; electron 40× slowdown is display only and stated.
- Model box limits verified: v ≤ 6,25 % of c (electron, 1000 V); weight/electric force ≥ 4,9·10⁹ (alpha, 100 V over 10 cm); figure field 4,9·10¹⁰.
- Experiments isolate their varied parameter (U and particle locked; U and d locked).
- Predictions: exactly one correct option each; every distractor's feedback names the right mechanism (work qEd = qU; energy from charge, speed from mass; electron toward higher potential).
- Definitions consistent with glossary and the circuit chapter: potential = E_p/q, potential difference = voltage, field from higher to lower potential, no work along an equipotential.
- Captions: lightning energy to light, sound and internal energy transferred as heat (guardrail wording); cloud base negative, electrons toward higher potential.
- Change this round: button "Alusta" in sim.js matches the howto text; no physics changed.
