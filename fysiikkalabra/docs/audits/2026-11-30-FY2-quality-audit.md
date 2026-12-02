# FY2 quality audit (report only) — 2026-11-30

`/quality-audit FY2` without `--fix` (teacher 2026-11-30 in the coordinator's chat: "Audit + fix all courses"). Only this report and the reviewers' raw reports (`2026-11-30-FY2-quality-audit/`, 30 files) are added; no content, `lang/`, script or template file is changed. Major and Critical findings are fixed in PR 2; Minor findings and every new or changed figure wait for the teacher (back 2 Dec).

## Scope (a sampling)
Model: `docs/audits/2026-11-30-fy9-quality-audit.md`. All three reviewers (visual & editorial first, then pedagogy and science, the PASS reports were *not* relied on) judged each item as a full audit from forced full packets (`review_packet.py` returns mode none for a current PASS, so the packets were made with the scope forced to full by a scratch script, not committed). Raw reports are in `2026-11-30-FY2-quality-audit/<role>-<item>.md`.

| item | what | content hash (fi) |
|---|---|---|
| `fy2-2` + its exercise set | first third of the course (fi) | `acfff69f3560b15f` / `4e7c5cec5ef77cce` |
| `fy2-5` + its exercise set | middle third (fi); the lesson also **en** and **fi-easy** | `ccbcb98865437f9c` / `da86523c46c3ef3e`; en `b8dadbad19fb3594`; fi-easy `9508e2e27287c169` |
| `fy2-8` + its exercise set | last third (fi) | `2f325f392884a173` / `3abf4d8724bef942` |
| `FY2-sovella` | Sovella itsenäisesti (2 tasks, 32 points) | `83530c0cd8777982` |
| `FY2-koe` | Esimerkkikoe | `de592b8af351e9f4` |

Not sampled: `fy2-1` (open #937 changes it), fy2-3, fy2-4, fy2-6, fy2-7, the en and fi-easy versions of the other items, the Sovella set and exam in en and fi-easy. Limits stated by the reviewers: the visual reviewers opened the key figure, example and theory captures and contact sheet 1, not every capture (each report's "Checked" lists what was opened); the pedagogy reviewer of fy2-2 and fy2-5 did not open simulation or exercise-solution captures; the en and fi-easy judgements rest on text and a programmatic parity check against fi (the science reviewer's script compared every number, correct-option flag, tolerance and mistake value: identical). Hashes were unchanged at the end of each report except where a reviewer says it did not re-run them (fy2-5 exercises, en, fi-easy pedagogy).

## Preconditions
- **`main` CI**: the latest `fysiikkalabra-ci` run on `main` (`dd0ef725`) completed with success. Not a red `main`.
- **Open pull requests touching FY2** (2026-11-30): #937 (fy2-1: review task and inquiry heading; 16 FY2 files) and #933 (5d, one FY2 file). Neither changes an audited item here. PR 2 must wait for #937 to merge and then merge `origin/main`.
- **Deterministic checks**: `round.py fy2-2,fy2-8` and `fy2-5` (fi, en, fi-easy): every check ok, nothing to review (all PASS current). `practice.py check FY2`: fi, en, fi-easy OK (2 tasks, 32 points).
- An audit report is not a gate report: it never replaces the PASS that publishes content.

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy2-2 | PASS (0 Major) | PASS (0 Major) | PASS (0 Major) |
| fy2-2 exercises | PASS | PASS | PASS |
| fy2-5 fi | PASS | **FAIL (2 Major)** | PASS |
| fy2-5 en | PASS | **FAIL (2 Major)** | PASS |
| fy2-5 fi-easy | PASS | **FAIL (2 Major)** | PASS |
| fy2-5 exercises | PASS | PASS | PASS |
| fy2-8 | PASS | PASS with 3 Major | PASS |
| fy2-8 exercises | PASS | PASS with 2 Major | PASS |
| FY2-sovella | PASS | PASS with 3 Major | PASS |
| FY2-koe | PASS | PASS with 3 Major | PASS |

(The pedagogy reviewer of fy2-8, Sovella and koe wrote PASS although it lists Major findings; the fy2-5 reports say Major findings "normally block" and give FAIL. The report counts both as Major.)

Findings: **Critical 0 · Major 13 distinct (17 per report: the two fy2-5 Majors recur in fi, en and fi-easy) · Minor 143 per report** (visual 49, pedagogy 63, science 31; some findings are reported by two reviewers or carry over between languages; counted per reviewer, not de-duplicated). No reviewer found a wrong number: the science reviewer recomputed every numeric answer of every item (scripts outside the repo) and all agree with `answers.py`, `lesson-answers.py` and the solutions.

### Scores (1–5, only where a reviewer gave one; blank means not scored)
| item | visual (illustr. · typogr. · Finnish · a11y) | science (dim 1 / dim 6) | pedagogy |
|---|---|---|---|
| fy2-2 | 4 · 5 · 4 · 5 | 4 / 4 | dims 2–6 at 3–4 (raw report) |
| fy2-2 exercises | 4 · 5 · 5 · 5 | 5 (exercise physics) | raw report |
| fy2-5 fi / en / fi-easy | 4 · 4 · 4 · 5 each | 4 / 4 each | effectiveness 3, experimental reasoning 3, others 4 (all three languages) |
| fy2-5 exercises | 4 · 4 · 4 · 5 | 5 | raw report |
| fy2-8 | 4 · 4 · 4 · 4 | 4 / 4 | raw report |
| fy2-8 exercises | 4 · 4 · 4 · 4 | 4 / 4 | raw report |
| FY2-sovella | 4 · 4 · 4 · 4 | 5 / 5 | raw report |
| FY2-koe | 4 · 4 · 4 · 4 | 4 / 4 | raw report |

(Dimensions not named were not scored in this summary; the exact pedagogy scores are in each raw report's "## Scores".)

## Critical
None.

## Major
Marking: **[fix]** = corrected in PR 2 (FY2's own files); **[teacher]** = needs a new or changed figure, a shared file or a decision, recorded under "Opettajalle palattuaan" in PR 2.

### fy2-5 (fi, en, fi-easy — the same two findings in all three; pedagogy)
1. **`ennuste-2` cannot be refuted and is disclosed by the next task** [fix]. Target: `inquiry.json` `ennuste-2`, `ruoka` text, `johtopaatos` criterion 4 (all three languages). Evidence: the prediction's second half ("kuvaavat eri asiaa", food label versus heat of combustion) is a claim no evidence in Tutki can confirm or refute; the `ruoka` task text states "se kuvaa elimistön hyödynnettävissä olevaa energiaa" before the student acts; the prompt's second question ("Voiko lukuja verrata … samana fysikaalisena suureena?") signals the trap. Proposed fix: the prediction asks only which number is larger (22 against 15 MJ/kg, testable); the food-versus-fuel distinction stays in the theory and the check `check-c3`.
2. **The hero picture shows the answer to `ennuste-1` and cues flame size as energy** [teacher: a changed figure]. Target: `lesson.md` hero `fy2-5-hero.webp` (aria-label "bensiinin liekki on selvästi suurempi kuin puun", capture `fig-1-390`). Evidence: a big flame by the petrol can, a small one by the logs, before the student commits to ennuste-1; flame size as a cue for energy released is itself a misconception. Proposed fix: equal flames (the scales show equal masses) and let the energy bars of the Ydinajatus figure carry the difference. A new or changed drawing waits for the teacher.

### fy2-8 lesson (pedagogy)
3. **Prediction 2 cannot be argued about, and its table is not an experiment** [fix]. Target: `inquiry.json` `ennuste-2`. Evidence: correct option "Suurimmat kivihiilellä ja pienimmät tuulivoimalla, koska tuulivoimalassa ei polteta polttoainetta"; the prediction has no `reveal`, so no experiment refutes it, `aineisto` asks only a multiplication; most students pick it on common knowledge. Proposed fix: predict a magnitude (how many times larger coal is than wind), reveal after `aineisto` (`reveal.after: "aineisto"`) and let the table refute a "wind is zero" guess. The science reviewer's Minor on the same prediction is fixed together: the correct answer holds under life-cycle accounting (IPCC, CO₂ of burning biomass counted as zero) which the prompt does not say, and the biomass distractor's feedback leans on "more carbon per mass" although per unit of energy burning wood releases more CO₂ than coal.
4. **Slot goal "maankäyttö" is only stated, never acted on** [fix if a named source can be verified, otherwise teacher]. Target: `lesson.md` "Päästöt eivät ole ainoa peruste" (five bullets, no figure) and `inquiry.json` `kuljetus`. Evidence: land use and transport are qualitative bullets and one choice task; the order-of-magnitude comparison first appears in exercise L3-02. Proposed fix: one data row or small table of land use per kWh with a named source in the lesson, tied to `muut-perusteet`.
5. **Workload above one hour** [fix]. Target: `inquiry.json` core path (hook, 2 predictions, sim and experiment, 3 interprets, example, kuljetus, siirto, 5-part `perustele`, exercises, 3 checks, exit). Proposed fix: make `alkupera` and `siirto` optional or merge them with `aineisto`; shorten `perustele` to three parts.

### fy2-8 exercises (pedagogy)
6. **Level-2 tasks that are level-3 work** [fix]. Target: `exercises.json` fy2-8-L2-10 (a–e), fy2-8-L2-11 (a–d). Evidence: L2-10 asks to compare three countries, compute a ratio, explain 16 g/kWh against 57,47 g/kWh and assess a claim; only part c is checked. Proposed fix: move both to level 3 or cut each to a, b, c and a one-line explanation. (The science reviewer's Minor on the same tasks is fixed together: the Fingrid readings do not add up, production plus import differs from consumption by 25–52 MW.)
7. **Exercise needs what the lesson does not teach** [fix]. Target: fy2-8-L1-07 (weather and climate). Evidence: the correct option "tammikuun keskilämpötila … jaksolla 1991–2020"; neither the lesson nor the brief defines climate as a long-term average. Proposed fix: one sentence in the lesson ("ilmasto on sään pitkän ajan keskiarvo") or a source-based statement the student interprets.

### FY2-sovella (pedagogy)
8. **fy2-s2 pays for form, not physics** [fix]. Target: `tasks.json` fy2-s2 parts a, b. Evidence: part a criterion 1 "Molemmista lähteistä on lähdemerkintä … tekijä, otsikko, julkaisuvuosi, verkko-osoite ja lukupäivä" (1 p of 3); part b criterion 2 "Kummankin lähteen luku on kirjoitettu oikein suureineen ja yksiköineen" (1 p of 3); the task has no calculation. Proposed fix: keep the source comparison, cut the citation and copying points to one, add a part that uses one of the two numbers in a calculation (e.g. the household's annual emission, m = e·E) and tests how much the source difference changes the answer. (Science Minor on the same task: the model answer's citation has no web address though the criterion asks for one.)
9. **Coverage gaps closed by tagging** [teacher if it needs a new graph figure, otherwise fix]. Target: `docs/coverage/FY2.md` rows "Kuvaajat ja aineiston analyysi" and "Kokeellinen päättely" (each "ohut näyttö: 1 p"). Evidence: the 1 p for experiment is fy2-s2 c criterion "Luvun epävarmuus on arvioitu", tagged `experiment`; the 1 p for graph is fy2-s1 d (reading a table share, tagged `graph`); neither task has a graph, a measurement or a design (`CLAUDE.md`: a gap is closed by a better activity, not by tagging). Proposed fix: a measured daily power curve or the seasonal table as a bar chart to read and sketch (a new figure goes to the teacher; a table-based variant is a fix), or a measurement-design part.
10. **Parts a and b of fy2-s1 are level-2 chapter work** [fix]. Target: `tasks.json` fy2-s1 a, b. Evidence: part a gives E = k·P_n·t via the definition of k and asks only for the number of turbines; part b m = e·E with e given; together 6 p of 18 are single-step calculations. Proposed fix: merge a and b into one part of 4 p, or make b select the three options itself.

### FY2-koe (pedagogy)
11. **No Osa 2 task with measurement uncertainty or reliability** [fix]. Target: `tasks.json` fy2-k2…fy2-k5. Evidence: `docs/exam-guidelines.md` requires across the four tasks at least one graph from data, one explanation part and one task with measurement uncertainty or reliability; "epävarmuu", "Delta x" and "Delta m" appear nowhere in the file. Proposed fix: a part in k4 (or replacing k2 d) where the monthly kWh readings carry a stated uncertainty and the student judges whether the difference of two months is real.
12. **The emission model of the last chapter is never calculated** [fix]. Target: whole exam. Evidence: k3 c gives "puu noin 112 g/MJ, kevyt polttoöljy noin 74 g/MJ" but asks only "Millä edellytyksillä …"; k5 d and k4 d are qualitative; Osa 1 j is the only greenhouse-effect item; a student can reach 70 p without computing m = e·E. Proposed fix: a calculation part in k3 (the annual emission of both boilers from 18 000 kWh with the efficiencies) before the pondering part c.
13. **k3 c and k6 d give the structure of the answer** [fix]. Target: `tasks.json` fy2-k3 c "Pohdi hiilen alkuperää, metsien kasvua ja tarkastelujakson merkitystä" lists the three rubric points (2 + 1 + 2 p); the guideline says a demanding part names neither formula nor method. Proposed fix: "Millä edellytyksillä … ? Perustele." and keep the points in the rubric only.

Two objective numeric inconsistencies were reported by the science reviewer as Minor and are fixed with the Majors of the same items because they are plain errors: koe k5 a) rubric says "noin 175 GWh" but the model solution gives 180 GWh, outside its own ±2 % tolerance; fy2-5 exercises L3-04 solution "4024 kg − 3313 kg = 710 kg" (4024 − 3313 = 711, visual reviewer). Everything else Minor waits.

## Minor (143 per report; not fixed; the raw reports hold the quotes and captures)
Recurring themes, by area:
- **Hero and figures** (visual): fy2-2 hero shows a loaf of bread while the text speaks of puuro; the "kasvi" label of the chain figure floats off its icon; fy2-2 exercises `tikapuut-kohteet` guide line cuts a label; fy2-8 bar chart says "tuuli" while text and table say "tuulivoima"; koe bar chart x-axis "kk" only and bars in the blue reserved for velocity; fy2-5 palette green on e = 22 MJ/kg. Any change to a drawing waits for the teacher.
- **Units and typography** (visual): the same unit set as a stacked fraction in solutions and tables but as a slash in running text (fy2-5, fy2-8 exercises, Sovella); inline fractions stretch the line height at 390 px (Sovella, koe); koe k6 b model answer starts a chain with a bare fraction; a year range breaks at the dash; fy2-5 "Lähteet" lines cut with an ellipsis (fi, en, fi-easy); the exercise task-table caption squeezed to four short lines (task 5-16; a shared-component fix).
- **Terms** (visual, pedagogy, science): "muuntuu lämmöksi" against fy2-2's "lämpöenergia"; en uses "heat of combustion" and "heating value" for the same quantity; fi-easy leaves "verrannollinen", "kumota", "ilmakuiva", "suure" and "jyrsinturve" unexplained (NOTES §12.3); a feedback calls statistical table values "mittaukset".
- **Pedagogy**: fy2-5 kWh cross-reference points to the joule chapter, kWh is taught in Teho; fy2-5 exit ticket has one plug-in question; fy2-5 Tutki's only step that builds E = Hm (`rakenna`) is optional; fy2-5 L3-04 and L3-05 near-duplicates, L3-02 is level 2; fy2-2 koe-2 uses the EJ prefix not in the prefix chain; fy2-2 L1-11 uses kW before Teho; fy2-8 exercises L1-01, -02, -03, -08 are the same one-step product; fy2-8 L1-05 prints the bar value; Sovella and koe lack items on efficiency, transmission and a graph; koe k6 and k1 i figures without a named source.
- **Science (Minor only)**: fy2-2 petrol and food compared without saying a food label gives usable energy and a fuel's value the energy released; fy2-2 L3-01 daily average against peak demand; fy2-2 L3-05 37 MJ/kg is pure fat; fy2-5 "kuivan puun 16,2 MJ/kg" without a moisture content against 19,0 MJ/kg at 0 % in L2-05; fy2-5 L2-05 and L3-05 solutions name the wrong datum for the significant figures; fy2-5 `lesson-answers.py` has keys for exit-ticket questions that do not exist; fy2-8 `ennuste-1` and `tarkistus-1` feedback state "noin 33 K" as a fact although the theory calls −18 °C an illustration; fy2-8 exercises L1-09, L2-04, L3-01, L3-03 give real emission factors and energy contents without a named source; koe k1 j wording "lähes esteettä" and "johtuu" against the chapter's "suurelta osin"; koe k3 heating values and k6 capacities without a source; en "two kilograms of firewood have the same mass" does not make sense.

## What held (no finding)
Every numeric answer, mistake value, tolerance and rubric sum recomputed independently by the science reviewer agrees (fy2-2 also the simulation's 28 energy values; the to-scale figures — fy2-2 energy ladder and 800 kJ split, fy2-5 heating-value bar chart and wood/petrol energy bars — are to scale). The en and fi-easy files of fy2-5 carry the physics of the fi file unchanged. All deterministic checks ok.

## The three most valuable corrections
1. fy2-5 `ennuste-2` (Major 1, all three languages) and the fy2-8 `ennuste-2` (Major 3): predictions that the later evidence can actually confirm or refute.
2. FY2 exam (Major 11–13): add the missing measurement-uncertainty part and a calculation of m = e·E, and stop listing the rubric points in k3 c.
3. Sovella fy2-s2 and the coverage gaps (Major 8–10): points for physics instead of citation form, and a graph activity instead of a tag.

## Method note (for the coordinator)
Packets: lessons and exercise sets `review_packet.py` with the visual and exercise scope forced to full (`/tmp` scratch script `force.py`, not committed), Sovella and koe `practice.py packet FY2[/koe] --role science|pedagogy` and `item_packet` with the visual status forced to non-PASS. Agents: visual-editorial-reviewer Sonnet medium (2 runs), pedagogy-reviewer Sonnet medium (2), science-reviewer Opus medium (2), one run per role and batch (A: fy2-2 and fy2-5; B: fy2-8, Sovella, koe), each writing to the raw folder instead of `review/` so the PASS reports stay untouched. Subagent tokens (final contexts): visual 142 k + 112 k, pedagogy 185 k + 175 k, science 246 k + 259 k, about 1 120 k in all (not split per audited id; the 350 k per id limit is not exceeded: eight audited items).
