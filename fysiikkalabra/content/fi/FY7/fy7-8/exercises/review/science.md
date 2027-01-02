VERDICT: PASS
CONTENT-HASH: b81b1bbc0392a06f

## Blocking
None.

## Polish
- exercises.json:362 (L2-11) — carried over: the lamp should get voltage "jatkuvasti", but a chopped primary current induces it "toistuvasti", as the feedback and solution say — "toistuvasti" would agree with them. It needs the teacher's word; the correct option is the only workable one either way.

## Checked
- L2-11, new wording "pitäisi saada": same requirement as before; only chopping the current keeps the flux changing.
- L2-11: more turns or a larger battery voltage leave the steady flux constant, so the other options stay wrong and their feedback right.
- answers.py run: every numeric answer in exercises.json is within its tolerance, and every multiple-choice task has one correct option equal to `answer`. The unchanged tasks were not re-derived in this delta.
