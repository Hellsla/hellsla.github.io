VERDICT: PASS
CONTENT-HASH: 519a3e95523af70a

## Blocking

## Polish
- inquiry.json `epavarmuus`, feedback of the option "About $2\,\text{s}$, that is, a hundred times as large" — the feedback opens "The uncertainty does not grow when fewer cycles are measured". Read literally, that contradicts the correct option: the period's uncertainty does grow tenfold, from $0.02\,\text{s}$ to $0.2\,\text{s}$. The Finnish source says the same ("Epävarmuus ei kasva …"), so this is not a translation error. Fix: "The timing uncertainty itself stays about $0.2\,\text{s}$: in a one-cycle measurement it falls directly on the period …". Minor, B.

## Checked
- I recomputed every number in one script with my own formulas (pendulum periods both by AGM and by my own Verlet integration). All of them agree: the 0.49 s check question, the worked example (24.67 N/m, 0.795 s, 0.25 N per cm), experiments 1–5 (0.993/1.987 s; 0.316/0.632 m/s; 2.010, 1.00, 2.007–2.153 s), the T : T₀ table (1.002, 1.008, 1.031, 1.073), the 40° check question (2.06 s), the measurement task (20.04 s, 2.004 s, ±0.02 s, half range 0.17 s), g (9.830, 9.64, 10.03 m/s²), the error-spotting task (22 vs 1.79 s), the transfer task (73.76 kg; mistake values 83.8, 8366 and 40.5), check 2 (61.69 N/m; 246.7 and 24.7), the Moon check (√6 ≈ 2.4) and the energy figure (0.10 J, 0.025 J).
- Models and conditions are stated where they are used: frictionless surface, the spring's harmonic force as the only force along the motion, vertical spring (equilibrium shifted), point mass on a light string, small angles with the error quantified, damping turning mechanical energy into internal energy. All within FY5's contents, with no ω.
- The pendulum force diagram: S equals Gₙ only at the extreme position (as stated); Gₜ = G sin α and Gₙ = G cos α match the drawn 35° to within a few px; no velocity or acceleration is drawn as a force.
- The energy figure is to scale as it claims (2000 px/J, 19 px/cm). The x(t) figure and kuvaaja-k (peaks at 0, 0.40 and 0.80 s) match their texts.
- Every prediction has exactly one correct option, and the distractor feedback is right.
- Each experiment locks the right parameters. simState gives T, vmax and E (pendulum vmax = ωmax·l, E = mgl(1 − cos α₀)).
- sim.js: Verlet integration of x'' = −(k/m)x and of the exact α'' = −(g/l) sin α. T is measured from the motion with interpolation, the release-side peak counting is correct, and the pendulum's acceleration arrow combines tangential and normal (v²/l) parts. The howto, model and calc boxes say what the code does.
- The conclusion, the energy explanation, the exit ticket and the summary agree with the theory.
- Translation: units, decimals, numbers and the physics claims match the Finnish lesson. The English sim strings (lang/en.json `fy5-9`) are correct.

## Scores
- Dimension 1 (physics correctness): 5. All numbers were recomputed independently; models and their conditions are explicit; I found no A or B error in the theory, figures or sim.
- Dimension 6, physics consistency: 4. Theory, summary, sim boxes, feedback and exit ticket agree; one feedback sentence is worded against the correct option (Minor).
- Findings: 1. Minor (B): the epavarmuus feedback wording.
