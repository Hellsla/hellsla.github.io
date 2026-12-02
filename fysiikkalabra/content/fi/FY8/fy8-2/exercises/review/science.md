VERDICT: PASS
CONTENT-HASH: 9dfcbc5a530600c3

## Blocking

## Polish

## Checked
- Delta only: L1-01 (replaced), L3-02 (turned into a reasoning task) and the matching answers.py lines. The hash was 9dfcbc5a530600c3 at both the start and the end.
- I recomputed both tasks in one script with my own formulas (scratchpad rc.py), side by side with answers.py:
  - L1-01: 4,50·10⁻¹⁹ J / 1,602·10⁻¹⁹ J/eV = 2,8090 eV, rounded to 2,81 eV. answers.py also gives 2,808989.
  - Three significant figures, as in 4,50·10⁻¹⁹ J, is the right rounding. Tolerance 0,02 is fine.
- L1-01 physics: ΔE = E_fotoni follows from energy conservation in emission. The reasonableness check is a real one (4,5/1,6 ≈ 2,8). The claim "näkyvää valoa" is right, since the photon is at 441 nm.
- L3-02 numbers:
  - E = hc/λ = 0,08267 eV, and 1240/15 000 = 0,0827 eV (82,7 meV).
  - This lies inside the given 0,08–0,5 eV.
  - 1,7/0,5 = 3,4, which supports "yli kolme kertaa".
  - 1,7/0,083 ≈ 20,6 and 15 000/730 ≈ 20,5, so the ratio check is consistent.
- L3-02 physics:
  - Absorption needs an exact match with a state difference, as the lesson teaches.
  - That visible photons match no vibrational gap is a fair simplification (C): CO₂ has no electronic absorption in the visible either.
  - The task gives every datum the model answer uses.
- L3-02 form: it is a text task with unit "" and tolerance 0,02, the same pattern as L1-07 and the set's other written tasks. answers.py rightly gives no number.
- The notation (ΔE, E_y, E_a, hc/λ) is the same as in the brief's Kaava section. There is no later-course physics.
