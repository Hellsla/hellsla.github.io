VERDICT: PASS
CONTENT-HASH: 9d5769fca08bd111

## Blocking
(none)

## Polish
- inquiry.json `simulaatio.text` — the visible lead is about 45 words (CLAUDE.md "Lesson page" 4: at most 30), and at 390 px it stands as a block under the controls — cut it to one sentence ("Kaksi vaunua törmää ilmatyynyradalla. Pylväät näyttävät liikemäärän ja energian.") and leave the rest in `howto`.
- lesson.md, section Kimmoisa törmäys — "Kun tunnetaan toisen kappaleen nopeus törmäyksen jälkeen, toinen nopeus saadaan liikemäärän säilymislaista. Vertaamalla liike-energioita nähdään, oliko törmäys kimmoisa." is vague, and the student gets no tool for unequal masses in an elastic collision (exp-2 shows the values but the theory never says how to get them) — say plainly that the elastic case with unequal masses is read from the simulation or the data in this chapter, or give the one-line check.
- lesson.md (Yleinen virhekäsitys), check-3 model, inquiry `virhe` — "pallot olisivat savea" should be "pallot olisivat savesta" or "savipalloja"; "Korotetaan ensimmäinen ehto toiseen potenssiin" is heavy for an S2 reader: "Ensimmäisen ehdon molemmat puolet korotetaan neliöön."
- Hero figure — the caption/aria say the cue ball has stopped and the red ball is racing, but the capture shows both balls near the same point with only short motion lines; strengthen the contrast (faint trail behind the stopped ball, longer lines behind the red one).
- pred-2 prompt says "Sitten jousi palauttaa kaiken energian. Siksi liike-energia on … yhtä suuri" — it defines "kimmoisa" fully, which is right, but the pred-3 distractor figures show arrows of equal length for "yhtä nopeasti"; check that the arrow lengths in opt-fast1 and opt-only2 are drawn to scale so the figure itself does not mislead.

## Checked
- Path: prerequisites (impulse, energy) retrieved optionally; Newton 3 → conservation derivation precedes the formulas; the opening question is answered only in the theory, after the hook, predictions and experiments.
- Predictions: three, each wrong option's feedback repairs a named misconception (energy conserved, momentum doubled, direction reversal, heavier moves faster); exp-1/exp-2 vary only m2 with the rest locked, `min` 2, and the data (p constant, Ek 0,029–0,048 J) can refute the predictions.
- Simulation is a model whose momentum conservation emerges from the buffer forces (not written in); the energy bar with Ek, Ep and Esis makes "where the energy went" visible; the model's simplifications are stated in `model`.
- Worked example: seven stages, one step each, sign convention and the condition for conservation stated; the reasonableness check includes energy.
- Figures are legible at 390 px and sit by their paragraphs; colour pairs with labels (F, p, v arrows are named).
- Etsi virhe and the transfer task (boy and boat) have three progressive hints and feedback for real errors (sign, mass ratio, reference frame); numbers check out (0,025 m/s; 1,0 m/s; 0,15 m/s).
- Checks: concept (clay ball and Earth, a misconception distractor with "lämmöksi" kept as a wrong option), calculation, explain with observable criteria matching the prompt; exit ticket tests the condition for conservation and the explosion idea.
- Workload: one lesson (pred-3, exp-3, reflect, kertaus, virhe are optional); no 2D collisions, scope kept.
- Exercises not judged (own review).
