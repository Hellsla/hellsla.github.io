VERDICT: PASS
CONTENT-HASH: 8dec4665f0e7d57a

Full review, round 1 (en): unit texts, inquiry.json, teacher.md, sovella tasks, solutions, answers.py, figures.py and the referenced FY8 figures. Hash unchanged start to end.

## Blocking
None.

## Polish
- [Minor, consistency] teacher.md says "All the data are invented examples, not real measurements". s7 uses real sourced figures (Yle 3.15/2.05 MJ, the laboratory's 300 MJ; `source: statistics`), and s1 uses real constants. The sentence should exempt them.
- [Minor] answers.py s1 uses 1 u = 1.66054e-27 kg; the task gives 1.66e-27 kg, which gives 0.32650 ng unrounded. It is inside tolerance, but the script should use the task's value.

## Checked
1. One script recomputed every number from the task data with my own formulas. All of them match the answers, solutions, mistake values and feedback:
   - inquiry: half-value thickness 5.79 mm (mistakes 4.09, 6.17), 0.01908 nm, 2701 a (10470, 3192), 3.27 MeV (942.8, 5.24e-13 J), 16.0 µSv/h, 1.3e16 1/s, Q = 0.79 MeV, 57.8 ng (all three mistakes), 1s 90 % radius 0.141 nm
   - s1: 1.873 pm, 1048, 0.0681 mSv, 1.44e12
   - s2: 656.5 nm, 7080 km/s, 101 Mpc, 497.6 nm
   - s3: least-squares slope 4.13e-15 V s, intercept −2.24 V, f0 5.43e14 Hz, residuals ≤ 0.015 V, 2.10 eV at 590 nm
   - s5: net fit 153 s, raw 157 s, two-point 151 s
   - s6: 37.2 %, 1.342e20 1/s, 1653 kg, 1.51 kg, 5.86e4 kg/s, 5.26e6 t
   - s7: 1.537, 9.40 kg, 35 ng
   - s8: μ = 0.1386 1/cm, 6.60 µSv/h, 2.18 mSv, 23.6 cm
   - s9: 72, 116.7 Mpc, 1.358e10 a
2. The figure data agree with the readings:
   - vaimennus: 80 µSv/h with a 5.0 cm half-value layer
   - hubble-t: line through (250; 18 000)
   - binding-energy curve: 7.6, 8.5 and 8.8 MeV
3. Every shown rounded answer passes its check field (tolerance or half a last digit). The points add up to 136, as teacher.md says.
4. Physics and models are correct and their conditions are stated:
   - one photon, one electron
   - absorption only at level differences
   - decay equations with the antineutrino
   - decay law for a large set of nuclei
   - background subtracted
   - 1/r² for a point source
   - attenuation for photons only
   - v = cz for small z; 1/H0 under constant rate
   - radon via inhaled progeny
   - X-rays do not activate nuclei
   - fusion's system boundary and E = Δmc²
5. Assessment and scope:
   - every choice set has exactly one correct option, and its distractor feedback is right
   - rubrics ask only what the tasks give
   - "Hyväksytään myös" covers the alternative methods
   - scope stays within FY8 plus FY2/FY3 energy
   - no guardrail breaches
