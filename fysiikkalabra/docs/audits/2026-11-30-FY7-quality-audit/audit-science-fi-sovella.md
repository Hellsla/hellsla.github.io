VERDICT: PASS
CONTENT-HASH: ecc3b4f9a728f045

## Blocking

## Polish
- solutions.md fy7-s4 a) "Vastaus" and tasks.json fy7-s4 a units_precision — Minor (assessment). The reading is written as $\lambda_\text{max} = 2{,}0\,\mu\text{m}$ (two figures), but the answer is given as "1450 K eli 1180 °C, kolme merkitsevää numeroa, koska huippu on ruudukon viivalla". Part d itself gives ±36 K. A student who rounds correctly to $1{,}2 \cdot 10^{3}\,{}^\circ\text{C}$ is not listed under *Hyväksytään myös*. — Fix: write the reading as $2{,}00\,\mu\text{m}$ (the gridline), or accept $1{,}2 \cdot 10^{3}\,{}^\circ\text{C}$ and $1{,}4 \cdot 10^{3}\,\text{K}$ in Hyväksytään myös.
- solutions.md fy7-s3 e) — Minor, B. $F/l = \mu_0 I^2/(2\pi r)$ with an effective (rms) current of $8{,}0\,\text{kA}$ is the time-averaged force. With AC the repulsion pulses at $100\,\text{Hz}$ up to twice that. The conclusion (repel, about twice the weight) stands. — Fix: one clause, "keskimäärin; vaihtovirralla voima sykkii ja on hetkittäin kaksinkertainen".
- solutions.md fy7-s2 c) Periaate — Minor, C/B. $e_0 = NBA \cdot 2\pi f$ is the rotating-coil formula. It is used here only for the proportionality $e_0 \propto f$, which holds because the flux amplitude through the fixed coil is constant. — Fix: say "vuon vaihtelun suuruus pysyy samana, joten $e_0 \propto f$" and drop $NBA$.

## Checked
- I recomputed every answer in one independent script; all agree with tasks.json and answers.py: s1 v, U_s, B, r₁₀, Δx = 7,24 cm, mass ratio 0,9095; s2 33,3 Hz, 9,90 V, 18,8 and 11,4 km/h, 0,955 N; s3 9,40 Ω, 846 kW (14,1 %), 28,0 kW, 17,18 kV, 4538 mm² and 7,6 cm, 20 → 613 t, 0,012 and 8,53 N/m against 3,97 N/m; s4 1449 K, 80,44° and 13,84°, ±36 K, 362 nm, reflection maxima 1000/500/333 nm and minima 2000/667/400 nm; s5 all six angles from d = 1666,7 nm, 589,1 nm, ±2,7 nm, He/Na 20,64°/20,70° and 44,84°/44,97°.
- Physics: the selector's force directions and the upper plate positive (qv×B); the selector selects speed, not mass (s1 e); Lenz braking and eddy currents (s2 d); $P_\text{h} = RI^2$, not $U^2/R$; the direction of the force between opposite currents; Wien's law and a grey-body versus a wavelength-dependent emissivity (s4 d); both reflections inverted for MgF₂ on glass; grating versus prism dispersion.
- Rubrics: every part's criteria add up to its points (s1 16, s2 16, s3 17, s4 17, s5 17). Each criterion asks only what its part gives and asks. Other correct methods are listed.
- Scope: everything is FY7 content or in the scope notes (velocity selector, mass spectrometer, $e_0 = NBA \cdot 2\pi f$); no FY8 photon physics.
- Data honesty: s4 is a labelled model spectrum, and s5 angles are labelled as computed from NIST wavelengths for an invented grating, rounded to 0,1°.

## Scores
- Dimension 1: 4. Every number reproduces and the physics is right; two small unstated conditions and one sig-fig inconsistency in a rubric.
- Dimension 6, physics: 5. Honest data labels and real uncertainty reasoning (s4 d, s5 d).
- Findings: Critical 0, Major 0, Minor 3.
