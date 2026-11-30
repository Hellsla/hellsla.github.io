VERDICT: PASS
CONTENT-HASH: 35ff25f1d4829870

## Blocking

## Polish
- lesson.md, figure `kuvio` — the label "nodal line" sits over the gap between the left solid line and the inner dashed line and has no leader line, so a student may attach it to the wrong line — move it straight above the inner left dashed line or add a short leader.
- inquiry.json `johtopaatos` model — "path difference ... $4.0\,\text{cm}$" while the readout at $x = 7.4\,\text{cm}$ shows $3.99\,\text{cm}$ (ratio $2.00$) — optionally write "about $4.0\,\text{cm}$", as is already done for the minima.
- lesson.md, Fourier analysis — "every periodic signal can be written as a sum of sine waves" leaves out that the sine waves also have their own phases (a fair C simplification; one clause such as "with suitable phases" would make it exact).

## Checked
- One script recomputed every number with my own model ($A_\text{P} = 2A|\cos(\pi\,\Delta s/\lambda)|$, $\lambda = v/f$): koe-1 at $x = 0, 1.4, 3.0, 4.9, 7.4\,\text{cm}$ gives $\Delta s = 0, 0.97, 2.00, 3.02, 3.99\,\text{cm}$ and $A_\text{P} = 2.0, 0.09, 2.0, 0.06, 2.0\,\text{mm}$ (readout $0.1$); koe-2 ($s_1 = 10.0$, $s_2 = 8.0\,\text{cm}$) gives ratios $2, 1, 0.5$, $A_\text{P} = 2, 2, 0\,\text{mm}$, $f = 20, 10, 5\,\text{Hz}$. All of these agree with lesson-answers.py, the feedback texts and the model answer.
- Worked example ($0.500\,\text{m}$, $1.25\,\text{m}$, $2.5$, so destructive), kertaus ($0.68\,\text{m}$; the distractor $1.47 \to 1.5$; $170\,000$), siirto ($1000\,\text{Hz}$, two significant figures; mistakes $2000$ and $32.9$), tarkistus-2 ($4.0\,\text{mm}$), virhe ($\Delta s = \lambda$, so constructive; $0.40$ and $1.20\,\text{m}$): all right. Every solution is symbolic first.
- Every choice item has exactly one correct option, and every distractor's feedback names the right physics. The exit ticket and tarkistus-3 agree with the theory.
- Experiments: koe-1 locks $d$ and $\lambda$ and varies $x$; koe-2 locks $d$ and $x$ (so $\Delta s$ stays fixed) and varies $\lambda$. Both isolate the varied parameter. simState provides `ds`, `ratio`, `AP` and `f`, and the slider steps reach every value the tasks ask for.
- sim.js: the amplitude comes out of the sum of the two waves (360 samples), not from the formula. The nodal hyperbolas $a = (n + \tfrac12)\lambda/2$ with foci $\pm d/2$ are right. The colour map is the same sum. The Assumptions box states the limits (no decay, no reflections, model values).
- Figure `ehdot`: in phase the sum has double amplitude; in antiphase the sum is zero. Figure `fourier`: amplitudes 1 : 1/3 : 1/5, periods and bar heights to scale, and the peak of the sum ($0.933$ times the fundamental) matches the drawing. Figure `kuvio`: nodal lines at about 14° and 49° and the $\Delta s = \lambda$ line at about 30–34°, as $d = 2\lambda$ requires. Figure `pulssit`: directions are right after the meeting. Figure `matkaero`: $S_1$ is the farther source.
- Theory: superposition, the conditions, the triangle limit $\Delta s \le d$, the bisector, energy redistribution and drifting with unequal frequencies are all right. Scope fits FY5 (interference, Fourier optional).
