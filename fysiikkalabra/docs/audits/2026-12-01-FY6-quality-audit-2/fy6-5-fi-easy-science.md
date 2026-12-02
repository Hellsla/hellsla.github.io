VERDICT: PASS
CONTENT-HASH: f4b7d6175c40087d

## Blocking

## Polish
- inquiry.json:325 (johtopaatos model): "Virtaa ei katoa eikä synny" names the current as the thing that is conserved, and that is close to the "virta kuluu" picture the lesson removes. Minor, C/B-borderline. Fix: "Varausta ei katoa eikä synny, joten virtojen summa säilyy."
- inquiry.json:28 (kertaus): the hypothetical "linnun kehon yli olisi jännite 4,0 V" is about 2000 times the bird's real millivolt voltage worked out later. Minor. Fix: mark it plainly as a made-up Ohm's-law value, for example "Jos linnun yli olisi…", or use a body touching two different wires.
- inquiry.json:98 (ennuste-2 correct option): "muuttuu vain vastusten kohdalla" is true for the order A→F the prompt gives. Read back to front (F→A), the reading also jumps at the source. Minor. Fix: "vain vastusten (ja lähteen) kohdalla".
- lesson.md:171 / hook: power lines carry alternating current, while the chapter's model is DC. U = RI for the wire segment works for the instantaneous values, so this is a fair simplification (C). An optional half-clause would head off the question.

## Checked
- One script with my own formulas gave the same numbers as the lesson in every case: figure/sim circuit (0,30 A; 3,0/6,0 V; 0,20/0,10 A), worked example (R23 = 20 Ω, V_B = 6,0 V, I3 = 0,20 A), koe-1 rows at R3 = 30/60/120 Ω (I2 + I3 = I1 exactly), koe-3 with ground B (V_A = 3, V_F = −6, U1 = 3 V), pred-1, virhe (0,45 A > 0,30 A), kertaus and its three distractor values, siirto 1,92 mV with mistakes 192 and 1920 mV, the 48 V/km check, tarkistus-2 (3,0; mistakes 15 and 9), exit ticket (0,15 A; 3,5 V), pysähdy boxes.
- Potential graph is to scale as its label says (20 px/V on both levels); its loop F→A→R1→B→R2→E→F matches the circuit figure's point labels.
- Junction arrows are 3:2:1 as captioned. Prediction figures (junction-q, circuit-q) do not give the answers away.
- sim.js uses the lesson's model (R23, I1, U1, U2 = U3 = U − U1). The ground shift is the same for every point. simState provides I1, I2, I3, Vp, VA, VB, VF and U1 for all three experiments. Locked parameters isolate the varied one.
- The model box states an ideal source, ideal wires and an ideal voltmeter, and calls the values model values.
- Each prediction and choice has exactly one correct option, every distractor is wrong, and each feedback gives the right reason.
- Definitions (potential, nollakohta, both laws with "kun virrat pysyvät vakioina") agree with the glossary.
- Energy wording follows P1 (sisäenergiaksi, siirtyy lämpönä). "lämmöksi" appears only in a wrong option.
- Bird causality: parallel branch, mV voltage, negligible current; the arc-flash safety note is correct.
- Exercises were not judged; they are reviewed separately.

## Scores
- Dimension 1 (physics accuracy): 5. No error or missing condition found, and every number recomputes.
- Dimension 6, physics (internal consistency): 5. Theory, summary, figures, sim, feedback and model answers agree.
- Findings: all four are Minor (C or wording); none is Critical or Major.
