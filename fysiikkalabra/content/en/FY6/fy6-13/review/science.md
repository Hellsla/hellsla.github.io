VERDICT: PASS
CONTENT-HASH: 0ce459d39a665a09

## Blocking

## Polish
- lesson.md:237: "about 2 W" has one significant figure, but the reasonableness check gives "≈ 3.4 s". The diff does not touch this line, and I raised it in earlier reports. Fix: write "≈ 3 s".

## Checked
- inquiry.json tarkistus-2: the diff adds `layout: figures` and one figure per option. The four option texts, the feedback and which option is correct are all unchanged.
- opt-decay (figures.py:263): I = 1.1·e^(−t/1.6). It is greatest at t = 0 and falls more and more slowly towards zero. This matches the correct option and the qualitative charging model in the lesson. It also matches the lesson's own charging figure, where the current falls as U_C rises. The figure shows no exponential formula and no numbers, so it stays inside the scope (charging only qualitatively).
- opt-rise: I is 0 at t = 0 and rises along a straight line. This matches "zero at first and grows steadily", and the option's feedback still explains correctly why it is wrong (at the start only the resistor limits the current).
- opt-plateau: the current is constant up to t = 9.5 and then drops vertically to zero. This matches "stays constant … then stops", and the feedback still explains correctly why it is wrong (U_C grows the whole time, so U_R and I fall).
- opt-zero: the line runs along the time axis, labelled I = 0. This matches "no current passes at all", and the feedback still correctly separates charge passing through the dielectric from current in the wires.
- Each figure shows only its own option's claim: no figure adds an extra error or a second correct reading. The four share the same axes and scale (t 0–10, I 0–1.25), so they can be compared fairly, and exactly one option is still correct.
- The teacher approved the drawings (figure:fy6-13/opt-*). I judged only their physics against the option texts. I compared the 390 px captures fig-8 to fig-11 with the figures.py code.
- The diff changes no formula, model condition or answer value. The rest of the lesson is as I passed it.
- The content hash (--lang en) is 0ce459d39a665a09 at the start and at the end.
