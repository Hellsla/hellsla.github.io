VERDICT: PASS
CONTENT-HASH: 665c99d4032274a8

## Blocking

## Polish
- lesson.md:415 — "noin 1 % sähkötehostaan" is unsourced; PA horn systems often reach several per cent — write "yleensä vain muutaman prosentin" (the conclusion "satoja watteja" holds either way).
- assets/sims/fy5/fy5-15/sim.js:1006 — the drawn r starts at the cabinets' front while the model puts all speakers at one point; Mallin oletukset already says so, optional: start the r bar at the block's centre.
- assets/sims/fy5/fy5-15/sim.js:948,952–953 — literal 'Kaiuttimia', 'Nopeus', 'hidas/normaali/nopea' (house rule: sim texts in lang/fi.json). Not physics.

## Checked
- One script recomputed every number with my own formulas against lesson-answers.py: koe 1 (96,0/90,0/84,0/77,9 dB; 3,98/0,995/0,249/0,0622 mW/m²), koe 2 (90,0/93,0/96,0/100,0 dB), worked example (3,98e-3 W/m², 5,0 W), 83,0 dB, 70,4 dB and 1,1e-5 W/m², siirto 0,969 dB and mistakes 3,0/1,76, virhe 3,16e-6 W/m² and 8,1 dB, tarkistus-2 100, exit ticket 1,0e-4 W/m² and 84,8 dB: all agree.
- Kaava graph is to scale: P = 4π mW gives 90,0/84,0/78,0/71,9 dB, polyline on x = 110 + 39r, y = 376 − 3,06L; asteikko and summa bars to scale; kartio says "ei mittakaavassa".
- Conditions stated where used: point source, no reflection or absorption, I0 a convention, independent sources add intensities, coherent ones interfere; Lp − LI ≈ 0,14 dB in a free field, so "likimain sama" is right; diffuse-field difference explained correctly.
- Loudness claims consistent: +10 dB ≈ twice, 20 dB ≈ four times, −6 dB ≈ 0,66 ("noin kolmanneksen hiljaisempi").
- Predictions, virhe, tarkistus-1: exactly one correct option; distractor feedback right and uses the model values.
- Experiments isolate the varied parameter (koe-1 locks P, N; koe-2 locks P, r); slider/select reach every asked value; simState gives ImW and L (screenshots: 9,95e-4 W/m², 90,0 dB at start).
- sim.js implements I = NP/(4πr²), L = 10 lg(I/I0); speed changes only the arcs; the 40 dB axis start is stated in Laskennan selitys.
- Model answers, criteria, summary and exit ticket agree with the theory; scope inside FY5 "äänen intensiteettitaso".
- Hash at start and end: 665c99d4032274a8.
