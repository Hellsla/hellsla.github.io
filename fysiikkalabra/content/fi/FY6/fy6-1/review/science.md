VERDICT: PASS
CONTENT-HASH: ee2807e517a7c6da

## Blocking

## Polish
- lesson.md "Yleinen virhekäsitys" — "ne alkavat liikkua kaikkialla piirissä yhtä aikaa" is stronger than the theory ("hyvin nopeasti mutta rajallisella nopeudella", "lähes heti") and check-1 ("lähes heti"). It is a fair simplification (C), but "lähes yhtä aikaa" would match the rest of the lesson.
- inquiry.json kertaus, third option feedback — "Paristoon palaa varaus, ei energia" is fine at this level. "Paristoon palaa varaus, jonka energia on jo siirtynyt lamppuun" would say it more exactly. Optional.

## Checked
- Every number recomputed in one script with my own formulas, matching lesson-answers.py and the texts: example Q = 180 C (1,8·10² C, about 1,1·10²¹ electrons); 1/e = 6,24·10¹⁸; siirto 432 kJ (mistakes 7,2 kJ and 12 000 C; 0,12 kWh); check-2 5400 C (mistakes 90 and 1350; 1,5 Ah); exit 6,0 J; exp-1 0,200 A (mistakes 20 and 5); exp-2 0,100 A.
- sim.js: I = 1,5 V·n/(m·15 Ω), with 0,05 C per dot. The counting gives exactly 20/40/60 dots with one lamp and 10/20/30 with two, at any starting phase (floats checked). Q_A = Q_B by construction, and the model box says so. The brightness √(P/1,35 W) is right: 1,35 W is the 3-cell maximum.
- Direction in the sim: the dots move against the conventional current. The arrows run + → top → right → bottom. A is before the lamps, B is on the return wire, matching howto and the pred-1 wording. An open switch stops all motion and hides the arrows.
- Model limits are stated: constant lamp resistance (unlike a real filament), wire and cell resistance neglected, electron speed exaggerated, values called model values.
- Definitions match the glossary: I = Q/t, U = E/Q, Q = Ne, e as the smallest free charge. The conventional direction and electron flow are named apart. Energy "sisäenergiaksi, joka siirtyy lämpönä" follows the guardrail. The 1,5 J per coulomb claim carries its condition (internal resistance neglected).
- Signal speed versus drift speed: the theory and check-1 give the right mechanism. Every distractor is wrong, and its feedback says why.
- Predictions, experiments and feedback: exactly one correct option each, and the values agree with the sim. Each experiment's initial and locked parameters isolate the varied one, and simState gives QA and QB.
- Etsi virhe figure: the lamp loop returns to the + side and the − terminal is left open. Only the keyed option is right. check-3: option A is correct, B uses the resistor symbol, and in C the switch sits in a dead branch.
- Figures 2, 3, 5 and 7: the current arrows run + → −, electrons the opposite way, and the IEC cell symbol has the long thin line as +.
- The photo caption's 6,3 V is visible on the capacitor. The table values are plausible magnitudes.
- Scope: within the FY6 central content "jännite ja sähkövirta tasavirtapiireissä"; Ohm's law is not used.
