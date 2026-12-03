VERDICT: PASS
CONTENT-HASH: 4e1f304c8b9ee4d2

# Science audit fy2-6 (en): full, round 1
The hash was the same at the start and the end. No Critical or Major findings.

## Parity with fi (programmatic)
- inquiry.json and exercises.json: activity ids and order are identical. Every `answer`, `tolerance`, mistake `value`, `correct` flag, `level`, `core`, `figure` and `lookup` equals fi. The only differences are translated row labels in the data tables; all numeric cells are equal.
- The set of numbers in every text string of inquiry.json and exercises.json equals fi (0 differences).
- In solutions.md (23 sections) and lesson.md prose, the number multisets equal fi section by section. exit-ticket.json has 1 item, as in fi.

## Blocking
(none)

## Polish
- [Minor, C] inquiry.json tarkistus-3 model: "Neither can be adjusted quickly". The same point as in fi: wind output can be cut quickly. Fix: "Neither can raise its output quickly".
- [Minor] inquiry.json siirto and data-yksikko: the rounding reason "three significant figures like the power 1600 MW" (P7 makes 1600 four figures). Fix as in fi.
- [Minor] lesson.md Summary: "becomes waste heat", while the Key idea says "ends up as heat in the surroundings". Fix: use the same wording in both.

## Checked
- I read the wording of every choice and its feedback, the explain model answers, the numeric prompts, the mistakes and the exit ticket. The physics is the same as in fi: rated against average power, controllable, weather-dependent and base load, E = P·t, "renewable ≠ always available".
- The terms "rated power", "average power", "base load" and "controllable" are used the same way throughout.
- The worked example, the Reasonableness step and the Summary agree with the theory.
- Exactly one correct option in each choice item.
- The recomputed values (see the fi audit) apply unchanged, because every number equals fi.

## Scores
1 Physics and mathematical correctness **5**: exact numeric parity with fi and faithful physics wording; only minor imprecision.
6 (data and models) **4**: same as fi; real data is sourced and invented data is labelled.
