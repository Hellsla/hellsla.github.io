VERDICT: PASS
CONTENT-HASH: 820f5de69c61d207

## Blocking

## Polish
- lesson.md:238 — the greenhouse figure (teacher-approved, `teacher-figure`) and its aria-label show one CO2 molecule that absorbs one IR photon and emits "a new infrared photon ... here two photons". Read literally, that is two photons of the same energy from one absorption, which breaks the energy balance the chapter teaches. Fix: say in the aria-label that these are two possible directions, or two emissions by different molecules. The picture itself needs the teacher's approval to change.
- lesson.md:106 — "gives away part of its energy in small steps as heat to the vibrations of the molecule" mixes heat with internal energy. Fix: "to the vibrations of the molecule, i.e. into internal energy, which is transferred as heat to the surroundings" (guardrail P1). The siirto solution's "gives away part of the energy as heat" can match it.
- inquiry.json:115 (sim `model`) — "they are measured values" is said of $E_n = -13.6\,\text{eV}/n^2$. Fix: "values that agree with measured spectra".
- lesson.md:100 — "An atom has only two energy states" and then ionisation is discussed. Fix: "only two bound states".
- inquiry.json ennuste-2 — 94–122 nm is vacuum UV, which air and glass cell windows absorb. This is a fair simplification (C) and needs no change unless a note is wanted.

## Checked
- Recomputed in one script with my own formulas: hc = 1.9865e-25 J m. Worked example 640 nm: 3.1039e-19 J, 1.9375 eV, given as 1.94. Kertaus: 1.91 and 3.02 eV. Balmer lines 656/486/434/410 nm, gaps 170/52/24 nm. Lyman lines 122–94 nm and 10.2 eV. 7→2 at 397 nm. All agree with lesson-answers.py.
- Virhe: 1.05e-25 "m", and 656 nm after converting 1.89 eV. Siirto: 3.062 − 2.340 = 0.722 eV, and the 9.92 eV mistake is right. Check 2: 2.271 eV, with mistakes 3.64 and 0.440. Exit ticket: 1, 2 and 3 eV. Pysähdy: 1.90/2.48/3.40 eV.
- Figures: in the spectra figure, 1 px = 1 nm and the lines are at 410/434/486/656 to within 0.5 nm. The levels figure's energy axis is to scale (about 12.4 px/eV). In the fluorescence figure, 3.40 and 2.38 eV agree with 365 and 520 nm, and the arrow ratio is about 0.75 against 0.70. The lamp figure's lines are at the Hg wavelengths 405/436/546/577/579.
- Interpret: the NIST Hg, He, Na and H lines are right. Exactly one option (mercury) is correct, and each distractor's feedback is right.
- In every choice item exactly one option is correct, and the distractor feedback is right (kertaus, ennuste-1/2, virhe, tarkistus-1).
- Sim: λ = hc/ΔE uses the lesson's constants. It cannot pick n_u ≤ n_l. simState gives dE and lam. The koe-1/koe-2 setups lock mode and n_l and vary n_u. The koe-2 capture confirms its start state (absorption, 1→2, 122 nm UV).
- Sim change since the last pass: only the legend line was removed (`p.note`), and the test was changed to match. No physics changed.
- Greenhouse box: CO2 at 15 µm is 0.083 eV, and the 0.08–0.5 eV range is right. The mechanism (absorption, collisions, re-emission in all directions) is a fair simplification (C).
- Fluorescence and the exit-ticket condition (no extra energy, one photon in and one out) are stated. The helium 1868 model answer is right.
- Scope matches FY8: E_n is given as data and nothing about Schrödinger is taught.
