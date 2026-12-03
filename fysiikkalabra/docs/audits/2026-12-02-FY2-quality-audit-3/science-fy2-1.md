VERDICT: PASS
CONTENT-HASH: fd396222f0aa58af

Quality audit, fy2-1 lesson (full, round 1). Hash identical at start and end.

## Blocking
(none)

## Polish
- inquiry.json `exp-1` question, correct option "$E_\text{p}$ pienenee ja $E_\text{k}$ kasvaa yhtä paljon, joten summa pysyy samana." — **Minor (B)**. The intro suggests $t = 1{,}0$, $2{,}0$, $3{,}0\,\text{s}$; the model gives $E_\text{p}$ = 63 → 862 → 424 J (recomputed), so between the first two rows $E_\text{p}$ *rises*. The student's own table contradicts "pienenee". The option is still the only correct one. Fix: "Kun $E_\text{p}$ muuttuu, $E_\text{k}$ muuttuu yhtä paljon vastakkaiseen suuntaan, joten summa pysyy samana."
- inquiry.json `data` text "Pallo ja lattia muodostavat eristetyn systeemin" — **Minor (B)**. The ball moves through air, and air resistance also turns energy into thermal energy. The exercise L1-09 and check-3 (pallo, lattia **ja ilma**) define the system differently. Fix: add "ja ilma".
- inquiry.json `virhe`, correct-option feedback "Lämpöenergia on yhtä suuri kuin auton alkuperäinen liike-energia" — **Minor**. What equals the kinetic energy is the *increase* in thermal energy. Fix: "Lämpöenergian kasvu on …".
- inquiry.json `simulaatio.model` — **Minor (C, keep)**. Friction is a constant $\mu m g$ along the track, not $\mu N$. The model box states it ("jokaisella liukumetrillä yhtä paljon"), which suits FY2; it is noted here only so FY4 does not reuse the sim unchanged.

## Checked
- Recomputed in one script, with my own RK2 integrator ($\Delta t = 10^{-4}\,\text{s}$, Lagrangian bead-on-parabola, my own friction-work integral). Every model value matches: 981 J total; exp-1 63/918, 862/119, 424/557 J; exp-2 mechanical energy 981/469/143 J and thermal 0/512/838 J. lesson-answers.py agrees.
- Worked example 840 − 720 = 120 J: solved symbolically, the rounding reason is right, and the check is real.
- Data 0,29 J, siirto 335 kJ, check-2 2380 J (2,4·10³ J inside the 2 % tolerance) and exit ticket 3,8 kJ are correct, and so are their mistake values.
- `sailyminen` figure: the bars are to scale as claimed (0,16 px/J: 128 = 800 J; 8/72/48 px = 50/450/300 J; 16/112 px = 100/700 J). The skater at "välillä" sits at h/h_rim = 0,375 = 300/800.
- Heat vs thermal energy: net transfer is worded per the guardrails, and "lämpöenergia" is kept as FY2 allows. Friction "ei luo energiaa" is said everywhere.
- Every prediction, experiment and check has exactly one correct option, and the distractor feedback is right. Experiments lock kitka and h0 and vary t; simState exposes Ep, Ek, Eth and Ekok.
- sim.js: Eth is integrated from the friction work and is not subtracted from the total, so the constant sum emerges from the motion. The stuck condition is right. The limits (point mass, no air resistance) are stated.
- Scope: no $E_\text{k}=\tfrac12mv^2$ or $mgh$ in the lesson text; it stays inside the FY2 contents.

## Scores
- Dim 1 (physics correctness): **4** — everything recomputes and nothing is taught wrong; three small wording or condition imprecisions (Minor).
- Dim 6 (physics of experimental reasoning): **5** — sim values are called model values, the simulated data is labelled, controlled variables are locked, and the conclusion uses the recorded numbers.
