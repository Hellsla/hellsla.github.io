VERDICT: PASS
CONTENT-HASH: 41c3567558316fb3

## Blocking

## Polish
- inquiry.json pred-2 prompt — "Miten pallojen nopeudet vertautuvat toisiinsa" is hard for S2 readers — "Kumpi pallo on nopeampi, vai ovatko nopeudet samat, kun pudotuksen alusta on kulunut $3{,}0\,\text{s}$?"
- inquiry.json simulaatio `calc` — "rajanopeus" is explained in one sentence, but "keskimäärin" and "lähestyy" are not — add a short example, e.g. "ilma ei anna pallon nopeuden kasvaa tämän yli".
- inquiry.json pred-1 — the prompt already gives $10\,\text{m/s}$ at $1{,}0\,\text{s}$, so the options differ only in how the speed grows; this works as a model prediction. Ask the student to give a reason ("justify" is on), not only to pick.
- inquiry.json exp-1 — in a vacuum the sim only computes $v = g\,t$, so it cannot refute the prediction. The conclusion's model answer says this honestly. Optionally add one line to the exp-1 intro saying the real evidence is the Moon experiment.
- lesson.md Yleinen virhekäsitys — "samankokoisista kappaleista kevyttä" is heavy. Split it: "Ilmanvastus hidastaa kevyttä kappaletta enemmän. Tämä pätee, kun kappaleet ovat yhtä isoja."

## Checked
- Path: hook, then retrieval ($s : t$), then predictions, then three experiments, then theory, then example, then checks. It follows from fy1-5 and reaches both slot goals: the linear model $v = g\,t$ and mass in free fall.
- The opening question is answered only after the commitment (pred-1 and pred-2 are revealed after at least 3 rows). The hero shows the Moon result but not the reason, and the hook already states the fact.
- Variable control is right: exp-1 varies only $t$, exp-2 only $m_\text{B}$ with air off, exp-3 only $m_\text{B}$ with air on and equal sizes. The 390 and 1280 px captures show locked controls marked "(vakio)".
- Exp-3 can refute: air and mass give real differences. I checked the model answer ($10{,}5$ and $37{,}5\,\text{m/s}$ at $4\,\text{s}$) against the quadratic-drag spec and it holds.
- Each option's feedback repairs its own misconception, and the numeric mistakes (19,6, 29,4, 22,2, 11,0) are real slips. The error-spotting task targets "g is a speed".
- The worked example has seven stages, one step each, symbols first, unit conversion explained, significant figures and a reasonableness check. It does not repeat the exercises' contexts.
- Figures: the free-fall figure at 390 px is legible and to scale. Colour is paired with labels. The check-1 figures duplicate their option text, which is fine. The lab at 1280 px puts the sim beside the experiments, with usage, model and calculation behind closed boxes.
- Phone: the sim, controls and table fit at 390 px, and nothing is clipped in the captures I opened.
- Finnish: case after number and unit is correct ($3{,}0\,\text{s}$:n), and glossary terms are used consistently. The level is mostly suitable for S2, apart from the items above.
- Workload: one lesson. The optional items (data, reflect, error-spotting, transfer) can be skipped. Exit ticket: $g$ on the Moon with a ratio to Earth tests the core idea.
