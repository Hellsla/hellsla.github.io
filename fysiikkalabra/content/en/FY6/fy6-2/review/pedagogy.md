VERDICT: PASS
CONTENT-HASH: f918f52ae17e3576

## Blocking

## Polish
- lesson.md (worked example, Result) — the relative error limits "2 % and 0.67 %" are computed from the rounded limits (0.03 V, 0.010 V), while the substitution gave 0.0275 V and 0.0095 V (1.8 % and 0.63 %). A student who divides the numbers just calculated gets different values — fix: add "(from the rounded error limits)".
- inquiry.json `koe-3` (optional) — the measuring range is a slot goal (clarification), and the only hands-on work on OL and resolution is in an optional experiment. The error-bands figure and the exit ticket carry it, but the experiment could be marked "recommended" or its OL step moved into koe-2 — fix: keep it, but say in the `harjoitukset`/`pohdi` text that the range experiment is worth doing.
- inquiry.json `ennuste-2` prompt — the resistance values (10 MΩ, "very small") are handed to the student in the prompt, so the prediction is half deduction. That is acceptable (it is the argument the student must make), but the first option's feedback already says "only 1.50 V" before the student has seen the parallel case in their own table — fix: optional wording "in parallel the model gives...".
- inquiry.json `ennuste-1` — no prediction on the ammeter wrongly in parallel, although the experiment tries it and the "lamp goes out" outcome is a surprise worth arguing about — fix: optional third prediction or a one-line prompt in koe-1 asking for a guess before trying it.
- lesson.md "Formula" — the term "error limit" is used for the manufacturer's limit and the whole page keeps it apart from "uncertainty"; consistent, but "digits" in "2 digits" could be glossed once as "steps of the last digit" in the table caption.

## Checked
- Path: prior lesson (current, voltage) plus resolution from fy6-0-type measuring chapter; opening question answered in the conclusion `explain` and the Key idea; goals (connection, multimeter, range, effect of the meter) all covered.
- Predictions refutable by the model: koe-1 gives 97.8 mA in both series places, koe-2 gives 4.50 V in series and 1.50 V in parallel; each wrong option's feedback repairs its misconception.
- Variable control: connection varied, selector and batteries locked; koe-3 varies the range only.
- Simulation (390 and 1280 px captures): circuit, meter, selector, jacks, readout and lamp state legible; the text sits behind its named boxes; wide layout puts sim beside the experiment.
- Numbers consistent (4.5 V / 46 Ω = 97.8 mA; OL for the resistor on 2 V).
- Worked example staged one step per stage; error-spotting item has real distractors; the transfer task has three hints and common-mistake feedback.
- Tarkista: check 1 concept with misconception distractors, check 2 calculation, check 3 explain with observable criteria matching the question.
- Exit ticket tests OL and the error limit, the core ideas.
- Workload: two predictions, two core experiments, one optional; one lesson.
- Figures (hero, connections, multimeter, wrong, error-bands) are described in text for readers who cannot see them without giving the answer; no wall of text.
