VERDICT: PASS
CONTENT-HASH: 8222993559c4d413

Audit of en/FY8/fy8-8 (lesson, inquiry, exit ticket, simulation, and the exercise set `afac6f75aa830220`). Raw report from the quality audit, not a gate review. The hash was the same at the start and at the end.

## Blocking
(none)

## Findings
- **Minor (B).** `exercises/exercises.json` fy8-8-L2-07 and `exercises/solutions.md` fy8-8-L2-07. The text says "its channel number is proportional to the energy", but the fitted line has an intercept $b \approx 1.2\,\text{keV}$, and the solution then fits $E = kK + b$. A strictly proportional line would pass through the origin. The Finnish says "verrannollinen", so the error is in both languages. **Fix:** write "depends linearly on the energy" (fi "riippuu lineaarisesti").
- **Minor (A, in a reason).** `exercises/solutions.md` fy8-8-L3-06 Answer. It says "three significant figures as in the given constants", but $h$, $c$ and $e$ are given with four figures and the energies with five. The answer $0.495\,\text{pm}$ is fine, but the reason given for it is wrong. The Finnish has the same reason ("kuten annetuissa aallonpituuden vakioissa"). **Fix:** say that the house default of three figures applies (or give $0.4949\,\text{pm}$ with four figures).
- **Minor.** `exercises/solutions.md` fy8-8-L2-03 Substitution. The intermediate value is printed as $293\,500$, which would round to $2.94 \cdot 10^5$, but the answer is $2.93 \cdot 10^5$. The exact value is $293\,497$. The Finnish has the same. **Fix:** print $293\,497$ (or $2.935 \cdot 10^5$).
- **Minor.** `exercises/exercises.json` fy8-8-L2-05 c). "this decay" does not say which row it means (the Na-22 row is meant). The Finnish ("tämän hajoamisen") has the same gap. **Fix:** name the row, "the Na-22 row".

## Checked
- **English against Finnish.** I compared every number by script, per lesson section, per inquiry activity, per exercise (text, data, answer, tolerance) and per solution, and found no difference. The SVGs differ only in where the label boxes sit.
- **Answers recomputed with my own formulas.** All 22 exercise answers, the worked example ($1.874\,\text{pm}$), tarkistus-2 ($8.826\,\text{pm}$), siirto (7 α, 4 β⁻), gammaspektri ($2505.7\,\text{keV}$) and every mistake value agree with answers.py and lesson-answers.py. For L2-07 the least-squares line gives $916.4\,\text{keV}$ with residuals under $0.53\,\text{keV}$.
- **Decay series.** The U-238 chain in sim.js has 8 α and 6 β⁻ decays, and every step is consistent. The Th-232 → Pb-208 (6 α, 4 β⁻) and U-235 → Pb-207 (7 α, 4 β⁻) counts are right. The STABLE cells (Tl-203/205, Pb-204/206/207/208, Bi-209) are right.
- **Co-60 numbers.** The ENSDF level and gamma values are right. The recoil is $0.028\,\text{keV}$ ("about $0.03$" in the lesson, "about $0.01$" for one photon in L2-01). The exact level difference is $1173.24\,\text{keV}$.
- **L3-05.** The levels 351.2/820.5/1501.4 keV reproduce all five lines within $0.4\,\text{keV}$. The missing line is $1150.2\,\text{keV}$, and the alternative ordering is correctly ruled out. In L3-06, the case "A = 1173.2" is correctly rejected.
- **Figures.** The level diagram, marked "to scale", is proportionate (0.537 against 0.532). The chart of nuclides puts the end of the band at $N \approx 126$, $Z \approx 83$. The shifts grid shows α (−2, −2), β⁻ (−1 in $N$, +1 in $Z$) and β⁺ (+1 in $N$, −1 in $Z$). The spectrum peaks sit at 1173.2 and 1332.5 keV.
- **Physics of the text.** The electron in β⁻ decay is created in the decay, and the weak interaction causes it. The beta spectrum is continuous, and the text explains why. Electron capture shows the change $Z-1$ and a nucleus that stays the same element in gamma decay. Every inquiry option has exactly one correct answer, and each feedback is right.
- **koe-1.** The experiment starts at $k = 0$ and varies $k$. simState gives Z, N, A and mode. The model box states that the most common decay mode is shown, that Pa-234m is the state formed, that Bi-209 is practically stable, and that the picture of the nucleus is schematic.

## Scores
- **1 Physics and mathematical correctness: 5.** Every number recomputes, the English matches the Finnish exactly, and the remaining findings are small wording issues in solutions and task texts.
- **6 Experimental reasoning (physics): 4.** The calibration fit and the deductions of levels are sound. The word "proportional" against a fit with an intercept is the only modelling slip.
