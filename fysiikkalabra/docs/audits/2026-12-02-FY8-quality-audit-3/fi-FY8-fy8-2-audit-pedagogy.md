# Pedagogy audit: fi FY8 fy8-2 (Spektrit paljastavat atomin energiatasot)
Role pedagogy, full audit (lesson + exercise set), round 1. Content hash 581116e16614012c.
Captures opened: `review/shots/fy8-2-lab-1280.png` (experiments + simulation, 1280 px), `review/shots/fy8-2-fig-2-390.png` (lamp spectrum figure used by the tasks, 390 px). Not opened: the other figure captures, the worked example, exercise cards; figures judged from aria-labels and captions only. A 360 px view of the figure tasks was not looked at.

## Critical
None found.

## Major
1. **Predictions have no basis the student can argue from** (class C). `inquiry.json` ennuste-2: "Huoneenlämpöisessä vetykaasussa lähes kaikki atomit ovat perustilassa n = 1 ... Missä absorptiospektrin tummat viivat ovat?"; ennuste-1: "Miten syntyvien fotonien aallonpituudet muuttuvat...". The level energies (-13,6 eV, gap 10,2 eV vs visible 1,7-3,3 eV) appear only in the sim and the Kaava section, after the prediction. A student can only guess between "tasaisin välein" and "välit pienenevät", or between "UV" and "näkyvä". Fix: put one premise into each prompt (ennuste-2: the n=1 to n=2 gap is 10,2 eV and visible photons 1,7-3,3 eV; ennuste-1: drop the spacing claim or give E_n), so the prediction is a reasoning step, not a coin toss.
2. **Fluoresence slot goal has no investigation** (class C). Slot goal "spektrin muutoksen tarkastelu fluoresenssi-ilmiössä": inquiry has hook, 2 predictions, sim, 2 experiments, interpret, all on hydrogen/lamp spectra. Fluorescence is only told (lesson.md "Fluoresenssi") and met in the numeric `siirto`. Fix: an `interpret` activity with a small table (absorbed vs emitted wavelengths of 2-3 dyes, like L3-05's data) asking where the spectrum shifts and why.
3. **Level-3 task answered in the text** (class C). `exercises.json` fy8-2-L3-02 (CO2, 15,0 µm, answer 82,7 meV) versus lesson.md: "absorptiovyö on aallonpituuden 15 µm kohdalla, jossa fotonin energia on noin 0,083 eV". One formula, no reasoning; not level 3. Fix: ask for reasoning (why CO2 does not absorb visible light, using the 0,08-0,5 eV range and 1,7-3,3 eV), or move to level 2 with a different wavelength.
4. **Level-1 task repeats the worked example** (class C). fy8-2-L1-01 ("502 nm ... energiatilojen erotus ... eV") has the same structure as Esimerkki (640 nm neon, eV) and tarkistus-2 (546 nm Hg, eV): three identical tasks; CLAUDE.md: "None repeats the worked example." Fix: change L1-01 to a different one-step task (e.g. photon energy in J from frequency, or the level difference from given E_y, E_a with no conversion).
5. **Over-long paragraph** (class C). lesson.md "Energiatilat selittävät viivat", third paragraph ("Absorptio on käänteinen tapahtuma ... spektrit ovat siitä suorin todiste"), about 170 words with five ideas (absorption, re-emission, cold gas, Sun, hydrogen red line). House rule: at most about 120. Fix: split into "Absorptio ja tummat viivat" and "Miksi Auringossa vetyviiva on tumma".

## Minor
- Experiments only show the formula's output from given E_n (`koe-1`, `koe-2`); they can refute options of both predictions, but the sim computes what is being predicted. Acceptable; the grey UV lines carry koe-2. Proposed: none beyond a "which line is brightest?" step if wanted.
- `tunnista` (stage tutki) needs "jokaisella alkuaineella omat viivat", which the theory gives only afterwards; the correct option is also the longest and contains the reasoning. Fix: shorten it or lengthen the wrong ones.
- hook already states the coincidence ("osa niistä on täsmälleen siellä, missä ... vetykaasu ... lähettää"); the question then partly answers itself.
- L1-02, L1-05 need eV/J conversion, which the house definition puts at level 2. L3-03 is a two-step calculation, arguably level 2. Fix: rebalance or accept.
- hc ≈ 1240 eV nm first appears inside a pysähdy solution; introduce it in the Kaava section.
- Workload: 8 inquiry steps plus 23 exercises plus 3 checks and exit ticket; the optional marking (reflect, greenhouse, tarkistus-3) keeps the core near an hour. No change needed.

## Positive (kept)
Retrieval, error-spotting (`virhe`) and misconception feedback name the misconception; the 3 hints and 4 mistake values in `siirto` are real; exit ticket 2 (blue to violet) tests the energy argument; energy-to-internal-energy wording follows P1; L3-04 and L3-06 data are consistent (checked: levels 1,10/2,40/3,90 eV; 0,79 eV); L2-08 distractors are misconception-based; exit tickets and criteria are observable. Lab layout at 1280 px is clear: sim beside the experiments, key readouts shown, text behind boxes.

## Scores
- 2 Learning path and goals: 4
- 3 Inquiry quality (predictions, experiments, feedback): 3
- 4 Lesson form and page (figures, staging, text): 4
- 5 Exercises and exit ticket: 4
- 6 Finnish and phone usability: 4
