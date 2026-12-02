# FY8 quality audit, third sample (report only) — 2026-12-02

`/quality-audit FY8 --audit-only`, third sample (teacher 2026-11-30 "Audit + fix all courses"; 2026-12-02 "82 % used … How to use all of it?"). Only this report and the reviewers' raw reports (`2026-12-02-FY8-quality-audit-3/`) are added; no content, `lang/`, script or template file is changed. Major findings of class **C** are corrected in a second pull request; class **T** and every Minor wait for the teacher.

## Scope (a sampling)
The first sample (`2026-11-30-FY8-quality-audit.md`) covered fy8-3, fy8-9, fy8-14, the Sovella set and the exam; the second (`2026-12-01-FY8-quality-audit-2.md`) fy8-6, fy8-12, fy8-16. This sample covers three chapters that neither covered, one from each third of the course, lesson and exercise set, all three reviewers as full audits (visual & editorial first; current PASS reports not relied on; packets forced to mode full with an uncommitted scratch script):

| item | what | hash (lesson / exercises) |
|---|---|---|
| `fy8-2` fi | Spektrit paljastavat atomin energiatasot (first third) | `581116e16614012c` / `a06061f1b4a8852f` |
| `fy8-8` fi | Atomiydin ja radioaktiivinen hajoaminen (middle third) | `048c15375d56ceaf` / `5433b70d6a027ccd` |
| `fy8-13` fi | Säteilyannos ja säteilyturvallisuus Suomessa (last third) | `d4daf68bdbf21366` / `6bc95d2c0a5c1777` |
| `fy8-8` en | English version | `8222993559c4d413` / `afac6f75aa830220` |
| `fy8-8` fi-easy | Easy-Finnish version | `8809b63ca9adf858` / `a85402d6b3269e8c` |

Not sampled by any of the three audits: fy8-1, 4, 5, 7, 10, 11, 15; also en and fi-easy of every chapter except fy8-8, fy8-12, fy8-9, the Sovella and exam translations. Limits the reviewers stated: no visual reviewer opened every capture (14–30 of 75–86 per chapter at full size; the rest only as contact sheets: fy8-8 fi-easy and fy8-2 L3 states, fy8-13 `fig-7`, which is not in the capture set); there is no 390 px capture of fy8-2 L2-08; the en visual reviewer read only the first third of the packet text (to line 625 of 1813), so the English language score rests on that; the pedagogy reviewers opened 2–6 captures each, none ran the simulations; the fy8-13 pedagogy reviewer judged most figures from their aria-labels.

## Preconditions
- **`main` CI**: not checked as a gate here; no red `main` was reported to this session. Base `main` `e3a703d8`.
- **Open pull requests**: #971 (FY8 Major fixes of sample 1: fy8-3, fy8-9, fy8-14, Sovella, exam) and #991 (sample 2: fy8-6, fy8-12, fy8-16) touch none of fy8-2, fy8-8 or fy8-13. #1016 (self-assessment statements as tasks, work queue 36) touches FY8 files; PR 2 of this audit waits for it, #971 and #991 before editing files they also touch.
- **Deterministic checks**: `round.py` for fy8-2, fy8-8 and fy8-13 and fy8-8 en and fi-easy: checks ok, "no review needed: every PASS holds for the current content". Captures made for every item.

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy8-2 | PASS (1 Major, 5 Minor) | PASS (5 Major) | PASS (5 Minor) |
| fy8-8 | PASS (9 Minor) | PASS (4 Major) | **FAIL** (1 Major, 6 Minor) |
| fy8-13 | PASS (9 Minor) | PASS (1 Major) | **FAIL** (2 Major, 4 Minor) |
| fy8-8 en | PASS (6 Minor) | PASS (2 Major) | PASS (4 Minor) |
| fy8-8 fi-easy | PASS (9 Minor) | PASS (2 Major) | PASS (5 Minor) |

An audit FAIL does not unpublish content and is not a gate report. Both science FAILs rest on a finding that fits in a few lines (a claim about the spectrum, two roundings).

Findings: **Critical 0 · Major 18 as counted per reviewer (15 distinct findings; the fy8-13 science item is one rounding finding in two exercises, and the en pedagogy M1 repeats the Finnish M2) · Minor about 105**. Every numeric answer of every exercise set, the worked examples, the transfer tasks and the simulations' model values were recomputed by the science reviewers and agree with the keys, except the items below. English and fi-easy of fy8-8 carry exactly the Finnish numbers (checked by script). Decimal commas: the visual and pedagogy reviewers checked tables on the built pages; **no decimal-point finding is recorded**.

### Scores (1–5; blank where a reviewer gave none; dimension names as the reviewers read them)
| item | pedagogy 2 / 3 / 4 / 5 / 6 | science 1 / 6 | visual lesson 7 / 8 / 9 / 10 (exercises) |
|---|---|---|---|
| fy8-2 | 4 / 3 / 4 / 4 / 4 | 5 / 4 | 4 5 4 4 (3 5 4 4) |
| fy8-8 | 4 / 3 / 4 / 3 / 5 | 3 / 4 | 4 4 4 4 (4 4 4 4) |
| fy8-13 | 4 / 3 / 4 / 4 / 5 | 4 / 4 | 4 4 4 4 (4 4 4 4) |
| fy8-8 en | 4 / 3,5 / 4 / 3,5 / 4 | 5 / 4 | 4 4 4 4 |
| fy8-8 fi-easy | 4 / 4 / 4 / 4 / 3 | 5 / 4 | 4 5 4 4 |

## Critical
None.

## Major
Fix class: **C** = content fix in FY8's own files (to PR 2); **T** = needs the teacher, a new activity or figure, a restructuring or a shared change (only recorded). The reviewers gave their own class letters; this report applies the definition above. Each Major was read against the source before it was written here (the two science Majors in the exercise and inquiry files; the others are quoted by the reviewers from the files).

### fy8-2 (fi)
1. **Predictions have no basis to argue from** (pedagogy). Target: `inquiry.json` `ennuste-1`, `ennuste-2`. Evidence: the level energies (−13,6 eV, the 10,2 eV gap against visible photons of 1,7–3,3 eV) appear only in the sim and the Kaava section, after the prediction; the student can only guess between "tasaisin välein" and "välit pienenevät", or "UV" and "näkyvä". Fix: put one premise into each prompt so the prediction is a reasoning step. **C**
2. **The slot goal "spektrin muutoksen tarkastelu fluoresenssi-ilmiössä" has no student activity** (pedagogy). Target: `inquiry.json`. Evidence: the inquiry is on hydrogen and lamp spectra only; fluorescence is told in `lesson.md` and met in the numeric `siirto`. Fix: a new interpret activity with a table of absorbed and emitted wavelengths. A new activity. **T**
3. **L3-02 is answered in the lesson text and is not level 3** (pedagogy). Target: `exercises.json` fy8-2-L3-02 (CO₂, 15,0 µm, 82,7 meV), `lesson.md` ("… noin 0,083 eV"). Fix: ask for reasoning, or re-level to 2 with another wavelength. **C**
4. **L1-01 repeats the worked example** (pedagogy). Target: `exercises.json` fy8-2-L1-01 (wavelength to ΔE in eV, as Esimerkki and `tarkistus-2`). Fix: change L1-01 to another one-step task, id kept. **C**
5. **A paragraph of about 170 words with five ideas** (pedagogy; visual Minor says about 140). Target: `lesson.md` "Energiatilat selittävät viivat", third paragraph ("Absorptio on käänteinen tapahtuma …"). Fix: split into two. **C**
6. **L2-08: tick numbers and axis title of the Spektri A–D option figures are about 8–9 px at 1280 px** (visual, exercises). Target: `exercises.json` L2-08, the `pick-*` figures. Evidence: the answer rests on reading 413, 496, 653 nm from that scale; no 390 px capture exists. Fix: larger tick type or one option per row. A changed figure and possibly a shared figure component. **T**

### fy8-8 (fi; en and fi-easy share them unless noted)
7. **`ennuste-1` gives the answer** (pedagogy; also minor in en and fi-easy). Target: `inquiry.json` `ennuste-1`. Evidence: the prompt states "alfahiukkanen … kaksi protonia ja kaksi neutronia"; the distractor "Z = 88" contradicts that sentence; the answer follows by subtraction. Fix: ask before the composition is given, or predict something the data can overturn (number of steps, where the series ends). **C**
8. **The hook's second question is answered only in an optional item** (pedagogy). Target: `inquiry.json` `hook`, `pohdi` (`"optional": true`), `johtopaatos`. Evidence: "miksi ytimestä tulee lisäksi gammasäteilyä?"; no `johtopaatos` criterion covers gamma. Fix: a criterion on why a gamma photon follows, or make `pohdi` non-optional. **C**
9. **`johtopaatos` expects data `koe-1` need not collect** (pedagogy). Target: `inquiry.json` `koe-1`, `johtopaatos`. Evidence: "Kirjaa ainakin vaiheet 0–5" against criterion 3 "sarja päättyy Pb-206" and "8 alfa- ja 6 beetahajoamista" (step 14); the prompt asks about N but no criterion does. Fix: instruct the student to run to the end; add a criterion for N. **C**
10. **The exercise set leans on the wavelength calculation and repeats the worked example** (pedagogy). Target: `exercises.json`. Evidence: wavelength from energy in 7 of 23 exercises, the example and `tarkistus-2`; L1-04 and `tarkistus-2` have the same steps; five level-1 tasks are the same subtraction; no task writes a beta-plus or electron-capture equation. Fix: replace L1-04 (or L2-03) and one of L3-05c/L3-06c by equation-writing tasks; new tasks follow the exercise rules, ids of existing ones kept. **C**
11. **The `gammaspektri` task calls a schematic figure a measured spectrum and says there are no other peaks** (science). Target: `inquiry.json` `gammaspektri` (prompt; solution: "Muita piikkejä ei ole, joten ydin lähettää vain nämä kaksi fotonienergiaa"). Evidence: the figure's own source note says the shape is schematic; exercises L2-09 and L3-06 of the same chapter use the weak Ni-60 lines at 826,1 and 347,1 keV. Fix: "kaavakuva, jossa mitatut piikkienergiat"; "ei muita vahvoja piikkejä … lähes aina nämä kaksi". **C**
12. **Quantised nuclear levels are never investigated before the theory** (pedagogy, en; the Finnish text is the same, so it holds in all three languages). Target: `inquiry.json` `gammaspektri`, hook. Evidence: both predictions and the experiment are on alpha and beta; the gamma task is one addition, its hint 3 says "add the energies". Fix: a short choice or explain item "why only two narrow peaks?", the figure's background named as detector background. Overlaps 8; the fix is one item. **C**
13. **Numeric exercises have almost no misconception feedback** (pedagogy, en; `exercises.json` is shared). Target: `exercises.json`. Evidence: only L1-02 has `mistakes`, and it is a question; L1-05, L1-07, L2-02, L2-04, L3-01, L3-03 have predictable wrong values and none. Fix: one or two `mistakes` per count task, each naming the error. **C**
14. **fi-easy: a dense side-topic paragraph** (pedagogy, fi-easy). Target: `content/fi-easy/.../lesson.md` "Ytimen energiatasot ja gammaspektri", paragraph 2 (recoil, rounding, alpha energies, beta continuum; "Fotonienergioiden summa jää tasosta noin 0,1 keV"). Fix: trim, or move to a closed box with "eli" explanations; the Finnish source has the same paragraph, so a change departs from its cut. **T**
15. **fi-easy: "tytärydin"/"emoydin" used before their only definition** (pedagogy, fi-easy; NOTES.md §12.3). Target: `lesson.md`, first Pysähdy ("tyttärytimen" in five places, a misspelling of "tytärytimen") and the electron-capture paragraph. Fix: define both at first use, correct the spelling. **C**

### fy8-13 (fi)
16. **Dose quantities and the effective-dose weighting have no investigation** (pedagogy). Target: `inquiry.json`. Evidence: `learn` goals 1 and 2 ("laskemaan absorboituneen, ekvivalentti- ja efektiivisen annoksen …"); Tutki covers only distance and shielding; weighting and source mix are text, a static figure and a prediction revealed by reading. Fix: a small data or model activity, or narrow the `learn` goal. **T**
17. **L2-02 and L3-05 round a maximum working time up** (science; counted as two Majors, one finding). Target: `exercises.json` L2-02, L3-05 and `solutions.md` (L2-02: exact 4,1667 h, stored answer 4,2 h, dose at 4,2 h = 100,8 µSv over the 100 µSv limit; L3-05: exact 2,357 h, stored 2,4 h, 25,5 µSv over 25 µSv). Evidence: read in `solutions.md` ("**Vastaus:** 4,2 h, kaksi merkitsevää numeroa"); house rule P7: an "at most" value is rounded down, and the tolerance band (4,116–4,284 h; 2,304–2,496 h) then rejects the safe-side 4,1 h and 2,3 h. Fix: answers 4,1 h and 2,3 h, the reason in the solution, tolerance wide enough to accept the exact value as well. **C**

### Class T items for the teacher
Major 2 (new fluorescence activity), 6 (changed figures), 14 (cut in fi-easy), 16 (new activity or goal change). Any one of 12 that turns out to need more than one item.

## Minor (not fixed in PR 2; the teacher decides)
Full lists with evidence and fixes are in the raw reports. One line per group.

### fy8-2
- Pedagogy: the experiments show only the formula's output from the given E_n; `tunnista` needs the "sormenjälki" idea that comes later and its correct option is the longest; the hook partly gives away the coincidence it asks about; L1-02, L1-05, L3-03 look mis-levelled by the house definition; hc ≈ 1240 eV nm first appears inside a Pysähdy solution.
- Science: the dark-line condition (a gas cooler than the source) is missing at `lesson.md:14` while the `spectra` figure says "(kuuma kaasu)" and the sim's absorption mode is a hot gas; "lämpönä molekyylin värähtelyihin" at `lesson.md:106` and "lämpö" in `siirto`'s solution break P1; 94–122 nm light through hydrogen is not a bench experiment (one clause in the sim's model box); the shared glossary's `fluoresenssi` says "muuttuu lämmöksi" (class T, a shared file).
- Visual: the fluorescence figure's 3,40 eV and 2,38 eV are not marked as photon energies; "(kuuma kaasu)" against the cold-gas text; the Shinjuku neon photo sits between paragraphs it does not explain; bare units "(J tai eV)", "(Hz)", "(m)" in the symbol list are plain text.

### fy8-8
- Pedagogy: `koe-1` is a database lookup with no controlled variable; the cloud-chamber photos come before alpha and beta are defined; "nuklidi" neither bold nor in the glossary; the spectrum's continuum step is unexplained; L2-09 reuses the Co-60 levels the lesson shows; "β⁺" is Unicode in L2-05 c; L1-07 is tagged `concept` but is a calculation; the hydrogen-ionisation retrieval item is loosely tied; the worked example joins the decay equation and the wavelength.
- Science: L3-04 says every nuclide is the previous one's daughter but part b says some are missing; L2-07 calls the channel number "verrannollinen" to the energy while the fitted line has a 1,2 keV intercept ("riippuu lineaarisesti"); L2-09 rounds 2158,6 to 2159 keV, L3-06 gives a wrong reason for three figures, L2-03 prints 293 500 for 293 497; "elektronisieppaus" against the formula name "elektroninsieppaus"; the sim's model box calls Pa-234m "pitkäikäinen" (about 1 min); an unused `kert` entry in `lesson-answers.py`.
- Visual: "Ero on mittakaavassa." unclear; a sentence split by a display block in example stage 6; no name row for the gamma formula; the shifts figure has no ticks and its γ label overlaps the loop; spectrum and chart text small, the spectrum cramped in 8-23; units missing from the stage 4 chain; detached closing paragraphs in solutions L2-01 and L1-06 ("Se" ambiguous); the table title in 8-21 cramped.

### fy8-13
- Pedagogy: the sim only computes the formulas it asks the student to confirm (labelled as model values); ennuste 2 gives away the first halving; `ennuste-3`'s `pending` still says "Teoriatiivistelmän"; four items overlap on gray against sievert; the example's alpha energy is invented and its check circular; the time control is never investigated; the Japan dosimeter photo does not teach; L2-09 is level-3 work and part d gives away its conclusion, L3-02 is level-2; the misconception box is used in no activity.
- Science: L3-04 d rounds 58,75 Bq/m³ up to 59 (58 is accepted); L1-06 feedback and solution say the sievert "kuvaa terveysriskiä" without "keskimääräistä pitkän aikavälin"; `lesson.md:285` "radonin mittaaminen ja korjaaminen on tehokkain tapa …" holds only for high radon; the sim's photons are a flat 2D fan (the model box already says the readings are calculated).
- Visual: the dense minor grid and one marker in `fig-8` at 390 px; the third dashed guide in `fig-5` has no tick label; `H_T = 20 mSv` in force-red in `fig-3`; "ulkona … ulkoisen taustasäteilyn"; "terveydenhuolto" in the table and `fig-2` against "lääketieteellinen käyttö" in 13-13 and 13-17; seven digits in a stage 5 intermediate value (`0,0016667 Sv`); the tables of 13-13, 13-22, 13-23 narrower than the card with wrapped captions and no decimal alignment; 13-23's `(300 + 380 + 260) : 3 ≈ 313` has no lead-in; one solution row mixes µSv and mSv.

### fy8-8 en
- Pedagogy: wavelength calculations about eight times, L3-05 and L3-06 auto-check the wavelength rather than the level deduction; prediction 1 by subtraction; the cloud-chamber photos before alpha and beta; a theory paragraph of about 150 words; "charge number" not linked to Z; the exit ticket never touches gamma or levels; electron capture taught but barely practised; the red and grey of the nucleus picture have no legend.
- Science: the four science Minors of fy8-8 above (L2-07 wording, L3-06 reason, L2-03 intermediate value, L2-05 c "this decay" does not name the row); the English carries the Finnish numbers exactly.
- Visual: the spectrum's background step; "excited state *" near the divider; a tall gap beside the `decays` figure at 1280 px and "beta plus decay (" / "Z − 1)" split across lines; small fractions in the prior-knowledge item and in "1.24/0.60 pm"; task 8-13 c writes "β⁺" as plain text; small chart tick labels at 390 px.

### fy8-8 fi-easy
- Pedagogy: "sarja" used before it is explained; unexplained "sieppaa", "alaindeksien summa", "antineutriino", "kalibroimalla"; L2-05 c "β⁺" Unicode; the `key_concepts` entry for isotooppi is ambiguous; ennuste-1 gives the alpha particle's make-up.
- Science: L3-06 and L2-09 give wrong reasons for the number of figures (copied from the Finnish); the L3-05 solution rules out only one alternative level (another, 1032,5 keV, fits two lines exactly); L2-07 "verrannollinen"; "elektroninsieppaus" / "elektronisieppaus"; two reasonableness checks begin with a bare number.
- Visual: the spectrum's background step; the nuclide chart's origin "0" off the corner and the alpha arrow's unexplained dot; the γ label touches the orange square; small beta labels at 390 px; "ionisoi", "kvantittunut", "nuklidi" unexplained; "tarkka lukumäärä/kokonaisluku" repeated in nearly every L1 answer; L1-06's "Käydään hajoamistavat läpi."

## What held (no finding)
All other exercise answers, mistake values and tolerances recompute: fy8-2 20 answers (largest deviation from CODATA 0,37 %), fy8-8 21 numeric answers, fy8-13 22 numeric answers (within 1,9 %); the worked examples (fy8-8 1,874 pm; fy8-13 4,0 mSv), the transfer tasks and the L2-07 least-squares calibration (916,4 keV); the simulations' models (fy8-8 U-238 chain 8 alpha and 6 beta minus to Pb-206; fy8-13 40/r² · 0,5^(d/6); fy8-2 values at the koe-1 and koe-2 settings); the Co-60 level diagram is to scale; STUK, ICRP 103 and the half-value layers of fy8-13. English and fi-easy of fy8-8 carry exactly the Finnish numbers. Finnish decimal commas render correctly on the built pages; units with numbers are LaTeX in the passages read.

## The three most valuable corrections
1. fy8-13: the two rounded-up working times (Major 17), and fy8-8: the gamma spectrum claim and the figure called measured (Major 11).
2. fy8-8: the inquiry's thread, `ennuste-1`, the gamma question, `koe-1` against `johtopaatos` (Majors 7–9, 12) and the missing `mistakes` (13).
3. fy8-2: the predictions' premises (Major 1) and the exercise set's L1-01, L3-02 (3, 4).

## Method note (for the coordinator)
`round.py` first needed `pip install -r requirements-ci.txt`. Packets came from an uncommitted scratch script that forces `scope` to full (science and pedagogy: `review_packet.packet(..., audit=True)`; visual: `visual_packet`, which with the forced scope also holds the exercise set); the agents wrote raw reports to `2026-12-02-FY8-quality-audit-3/`, never to `review/`. The pedagogy and science reviewers have no list of the dimension names; they scored by their own reading of dimensions 2–6 and 1/6, which the reviewers state in their reports (the scores above are comparable between chapters, not necessarily with other courses' audits). Two reviewers assumed a meaning for the fix classes; this report reclassifies them. One visual reviewer reported a hash mismatch (`reviews.py hash fy8-8` without `--lang fi-easy`); the packet's hash was right. Cost (subagent tokens): visual 83 k + 78 k + 80 k + 75 k + 66 k, pedagogy 105 k + 106 k + 113 k + 105 k + 111 k, science 158 k + 144 k + 154 k + 130 k + 137 k, about 1,65 M in all.
