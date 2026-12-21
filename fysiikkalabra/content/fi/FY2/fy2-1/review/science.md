VERDICT: PASS
CONTENT-HASH: 36f446a73fff082e

## Blocking

## Polish
- inquiry.json:178 (exp-1 question, correct option): "$E_\text{p}$ pienenee ja $E_\text{k}$ kasvaa yhtä paljon" covers only half of what the table shows. The suggested rows $t = 1{,}0 \to 2{,}0\,\text{s}$ go the other way ($E_\text{p}$ $63 \to 862\,\text{J}$). Suggest "Kun $E_\text{p}$ pienenee, $E_\text{k}$ kasvaa yhtä paljon (ja päinvastoin), joten summa pysyy samana."
- lesson.md:14 (hydropower caption): "potentiaalienergia muuttuu turbiinissa liike-energiaksi" is loose. The water gains kinetic energy as it falls in the penstock, and the turbine takes that energy as rotation. Suggest "muuttuu veden liike-energiaksi, joka pyörittää turbiinia, ja generaattorissa sähköenergiaksi".
- inquiry.json virhe, correct-option feedback: "Lämpöenergia on yhtä suuri kuin auton alkuperäinen liike-energia". This holds for the whole system (brakes, tyres, road and air), not for the brakes and tyres alone. It is a fair simplification at this level (C); adding "yhteensä" would make it exact.

## Checked
- Recomputed every number in one script, using an independent arc-length integrator ($10\,\mu\text{s}$ step, constant friction $\mu m g$ along the track). Total $981\,\text{J}$. Exp-1 at $t = 1, 2, 3\,\text{s}$: $E_\text{p}/E_\text{k}$ = $63/918$, $862/119$, $424/557\,\text{J}$. Exp-2 at $t = 0, 8, 16\,\text{s}$: mechanical energy $981/469/143\,\text{J}$, thermal energy $0/512/838\,\text{J}$. All agree with lesson-answers.py, the model answer and the feedback to within $0{,}1\,\text{J}$.
- Other answers recomputed: data task $0{,}29\,\text{J}$ (mistakes 0,31, 0,60 and 0,12 are distinct and diagnosed correctly; the "about a fifth per bounce" claim checks out at 0,20, 0,21 and 0,18), transfer task $335\,\text{kJ}$, check-2 $2380\,\text{J}$ (the rounded $2{,}4\cdot10^3\,\text{J}$ is inside the 2 % tolerance at 0,8 %), worked example $120\,\text{J}$ (rounding reason correct), exit ticket $3{,}8\,\text{kJ}$.
- sim.js equation of motion: a bead on $y = Ax^2/2$, with friction entering as a generalised force $-\mu m g\,\mathrm{sgn}(u)\sqrt{1+h'^2}$, which is correct. Thermal energy is the friction work $\int \mu m g v\,dt$. The three energies are computed separately, so the constant sum is a result, as the model and calc boxes say. Both boxes state the limits (no air resistance, constant friction per metre).
- simState holds Ep, Ek, Eth and Ekok. Largest-remainder rounding makes the parts add up to the total. The slider steps reach every suggested time and $h_0 = 2{,}0\,\text{m}$. Kitka and $h_0$ are locked, so each experiment varies only $t$.
- The sailyminen figure is to scale as it claims ($0{,}16\,\text{px/J}$, every segment checked). The four option figures of pred-1 match their texts.
- Exactly one correct option in kertaus, pred-1, pred-2, exp-1, exp-2, virhe, check-1 and check-kitka. Every distractor's feedback names the actual mechanism.
- Definitions follow the guardrails and FY2 scope: lämpö is energy in transfer (net, from warmer to colder), lämpöenergia is MAOL's FY2 word, and the isolated system matches the glossary. No $E_\text{k}$ or $E_\text{p}$ expressions, no W = Fs and no first law appear, so the lesson stays out of FY3/FY4 content.
- Conditions are stated where the law is used (isolated system in the example, data task and checks). The worked example solves symbolically before substituting.
- Hash was the same at start and end.
