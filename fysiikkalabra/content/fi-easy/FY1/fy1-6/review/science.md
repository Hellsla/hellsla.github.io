VERDICT: PASS
CONTENT-HASH: 3086061e517b7a1a

## Blocking

## Polish
- inquiry.json exp-1 solution, Vastaus (carried over): what limits the figures is the readout's one decimal, not "aikaväli 2,0 s"; the slider times are exact.
- lesson.md:213 (carried over): "nopeus kasvaa sekunnissa 9,81 m/s …" could carry "kun ilmanvastusta ei ole" itself, not only in the pysähdy below.

## Checked
- Delta only: `"layout": "figures"` and four option figures for check 1 ("1. Käsite"). The hash was 3086061e517b7a1a (`--lang fi-easy`) at the start and at the end.
- opt-rising: the line runs from (0; 0) to (4,25 s; 41,7 m/s). Its slope is $9{,}81\,\text{m/s}^2 = g$, drawn to scale on 0–44 m/s axes. This agrees with the correct option "kulmakerroin on $g$" and with the lesson's vt-graph.
- opt-flat: a horizontal line at $20\,\text{m/s}$. It shows the misconception "constant $g$ means constant $v$", and its feedback correctly separates constant acceleration from constant speed.
- opt-curve: $v = 2{,}4\,t^2$ starts at the origin and gets steeper. Its feedback is correct: a curve would need a growing increase per second.
- opt-falling: the line falls from 40 to $4\,\text{m/s}$. Its feedback is correct: the graph is not the path, and the speed grows. The prompt asks about a body falling from rest, so taking $v$ as the speed (magnitude) is consistent with the chapter.
- All four use the same axes, and each figure shows only its option's property. No figure gives away the verdict. Exactly one option is correct.
