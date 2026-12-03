# Pedagogy audit: en FY8 fy8-8 (The atomic nucleus and radioactive decay)
Round 1, full (lesson and exercise set). CONTENT-HASH: 8222993559c4d413 (same at start and end).
Captures opened: fy8-8-sim-390, fy8-8-fig-2-390 (spectrum), fy8-8-fig-6-390 (levels), fy8-8-lab-1280, fy8-8-exp-koe-1-390-1, fy8-8-stage-ennusta-390-1. Not opened: the rest (text and figure alt-text judged from the packet). The simulation was not moved in Playwright, so its animation is not judged.

## Critical
None.

## Major

**M1. Quantised nuclear levels, the slot's central clarification, are never investigated by the student before the theory (fix class C).**
- File: `inquiry.json`, activities `hook`, `gammaspektri`, `ennuste-*`.
- Evidence: the hook asks "why does the nucleus also give out gamma radiation?", but both predictions and the only experiment concern alpha and beta. The gamma `interpret` text says "the nucleus emits both photons one after the other", and hint 3 says "add the energies", so the task is one addition. Nothing asks why the spectrum has lines instead of a continuum, which is the atom-to-nucleus analogy named in `learn[2]`. The figure also shows an unexplained continuum with a step near 1050 keV.
- Fix: add a short choice or explain item to `gammaspektri`. The student first predicts or explains "why only two narrow peaks?" (discrete levels, as in the hydrogen spectrum), and the figure's background is named as detector background. Do not tell the student about the cascade in the lead text.

**M2. Numeric exercises have almost no misconception feedback (fix class C).**
- File: `exercises/exercises.json`.
- Evidence: of 23 exercises, only `fy8-8-L1-02` has `mistakes`, and that one entry is a question: "How many nucleons leave the parent nucleus with the alpha particle?". L1-05 (a student answers 9 or 8), L1-07 (138), L2-02 (84, 81), L2-04 (142), L3-01 and L3-03 (a wrong sign on the beta step) have predictable wrong values and no `mistakes`.
- Fix: add 1–2 `mistakes` per count task, each naming the error (daughter's N taken as the parent's, beta applied as Z−1, and so on).

## Minor

**m1. Wavelength arithmetic dominates the numeric work, and the levels reasoning is not auto-checked.**
- File: `exercises/exercises.json`.
- Evidence: the worked example, `tarkistus-2`, L1-04, L2-01, L2-03, L3-02, L3-05c and L3-06c all compute λ = hc/E. In L3-05 and L3-06 the checked answer is the wavelength, while the level deduction (part a) is only self-assessed. The wavelength is a fy8-5 skill, not a slot goal.
- Fix: make the checked answer the level energy or the missing line in L3-05 and L3-06, and drop one or two wavelength repeats.

**m2. Predictions can be settled by arithmetic.**
- File: `inquiry.json`, `ennuste-1`.
- Evidence: the prompt gives "two protons and two neutrons" and 92 protons, so Z=90, A=234 follows by subtraction. The experiment then reads database values, which confirms the subtraction rather than testing a belief. `ennuste-2` is better, because the electron-in-the-nucleus misconception is real.
- Fix: make ennuste-1 ask for the change in N, or for the nucleus after two successive decays, or fold it into ennuste-2.

**m3. Cloud-chamber photos sit under the wrong heading.**
- File: `lesson.md`, "Why some nuclei decay".
- Evidence: the photos and captions ("ionises the air less than an alpha particle") come before alpha and beta are defined and are used by no task.
- Fix: move them under "Alpha, beta and gamma decay", or link them to the hook.

**m4. Overlong paragraph.**
- File: `lesson.md`, "Energy levels of the nucleus…", second paragraph.
- Evidence: about 150 words covering the Co-60 example, rounding, recoil, alpha energies and the beta continuum.
- Fix: split it. The Co-60 example stays, and the recoil and alpha/beta spectra move into their own short paragraph.

**m5. "Charge number" is introduced beside "atomic number" with no link.**
- File: `lesson.md`, formula section.
- Evidence: "the charge number, the sum of the subscripts".
- Fix: say once that the subscript is the atomic number Z.

**m6. Exit ticket tests only equations and counts.**
- File: `exit-ticket.json`.
- Evidence: the two questions cover alpha decay and Z/N. Nothing touches gamma or levels (slot goal 2).
- Fix: replace the second question, or add a third that asks for the result when a nucleus emits a photon.

**m7. Electron capture is taught but barely practised.**
- File: `lesson.md` and exercises.
- Evidence: electron capture is only in an optional L2-05c, and it is outside the slot's stated goals.
- Fix: keep it as a short aside or add one exercise.

**m8. Retrieval item sits in hydrogen, not in air.**
- File: `inquiry.json`, `kertaus`.
- Evidence: it is optional and its link to the hook is thin ("In a simplified example the atom is hydrogen").
- Fix: acceptable. Optionally state that air consists of nitrogen and oxygen.

**m9. Proton and neutron colours in the nucleus picture have no legend.**
- File: simulation (capture sim-390).
- Evidence: red/grey carries meaning, and the legend explains only the arrows and the green cells.
- Fix: add a "red: proton, grey: neutron" line, as in the isotopes figure.

## Positive findings
- Stages, staged 7-step example and gated predictions work. The experiment table and reading are clear on a phone (capture exp-koe-1-390-1).
- The three-level set has real variety: a data table, calibration line fitting, error analysis, level diagrams.
- The 20-exercise minimum is met (8+9+6), and the solutions are complete.
- Series data, steps 0–5 and the siirto task (U-235: 7α, 4β) are consistent.

## Scores
- Dim 2 (learning path and goals): 4. Alpha/beta are well scaffolded, but the nuclear-levels goal is thin (M1).
- Dim 3 (activities, inquiry quality): 3.5. The predictions are partly arithmetic (m2) and gamma is not investigated (M1).
- Dim 4 (lesson form, figures, example): 4. Minor paragraph and photo placement issues (m3, m4).
- Dim 5 (exercises, feedback, exit ticket): 3.5. Good variety, but feedback is missing (M2) and wavelength repeats (m1).
- Dim 6 (language and phone usability): 4. The English is clear, the phone captures are fine, and "charge number" is slightly loose (m5).
