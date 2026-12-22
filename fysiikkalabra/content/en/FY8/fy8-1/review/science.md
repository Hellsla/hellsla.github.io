VERDICT: FAIL
CONTENT-HASH: 4f63cd77774863bd

## Blocking
- lesson.md:12 — A: sodium's work function is given as "about 2.3 eV"; the chapter's value is 2.36 eV, which rounds to 2.4 — write `$2.4\,\text{eV}$` (or 2.36).
- lesson.md:186 and :188 — A: the Pysähdy question and answer use W = 2.3 eV for sodium (0.7 and 3.7 eV), against 2.36 eV everywhere else — use 2.36 eV: 3.0 − 2.36 = 0.64 eV and 6.0 − 2.36 = 3.64 eV, about 5.7 times ("more than five times" holds).
- lesson.md:38–39 (assets/pics/fy8/fy8-1-energia.webp) — A: the figure says it is to scale for 2.36 eV, but the picture is still drawn for the old 2.28 eV. Measured arrow lengths: violet/W = 1.344 (should be 3.06/2.36 = 1.297), red/W = 0.834 (should be 0.809), so E_k,max looks like 0.81 eV, not 0.70 eV; the overlaid labels have moved, the lines have not — re-render the picture from figures.py `energia()`.

## Polish
- none

## Checked
- Threshold wavelengths 525.4 (Na), 338.8 (Mg), 285.7 nm (Zn) and threshold frequencies: agree with 2.36, 3.66, 4.34 eV
- Worked example 0.702 eV; transfer 652.6 nm; 450 nm photon 2.756 eV; exit ticket 2.10 and 2.64 eV
- sim.js work functions and emission rule (read in code, not run in a browser)
- Experiments vary one quantity; options and feedback right
- K 2.29 eV occurs only in the exercise set, not judged here
- review/shots still show 2.28 eV and 544 nm (stale): not used as evidence
