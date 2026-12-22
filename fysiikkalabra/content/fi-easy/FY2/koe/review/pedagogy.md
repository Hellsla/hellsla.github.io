VERDICT: PASS
CONTENT-HASH: a0d78432c2e06091

## Blocking
None.

## Polish
- fy2-k4 e, solution: the first display equation ends in a comma and a new sentence ("Erotuksen epävarmuus ...") starts straight after it. The Finnish original reads smoothly. Rewrite so the sentence continues, or end the equation with a full stop.
- Some solution sentences are long: the Kaava and Sijoitus blocks (k3 a, k3 c, k7 c) have more than 30 tokens each. This is fine for equations. The prose sentences in k3 d and k7 d are 3 to 5 clauses long. Splitting them would help a Selkeä suomi reader.
- "säätövoima" and "perusvoima" (k1 h, k6 c, k4 d) get a gloss only once; add a short one at first use in the solutions.

## Checked
- Delta review of the changed lines only, since the version passed at 8078a7a84b1e0a43; the rest of the exam was not re-read and rests on that pass.
- Only change: tasks.json k1 j, correct option: the Sun's radiation passes "suurelta osin" (was "lähes esteettä").
- The wording is more accurate (part of sunlight is reflected or absorbed on the way). The option stays the only true one and the three distractors (blocks sunlight, warmer without the effect, ozone thinning) keep their misconceptions, so the item's demand is unchanged and the new phrase gives no extra clue that matters.
- The k1 j justification still says visible light passes almost freely. That is a claim about visible light, not all solar radiation, so it does not contradict the option.
- practice.py check FY2/koe is OK. Hash a0d78432c2e06091 matches the packet.
