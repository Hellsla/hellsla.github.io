VERDICT: PASS
CONTENT-HASH: 25c55dd5235734a1

## Blocking

## Polish
- inquiry.json:242 (koe-3, hint 1): the hint says that a fit with $d$ over $1\,\text{cm}$ does not yet run through the middle of the points. With $A = 8{,}5\,\text{cm}$, data set 3 gives $d = 0{,}89\,\text{cm}$ at $T = 2{,}15\,\text{s}$ and $0{,}84\,\text{cm}$ at $2{,}25\,\text{s}$, and those fits are still visibly wrong. Fix: change the threshold to about $0{,}5\,\text{cm}$, or say "a few tenths of a centimetre, the size of the points' error".
- inquiry.json:18 (hook): the motion detector samples "kaksikymmentä kertaa sekunnissa", but the simulated data that follow have 10 points per second. This is not an error (the hook describes a real setup). Fix: say ten times a second so the two agree.

## Checked
- One script recomputed every number from the task text with my own formulas and compared them with lesson-answers.py. All agree: the worked example ($T = 0{,}60\,\text{s}$, argument $2{,}618$, $x = 2{,}0\,\text{cm}$, $0{,}18\,\text{cm}$ in degree mode), siirto 3,804 cm and its mistakes 0,0877 and −3,80, tarkistus-2 0,556 Hz and its mistakes 1,8, 1,11 and 0,185, tarkistus-3 $T = 0{,}800\,\text{s}$, $f = 1{,}25\,\text{Hz}$ and the range 0,378–0,482 m, Etsi virhe 1,1 Hz, kertaus 2,0 1/s, and the pendulum check $L \approx 0{,}81\,\text{m}$.
- Sim data regenerated with the same Park–Miller noise. Koe 1 gives $d$ = 1,85 / 0,13 / 3,70 cm (A = 3 / 6 / 12 cm). Koe 2 gives N = 6 and 3, f = 1,25 and 0,625 Hz. In koe 3 the best grid fit is A = 8,5 cm, T = 2,20 s, d = 0,13 cm. These match ennuste feedback, the conclusion model answer and the numeric solution.
- Experiments: each locks the data set and every model parameter except the varied one. simState carries d, N, f and A. Koe 3 leaves both A and T free on purpose, and its intro says so.
- sim.js implements $x = A\sin(2\pi t/T)$, d as the mean absolute vertical deviation, $N = \lfloor 5/T \rfloor$, and the nearest point as "simuloitu mittaus", as the calc box states. Its limits (no damping, simulated noise ≤ 0,25 cm, model values) are stated in the model box.
- Figures "kuvaaja" (T = 0,8 s, A = 4 cm, peaks at 0,2 and 1,0 s, upward crossings at 0,8 and 1,6 s), "sovitus" (to scale: 120 px = 1,2 s, peak 3,0 cm, noise ≤ 0,25 cm) and tarkistus-kuvaaja (T = 1,8 s) agree with their texts. The circle in "ympyra" turns counter-clockwise.
- Definitions (jaksollinen liike, värähtelyliike, tasapainoasema, poikkeama, amplitudi, jaksonaika, taajuus, vaihe) match the glossary. The sine model's condition is stated each time it is used: timing starts at an upward pass of equilibrium, the pendulum only for small swings, no damping, radians.
- Vaihe: C = π/2 means the weight was at an extreme; exactly one option is correct and each distractor's feedback is right. Tarkistus-1 has one correct option out of four.
- The GA Pro model $A\sin(Bt+C)+D$ and $T = 2\pi/B$ are correct. Scope matches the FY5 central contents; nothing uses ω.
- The exit ticket, summary and theory say the same thing.
