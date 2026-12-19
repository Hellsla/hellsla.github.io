VERDICT: PASS
CONTENT-HASH: 9f9fb5a8f3d4a4de

## Blocking

## Polish
- lesson.md:347: "elektroni liikkuu kohti suurempaa" has no "levosta". With an initial velocity an electron can move towards a lower potential. Fix: "elektroni lähtee levosta liikkeelle kohti suurempaa".
- lesson.md:356: the summary line "Positiivinen varaus lähtee liikkeelle …" leaves out "levosta", which line 167 has. Fix: add "levosta".
- assets/sims/fy6/fy6-12/sim.js:1025: the comment says "E_p green", but the bar is drawn in ink (INKC). Fix the comment; nothing visible changes.
- lesson.md:294: a display formula `$$…$$` sits in the middle of the sentence after "koska". Fix: use inline `$…$` (style).

## Checked
- The sim.js diff against HEAD~1 changes only drawing code. model(), advance(), the arrival step, Ep = qV with V = Ex, the 40× time scale and the simState keys are unchanged.
- All numbers recomputed in one script. Worked example: 4.806e-16 J and 3.248e7 m/s (11 % of c; the relativistic correction is about 0.4 %). 5 keV gives 41 900 km/s. Pysähdy: 1.0e-7 J. Figure: E = 5000 V/m.
- Koe 1: E = 20 000, 10 000 and 5000 V/m, t = 161.6, 323.2 and 646.3 ns, 500 eV every time. Koe 2: 309, 13 262 and 220 km/s, 500, 500 and 1000 eV, speed ratio 43. The feedback and the model answer agree with these.
- Siirto: 42.0 km/s; the mistakes 1.33, 29.7 and 41 996 match their feedback. Tarkistus-2: 300 eV, mistakes 30 000 and 4.8e-17. Exit ticket: −50 eV and 4.8e-16 J. Kertaus: 1.0e-15 J.
- Sim model box: the top speed is under 7 % of c (6.25 %). The smallest weight-to-force ratio is 4.9e9 (alpha), so "miljardeja" holds. In the figure's field the ratio is 4.9e10, so "kymmeniä miljardeja" holds.
- Experiments: each one locks everything except the parameter it varies, and simState gives every measured key on arrival.
- Each choice item has exactly one correct option, and every distractor's feedback names the actual error.
- The signs of E_p = qV, W_AB = q(V_A − V_B), the electron's −eV and the energy-figure bars are consistent.
- Context: aurora at a few kV and thousands of km up, green light from oxygen, a negative cloud base, ion exhaust about 10× a rocket's. All hold.
- Scope: a uniform field and classical ½mv², within FY6.
