VERDICT: PASS
CONTENT-HASH: 7886be3af32f5e18

## Blocking

## Polish
- lesson.md:158 vs glossary *tasapaino* — the lesson says "tasapainoehto liikkeen / kiertymisen suhteen", the glossary says "etenemisen / pyörimisen suhteen". The physics is the same in both, but an S2 reader may think these are four different ideas. Fix: use one word pair, or name the glossary words once in the lesson.
- inquiry.json koe-2 — at $x_\text{k} = 3{,}6\,\text{m}$ the table records the negative $N_1$ from `simState` while the readout shows only "kaatuu". The *Mallin oletukset* box explains this, but the intro could add one sentence saying that a negative value means the plank tips.
- inquiry.json siirto, Järkevyys — the factor "lähes kaksi kertaa" ($1{,}83$) comes from the diver's arm ratio ($1{,}67$) and from the board's own weight. The check names only the arm ratio. Fix: say that the board's weight adds the rest.

## Checked
- One script with my own formulas (moments about the other support, or about the bolt, then ΣF) recomputed every lesson-answers.py value: worked example 196,2/392,4 N; koe-1 98,1/98,1, 78,48/117,72, 49,05/147,15 N; koe-2 N1 78,5→47,1→15,7→0→−15,7 N, x_pp 3,0 m at x_k 3,5 m; siirto 1079 N (mistakes 1962, 981, 883); check 2 294 N (188, 235); virhe 78,5/117,7 N; kertaus 40 Nm. All match.
- Worked example: seven stages; solved symbolically first; moment point and sign stated; three significant figures justified; the check about the centre of mass is a real check.
- Tipping figure (to scale): tan 30° = 0,577 > b/h = 0,375, so the tall box tips; 0,577 < 1,0, so the low box stays. Figure and caption agree.
- Component figure: F cos α passes through the hinge, M = F sin α · r. This is correct and fits the slot's "komponentteihin" note.
- Force diagrams (lankku, hirsi, virhe, lauta model answer): only forces on the object, from their points of application, directions right; arrow lengths match the computed forces. The virhe figure has only the intended error (equal N's). The bolt pulls down, explained correctly from moments.
- sim.js: moments about support 1 and ΣF match the model box and calc box; tip direction right (N1 < 0 tips over support 2); drawn tipping angle geometrically right. Readout at 1280 px (N1 261,6, N2 130,8 N, moments +392/−294/−98 Nm) and in koe-2 (235,4/353,2 N) recomputed correctly.
- Experiments: initial values, locked keys and the varied key isolate the parameter; `simState` gives N1, N2, xpp and kaatuu.
- Predictions: exactly one correct option each; every distractor's feedback names the right physics and model values.
- Check 1, check 3, exit ticket and Tiivistelmä agree with the theory (ΣF = 0, ΣM = 0 about any point; the vertical through the centre of mass decides tipping).
- Scope: equilibrium against rotation in simple cases, with no rotational dynamics and no angular quantities.
