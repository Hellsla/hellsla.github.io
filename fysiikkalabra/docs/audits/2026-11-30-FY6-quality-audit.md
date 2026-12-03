# FY6 quality audit (report only) — 2026-11-30

`/quality-audit` without `--fix`, work queue 43 (teacher 2026-11-30, coordinator's chat: "Audit + fix all courses"). Only this report and the reviewers' raw reports (`2026-11-30-FY6-quality-audit/`, one file per item and reviewer) are added; no content, `lang/`, script or template file is changed. Critical and Major findings are corrected in a second pull request; Minor findings and every new or changed figure wait for the teacher (2 Dec).

## Scope (a sampling)
Sampled on the current `main` (`dd0ef725`), all three reviewers on every item (visual & editorial first), each as a fresh full audit; the current PASS reports were not relied on (the audit packets were forced to full mode, scratch scripts not committed; the gate reports `review/*.md` were never written, the audit reports are `audit-<role>.md`).

| item | what | hash |
|---|---|---|
| `fy6-3` fi | Resistanssi ja Ohmin laki (first third) | `ae1f462eff7c92a8` |
| `fy6-8` fi | Lähdejännite ja sisäinen resistanssi (middle) | `9f4f47390e92288f` |
| `fy6-13` fi | Kondensaattori ja sen energia (last third) | `8cbd2cf885e59b88` |
| `fy6-3` en, fi-easy | translations of the first chapter | `7cbfe68258311b7d`, `9fa6f1be9fd74951` |
| FY6 Sovella itsenäisesti fi, en, fi-easy | 4 tasks | `2d8bc437a6bc72e9`, `1d512ee12420595c`, `9531f6927031d399` |
| FY6 Esimerkkikoe (fi only) | 7 tasks | `b1a896e1400b409c` |

Not sampled: the other 13 chapters, the English and fi-easy versions of fy6-8 and fy6-13.
Limits stated by the reviewers: the visual reviewers opened contact sheets and a part of the full-size captures (each report's "Checked" lists them; the stage captures and, for the Sovella/koe sets, some stage captures were not opened); the pedagogy reviewers of the fy6-3 translations and of the three Sovella sets had no captures (dimension 6 provisional); the Sovella visual review ran in Finnish only (`screenshot.py` captures a Sovella set in fi only), so the en and fi-easy Sovella sets have no visual audit; the exercise sets of the fy6-3 chapters were judged by the visual reviewers inside their reports (`## Exercises`).

## Preconditions
- **Open pull requests** (2026-11-30): #936 (FY6 item 10, simulations: touches FY6 sims, the audit judges `main`), #940, #938, #937, #935, #933 and further audit PRs of other courses. Findings about simulations may overlap with #936.
- **Deterministic checks**: `round.py fy6-3,fy6-8,fy6-13 --lang fi`: checks ok, figure catalogue and generated files up to date, no review needed (all PASS current). Note: `fy6-3` is shown as "exercises: draft (science=stale, pedagogy=stale, visual=stale)" in the visual packet's status line while `round.py` says "nothing to review"; not investigated, not a content finding.
- **`main` CI**: not checked as a precondition beyond the open-PR list; a red `main` was not reported by the coordinator.

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy6-3 fi | PASS | PASS | PASS |
| fy6-8 fi | PASS | PASS | PASS |
| fy6-13 fi | PASS | PASS (2 Major) | PASS |
| fy6-3 en | PASS | PASS | **FAIL** (1 Major) |
| fy6-3 fi-easy | PASS | PASS | PASS |
| Sovella fi | PASS | PASS (2 Major) | FAIL (formal, 4 Minor) |
| Sovella en | not run | PASS | FAIL (formal, 4 Minor) |
| Sovella fi-easy | not run | PASS | FAIL (formal, 4 Minor) |
| Esimerkkikoe fi | PASS | PASS (1 Major) | PASS |

An audit verdict is not a gate report and never unpublishes content. Three Sovella science "FAIL"s are formal: the report format turns any item under Blocking into FAIL, and the one Blocking item (a rubric wording slip, see Minor) is classed Minor by the reviewer. The pedagogy reports gave PASS together with Major findings; the Major findings count here as Major regardless of the verdict.

Findings: **Critical 0 · Major 6 · Minor 125** (per item and reviewer, not de-duplicated: the same Minor finding in fi, en and fi-easy of fy6-3 counts once per item). Major per item: fy6-13 2, Sovella fi 2, Esimerkkikoe 1, fy6-3 en 1.

### Scores (1–5; blank = not scored)
| item | reviewer | scores |
|---|---|---|
| fy6-3 fi | science | dim 1 = 5, dim 6 = 5 |
| fy6-3 fi | pedagogy | dim 2 = 4, 3 = 4, 4 = 4, 5 = 4, 6 = 4 |
| fy6-3 fi | visual | illustrations 4, typography 4, Finnish 4, accessibility 4 |
| fy6-8 fi | science | dim 1 = 5, dim 6 = 4 |
| fy6-8 fi | pedagogy | dim 2 = 4, 3 = 4, 4 = 4, 5 = 5, 6 = 4 |
| fy6-8 fi | visual | 4 · 4 · 4 · 4 |
| fy6-13 fi | science | dim 1 = 5, dim 6 = 4 |
| fy6-13 fi | pedagogy | dim 2 = 3, 3 = 4, 4 = 4, 5 = 4, 6 = 4 |
| fy6-13 fi | visual | 4 · 4 · 4 · 4 |
| fy6-3 en | science | dim 1 = 4, dim 6 = 4 |
| fy6-3 en | pedagogy | dim 2 = 4, 3 = 4, 4 = 4, 5 = 4, 6 = provisional 3 |
| fy6-3 en | visual | 4 · 4 · 4 · 4 |
| fy6-3 fi-easy | science | dim 1 = 5, dim 6 = 4 |
| fy6-3 fi-easy | pedagogy | dim 2 = 4, 3 = 4, 4 = 4, 5 = 4, 6 = provisional 3 |
| fy6-3 fi-easy | visual | 4 · 4 · 4 · 4 |
| Sovella fi | science / pedagogy / visual | dim 1 = 5, dim 6 = 4 / authenticity 4, rubric 4, solutions 5, workload 4, coverage 3 / 4 · 4 · 4 · 4 |
| Sovella en | science / pedagogy | dim 1 = 5, dim 6 = 4 / 4, 4, 5, 4, coverage 3 |
| Sovella fi-easy | science / pedagogy | dim 1 = 5, dim 6 = 4 / 4, 4, 5, 4, coverage 3 |
| Esimerkkikoe fi | science / pedagogy / visual | dim 1 = 5, dim 6 = 4 / authenticity 4, rubric 4, solutions 5, exam balance 3, workload 4 / 4 · 4 · 4 · 4 |

(Dimensions 7–10 are the visual reviewers' four scores; the others were scored only where a report gave a number. The Sovella and koe pedagogy reviewers used the set's own dimensions, as their packet names them.)

## Critical
None.

## Major
1. **fy6-13 fi, the hook's question is never investigated** (pedagogy). Target: `inquiry.json` `hook`, `pohdi`, `simulaatio` model text. Evidence: the opening question "miksi kerääminen kestää sekunteja mutta vapautuminen millisekunnin"; the sim's model note "Lataus ja purkautuminen tapahtuvat mallissa heti, joten kuva näyttää aina lopputilan"; no prediction, experiment or data touches time; the hook itself says "Paristot eivät pystyisi antamaan sellaista tehoa suoraan" and the answer is a theory paragraph. Proposed fix: a small task on the existing `lataus` figure (read the current at the start and the end, compare a large and a small resistor) or a prediction on charge time; drop the power remark from the hook. (No new figure, no sim change.)
2. **fy6-13 fi, too much for one lesson** (pedagogy). Target: `inquiry.json`. Evidence: two predictions, five experiments (koe-1, 2, 3, 5 core; koe-4 optional), nine theory subsections, example, error item, transfer, three checks; four slot goals plus qualitative charging. Proposed fix: make koe-2 or koe-5 optional or move the breakdown to a short worked item; keep koe-3 and koe-4 as the dielectric pair.
3. **FY6 Sovella fi, coverage** (pedagogy). Target: `sovella/tasks.json` (four tasks: battery, circuit, field, capacitor). Evidence: nothing demands independent application of semiconductors/diode/LED/solar cell, battery charging or resistivity (chapters fy6-9, fy6-14, central contents); `docs/coverage/FY6.md` has no content-area view, so the gap is invisible there. Proposed fix: one task (an LED/diode characteristic from a table with a series resistor and a charging or solar-cell source), or state which contents the module-end tasks deliberately leave to the chapters.
4. **FY6 Sovella fi, the one open coverage gap rests on one part** (pedagogy). Target: `docs/coverage/FY6.md` "Aukot" ("kuvaajan laatiminen aineistosta: ohut näyttö: 2 p"); `fy6-s1` a) is the only place where the student builds a graph. Proposed fix: a data-to-graph part in another task (fy6-s2 or s3).
5. **Esimerkkikoe fi, Osa 2 choice breaks the core** (pedagogy). Target: `koe/tasks.json` `sections` (Osa 2 `choose: 2` of fy6-k2…k5). Evidence: choosing fy6-k4 (ion engine) and fy6-k5 (bicycle light) gives no resistor, Ohm's law or circuit analysis, no graph and no uncertainty; those sit only in k2 and k3; the exam guide requires that any two chosen tasks still meet the course core. Proposed fix: put a circuit element (a series resistor or a Kirchhoff step) into k4 or k5, or pair the tasks (k2 or k3 required).
6. **fy6-3 en, energy-into-heat guardrail** (science, translation error). Target: `inquiry.json:75` (ennuste-1, feedback of the option "The current stays the same…"). Evidence: "In the lamp electrical energy is changed into light and heat, not current."; the Finnish says "valoksi ja hehkulangan sisäenergiaksi" (`CLAUDE.md` P1: from FY3 on energy never "changes into heat"). Proposed fix: "…is changed into light and internal energy of the filament, not current."

## Minor
(Counts in brackets; the raw reports hold the quotes, files and proposed fixes. Nothing here is fixed in the second pull request.)

### fy6-3 (fi; en and fi-easy repeat the shared ones)
- Science (3): the hook's "same current in the extension cord and the toaster wire" holds only if the toaster's wires are in series; check 2's solution gives 0,86 V : 0,040 A ≈ 22 Ω, it is 21,5 Ω; the text does not say that the same current flows through cord and heating wire.
- Pedagogy (7): koe-4 (thickness) optional and without a prediction; the sim shows length and area sliders that do nothing for the resistor; the correct option in "Etsi virhe" is findable by its length; the hook names the thick copper and thin nichrome before the question; a few wording slips.
- Visual (6): the dashed U : I secant in `curves` unlabelled; the Järkevyys display block sits mid-sentence with a trailing comma; the L1-09 option graphs have 7–8 px tick labels, and the opened feedback leaves an empty card beside it; the expand icon touches the last word of the first line of a task; 3-5 solution shows 2500 Ω and then 2,5 kΩ; task 3-9 says the resistor follows Ohm's law "koska" its temperature stays constant (for science); 3-18 has a dense closing paragraph.
- en (science 3, pedagogy 5, visual 6): check 3 model answer attributes the thicker conductor of a long cord to heating, the voltage drop does it; "collides more often" should be "more times"; error-spotting feedback "Only on a straight characteristic curve" needs "through the origin"; Järkevyys chain starts with a bare number and ends the display with a comma; "electrons" label touches its arrow and the current arrow is violet (palette: momentum); the readings table's header "voltage" has no symbol or unit at 390 px; sim controls wrap unevenly at 1280 px; exercise 3-10 leaves the Finnish MAFY table name; narrow measurement tables in 3-16…3-18.
- fi-easy (science 5, pedagogy 5, visual 6): heating vs. voltage-drop link weakened by the sentence split; "jännitettä … eikä se ehdi laitteelle" suggests a delay; the Ohm's-law condition placed after the claim; "puolet pienempi pituus" loose; "törmää useammin" should be "useamman kerran"; "Vastuksen pitää noudattaa Ohmin lakia." reads as an order; "sisäenergia", "kulmakerroin", "kääntäen verrannollinen" unexplained for S2; the same figure and table issues.

### fy6-8 (fi)
- Science (4): the transfer task's reasonableness check assumes a headlight's power goes as U², contradicting the lamp model of fy6-3 (the filament's resistance falls with its voltage); a pause answer "Lähdejännite kuluu sisäiseen resistanssiin" echoes the "use-up" misconception; the reason for two significant figures in experiment 1's solution does not match the 3-decimal readings; the slot goal "akun latauspiiri" is not in this lesson (probably fy6-9, not confirmed).
- Pedagogy (7): the example's new AA cell has Rs ≈ 0,36 Ω while the theory and sim use 0,20 Ω; one paragraph over 120 words; the model figure draws no ammeter; cue words in the correct options of ennuste-1 and -2; the transfer task reuses the hook's car; (two more in the raw report).
- Visual (5): `check-graph` line solid beyond the measured range (extrapolation not dashed); two paragraphs of 120–130 words; the knowns list gives the number but not the symbol `E`; the "paristo" label in the sim tiny and low contrast; the expand icon touches the end of the first line of task 8-8.

### fy6-13 (fi)
- Science (5): the worked example rounds W to 6,8 J "with two figures" though 150 µF and 300 V have three (W = 6,75 J; only the power is limited by 1,0 ms); its reasonableness check ignores the half-energy loss the lesson teaches (that model gives about 6,8 s, not 3,4 s); the retrieval item writes energy as E = Pt where the lesson reserves E for field strength; `lessons/FY6/fy6-13/lesson-answers.py` holds stale `kertaus` keys; "Lataus päättyy, kun U_C = U_0" (it only approaches U_0).
- Pedagogy (6): koe-5 and koe-4 are outside the conclusion; the correct options in the predictions leak the mechanism; the "Latauksen kuvaaja" check shows no graph; the retrieval feedback writes "E = Pt" where the lesson uses W; safety wording "avattua laitetta ei kosketa" implies opening is fine; the dielectric explanation is split in two places.
- Visual (5): the `energia` figure's staircase bars rise above the line (the area looks larger than the triangle) and the axes carry only the words "jännite" and "varaus"; the current curve in `lataus` is red (the project's force colour); the sim's source symbol has no + and − marks; example stage 6 repeats stage 2; the L2-05 solution uses 566 µC then 567 µC, and its inline µC/V fractions are tiny.

### FY6 Sovella itsenäisesti
- fi, science (4): s1 d rubric: "Ääriviivojen kulmakertoimet poikkeavat toisistaan … 0,08 Ω" (`tasks.json:132`): each extreme line differs from the best line by 0,08 Ω, from each other by 0,16 Ω (the solution has it right; this is the sole Blocking item, so three formal FAILs); the drift-velocity aside in s1 is not needed by any part; "edelleen 300 V:ssa" (s4 d) needs "may still be"; "kipinöintiä ei synny" should say it holds in the uniform-field model.
- fi, pedagogy (6): `fy6-s2` "enintään $4{,}0\,\text{A}$ virran" should be "$4{,}0\,\text{A}$:n virran" (fi-easy has it right); two criteria not asked by their question; s1/s4 partly scaffolded; others in the raw report.
- fi, visual (7): the s1 graph line runs solid past the last data point (0,60 A); inline `\dfrac` in running text spaces the lines unevenly; the s1d "Ryöminnän suuruus" paragraph is about 140 words; a lone full stop on its own line after display maths; E is 4,6 V in one place and 4,60 V in the next; others in the raw report.
- en (science 4, pedagogy 3): the same rubric line (inherited); `solutions.md:117` "heat is produced" breaks the P1 guardrail (Finnish: "siirtyy lämpönä"); "creep of the reading" next to "drift velocity" is confusing (use *drift* of a reading); Finnish subscripts $R_\text{k}$ and $U_\text{n}$ kept while other symbols were translated.
- fi-easy (science 4, pedagogy 4): the same rubric line; `tasks.json:85` "siirtyy lämpönä pariston sisäiseen resistanssiin" reverses the direction (Finnish: "sisäisessä resistanssissa"); malli, sulake, nimellisvirta unexplained at first use; "Palaa loppuun" is an idiom that may confuse an S2 student.

### FY6 Esimerkkikoe (fi)
- Science (3): k2 c says "atomit" where the chapter uses "ionit"; k6 e's 12 % vs. 7 % uncertainty argument leaves out the slope's own uncertainty of about 4 %; k7 e "yli 120 V … vaarallisen virran" can be read as "below 120 V is safe".
- Pedagogy (5): see the raw report.
- Visual (7): the interface text "Monivalinnat pisteyttää sivu" has a singular verb after a plural subject; k1e writes "3,0 minuutissa" and "5,0 tuntia" with the unit as a plain word; the k6 and k2 figure labels are 20 px (house rule 24 px) and "vaaka" touches the scale edge; the k6 figure sits after the data table instead of right after its paragraph; k1d does not introduce lamp L3, which is in the figure.

## What held (no finding)
All numeric answers, worked examples, mistake values, rubric point sums and model values of the three chapters and of the Sovella and koe sets were recomputed independently by the science reviewers (one script per item, not committed) and agree with the content; the translations' numbers match the Finnish originals in every sampled item. Figures are to scale where the lessons say so. The deterministic checks (layout at 360–1280 px, latex, lint, i18n, inquiry 164 passed, answer positions) are all ok for the three chapters.

## The three most valuable corrections
1. fy6-13: make the hook's question (charge and discharge time) something the student does, and lighten the lesson (Major 1 and 2 together).
2. The Sovella and exam set: cover semiconductors/charging/resistivity and a second data-to-graph part, and make every Osa 2 pair meet the core (Major 3–5; needs new or changed tasks, so the teacher's word).
3. fy6-3 en: the "light and heat" sentence (Major 6) and the rubric's 0,08 Ω line, which three Sovella versions share (Minor, objective).

## Method note (for the coordinator)
`round.py` finds "no review needed" for a current course, so the audit packets were produced as in the FY9 audit: science and pedagogy with `review_packet.py <id> --role <r> --audit`; visual with a scratch script that forces the visual scope to full (`visual_packet`) and, for the Sovella and koe sets, forces `practice.status` to non-PASS before `item_packet`; the Sovella/koe science and pedagogy packets are `practice.py packet … --role <r>` and name the gate reports (`science.md`, `pedagogy.md`) as the report path, which the prompts overrode to `audit-<role>.md`. `/quality-audit` has no route for a Sovella set's translations' screenshots (`screenshot.py FY6-sovella --lang en` answers "FY6-sovella is captured in fi"): their visual audit is missing. Cost: eight reviewer agents (science Opus ×2, pedagogy Sonnet ×2, visual Sonnet ×3 + the fy6-3 translations), subagent tokens reported 143 k, 149 k, 96 k, 149 k (visual); 222 k, 150 k (pedagogy); 206 k, 275 k (science): about 1,39 M in all (not split per audited id). The audit step also ran `round.py` for the three chapters (19 min).
