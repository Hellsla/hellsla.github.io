VERDICT: PASS
CONTENT-HASH: 62c90b336bba93f0

## Blocking
None.

## Polish
- lesson.md:468 — the formulas' limit names only the source's speed, but a listener moving away must also be slower than sound (at v_H ≥ v no front reaches them) — "lähteen ja loittonevan kuulijan nopeus on pienempi kuin äänen nopeus".
- lesson.md:544 — Δf = 55,32 Hz comes from the rounded intermediates; unrounded it is 55,31 Hz. The answer 55 Hz is not affected — show 55,31 or write one decimal.
- inquiry.json:404 — the check says "3,7 % eli noin 75 Hz"; f₀v_L/v is 73,9 Hz and the actual rise 76,8 Hz — "noin 74 Hz, hieman enemmän tarkalla kaavalla".
- assets/sims/fy5/fy5-14/sim.js:188 — in the wide layout the velocity arrow is not drawn below about 27 m/s, while its label v_L or v_H still shows — hide the label too, or draw a minimum-length arrow.
- glossary.json:3405 and the Doppler entry — symbols f_h, v_s, v_h differ from the lesson's f_H, v_L, v_H — align the glossary (shared file, not a lesson fix).

## Checked
- Every number in the worked examples, inquiry tasks, mistakes, feedback and exit ticket recomputed in one script with own formulas; all agree apart from the rounding remarks above.
- Doppler values of both experiments (0, 34, 102 m/s) recomputed by solving wavefront arrival times numerically: 444/571 Hz and 440/520 Hz, λ_A 0,765/0,595 m.
- Simulation code: arrival times, wavelengths, ear-ring timing and restart follow the stated model; no Doppler formula is used.
- Simulation change since main: a pause button only; it freezes the slowed time and leaves frequencies and wavelengths unchanged. The test diff adds one assertion and removes or loosens none.
- Experiments: situation and f₀ locked, only the speed varied; measured keys exist in simState.
- Doppler figure: spacing ratio λ_A/λ_B matches 0,6/1,4 for v_L = 0,4v; listener's case has equal spacing.
- Spectrum figure (200–1000 Hz, highest at 400 Hz) and beat figure (maxima every 0,25 s) match their tasks.
- Beats example: the tightening observation selects 437 Hz correctly.
- Choice tasks: exactly one correct option each; feedback gives the right mechanism (wavelength versus rate of meeting fronts).
- Scope: Doppler formulas are marked additional; conditions (still air, straight line, one mover) stated.
