VERDICT: PASS
CONTENT-HASH: 147b6688ecad4343

## Blocking

## Polish
- lesson.md:129 — "A standing wave can form only if a whole number of half wavelengths fits": the sim shows a weak steady pattern with nodes and antinodes at every frequency (for example $150\,\text{Hz}$: $A = 1.0\,\text{mm}$, the readout says 2 nodes and 2 antinodes), because the driven end is not a node. That fits the lesson's "strong standing wave" wording, but a student counting nodes off resonance may be puzzled — consider "A *strong* standing wave forms only if …" or a line in the Model assumptions box saying that between the peaks the driven rope makes only a small, weak pattern.
- inquiry.json:118 (calc) — for the tubes, $a$ is not the source's displacement amplitude. $U = a\cos ks/\sin kL$ and $a\sin ks/\cos kL$ amount to a fixed pressure drive at the loudspeaker, so $|U(0)| \ne a$. The model box (line 117) does say "for the string", but the calc box gives $a = 1.0\,\text{mm}$ for all three. Consider "$a$ sets the strength of the drive" for the tubes.

## Checked
- The sim's three formulas, rederived independently: incident plus reflected wave with damping, string $u(0)=a$, $u(L)=0$; tubes driven by pressure at $x=0$, with $\partial u/\partial x(L)=0$ (open) or $u(L)=0$ (closed). My results match sim.js and lesson-answers.py exactly. Resonances emerge at $nv/(2L)$ and at odd $nv/(4L)$; the peak is $1/\sinh 0.06 = 16.7$.
- Every feedback number in the predictions and the conclusion matches the model: string 100/200/300 Hz give 16.7 mm with 2/3/4 nodes and λ = 1.20/0.60/0.40 m, and 50/150 Hz give 1.0 mm; closed tube 100/300/500 Hz give 16.7 mm, 150 Hz gives 1.41 mm and 200/400 Hz give 1.0 mm. The open tube peaks at 200 and 400 Hz.
- Each experiment isolates $f$: for experiment 1, tila, L and v are locked; for the tubes, v is fixed at $340\,\text{m/s}$ (slider disabled). The measured keys A, solmut, kuvut and lambda are all in simState.
- Worked example: 143 m/s and 0.433 m, symbolic first, three significant figures justified, a real ratio check.
- siirto: 170 Hz, with mistakes 113, 227 and 56.7 Hz. tarkistus-2: 0.80 m, with mistakes 0.40 and 2.4 m. Both solutions are complete.
- Every choice item has exactly one correct option, and every distractor's feedback is correct (kertaus, ennuste-1/2, virhe, tarkistus-1).
- Theory: nodes and antinodes, λ/2 and λ/4, n antinodes and n+1 nodes, displacement nodes and antinodes in tubes, end correction stated, closed pipe an octave lower, tension/thickness → v. The conditions are stated: ideal reflection, real nodes vibrate slightly, no energy transport in the ideal case.
- Figures 2–5: the λ/2 and λ/4 brackets are correct; the closed tube's f₃ interior node lies L/3 from the open end; the length labels are right.
- The exit ticket (n = 3: 4 nodes, 3 antinodes; flute against clarinet, factor 2) and the explain model answer agree with the theory.
- Scope: standing waves are in FY5's central contents; no later-course physics.
