VERDICT: FAIL
CONTENT-HASH: 1486e60c2f055208

## Blocking
- lesson.md:70 — A (definition): "Kuvan piirissä on kaksi silmukkaa." The lesson defines a silmukka as any closed path in the circuit, the same as the glossary, and under that definition the circuit has three: R2–R3 (the path around the two branches, which has no source) is a loop too, and its ΣΔV = 6,0 V − 6,0 V = 0 is the reason the parallel branches have the same voltage. — Fix: write "Kuvan piirissä on kaksi silmukkaa, jotka kulkevat lähteen kautta". Optionally add one sentence: in the loop R2–R3 the two branch voltages cancel, so the branches have the same voltage.
- lesson.md:102 — A (sign, internal consistency): "Lähteen nousu $+9{,}0$ V on yhtä suuri kuin vastusten laskujen $-3{,}0$ V ja $-6{,}0$ V summa". Read literally this says +9,0 V = −9,0 V, which contradicts the signed ΣΔV = 0 the Kaava section teaches. — Fix: "Lähteen nousu $+9{,}0$ V ja vastusten laskut $-3{,}0$ V ja $-6{,}0$ V ovat yhteensä nolla" (or compare magnitudes without signs: "laskujen 3,0 V ja 6,0 V summa").

## Polish
- inquiry.json johtopaatos model — "Virtaa ei katoa eikä synny": better "Varausta ei katoa eikä synny", which matches the theory section at lesson.md:110.
- inquiry.json simulaatio/koe-1 — the sim only evaluates the formulas the predictions test, so the result does not emerge from the model. This is acceptable for a circuit-law chapter, and the model box says the numbers are model values.
- inquiry.json ennuste-2 prompt — D and E are named only in the figure. One phrase on where they are ("haarojen alapäissä") would help a student reading the prompt alone.

## Checked
- One script recomputed every number: sim start state (R23 20 Ω, I1 0,30 A, U1 3,0 V, branch voltage 6,0 V, I2 0,20 A, I3 0,10 A), koe-1 at R3 = 30, 60 and 120 Ω (I2 + I3 = I1 in every row), the worked example (V_B 6,0 V, I3 0,20 A), ennuste-1, the virhe sum 0,45 A, siirto 1,92 mV and its mistakes (192 and 1920 mV), the 48 V / 25 000 check, tarkistus-2 (3,0 V, minus pole −6,0 V), kertaus 2,0 mA and the exit ticket (0,15 A, 3,5 V). All match.
- sim.js: solve() implements the stated model. The potentials are A = U, B = C = U − U1, D = E = F = 0, and moving the reference point shifts all of them equally. The graph path F→A→R1→B→R2→E→F and the probe positions (C drawn at B's place, D at E's) are right. Slider ranges match sim-spec. simState has I1, I2, I3, Vp, VA, VB, VF and U1.
- Each experiment's setup isolates its varied parameter: koe-1 R3 (values within the 10–120 slider range), koe-2 the probe point, koe-3 the reference point (U1 stays the same).
- Every choice item has exactly one correct option, and every distractor's feedback is correct.
- The model box and the theory say the conditions: ideal source, ideal wires, a voltmeter that takes no current.
- The bird explanation: a parallel path with a millivolt voltage, a danger only on contact with a different potential, and the arc warning for people.
- Wording follows the guardrails ("muuttuu sisäenergiaksi, joka siirtyy lämpönä"), and the content stays within the FY6 scope.
- Hash checked at the start and the end: unchanged.
