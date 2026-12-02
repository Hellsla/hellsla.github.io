VERDICT: PASS
CONTENT-HASH: 46abba073849234b

## Blocking

## Polish
- inquiry.json:39 (kertaus, third distractor's feedback): "senttimetreistä kymmeniin metreihin" overstates the upper end; at $340\,\text{m/s}$ the audible range 20 Hz–20 kHz gives about 1,7 cm–17 m. Write "noin $2\,\text{cm}$:stä $17\,\text{m}$:iin" or "senttimetreistä yli kymmeneen metriin" (C bordering B).
- inquiry.json:53 (ennuste-1 `reveal.pending`): names the stage "Teoriatiivistelmä", which has been renamed "Teoria". Not physics; the pedagogy/visual reviewer may want it changed.
- lesson.md "Fourier-analyysi": "Jokainen jaksollinen signaali … siniaaltojen summana": strictly it is a constant term plus sine waves with their own phases. This is C at this level. "sopivasti vaiheistettujen siniaaltojen" would make it exact if wanted.
- assets/sims/fy5/fy5-12/sim.js:878–906: the interface strings (Tauko, Nopeus, Lähteiden väli, readout words) are literals in sim.js, not `lang/fi.json` `sims.fy5-12`. This is a house-rule matter, not physics, and the `sims` and `i18n` checks passed it. Mentioned for the developer.

## Checked
- One script recomputed every number from the task data with my own model ($A_\text{P} = 2A|\cos(\pi\Delta s/\lambda)|$, exact $s_1, s_2$) and compared it with lesson-answers.py. All agree: koe 1 $\Delta s$ = 0; 0,972; 2,00; 3,021; 3,991 cm, $A_\text{P}$ 2,0/0,09/2,0/0,07/2,0 mm; koe 2 $s_1 = 10{,}0$, $s_2 = 8{,}0$ cm, ratios 2/1/0,5 → 2,0/2,0/0 mm, $f = v/\lambda$. Also: worked example 0,500 m, 1,25 m, 2,5 (destructive); siirto 1000 Hz with mistakes 2000 and 32,9 Hz; tarkistus-2 4,0 mm; virhe ratio 1; kertaus 0,68 m, with distractor values 1,47 and 170 000.
- sim.js implements the stated model: point sources in phase, no decay (stated in Mallin oletukset), the amplitude found from the sum over 360 samples, nodal hyperbolas correct ($a = (n+\tfrac12)\lambda/2$, $c = d/2$, drawn only while $(n+\tfrac12)\lambda < d$). simState gives d, lam, x, ds, ratio, AP, f. Slider steps reach every requested value.
- Experiments isolate their variable: koe 1 locks d, λ and varies x; koe 2 locks d, x (so Δs is constant) and varies λ, and the intro says f changes with it.
- Kuvio figure measured from the image: d = 2λ, the asymptotes of Δs = λ/2 and λ at 14° and 30° match arcsin 0,25 and arcsin 0,5, and the 3λ/2 hyperbola matches. "Mittakaavassa" holds.
- Ehdot figure (amplitudes 26/26/52 px; antiphase sum 0) and Fourier figure (periods 250/83/50 px, amplitudes and bars in ratio 1 : 1/3 : 1/5, bars at 220/660/1100 to scale) are correct.
- Pulse figure: the pulses pass through each other and keep their direction.
- Every choice item has exactly one correct option, and each distractor's feedback names the right physics.
- Theory, summary, glossary, exit ticket, model answers and criteria agree. Each states its conditions: same frequency, in phase, equal amplitudes for complete cancellation, energy redistributed rather than lost, the pattern stationary only at equal frequencies.
- Scope: diffraction, interference and superposition per the slot; Fourier is marked optional. Hash identical at start and end.
