VERDICT: PASS
CONTENT-HASH: ae1f462eff7c92a8

Audit (full) of fy6-3 Resistanssi ja Ohmin laki. Counts: Critical 0, Major 0, Minor 7.

## Blocking
(none)

## Polish
1. **Minor** — inquiry.json `koe-4` (`"optional": true`) and `johtopaatos` (`after` koe-1..3). Evidence: the goal "laskemaan johtimen resistanssin ... poikkipinta-alasta" is practised in an optional experiment with no prediction; the conclusion asks only about length, yet exit ticket q2 and `siirto` test A. Fix: make koe-4 core or add a thickness clause to the conclusion's prompt and criteria.
2. **Minor** — sim at 1280 px (`shots/fy6-3-lab-1280.png`). Evidence: with "vastus" chosen, the sliders "Langan pituus l = 1,00 m" and "Langan poikkipinta-ala" stay visible although they do nothing. Fix: grey out or hide them when `comp` is not `lanka`.
3. **Minor** — inquiry.json `virhe`. Evidence: the correct option is the longest and the only one with the value "$12\,\Omega$", so it can be picked by form. Fix: even out the lengths; let a wrong option name the number too.
4. **Minor** — inquiry.json `johtopaatos` criterion 4 / `tarkistus-3` criterion 4. Evidence: "Mainitsen, että kuparin resistiivisyys on pieni" is not asked by "Selitä miksi [paksumpia johtimia] ... " Fix: drop it or ask for the material in the prompt. Model answer "metallien pienimpiä" ignores silver in the lesson's own table: write "lähes pienin".
5. **Minor** — `ennuste-1`. Evidence: before the theory, a student with only the prerequisites has no basis to choose between "alle kaksinkertaiseksi" and "yli"; the hook only hints at a hot wire. The lamp's R(U) is a fitted formula with exponent 0,6 (`calc`), so the experiment confirms a designed model; this is stated ("mallin arvoja"). Fix: add one line to the prediction that the filament heats up, or accept it as a guess to be argued about.
6. **Minor** — lesson.md "Järkevyys" stage and exit ticket q2. Evidence: a `$$…$$` block inside a sentence in stage 7; the last sentence adds an unrelated I = U : R check; "puolet pienempi pituus puolittaa" is ambiguous. Fix: split the stage into two paragraphs; write "puolitettu pituus puolittaa resistanssin".
7. **Minor** — inquiry.json `kertaus` option 3 feedback. Evidence: "joten varaus on $Q = It$, joten $Q = …$" (doubled "joten"). Fix: "Virta on $I = Q : t$, joten $Q = It = …$".

## Checked
- Path: kertaus (Q = It) → hook → two predictions → sim → experiments → theory; the opening question is answered by the lesson and `pohdi`.
- Predictions can be refuted (1,4-fold current, 2,50 → 5,00 Ω); each wrong option's feedback repairs its idea.
- Variable control: koe-3 locks U and A; koe-4 locks U and L.
- Numbers in feedback (8,3 Ω, 12 Ω, 27 Ω tangent) recomputed from the model: consistent.
- Example staged, one step per stage, none repeated in the exercises.
- Figures (curves, 390 px): legible; the colour is paired with a label.
- Common misconceptions (R depends on U; current is used up) are met in the lesson and in the checks.
- Exit ticket tests the core idea (R = U : I, R = ρl : A).
- Hand-in workload fits an hour (4 experiments, 2 optional).

## Scores
- 2 Activities: 4: predictions, data and a graph the student marks; the lamp model is designed, so it is not emergent.
- 3 Lesson form: 4: staged example, figures beside their paragraphs; the "Järkevyys" stage is clumsy.
- 4 Exercises and checks: 4: misconception feedback is specific; some distractors are distinguishable by form.
- 5 Finnish: 4: correct and consistent; a few doubled clauses.
- 6 Phone: 4: captures show no clipping; the sim shows controls that do nothing for the resistor.
