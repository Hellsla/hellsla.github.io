VERDICT: PASS
CONTENT-HASH: be064ec846c26a0c

## Blocking

## Polish
- lesson.md:192 — "Yhden silmukan piirissä on kaksi vastusta. Laki antaa silloin …" reads as if every one-loop circuit had two resistors — "Kun yhden silmukan piirissä on kaksi vastusta, laki antaa …".
- inquiry.json johtopaatos model — "Virtaa ei katoa eikä synny" (left from round 1) — "Varausta ei katoa eikä synny", as at lesson.md:110.

## Checked
- Round 1 findings fixed. Line 168 "kaksi silmukkaa, jotka kulkevat lähteen kautta" is right: the third loop, R2–R3, has no source in it. Line 200 now compares magnitudes, which is right and agrees with the figure's signed +9,0/−3,0/−6,0 V and with ΣΔV = 0.
- My own script recomputed the sim start state (I1 0,30 A, U1 3,0 V, V_B 6,0 V, I2 0,20 A, I3 0,10 A), koe-1 at R3 30/60/120 Ω (I2 + I3 = I1), koe-3 (V_A 3,0 V, V_F −6,0 V), and the worked example (V_B 6,0 V, I3 0,20 A). All agree with lesson-answers.py.
- siirto 1,92 mV, given as 1,9 mV; its mistakes 192 and 1920 mV; the 48 V/25 000 check. tarkistus-2 3,0 V with mistakes 15 and 9. Kertaus 2,0 mA and its distractors. Exit ticket 0,15 A and 3,5 V.
- Each choice item has exactly one correct option; the distractor feedback is right, including the 0,45 A > 0,30 A argument in Etsi virhe.
- Each experiment isolates its varied parameter, its values are within the slider ranges, and the measured keys are in simState.
- sim.js implements the stated model: potentials relative to the minus pole, a reference shift moves them all equally, the graph path is F→A→R1→B→R2→E→F. The model box states its limits.
- The potential graph's vertical axis is to scale (20 px/V).
- Definitions and causality (charge conservation, energy to internal energy that leaves as heat) match the glossary and the guardrails. The bird section is consistent with siirto. Within FY6 scope.
- Hash checked at the start and the end: unchanged.
