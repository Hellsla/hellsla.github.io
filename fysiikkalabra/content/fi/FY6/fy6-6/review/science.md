VERDICT: PASS
CONTENT-HASH: 78b6340b20ed733a

## Blocking

## Polish
- inquiry.json:110 (simulaatio `model`): "Oikeassa lasissa nousu hidastuisi" can be read as "in the right-hand beaker", which is a real beaker in the sim. Write "Todellisessa lasissa" instead.
- inquiry.json:241 (johtopaatos model answer): "$P_2$ ei kasvanut koko ajan" understates it. At the suggested $R_2 = 4, 8, 16\,\Omega$ the power $P_2$ fell every time ($9{,}0$, $8{,}0$, $5{,}76\,\text{W}$), because the shared current falls faster than $R_2$ grows. Say that $P_2$ fell, or add "(suurin, kun $R_2 = R_1$)".
- lesson.md:89 (Paahdin ja sen johto): the $59\,\Omega$ and $3{,}9\,\text{A}$ follow only from $230\,\text{V}$, but the paragraph does not give the voltage. Add "$230\,\text{V}$:n".
- inquiry.json:29 (kertaus): this toaster wire is $46\,\Omega$ ($1150\,\text{W}$), while the theory's toaster is $59\,\Omega$ ($900\,\text{W}$). The two do not contradict each other, but one toaster across the chapter would read more cleanly.

## Checked
- One script recomputed every number in lesson.md and inquiry.json with my own formulas and matched each against lesson-answers.py:
  - the predictions and experiments (series and parallel, $R_2 = 4/8/16\,\Omega$)
  - the toaster cord ($0{,}77\,\text{W}$, ratio about 1200)
  - the worked example ($9{,}6\,\text{W}$, $4{,}8\,\text{W}$, $4320\,\text{J}$)
  - transfer ($37{,}2\,\text{min}$; the mistakes 2235, 77,6 and 447)
  - check 2 ($12{,}8\,\text{W}$; the mistakes 1,6 and 320)
  - lamps ($1322\,\Omega$ and $529\,\Omega$) and the exit ticket ($5{,}0\,\text{A}$)
- In the browser, at $U = 12\,\text{V}$, $R_1 = 4\,\Omega$, $R_2 = 2$–$20\,\Omega$ in both connections, the sim's `simState` (I, I1, I2, U1, U2, P1, P2, P, Psum) equals the circuit model. Every measured key of both experiments exists, and locking U, R1 and kytkenta isolates R2.
- The sim's heating matches $\Delta T = Pt/(cm)$: at $72\,\text{W}$ for $248\,\text{s}$ the rise was $42{,}6\,\text{K}$. The stop at $80\,{}^\circ\text{C}$ is exact. The full bar ($72\,\text{W}$) equals the largest power one resistor can get ($12\,\text{V}$, $2\,\Omega$ in parallel). The `model` box states the limits: ideal source and wires, constant R, no losses, linear heating.
- Sim drawing: the conventional-current arrows point the right way in both connections. Parallel return currents meet at the junction.
- The bar figure and the P–I graph are to scale (pixel check of every bar and point, and of the ends of both parabolas). The steady-state figure is labelled schematic.
- Joule heating: the mechanism (collisions, ion vibration) is right. The wording "sisäenergiaksi … siirtyy lämpönä" follows the guardrail. The equilibrium explanation (power in equals heat out) is right.
- Conditions are stated where they are used: ideal source and wires; $Q = cm\Delta T$ with no evaporation; R "likimain" constant at a lower voltage; lamps at their rated voltage.
- Predictions, error-spotting and check 1: exactly one correct option each. Every distractor is really wrong, and its feedback is correct.
- Worked example: symbolic first, the seven stages complete, two significant figures justified, a real reasonableness check ($UI$ = sum of powers).
- Scope is inside FY6 "sähköteho ja Joulen laki" and the slot's power-distribution goal. The formula section is named after its law.
