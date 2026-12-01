VERDICT: PASS
CONTENT-HASH: 546aacc248044ff7

## Blocking
(none)

## Polish
- lesson.md "Fitting" section and worked example, e.g. `0.6931 : 0.004564` and `550 MBq : 4` — a colon as division sign is Finnish usage and unclear in English — write `\div` or a fraction.
- lesson.md fit model `y = A e^{-Ct} + B` — the fit's `A` shares its letter with activity `A`; the text warns about it, but a student may still confuse them in the same page — rename the fit coefficient (for example `a`) or repeat the warning in the task hint.
- inquiry.json `ennuste-2` — `reveal.after` is only `koe-3`, yet its feedback quotes the `20`-nucleus results of `koe-2`; a student who does only `koe-3` reads numbers never seen — require `koe-2` too, or word the feedback so it stands on `koe-3` plus the student's own `koe-2` table.
- exit-ticket.json — both questions test calculation and the role of `B`; the lesson's core idea (random single nucleus, no memory, same fraction) is not asked — swap the first question for "a nucleus has survived two half-lives; how likely is it to decay in the next one?" or add it.
- inquiry.json `hook` — gives the 740 / 370 / 185 MBq halving before the student commits, so the prediction later tests only the second halving; acceptable, but the hook could give only the first two values.

## Checked
- Path: prerequisite beta-decay recall (optional), hook, two predictions, three experiments, theory, example, fit task: follows the slot's three goals and nothing more; workload fits one lesson since retrieval, error-spotting and third check are optional.
- Predictions are arguable before evidence (including the "all gone after two half-lives" and "nuclei trigger each other" misconceptions); each wrong option's feedback cites the model values that refute it, gated by the experiments; seeded random draws can really refute them.
- Simulation: result emerges from drawn decay times, not a plotted formula; variable control is clean (one varied quantity each, others locked); model values are called model values; the lead text, controls and boxes read well at 390 px, and the experiment sits beside the simulation at 1280 px.
- Worked example has seven one-step stages; unit step, principle and reasonableness are present; it does not repeat an inquiry task.
- Fit task: simulated data have a source note, copyable table, three progressive hints, misconception-based wrong values (1/C, C, no B, literature value).
- Tarkista: the concept check has real distractors (due, 1/16, proven stable); the graph task has a mistake feedback for the quarter reading; the explain task has observable criteria and a model answer; figures are needed to answer and have descriptions without the answer.
- Common misconception and summary sections are present; paragraphs are short.
- Language: English terms consistent with the glossary; numbers with units are in LaTeX.
- Exercises were not judged here (own review).
