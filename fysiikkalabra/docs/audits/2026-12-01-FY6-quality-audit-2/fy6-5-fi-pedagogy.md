VERDICT: PASS
CONTENT-HASH: e32cb3f3905b9185

## Blocking
(none; no Critical finding)

## Polish
1. **Major** — `exercises/exercises.json` fy6-5-L3-04 (and `lesson.md` Kaava section) — the lesson applies the voltage law only to a one-loop circuit and uses the current sign rule only (ΔV = −RI along the current). Nothing shows how to set up two loop equations plus a junction equation for a branched circuit with two sources, and nothing says what ΔV is when the loop goes against the current. L3-04 asks for exactly that, and the packet's goals include branching circuits. Proposed fix: add one short `pysahdy` or a line in the Kaava section ("against the current ΔV = +RI; choose a loop direction and keep it") and a worked example of the two-loop equations. Keep L3-04 only if the chapter teaches this.
2. **Minor** — `inquiry.json` activity `siirto` and `lesson.md` "Lintu johdolla" — the bird's own current is never computed. The text says the current is "häviävän pieni", and siirto ends at 1,9 mV. The optional retrieval item has the 2 kΩ body, so the hook is not closed with a number. Fix: add a closing line to the solution, e.g. 1,9 mV : 2,0 kΩ ≈ 1 µA, so the "tiny current" claim is a result.
3. **Minor** — `inquiry.json` koe-1/koe-2 — the sim computes the same formulas the prediction is about (sim-spec.md), so the experiments confirm the model rather than let the result emerge. The data is honestly labelled "mallin arvot". The chapter has no real measurement (the course's "Kokeellisuus" goal) and no uncertainty. Fix: link a TVT measurement guide for the current junction, or add one line saying a real meter would show a slightly different sum.
4. **Minor** — `inquiry.json` ennuste-2 — the prompt says B and C are "vastuksen R1 jälkeen" and the first distractor ("pienenee tasaisesti") is weak, so the right answer is guessable. Fix: drop the B/C hint from the prompt and make a distractor from the misconception that potential falls at every junction.
5. **Minor** — `exercises.json` L2-08 and L3-02 echo the lesson's example (a main current, a divided one, R = 20/30/60 Ω). The example and L2-08 are both "main-line current known, find a branch". Fix: change L2-08's values and context.

## Checked
- Opening question is answered in "Lintu johdolla"; the path from the prerequisites is followable and stays in the slot's goals.
- Both predictions can be refuted by koe-1 and koe-2; locking and varying are sensible; option feedback repairs the misconceptions.
- The example is staged, one step per stage. Its solution starts from the basic law and checks both Kirchhoff laws.
- The "virta kuluu" misconception is met three times (text, check 1, L1-06 and L1-07).
- Workload fits one lesson because retrieval, koe-3, reflect and check 3 are optional; the exercise set is heavy but its core is marked.
- Check 2 (nollakohta) and the explain criteria are observable and match what the question asks.
- Finnish reads clearly; terms match the glossary.

## Scores
- 2 Conceptual clarity: 4 — current conservation and potential are well explained; the loop sign rule and the multi-loop setup are missing (finding 1).
- 3 Pedagogical effectiveness: 4 — predictions are refutable and the bird frames the chapter; the experiments are formula-driven (finding 3).
- 4 Exercise quality and variety: 4 — good spread of word, graph, data and error tasks; L3-04 outruns the lesson and two tasks echo the example (findings 1, 5).
- 5 YO readiness: 4 — L3-05 (data, model) and L3-04 are independent application; the loop-equation skill is practised only once.
- 6 Experimental reasoning: 4 — variables are controlled and values labelled as model; there is no real measurement or uncertainty (finding 3).
