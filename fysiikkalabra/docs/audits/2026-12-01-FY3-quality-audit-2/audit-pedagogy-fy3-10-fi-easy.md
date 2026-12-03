VERDICT: FAIL
CONTENT-HASH: 8cf08d2cce01091f

## Blocking
- lessons/FY3/fy3-10/figures.py:47 (`helium_air`, "helium-ilma"; capture fy3-10-fig-2-390.png) — the caption and aria-label say both balloons hold the same number of particles, but the capture shows about 7 helium dots and about 10 air dots (the scatter is asked for 12 each, but the minimum spacing and the `ins` filter drop a different number per balloon). The picture contradicts the lesson's central claim and feeds the misconception "more air particles in the air balloon" (Major, A) — fix: draw an equal, explicit count in both (for example 8 and 8) and test it in figures.py.

## Polish
- inquiry.json `pred-1` (Minor) — it is placed in Tutki after `punnitus-vertailu`, whose correct feedback already states "yhtä monta moolia". It is recall, not a prediction. The real misconception (heavy gas, more or fewer particles) gets no committed prediction before the weighing; the first prediction in Ennusta (`pred-n`) is the less central one. Move a balloon prediction into Ennusta before `punnitus`, and keep `pred-1` only as the reflect step.
- inquiry.json `punnitus` (Minor) — the mole and molar mass are met first in two sentences of a data task; theory comes in a later stage. Add one line "1 mol = aina sama hiukkasmäärä" next to the table, with the unit rule g ÷ (g/mol) = mol, in plain words for S2 students.
- lesson.md:133 (Minor, fi-easy) — "Kelvinlämpötila on suoraan verrannollinen hiukkasten keskimääräiseen liike-energiaan" brings in E_k, which is FY4 scope, and "vuorovaikutusten energiaa" is heavy for easy Finnish. Write "Mitä korkeampi lämpötila, sitä nopeammin hiukkaset liikkuvat." and drop the interaction-energy sentence.
- Workload (Minor) — Tutki has nine items (two data tasks, a choice, a prediction, the simulation, two timed experiments with 2 s averaging, a table, a calculation, an explain) before theory, example, 20 exercises and checks. This is more than an hour. Make `taulukko` or `laske-r` optional.
- lesson.md:207 vs inquiry `punnitus` (Minor) — the example uses n = 0,2073 mol and the weighing 0,2075 mol for the same helium balloon. Use the same value, 0,2075 mol (or state the rounding).

## Checked
- Hook, retrieval, `pred-n` and `exp-1`/`exp-2`: the measurement emerges from counted hits, and the experiment can refute the prediction; locks and `min` are sensible.
- Wrong-option feedback in `pred-n`, `punnitus-vertailu`, `check-1` and `check-c2` repairs the misconception and does not just restate the answer.
- All numeric answers and mistake values (`laske-r`, `siirto`, `virhe`, `check-2`, the exit ticket) recomputed; they are correct.
- The worked example has seven stages and symbolic-first solving; the solutions follow the seven-step shape.
- The simulation at 390 px: the controls and the readout are legible, and the explanations are behind closed boxes.
- The `sim-spec` hides the prediction formula, so the student has to find the dependence.
- Not judged: the exercise set (reviewed apart).

## Scores
- 2 Conceptual clarity: 3 — good model and error feedback, but the figure contradicts the claim (Major) and the mole concept is introduced thinly.
- 3 Pedagogical effectiveness: 3 — a strong investigation, but the central question has no committed prediction and the workload is high (Major/Minor).
- 4 Exercise quality and variety (inquiry tasks and exit ticket): 4 — varied tasks with specific mistake feedback; the exit ticket tests calculation, not the core idea (Minor).
- 5 YO readiness: 4 — unit conversions, kelvin and `p ∝ NT/V` are well practised.
- 6 Experimental reasoning and data analysis: 4 — noisy averages, model versus measurement, and a `pV/(NT)` table; the V dependence is only read from a table (Minor).
