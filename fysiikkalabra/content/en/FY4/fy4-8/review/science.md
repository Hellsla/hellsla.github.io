VERDICT: PASS
CONTENT-HASH: bcb24263354b3e3b

## Blocking

## Polish
- lesson.md:249–256 — the symbol $W$ means the total work in the work principle and only the work of forces other than the weight in the work–energy principle. Both are defined where they are used, but one subscript (for example $W_\text{other}$ in the second formula and the summary) would keep a student from substituting $mgh$ twice.
- lesson.md:191, 236 — the text cites "the chapter *Work and energy*" for the earlier idea of work. Check that a chapter with this exact title exists in the course sequence; the prerequisite slot names only *Kinetic energy, potential energy and mechanical energy*.
- inquiry.json simulaatio `model` — the constant $F_\text{res}$ also stands for air resistance, which really grows with speed. The text says "constant in magnitude", so this is a fair simplification (C). A half-sentence saying that real air resistance grows with speed would remove any doubt.

## Checked
- I recomputed every number independently in one script. Each number matched lesson-answers.py, the text and the feedback: sim $v_\text{bottom}$ $14.0\,\text{m/s}$ for every mass and both tracks. For $F_\text{res} = 100$ and $200\,\text{N}$ I solved $h_2$ and $s$ from the energy balance on the curved track: $8.79\,\text{m}$, $47.4\,\text{m}$, $-4.74\,\text{kJ}$ and $7.66\,\text{m}$, $45.9\,\text{m}$, $-9.19\,\text{kJ}$. Mechanical energy goes from $39.2$ to $30.1\,\text{kJ}$.
- Worked example: $924.16\,\text{J}$, $1569.6\,\text{J}$, $W = -645\,\text{J}$, $9.90\,\text{m/s}$, $41\,\%$, $27\,\text{N}$ against $314\,\text{N}$. It is solved symbolically first, uses two significant figures with the reason given, and the reasonableness check is a real check.
- Cart example ($36\,\text{J}$, $6.0\,\text{m/s}$), siirto ($4.85\,\text{m/s}$ and the mistake values $23.544$, $3.431$, $11.772$), check-2 ($14.7\,\text{m/s}$; mistakes $18.79$, $11.72$, $215.82$), virhe ($43.6\,\text{J}$, $4.2$, $6.4$, $5.4\,\text{m/s}$): all correct.
- The derivation $a\,\Delta x = \tfrac12(v_2^2 - v_1^2)$ uses signed velocities, and the text says when displacement and distance differ. The condition for $W = Fs$ is stated: a constant force, motion in one direction.
- The work–energy principle and conservation law are stated with their conditions. The normal force does no work, and the weight is the conservative force. Energy goes to internal energy and is never described as "heat".
- Predictions, experiment questions and checks: each has exactly one correct option, and every distractor's feedback says correctly why it is wrong.
- Experiments 1–3 lock $h_1$, $F$, $m$ and the track so that only the named parameter varies. `simState` exposes `vpohja`, `h2`, `s` and `dEm`.
- sim.js: RK4 integration of $a = -g\,dy/du - F/m$, with $W = -F s$ from the definition. The run stops at the first stop. With the controls' ranges the $W$ bar cannot exceed $E_\text{mek0}$. The rounded-joint assumption at the $45^\circ$ kink is stated.
- Figure laakso: point 2 is at half height and the bars are $35 + 35$. The arrow lengths are in the ratio $\approx 1/\sqrt2$, as they should be. In figure palkit, said to be to scale, $160 - 64 = 96$ px matches. In figure tyo, $\overline{F}$, $\overline{F}_\mu$ and $\overline{N}$ point the right way and the signs are right.
- Exit ticket and check-3 model answer agree with the theory.
