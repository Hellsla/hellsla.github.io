# FY6 quality audit, second sample (report only) — 2026-12-01

`/quality-audit` without `--fix`, work queue 43 (teacher 2026-11-30 "Audit + fix all courses", 2026-12-01 "lisää työntekijöitä"). The second sample of FY6 covers three chapters the first sample ([2026-11-30-FY6-quality-audit.md](2026-11-30-FY6-quality-audit.md), PR #956) did not: fy6-5, fy6-10 and fy6-14. Only this report and the reviewers' raw reports (`2026-12-01-FY6-quality-audit-2/`, one file per item and reviewer) are added; no content, `lang/`, script or template file is changed. Critical and Major findings are corrected in a second pull request; Minor findings, every new or changed figure and every shared-component change wait for the teacher.

## Scope

Sampled on `main` (`5b00a218`), all three reviewers on every item, visual & editorial launched first, each a fresh full audit (the audit packets were forced to full mode with a scratch script; the gate reports `review/*.md` were never written, the audit reports are `audit-<role>.md`, copied into the raw folder and removed from `review/`).

| item | what | hash |
|---|---|---|
| `fy6-5` fi | Kirchhoffin lait ja potentiaali virtapiirissä | `e32cb3f3905b9185` |
| `fy6-10` fi | Sähkövaraus ja Coulombin laki | `ae1c92122e8dcf22` |
| `fy6-14` fi | Puolijohteet, diodi, LED ja aurinkokenno | `45629dba57e420f0` |
| `fy6-5` en | translation of fy6-5 | `717581791b04f4d7` |
| `fy6-5` fi-easy | translation of fy6-5 (S2, also against NOTES.md §12) | `f4b7d6175c40087d` |

Not sampled: the other chapters (fy6-3, -8, -13 were the first sample), the English and fi-easy versions of fy6-10 and fy6-14, the Sovella set and the Esimerkkikoe (first sample).
Limits stated by the reviewers: the visual reviewers opened contact sheets and a part of the full-size captures (each report's "Checked" lists them); the three pedagogy reviewers of fy6-10, fy6-14 and the fy6-5 translations had no captures (dimension 6 and layout not assessed from captures); the exercise sets were judged inside the visual reports (`## Exercises`), not by science or pedagogy (their packets put them out of scope).

## Preconditions
- **Open pull requests** (2026-12-01): #970 (fy6-3 en, not a chapter of this sample), no open FY6 content pull request touches fy6-5, fy6-10 or fy6-14. #936 (FY6 simulations) is merged.
- **Deterministic checks**: `round.py fy6-5,fy6-10,fy6-14 --lang fi`: checks ok for all three, generated files up to date, "no review needed" (every PASS current). The run rewrote `review/checks.txt` of fy6-5 and fy6-10 in the working tree; those two files are not part of this pull request.
- **`main` CI**: the latest finished `fysiikkalabra-ci` runs on `main` were `success`; the run of the newest merge was still running when the audit started.

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy6-5 fi | PASS | PASS (1 Major) | PASS |
| fy6-10 fi | PASS | **FAIL** (1 Critical, 2 Major) | PASS |
| fy6-14 fi | PASS (1 Major, figure) | PASS (1 Major) | PASS |
| fy6-5 en | PASS (1 Major, shared CSS) | PASS (1 Major) | PASS |
| fy6-5 fi-easy | PASS | PASS (3 Major) | PASS |

An audit verdict is not a gate report and never unpublishes content.

Findings: **Critical 1 · Major 10 · Minor about 73** (per item and reviewer, not de-duplicated: a finding shared by fi, en and fi-easy counts once per item; the counts are the reviewers' own lists).

### Scores (1–5; blank = not scored)
| item | reviewer | scores |
|---|---|---|
| fy6-5 fi | science | dim 1 = 5, dim 6 = 5 |
| fy6-5 fi | pedagogy | dim 2 = 4, 3 = 4, 4 = 4, 5 = 4, 6 = 4 |
| fy6-5 fi | visual | illustrations 4 · typography 5 · Finnish 4 · accessibility 4 |
| fy6-10 fi | science | dim 1 = 5, dim 6 = 5 |
| fy6-10 fi | pedagogy | dim 2 = 3, 3 = 3, 4 = 4, 5 = 4, 6 = 3 |
| fy6-10 fi | visual | 4 · 5 · 4 · 4 |
| fy6-14 fi | science | dim 1 = 5, dim 6 = 4 |
| fy6-14 fi | pedagogy | dim 2–6 = 4 each |
| fy6-14 fi | visual | 4 · 5 · 4 · 5 |
| fy6-5 en | science | dim 1 = 5, dim 6 = 4 |
| fy6-5 en | pedagogy | dim 2 = 4, 3 = 4, 4 = 4, 5 = 4, 6 = 3 |
| fy6-5 en | visual | 4 · 5 · 5 · 4 |
| fy6-5 fi-easy | science | dim 1 = 5, dim 6 = 5 |
| fy6-5 fi-easy | pedagogy | (see raw report; dim 6 not assessed) |
| fy6-5 fi-easy | visual | 4 · 4 · 4 · 4 |

## Critical

1. **fy6-10 fi (and fi-easy), "Yleinen virhekäsitys" states wrong physics** (pedagogy; checked in the source by the worker). Target: `content/fi/FY6/fy6-10/lesson.md:225` and `content/fi-easy/FY6/fy6-10/lesson.md:227` (the English version to be checked in the second pull request). Evidence: "Coulombin laissa on varausten tulo, joten kummankin varauksen kaksinkertaistaminen kaksinkertaistaa saman voiman". Doubling both charges doubles the product twice, so the force becomes four times; the lesson's own exit ticket (`exit-ticket.json:8`) uses the product `2 · 2`, and the lesson text (line 119) says that doubling one charge doubles the force. Proposed fix: "kun toinen varaus kaksinkertaistuu, voima kaksinkertaistuu; kun kumpikin kaksinkertaistuu, voima nelinkertaistuu", in every language. Note: the fy6-10 science reviewer recomputed every number and passed this paragraph, which holds no number; the finding is a statement of physics found by the pedagogy reviewer.

## Major

1. **fy6-10 fi, a learn goal is never acted on** (pedagogy). Target: `inquiry.json` (`learn`, goal 3 "kuvailemaan pistevarauksen sähkökenttää kenttäviivojen avulla"). Evidence: "kenttäviiv" occurs in `inquiry.json` only in `learn` (line 7) and in the simulation's usage text; no prediction, experiment or check has the student read field lines. Proposed fix: one check or experiment step on the existing simulation's field-line toggle (no sim change), or drop the goal from `learn` if the teacher prefers.
2. **fy6-10 fi, workload over one lesson** (pedagogy). Target: `inquiry.json`, lesson structure. Evidence: charging, induction, polarisation, current, field, Coulomb's law and superposition with three predictions, two experiments and three checks (reviewer's count). Proposed fix: make an experiment or prediction optional or move one to *Lisää tutkittavaa*, without removing content.
3. **fy6-14 fi, the LED/diode characteristic is not required work** (pedagogy). Target: `inquiry.json`. Evidence: koe-4 (threshold voltage per component) is `"optional": true` (`inquiry.json:315`); koe-1 and koe-2 use table values; the only graph check (`tarkistus-2`) reads the solar cell curve. Proposed fix: a graph check on the LED curve, or make koe-4 required.
4. **fy6-14 fi, legend labels touch a curve in the `ominaiskayra` figure** (visual). Target: figure `ominaiskayra` (teacher-approved, carried over). Evidence: "punainen LED" and "sininen LED" touch the black silicon-diode curve (390 px capture, enlarged crop). A figure change: **not corrected in the second pull request**, left for the teacher ("Opettajalle palattuaan").
5. **fy6-5 fi, the voltage law is taught for one loop only** (pedagogy). Target: `lesson.md` (`## Kaava`, rule ΔV = −RI along the current; `lesson.md:94` in the English version, same in fi). Evidence: no sign rule against the current and no two-source loop, while exercise L3-04 needs exactly that; the science reviewer's Minor 2 and 5 name the same sentence and the summary line `lesson.md:211`. Proposed fix: state the sign rule for both directions (ΔV = +RI against the current) and "kun silmukassa on yksi lähde" where the summary says the source voltage is shared; no new worked example, no new figure.
6. **fy6-5 en, expand icon overlaps the first line of exercise cards** (visual; also Minor in fi and fi-easy). Target: shared task-card CSS (`templates/site.css`), tasks 5-3, 5-4, 5-9, 5-12, 5-16, 5-17, 5-19 at 1280 px. A shared change: **not corrected here**, left for the teacher; it affects every chapter (the first audit's Minor lists the same icon in fy6-3 and fy6-8).
7. **fy6-5 en, the bird section has no circuit figure** (pedagogy). Target: `lesson.md`, "A bird on a wire"; only a photo is given. A new figure: **not corrected here**, left for the teacher.
8. **fy6-5 fi-easy, a conclusion does not follow from the numbers before it** (pedagogy). Target: `content/fi-easy/FY6/fy6-5/lesson.md:70` ("Siksi rinnakkaisten haarojen yli on sama jännite"; the numbers before it never derive I₁ = 0,30 A or U₁ = 3,0 V). The same closing sentence is in the Finnish version (`lesson.md:70`) and the Finnish visual reviewer calls it a premise repeated as a conclusion (Minor). Proposed fix: say why the two branches share the voltage (both start at the junction and end at the source's other terminal) in fi, fi-easy and en.
9. **fy6-5 fi-easy, "Yleinen virhekäsitys" gives away the "Etsi virhe" task** (pedagogy). Target: `content/fi-easy/FY6/fy6-5/lesson.md:205`: the same circuit, the same wrong calculation (9,0 V : 30 Ω = 0,30 A), the correct 6,0 V and the branch currents. Proposed fix: describe the mistake in words without the task's numbers, in fi-easy; the fi and en versions to be compared first.
10. **fy6-5 fi-easy, the worked example has no circuit figure** (pedagogy). A new figure or reuse of the chapter's circuit figure at the example: a figure change, **not corrected here**, left for the teacher.

## Minor
(Counts in brackets; the raw reports hold the quotes, files and proposed fixes. Nothing here is fixed in the second pull request unless it is the same sentence as a Major.)

### fy6-5 (fi; en and fi-easy repeat the shared ones)
- Visual (8): the 3 V gridline runs through the "−6,0 V" label in `potential-graph`; ground symbol overlaps F and meter leads cross the circuit in the simulation, canvas text 8–9 px at 390 px; the example uses R₂ = 60 Ω, R₃ = 30 Ω while the figures use R₂ = 30 Ω, and its Sijoitus skips 1/R₂₃ = 1/20 Ω; "Lintu on rinnakkainen haara …" is clumsy; stray full stop after display maths in `exit-ticket.json` item 2; L3-04 and L3-05 have no circuit figure; the task-5-5 graph has y ticks every 2 V on 1 V gridlines.
- Pedagogy (4): the hook's bird current is never computed; the experiments only confirm the simulation's formulas; ennuste-2's prompt hints at the answer; L2-08 and L3-02 echo the worked example.
- Science (5): `lesson.md:212` "summa −3,0 V ja −6,0 V" vs +9,0 V (signs); the summary's "jännite jakautuu silmukan vastuksille" lacks "yksi lähde" (see Major 5); ennuste-2 feedback "vähitellen" vs the stepwise model; the retrieval task's 4,0 V across the bird is hypothetical (real value about 2 mV); the simulation's "haarautumispiste B".

### fy6-5 en
- Visual (3): R₂ in `fig-6` stands for the parallel pair and is not said; voltmeter lead crosses the circuit; 5-19 solution shows 0.1333 A with four figures where the data has two.
- Pedagogy (8): ennuste-2's correct option states the conclusion; the hook has no committed answer; the only zero-point experiment is optional while `tarkistus-2` depends on it; koe-1 only recomputes the predicted formula; the correct option of `virhe` is much the longest; the transfer task ends without the bird's current; both exit-ticket questions are one subtraction; the example's results repeat the theory figure's values.
- Science (2): prediction 2 "changes only at the resistors" (should add "and the source"); the voltage-law rule only covers a resistor crossed along the current (= Major 5).

### fy6-5 fi-easy
- Visual (8): "valokaari", "vertailukelpoinen" unexplained, "Ihmiselle tilanne ei ole vertailukelpoinen" is stiff; short dark segments on the V = 0 line under A, B (and C in 5-5) in `fig-6` and the 5-5 graph; the first slider label touches the graph panel's shadow edge at 390 px; "nollakoh-ta (V)" breaks mid-word in the koe 3 readout; nine short sentences in a row in "Virta ei kulu"; the 5-5 solution says both "exact to the gridline" and "two significant figures"; L3-04 solution "= 630 V Ω" runs into the next sentence; lone full stops after display blocks in L2-05, L2-07, L3-04, L3-05.
- Pedagogy (5): some wording hard for S2; one `virhe` distractor does not match the student's shown calculation; check 1 tests the series-current idea, not the Kirchhoff laws; stage 5's chain starts with a bare expression; the second "Potentiaali" paragraph is about 130 words.
- Science (4): the conclusion's "Virtaa ei katoa eikä synny" should be about charge; the 4,0 V across the bird should be marked hypothetical; ennuste-2 order A→F vs F→A; power lines carry alternating current while the model is DC (optional half-clause).

### fy6-10 (fi)
- Visual (6): the balloon floats free of the wall in the hero figure while the question says it sticks (teacher-approved figure); "Hankaamalla varatun ilmapallon varaus…" is awkward; the test charge in `kentta` is not labelled; the F/4, F/9, F/16 labels in `kuvaaja` are tiny at 390 px; simulation canvas text small and no 0 tick on the y axis; the last paragraph of the L2-10 solution (about 70 words) should be split.
- Pedagogy (4): Daniel's feedback in prediction 3 does not repair the "sticky balloon" idea; the Miksi line and the hook say the wall has "ei sähkövarausta" though it is neutral; the "Kaava ratkaistuna" stage only restates the law; one sentence about the charged balloon is ambiguous.
- Science (3): `lesson.md:49` earthing sentence omits that the earth connection is broken before the charged body leaves and that the conductor keeps the opposite sign (borderline B); `inquiry.json:115` still says "Teoriatiivistelmä" (the stage is "Teoria"); `lessons/FY6/fy6-10/lesson-answers.py:30` `vety-suhde` is not used by the lesson.

### fy6-14 (fi)
- Visual (5): "Miksi LED tarvitsee etuvastuksen" is about 165 words; the bulb sentence "lamppu rajoittaa itse virtaansa" appears twice; `U_t` and `I_k` in `kenno` sit close to the axes at 390 px; the two `teho` panels label axes unevenly; the L2-07 solution ends with a display block followed by a lone full stop.
- Pedagogy (4): "LED syttyy vain toisin päin" is ambiguous (Miksi and `pohdi`; better "yhteen suuntaan"); the hook states the 1,2 W result that ennuste-2 and the exit ticket ask; `simulaatio.model` and `calc` call the 10 mA point "kynnysjännite"; `tarkistus-3` says the bulb limits its own current without saying it is rated for that voltage.
- Science (4): the threshold voltage is defined three ways (lesson, `calc` box, glossary with "eU ≈ hf", outside FY6); the lamp "limits its own current because its resistance grows" is a partial reason (the filament is a resistance sized for the battery voltage), `lesson.md:17`, `:107`, `inquiry.json:602`; koe-2's reverse test at 5,0 V is about a red LED's reverse limit, 3,0 V is safer; `lesson-answers.py:103, :108` have "koe 3" and "koe 4" swapped.

## What held (no finding)
Every number of the three chapters and of the fy6-5 translations was recomputed independently by the science reviewers (one script per item, not committed) and agrees with the content; simulations implement the lessons' models and provide every value the experiments record; each experiment locks all but the parameter it varies; every multiple-choice item has exactly one correct option with correct feedback; figures are to scale where the lessons say so (potential graph 20 px/V, junction arrows 3:2:1); the energy wording follows the P1 guardrail. Deterministic checks (layout, latex, lint, i18n, inquiry) are ok for the three chapters.

## The three most valuable corrections
1. fy6-10: the wrong statement that doubling both charges doubles the force (Critical), in every language, with the field-line goal made an activity (Major 1).
2. fy6-5: the sign rule against the current and the "one source" condition (Major 5), and in fi-easy the giveaway paragraph and the non-sequitur conclusion (Major 8, 9).
3. fy6-14: a required activity on the LED/diode curve (Major 3), together with the ambiguous "toisin päin" wording and the threshold-voltage name in the simulation's texts.

## For the teacher on returning (not done in the second pull request)
- Shared: the expand icon over the first line of task cards (Major 6).
- New or changed figures: legend labels in `ominaiskayra` (Major 4); a circuit figure for the bird section (en, Major 7) and for the fi-easy worked example (Major 10); the unlabelled test charge, the tiny `kuvaaja` labels and the hero balloon in fy6-10; `fig-6` dark segments.
- Structure: whether fy6-10 loses a stage or an experiment to fit one lesson (Major 2).

## Method note (for the coordinator)
`round.py` finds "no review needed" for a current chapter, so, as in the first FY6 audit, the audit packets were made with a scratch script that forces the scope of every reviewer to full (`review_packet.packet(..., audit=True)` for science and pedagogy, `visual_packet` for visual); the script is not committed. The visual reviewers were told to write `audit-visual.md` (their packet names `visual.md`, the gate report). Captures: `screenshot.py <id> --if-stale` for fi, and `--lang en` / `--lang fi-easy` for fy6-5. The sample covers the translations of one chapter only. Cost: 15 reviewer agents (science Opus ×5, pedagogy Sonnet ×5, visual Sonnet ×5), subagent tokens as reported at hand-back: visual 55–101 k each, pedagogy 75–96 k, science 112–137 k (about 1,4 M in all); the audit step ran `round.py` for three chapters (20 min).
