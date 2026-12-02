VERDICT: FAIL
CONTENT-HASH: 048c15375d56ceaf

Science audit, fi fy8-8 *Atomiydin ja radioaktiivinen hajoaminen* (full: lesson, inquiry, sim, exercise set). Hash identical at start and end. Fix class: C = the lesson's own content files; T = shared tooling or templates.

## Blocking

1. **Major, B, fix class C.** `inquiry.json` `gammaspektri`: the `text` says the figure is "gammailmaisimella mitatun spektrin muoto", but `source_note` says the peak shape and height are schematic. The solution's graph-reading step then says "Muita piikkejä ei ole, joten ydin lähettää vain nämä kaksi fotonienergiaa." The exercises in the same chapter contradict this: fy8-8-L2-09 and L3-06 use the weak real Ni-60 lines at 826,1 and 347,1 keV in "pitkässä mittauksessa". A real Co-60 spectrum also shows a Compton continuum and a sum peak. This is an unstated condition (only the strong lines) and a theory–task inconsistency. Fix: in `text`, change "mitatun spektrin muoto" to "kaavamainen spektri, jonka piikkien energiat ovat mitattuja". In the solution, say "Kuvassa ei ole muita vahvoja piikkejä, joten ydin lähettää lähes aina nämä kaksi fotonia."

## Polish

1. **Minor, A (wording), C.** `exercises.json` fy8-8-L3-04: the text says "jokainen ydin on edellisen tytärydin", but part b says that nuclides are missing between Pb-210 and Pb-206. Fix: "jokainen ydin lyijy-210:een asti on edellisen tytärydin".
2. **Minor, B, C.** fy8-8-L2-07: the text says the channel "on verrannollinen fotonin energiaan", but the fit has a 1,2 keV intercept. Fix: "riippuu lineaarisesti fotonin energiasta".
3. **Minor, C.** The stated reasons for rounding do not match the data:
   - `solutions.md` L2-09: it rounds to $2159\,\text{keV}$ "neljä merkitsevää numeroa", but an addition keeps 0,1 keV, as the inquiry does with $2505{,}7$. Keep $2158{,}6\,\text{keV}$.
   - L3-06: "kolme merkitsevää numeroa kuten … vakioissa", but the constants have four figures.
   - L2-03: the intermediate $293\,500$ is then rounded to $293\,000$. Print $293\,497$.
4. **Minor, C.** `lesson.md` writes "elektronisieppaus", but the `kaavat` name is "elektroninsieppaus". Use one form. The sim's `model` calls Pa-234m "pitkäikäinen", but its half-life is about 1 min. Fix: "metastabiiliin viritystilaan (puoliintumisaika noin 1 min)".
5. **Minor, C.** `lesson-answers.py` keeps the stale entry `kert` (H 3→2, 1,889 eV), which no text uses. Delete it.

## Checked

- I recomputed all 21 numeric answers with my own formulas and a numpy fit (L2-07: k = 0,5978 keV/channel, b = 1,199 keV, 916,4 keV; residuals under 0,53 keV). All are inside tolerance. answers.py and lesson-answers.py print the same values.
- Inquiry: interpret 2505,7 keV (tolerance ±12,5 keV; mistakes 1332,5 and 159,3 keV are distinct); siirto 7 (mistakes 28, 10, 5); tarkistus-2 8,826 pm (mistake 8826 pm); kertaus 13,6 eV and its distractors.
- Worked example: E = 1,0600·10⁻¹³ J, λ = 1,874 pm, 500 nm/λ ≈ 2,67·10⁵. The chain is solved symbolically first.
- NNDC values: Co-60 levels and lines, Cs-137, Tc-99m and Am-241 energies are right. The Co-60 recoil of about 0,03 keV is right (0,028 keV), and so is the L2-01 value of about 0,01 keV.
- The U-238 chain in sim.js matches NNDC's main branch: 8 α and 6 β⁻ to Pb-206. Pa-234m is noted. The STABLE cells (Tl-203 … Bi-209) are right. The adapter sets k, and simState gives Z, N, A and mode.
- Every prediction, check and Etsi virhe item has exactly one correct option, and each distractor's feedback is right.
- Figures: the nuclide chart (the N = Z line, the band reaching Pb-208, the β⁻/β⁺ sides and the α direction), the shifts grid, and the levels diagram, which is drawn to scale.
- L3-05: the levels 351,2, 820,5 and 1501,4 keV are unique; the missing line is 1150,2 keV, and both routes agree.
- Electron capture, the continuous β spectrum and discrete α energies are stated correctly and are in scope.

## Scores

- **1 Physics and mathematical correctness: 3.** Every number and model is right. One B finding (the "only two lines" claim in the spectrum reading, contradicted by the chapter's own tasks) puts this at 3 under the rubric; fixing it gives 4–5.
- **6 (physics) Models and uncertainty: 4.** The data sources are labelled and the calibration fit is sound. The interpret task calls a schematic spectrum "measured".
