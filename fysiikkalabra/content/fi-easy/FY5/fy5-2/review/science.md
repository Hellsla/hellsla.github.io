VERDICT: PASS
CONTENT-HASH: ffec7298bd4caedc
## Blocking
- none
## Polish
- assets/sims/fy5/fy5-2/sim.js:911 — the new faint shadow strip under the plank is drawn inside the tipped frame, so it tips along with the plank. It is harmless (faint, not a force) — optional: draw it only when `!M.tip`.
- inquiry.json ennuste-1, figure `fy5-2/opt-moved` — this carries over from the previous report and the figure is unchanged. The arrows show N1:N2 at about 1:2, and N1 + N2 is shorter than G. The feedback says 49 N : 147 N = 1:3 with the sum equal to G. The figure does not claim to be to scale and is right qualitatively — optional: redraw it at 1:3 with N1 + N2 = G.
## Checked
- sim.js diff ccb889b..0fe04ab: only fills, gradients, shadows and highlight lines change. model(), the simState keys, the sliders, the mass options, the adapter, the arrows and the force scale are all unchanged.
- The sim's model matches the lesson's: moments about support 1, N1 = G + F_k − N2, tipping when a support force would be negative, and the x_pp formula. The forces are drawn to one scale per box mass: F_k on the top face, N on the bottom face, G from the centre of mass.
- Recomputed the readouts in the 1280 px capture (N1 = 261,6 N, N2 = 130,8 N, moments +392/−294/−98 Nm) and in the koe-2 initial-state capture (N1 = 235,4 N, N2 = 353,2 N, x_pp = 2,00 m). Both agree.
- One script recomputed every lesson number with my own formulas (moments about the other support), side by side with lesson-answers.py:
  - worked example 196,2/392,4 N
  - koe-1 98,1/98,1, 78,48/117,72 and 49,05/147,15 N
  - koe-2 N1 78,48 → 47,09 → 15,70 → 0 → −15,70 N, tipping limit x_k = 3,5 m (x_pp = 3,0 m)
  - siirto 1079,1 N (mistakes 1962, 981, 882,9)
  - check 2: 294,3 N (188,4; 235,4)
  - virhe 78,48/117,72 N
  - kertaus 40 Nm (62,5)
  - the slope boxes: b/h 1,0 and 0,375 against tan 30° = 0,577
  
  All agree.
- Experiments: initial values can be set on the sliders, the locked parameters isolate the varied one, and the measured keys are in simState.
- Exactly one correct option in each prediction and check, and every distractor's feedback is right.
- Theory, summary, glossary, checks and exit ticket agree. The scope is inside FY5's central contents.
