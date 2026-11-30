VERDICT: PASS
CONTENT-HASH: f4b7d6175c40087d

## Blocking

## Polish
- exit-ticket.json:7: a full stop is left after the display block (`\end{aligned}$$.`). Fix: remove the stray "." or put the sentence's end inside the formula.
- inquiry.json `siirto`: with `tolerance` 0.02, the answer 1,9 mV that the solution gives (two significant figures) is only just inside the tolerance if the tolerance is absolute. Fix: check that the student's rounded answer 1,9 is accepted (Yritä ensin ±2 % of 1,92 = 0,038 covers it).
- lesson.md:133 and :171: "Johtimen resistanssi on niin pieni, että sen jännite jätetään huomiotta" sits next to the bird section, which computes that small voltage (about 2 mV). This is consistent (small, not zero), but one clause such as "piirikaavion johtimissa" at :133 would keep a student from reading the two as contradicting each other.

## Checked
- One script recomputed every number from the task data with my own formulas and printed them beside lesson-answers.py: sim state (R23 = 20 Ω, I1 = 0,30 A, U1 = 3,0 V, U23 = 6,0 V, I2/I3 = 0,20/0,10 A), the koe-1 rows for R3 = 30, 60 and 120 Ω, koe-3 (V_A = 3,0 V, V_F = −6,0 V), the worked example (V_B = 6,0 V, I3 = 0,20 A), Etsi virhe (sum 0,45 A > 0,30 A), siirto (1,92 mV; mistakes 192 and 1920 mV), tarkistus-2 (3,0 V; 15 and 9 V), kertaus (2,0 mA) and the exit ticket (0,15 A; 3,5 V). They all agree.
- Definitions: the current law follows from conservation of charge (with the steady-state condition stated); potential is relative to a chosen reference point; voltage is a potential difference that does not depend on that choice. These agree with the glossary.
- Model conditions are stated where they are used: ideal source, wires with no resistance, constant resistances, and an ideal voltmeter (sim `model` box).
- Energy wording follows the guardrail ("sisäenergiaksi … siirtyy lämpönä"). "Lämmöksi" appears only in a wrong option.
- Bird: the bird is modelled as a parallel branch across a wire segment of tiny resistance. The danger case (touching another conductor or the pylon) and the arc-flash warning for people are both given.
- Potential graph (fig. 6): the vertical scale really is to scale (20 px/V, 0/3/6/9 V), with the rise and falls at U, R1 and R2. The sim's graph path and its probe ring match the circuit.
- sim.js uses the lesson's model. simState gives every measured key (I1–I3, Vp, VA, VB, VF, U1). With ground B every potential shifts by −U23, and the axis range ±13 V covers U ≤ 12 V.
- Experiments: koe-1 locks U, R1 and R2 and varies R3 (30, 60 and 120 Ω can be set with the 5 Ω steps); koe-2 locks the circuit and the ground and varies the probe; koe-3 locks the circuit and the probe and varies the ground. Each isolates its variable.
- Predictions, Etsi virhe and tarkistus-1: exactly one option is correct, and each distractor's feedback names the actual error.
- The figures' numbers (junction arrow widths 0,30/0,20/0,10, circuit potentials, IEC source polarity) agree with the text. The prediction figure circuit-q does not give away the answer.
