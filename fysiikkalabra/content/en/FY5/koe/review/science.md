VERDICT: PASS
CONTENT-HASH: 32cfcd7a18dfa511

## Blocking

## Polish
- tasks.json, fy5-k1 h: the task does not say that the loudspeakers are identical; the faint sound depends on nearly equal amplitudes. Say "Two identical loudspeakers". (Carried over.)
- solutions.md, fy5-k6 d: "as long as the echo still stands out clearly" can be read as a condition, not as the upper limit of the distance. Say "as long as possible while the echo still stands out clearly". (Carried over.)
- solutions.md, fy5-k6, also accepted: a graph with t against 2d has the slope 1/v, but part b asks for a graph whose slope is the speed of sound. Keep the acceptance, or say in the task that the speed is obtained from the slope. (Carried over.)

## Checked
- Delta review: the version before commit c8e480ef46 has exactly the hash that passed last time; since then one line of figures.py changed.
- That line moves the label T under the time axis of option B in fy5-k1-osc 7 units down; curves, axes, ticks and the other labels are the same.
- Figure rendered from the current code: T and 2T still belong to their ticks at one and two periods; x is a cosine, so C (minus sine) is the only right v(t).
- tasks.json, solutions.md and answers.py are unchanged, so the numbers were not recomputed; the previous full review covers them.
- Hash the same at the start and the end.
