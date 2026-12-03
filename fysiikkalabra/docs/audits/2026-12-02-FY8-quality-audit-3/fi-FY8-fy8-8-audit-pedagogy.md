# Pedagogy audit: fy8-8 Atomiydin ja radioaktiivinen hajoaminen (fi)

Role: pedagogy, full (lesson and exercise set). Content hash at start and end: `048c15375d56ceaf`.
Captures opened: `review/shots/fy8-8-sim-390.png`, `fy8-8-fig-2-390.png` (spectrum), `fy8-8-fig-6-390.png` (levels), `fy8-8-lab-1280.png`. Everything else (the other figures, the example stages, exercise cards) judged from the packet text and `aria-label`s, not seen.
Decimal points in source tables (L2-07, L3-05, L3-06 data) are taken to be commas on the built page; not reported.

Overall: a sound lesson. The decay-equation path, the staged example, the sources (NNDC) and the exercise set are strong, and the solutions are complete. The findings are about prediction quality, the unresolved hook, and balance in the exercises.

## Critical
None.

## Major

**M1. Prediction 1 can be answered by subtraction, so it is not a prediction (fix class C).**
File: `inquiry.json`, `ennuste-1`. Evidence: the prompt says "Ytimestä lähtee alfahiukkanen eli heliumydin, jossa on kaksi protonia ja kaksi neutronia"; the distractor "Järjestysluku on $88$ ... kaikki neljä hiukkasta ovat protoneja" contradicts that very sentence, and "$Z$ = 92, A = 234" ignores the two protons. Nothing is left for the student to argue about. The experiment cannot surprise them either, and its only role is to confirm the arithmetic. Fix: ask the question before the composition is given ("Mitä alfahiukkanen on? Millainen ydin jää jäljelle?"), or predict something the data can overturn (for example how many alpha and beta steps the series has, or whether the series ends at uranium or at lead).

**M2. The hook's second question is only answered in an optional item (fix class C).**
File: `inquiry.json`, `hook` and `pohdi`. Evidence: hook "ja miksi ytimestä tulee lisäksi gammasäteilyä?"; `pohdi` has `"optional": true` and is the only place that returns to "miksi samalla voi syntyä gammafotoni". The core path never asks the student to say why gamma follows alpha (excited daughter nucleus). The `johtopaatos` criteria do not cover gamma, and the Täsmennys goal (gamma spectrum as evidence of nuclear levels) is met only by one interpret task. Fix: add to `johtopaatos` a fourth criterion or a short question on why a gamma photon follows, or make `pohdi` non-optional.

**M3. `johtopaatos` expects data the experiment need not collect (fix class C).**
File: `inquiry.json`, `koe-1` and `johtopaatos`. Evidence: the intro says "Kirjaa ainakin vaiheet 0–5", but criterion 3 is "sarja päättyy pysyvään ytimeen Pb-206" and the model answer says "8 alfa- ja 6 beetahajoamista". Both appear only at k up to 14. The prompt also asks about $N$, but no criterion does. Fix: ask the student to run the slider to the end (record the last step), or add `k = 14` to the instruction. Add a criterion for $N$.

**M4. Exercise set tilts to the wavelength calculation and repeats the worked example (fix class C).**
File: `exercises.json`. Evidence: wavelength from energy is computed in the example, `tarkistus-2`, L1-04, L2-01, L2-03, L3-02, L3-05c and L3-06c: seven of 23 exercises plus the example and a check. The slot's goal is decay equations and nuclear levels. The CLAUDE.md rule "None repeats the worked example" is breached by L1-04 and `tarkistus-2` (same steps, one energy). L1-01, L1-02, L1-03, L1-05 and L1-07 are the same one-step subtraction. Few tasks ask the student to write a complete decay equation: only L2-06 b and L2-08. None covers beta plus or electron capture as an equation, though both are taught. Fix: replace L1-04 or L2-03 and one of L3-05c/L3-06c with equation-writing tasks (beta plus, electron capture, a two-step chain written out) and a nuclide-chart reading task. Keep one wavelength task per level.

## Minor

- **N1.** `inquiry.json` `koe-1`: the experiment varies only the step `k` ("Vakiona: ei mitään") and the sim says "Malli ei laske hajoamista vaan näyttää tietokannan tiedot". It is reading a database table, not an experiment with a controlled variable, and the packet's warning about a sim that only displays the answer applies. It does show data that can refute the predictions, so it is acceptable. Better fix (class T): let the student choose the decay mode for a nucleus and see the result before the table.
- **N2.** `lesson.md`: the two cloud-chamber photos come after the nuclide-chart figure and before "Alfa-, beeta- ja gammahajoaminen". Their captions use "alfahiukkanen" and "beetahiukkasten" before the section that defines them. Move them under that section (class C).
- **N3.** `lesson.md`: "Tietyn ydinlajin nimi on nuklidi." is a bare sentence, not bold and not in the glossary. The term is then used ("nuklidikartta", "pysyvä nuklidi"). Bold it at first use or add it to `glossary.json`.
- **N4.** `fy8-8-fig-2-390.png`: the spectrum has a continuum with a step near 1040 keV that the text never mentions; the peaks are already labelled with their energies, so "Lue kummankin piikin energia kuvasta" is trivial. Drop the step or add a caption line, and consider leaving the labels off for the task (the figure ids allow a variant without the answer).
- **N5.** L2-09 (a) asks for the lowest level from the same Co-60 spectrum and levels the lesson has already shown (`fy8-8-fig-6`); the answer is in the lesson. Use another nucleus or an invented one.
- **N6.** L2-05 c: "β⁺" is written as Unicode, not LaTeX (`$\beta^+$`).
- **N7.** L1-07 is tagged `concept` but is a calculation; L1-08 and L2-05 are labelled level 1 and 2 but have a written part that the page cannot check (self-assessment of a written part is not attached). Check that the solutions give observable criteria for the written part.
- **N8.** `kertaus` (hydrogen ionisation) is only loosely tied to the topic; it is optional, so no cost.
- **N9.** Worked example: the stage "Yksikkömuunnokset" converts to joules numerically before the symbolic result is carried to the end; acceptable, but the example mixes decay equation and wavelength in one problem, which is a lot for the first example. Splitting is a restructure (class T), not required.

## What works
- The hook (smoke detector, Am-241) is authentic, and its first question is closed by `pohdi`.
- Ennuste 2 targets a real misconception (the electron is in the nucleus), and the feedback names it.
- "Etsi virhe" (C-14 to B-14) and `siirto` (U-235 to Pb-207, three hints and mistake feedback) are well designed; mistake feedback names the likely slip.
- Levels 2 and 3 use data, calibration, graphs and error analysis. Sources are named (NNDC NuDat 3).
- Workload fits an hour on the core path (hook, two predictions, one experiment, one interpret task, example, checks).
- Finnish is natural and the terms are correct. The sim at 390 px is usable: nuclide chart, controls on one row, text behind Käyttöohje, Mallin oletukset and Laskennan selitys. At 1280 px the sim sits beside the experiment (`fy8-8-lab-1280.png`) with no empty column.
- Force-diagram and SCOPE items: not applicable.

## Scores
(1–5; dimensions numbered as in the audit brief: 2 learning path and goals, 3 activities and inquiry, 4 lesson and page form, 5 exercises and exit ticket, 6 Finnish and phone usability)
- 2 Learning path and slot goals: 4
- 3 Activities and inquiry: 3
- 4 Lesson form and page: 4
- 5 Exercises and exit ticket: 3
- 6 Finnish and phone usability: 5
