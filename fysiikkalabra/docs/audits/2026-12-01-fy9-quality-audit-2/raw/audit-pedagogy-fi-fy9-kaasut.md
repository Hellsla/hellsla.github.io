VERDICT: PASS
CONTENT-HASH: c4d5780e8f5b63b7

Audit, full, round 1: fy9-kaasut (unit, fi), pedagogy. No Critical finding. Judged from the packet (unit.md, inquiry.json, teacher.md, nine Sovella tasks, solutions, answers.py). The figure bodies are omitted in the packet, so their legibility is not judged here. docs/coverage was not in the packet and is not judged.

## Critical
None.

## Major

1. **Three meanings of `W` in the Kaava section** (target: unit.md "Kaava", "Kaasun työ ja lämpövoimakone", and the Sovella tasks).
   Evidence: the kaavat line gives "kaasun tekemä laajenemistyö / kaasuun tehty puristustyö :: W = p\Delta V". The next paragraph then says "ΔU = Q + W, missä W on kaasuun tehty työ" and "silloin W = −pΔV". The `johda` block uses W for the work the machine does (`W = Q_1 − Q_2`). The tasks (`tyo`, `manta`, s1) use `W_\text{k}`, which the theory never introduces.
   Why it matters: this is the sign trap of the unit, and a student reading the theory cannot tell which W the `manta` hint "ΔU = Q − W_k" refers to.
   Fix: define `W_\text{k}` (work done by the gas) once in the theory and use it in `W_\text{k} = p\Delta V`, `ΔU = Q − W_\text{k}` and `W = Q_1 − Q_2`. Or keep the single sign convention of ΔU = Q + W and mark the machine's W separately.

2. **The opening question is never committed to** (target: inquiry.json `hook`, `lt-1`…`lt-6`).
   Evidence: the hook asks "Mitä mittari näyttää aamulla…" and has no answer step. The "Ennusta" stage holds six retrieval questions (lumikengät, putki ja allas and so on). These test recall, not a prediction that the evidence can refute. The answer sits in the theory text ("Mittari näyttää enää noin 185 kPa").
   Why it matters: the topic allows a numeric prediction. The student guesses, then the Ydinajatus calculation tests the guess, and `lt-4` (the Celsius ratio) already prepares it.
   Fix: make the hook's estimate a committed choice (for example "yli 20 % pienempi / noin 14 % / ei muutu") that the Ydinajatus paragraph resolves. Move the six items under "Lisää ennusteita" or label them as a diagnostic.

3. **Two Sovella tasks repeat guided inquiry tasks** (target: tasks.json s8 and s9; inquiry.json `aineisto` and `tyo`).
   Evidence: s8a uses the same figure `fy3-10/pt-suorat` and asks for "kaasun A ainemäärä", answer 0,0602 mol, as `aineisto` (0,06017 mol). s9a uses `fy3-11/pv-isobaari` with 250 kPa and 1,0→4,0 l, answer 750 J, as `tyo` (750 J).
   Why it matters: a student who did the stages answers from memory. This is not independent application, and s8 and s9 are the least demanding tasks (known figure, standard steps, no unfamiliar situation).
   Fix: give s8 and s9 their own data, or change their first parts. For s8, ask about the gas amounts and the direction of the extrapolation, which `aineisto` skips. For s9, ask for ΔU from c and d, or use a different state.

4. **Rubric points for something the question does not ask** (target: s5b and s3d).
   Evidence (s5b): the question is "Nimeä… virhelähteet ja kerro, mihin suuntaan kukin muuttaa tulosta". The rubric gives `uncertainty` 2 points for sizes: "10 kPa pienempi ylipaine antaisi 27 g/mol". Evidence (s3d): the question asks how the line and the zero estimate change. The rubric gives 2 points for "noin 11 K".
   Why it matters: a student who answers the question as set cannot get full marks.
   Fix: add the request to the question ("Arvioi vaikutuksen suuruus laskemalla"; "kuinka paljon nollakohta siirtyy"), or move the magnitude to "hyväksytään myös" and the points to the direction.

## Minor

1. **Worked example in Ydinajatus is not staged** (unit.md): the tire calculation is one running paragraph with its aligned block. In a review unit with five Pysähdy boxes this is tolerable. Proposal: show the three steps (kokonaispaine, kelvinit, suhde) as separate lines.
2. **The hook discloses the structure of the answer** (inquiry.json `hook.question`): "miksi lukema muuttuu suhteessa enemmän kuin kelvinlämpötila" already says that it changes more. Proposal: "Mitä mittari näyttää aamulla?" and move the comparison to the debrief.
3. **`aineisto` (Tutki) is only a lookup and a calculation.** The unit goal "laatimaan ja tulkitsemaan kuvaajia ja niiden jatkeita" is practised only in s3, which is self-assessed. Proposal: add one question that has the student state why A is steeper than B and why the extensions reach the origin. teacher.md already does this orally.
4. **Workload**: the lesson has six predictions, an interpret task, four choices, four numeric tasks, three checks and an exit ticket, 75 min in all. teacher.md gives 14 min for four calculations including `pallo`, which has two temperature conversions and a mass difference. It names the slow-group route (`pallo` goes home), which keeps this Minor.
5. **s7 depends on a live web page** (values from 16.11.2026). The source note covers it. Proposal: print the four values in the model solution's "Annettu" in a form the student can compare, which is done. Keep.
6. **s2 and tarkistus-2** are close in kind (efficiency and heat power of an engine). Acceptable as a check, but s2c is the only place where the Q₂ concept gets 2 points.

## Strengths
- Misconception-based distractors with repairing feedback (`celsius`, `mittari`, `tyo` unit trap, `pumppu`, `pallo` mistakes).
- s3 (an experimental report, error analysis with a systematic offset), s4 (judging an inventor's claim), s5 (a critique of a report) and s6 (force diagram, friction and pressure force, safety factor) are authentic, multi-part and do not name the model.
- Solutions follow the seven steps and the diagram comes before the equations in s6.
- Learn goals map to tasks (goal 3 to s4 and s5).

## Scores
- 2 Conceptual clarity: 4. The W notation (Major 1) and the unexplained ΔT limit (qualitative only) are the gaps.
- 3 Pedagogical effectiveness: 3. The prediction is not committed (Major 2), the Tutki stage is thin, and the load is high.
- 4 Exercise quality and variety: 4. Strong s1–s7; s8 and s9 duplicate guided tasks (Major 3); rubric mismatches (Major 4).
- 5 YO examination readiness: 4. Multi-part tasks with points, real data in s7, graph in s3.
- 6 Experimental reasoning and data analysis: 4. s3 and s5 are strong; the rubric asks for magnitudes the question does not (Major 4).
- 10 Accessibility, phone use of tasks (pedagogy share): 4. Nothing blocking is visible from the texts; the figures were not checked.
