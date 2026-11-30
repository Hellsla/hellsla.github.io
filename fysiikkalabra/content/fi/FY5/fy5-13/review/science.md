VERDICT: PASS
CONTENT-HASH: d7265e8dd01289a8

## Blocking

## Polish
- inquiry.json ennuste-2, option "$150\,\text{Hz}$" feedback: it says "kokonaislukukertoja, koska … pariton määrä neljänneksiä, joten … parittomia kertoja". Saying the same thing twice reads oddly. Fix: "Ominaistaajuudet ovat perustaajuuden parittomia kertoja, koska putkeen on mahduttava pariton määrä aallonpituuden neljänneksiä."
- sim.js / calc box: the pipe cases use a pressure-type drive at $x = 0$, so the displacement at the speaker is $a\tan kL$ (closed pipe) or $a\cot kL$ (open pipe), not $a$. The model box says $1{,}0\,\text{mm}$ only for the string, so the box is correct. It could add "putkessa $a$ on herätteen mittakaava" so nobody reads $a$ as the speaker's displacement (C-level, not misleading).
- sim: away from resonance the canvas still marks a K at the open end (closed pipe, $50\,\text{Hz}$, $A = 1{,}0\,\text{mm}$). The 85 % rule is true to the model; one could hide S/K when $A$ is small. Optional.

## Checked
- Recomputed in one script (own complex steady-state model, node/antinode rule as in sim.js) against lesson-answers.py; all agree. String $L = 0{,}60\,\text{m}$, $v = 120\,\text{m/s}$: $A = 16{,}7\,\text{mm}$ at 100/200/300 Hz with 2/3/4 nodes, and $1{,}0\,\text{mm}$ at 50, 150 and 250 Hz. Closed pipe $0{,}85\,\text{m}$: peaks at 100/300/500 Hz, $1{,}0\,\text{mm}$ at 200/400 Hz, $1{,}41\,\text{mm}$ at 150 Hz. Open pipe: peaks at 200/400 Hz. Every feedback number in ennuste-1, ennuste-2 and the johtopäätös model matches.
- Boundary conditions in sim.js: fixed and closed ends are displacement nodes ($U(L) = 0$); at the open end $dU/dx = 0$. Eigenfrequencies are never coded in; the peak gain is $1/\sinh 0{,}06 = 16{,}7$, as the model box says.
- Experiments: koe-1 locks tila, L and v; koe-2 and koe-3 lock tila and L (v is fixed at $340\,\text{m/s}$ in a pipe). simState gives A, solmut, kuvut and lambda. Every target frequency can be reached on the 5 Hz slider.
- Worked example: $v = 2Lf_1 = 143\,\text{m/s}$, $L' = 0{,}433\,\text{m}$. Solved symbolically first; the sig figs and the ratio check are real.
- Siirto 170 Hz (mistakes 113, 227, 56,7); tarkistus-2 0,80 m (mistakes 0,40, 2,4); Etsi virhe 200 → 100 Hz; pysähdy 0,60 m and 300 Hz; misconception $\lambda_1 = 2{,}40\,\text{m}$.
- Each choice item has exactly one correct option, and every distractor's feedback is correct (kertaus, ennusteet, virhe, tarkistus-1). The exit ticket (3 antinodes / 4 nodes; clarinet an octave lower) agrees with the theory.
- Superposition figure: at the drawn moments the sum is twice the single amplitude ×1, ×0,707 and ×0. The nodes are $\lambda/2$ apart, one is at the wall, and the incident and reflected waves are opposite at the wall.
- Kieli and putket figures: modes, node/antinode positions and the $L$–$\lambda$ labels are right.
- Model conditions are stated: ideal reflection (then real damping), end correction ignored, $v = 340\,\text{m/s}$, model values called model values. Within FY5 "seisovat aallot" and the soittimet theme.
- Glossary terms (solmu, kupu, ominaistaajuus, perustaajuus, yläsävel, resonanssi) are used as defined.
