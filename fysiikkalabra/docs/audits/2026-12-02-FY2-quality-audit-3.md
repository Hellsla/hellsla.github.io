# FY2 quality audit, third sample (report only) — 2026-12-02

`/quality-audit` for FY2 without `--fix`, third sample (teacher 2026-11-30 "Audit + fix all courses", 2 Dec). Only this report and the reviewers' raw reports (`2026-12-02-FY2-quality-audit-3/`, 24 files) are added; no content, `lang/`, script or template file is changed. Critical and Major findings are fixed in PR 2; Minor findings and every new or changed figure wait for the teacher.

## Scope (a third sampling)
The first two samples (`2026-11-30-FY2-quality-audit.md`, `2026-12-01-FY2-quality-audit-2.md`, the latter in open #983) covered fy2-2, 3, 4, 5, 7, 8, the Sovella set and the exam. **Only fy2-1 and fy2-6 had not been sampled**; the course has eight chapters, so a third chapter in the last third of the course (fy2-7 or fy2-8) necessarily repeats an earlier one. I took **fy2-7**, whose fixes are not merged yet (#989), so it is a fresh look at the published text, and its findings that the second sample also made are marked "recurs" below. fy2-8 was left out: #968 is reworking it.

| item | what | content hash |
|---|---|---|
| `fy2-1` + its exercise set | first third (fi) | `fd396222f0aa58af` / `488edba2bc8932a7` |
| `fy2-6` + its exercise set | middle third (fi); the lesson also **en** and **fi-easy** | `a49e621fe4bda732` / `c5e3f249e10f5fbe`; en `4e1f304c8b9ee4d2`; fi-easy `a661cc1d34f1b0b1` |
| `fy2-7` + its exercise set | last third (fi); repeat of an earlier sample | `bf95125481c53fd0` / `a087415b76d715f9` |

All three reviewers (visual & editorial first, then pedagogy and science) judged each item as a full audit from packets whose scope was forced to full by a scratch script (`review_packet` with `scope` patched; not committed), so the current PASS reports were not relied on. Reports were written to the raw folder, never to `review/`. Hashes were unchanged at the end except where a reviewer says it did not re-check (fy2-6 en and fi-easy, pedagogy and visual). Raw reports: `2026-12-02-FY2-quality-audit-3/<role>-<item>.md`.

Limits the reviewers state: the visual reviewers opened the key figure, example and theory captures and the contact sheets, not every capture (each "Checked" lists them); the exercise sets have no captures of their own and were judged from the lesson page's open-solution captures (fy2-1) or from the packet text; the pedagogy reviewers did not open simulations; the science reviewers could not check outside sources (Energiateollisuus 2024, Tilastokeskus 2024, MAFY peat value, Fingrid readings).

## Preconditions
- **`main` CI**: the latest `fysiikkalabra-ci` runs on `main` (`e3a703d8`, `f9130a57`, `0906da60`) completed with success. Not a red `main`.
- **Open pull requests touching FY2** (2026-12-02): #989 (fy2-3, fy2-4, fy2-7 Major fixes from sample 2; **changes fy2-7**), #968 (fy2-5, fy2-8, Sovella, exam), #1007 (fy2-2 Minor), #983 (the sample-2 report). #937 is merged. **PR 2 must wait for #989 before it touches fy2-7** and merge `origin/main` first; fy2-1 and fy2-6 are free.
- **Deterministic checks**: `round.py fy2-1`, `fy2-6`, `fy2-7` (fi, en, fi-easy, lessons and exercises): every check ok, nothing to review, every PASS current.
- An audit report is not a gate report: it never replaces the PASS that publishes content.

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy2-1 | PASS (0 Major) | PASS (0 Major) | PASS (0 Major) |
| fy2-1 exercises | PASS | PASS with 1 Major | **FAIL (1 Major)** |
| fy2-6 fi | PASS | PASS with 1 Major | PASS |
| fy2-6 en | PASS | PASS with 1 Major (same) | PASS |
| fy2-6 fi-easy | PASS | PASS with 1 Major (same) | PASS |
| fy2-6 exercises | PASS | PASS with 1 Major | PASS |
| fy2-7 | PASS | PASS with 2 Major | PASS |
| fy2-7 exercises | PASS | PASS with 1 Major | **FAIL (1 Major)** |

(The pedagogy reviewers wrote PASS while listing a Major finding in several reports, as in samples 1 and 2; this report counts a listed Major as Major.)

Findings: **Critical 0 · Major 8 distinct** (11 per report: the fy2-6 environment-goal finding recurs in fi, en and fi-easy, and fy2-7 L2-10 is reported by the lesson and the exercise pedagogy report). Minor findings were not tallied; they are all in the raw reports and are summarised by theme below. No reviewer found a wrong numeric answer: the science reviewers recomputed every numeric answer of every item (scripts outside the repository) and all agree with `answers.py`, `lesson-answers.py` and the solutions, including the fy2-1 simulation's energy values (an independent integrator) and the to-scale figures (fy2-7 Sankey, fy2-6 bar and log figures).

The decimal-point worry of the earlier samples was checked on the built pages: the visual reviewers found the comma in every fi table, chain and bar they opened (fy2-1 energialajit table, fy2-7 tables, fy2-6 tables and bars; en uses the point as it should). Nothing is reported on it. One pedagogy reviewer (fy2-1 exercises) could not check it and said so; the visual reviewer of the same item found none.

### Scores (1–5, only where a reviewer gave one)
| item | visual (illustr. · typogr. · Finnish · a11y) | science (dim 1 / dim 6) | pedagogy (dims 2 · 3 · 4 · 5 · 6) |
|---|---|---|---|
| fy2-1 | 4 · 5 · 4 · 4 | 4 / 5 | 5 · 4 · 4 · 4 · 4 |
| fy2-1 exercises | 4 · 5 · 4 · 4 | 3 / 4 | dims 4 and 5 at 3, dim 2 at 4 |
| fy2-6 fi | 5 · 5 · 5 · 4 | 5 / 4 | 5 · 4 · 4 · 4 · 4 |
| fy2-6 exercises | 4 · 5 · 5 · 4 | 4 / 4 | 5 · 4 · 4 · 4 · 4 |
| fy2-6 en | 5 · 5 · 5 · 4 | 5 / 4 | 5 · 4 · 4 · 4 · 4 |
| fy2-6 fi-easy | 5 · 5 · 4 · 4 | 5 / 4 | 4 · 4 · 4 · 4 · 4 |
| fy2-7 | 4 · 5 · 4 · 4 | 5 / 4 | dims 3 and 4 at 4, dim 6 at 3 |
| fy2-7 exercises | 4 · 5 · 4 · 4 | 4 / 3 | raw report |

(Dimensions not named were not scored in this summary; the exact scores are in each raw report's "## Scores". The visual column's four values are illustrations, typography, Finnish and accessibility.)

## Critical
None.

## Major
Marking: **[fix]** = corrected in PR 2 (FY2's own files); **[teacher]** = needs a new or changed figure, a shared file or a decision, recorded under "Opettajalle palattuaan" in PR 2. Each item below was checked against the source file by the coordinator before it was recorded, except where it says otherwise.

### fy2-1 exercises
1. **L3-04 c) asks conservation of energy to explain something it does not explain** [fix] (science, A). Target: `exercises.json` `fy2-1-L3-04` c) and `solutions.md` L3-04. Evidence (task text, read from the file): "Kokonaiskulutus pysyy samana. … selitä energian säilymislain avulla, miksi kokonaiskulutus voi pysyä samana"; the solution says consumption can stay the same "koska energiaa ei synny eikä katoa". Consumption is set by demand and by how statistics count primary energy; replacing condensing fossil power with wind or hydro would lower primary consumption, because the plant's conversion losses are counted. The task teaches a wrong mechanism. Proposed fix: keep the unchanged total as a stated assumption and ask what conservation does say (the replaced energy has to come from another source), or drop the explanation.
2. **L3-01 and L3-02 are level-2 work in level 3** [fix] (pedagogy). Target: `exercises.json` `fy2-1-L3-01`, `fy2-1-L3-02`. Evidence: L3-02 (read from the file) gives 5,00 / 4,00 / 3,20 J and asks "Kuinka paljon enemmän energiaa muuttuu lämpöenergiaksi ensimmäisessä pompussa kuin toisessa?", two subtractions with the answer 0,2 J; L3-01 is the lesson's balance applied twice. Only L3-03 to L3-05 are real level 3 (three of five, the minimum). Proposed fix: turn L3-02 into a reasoning task (predict the next bounce from the loss pattern and justify) and L3-01 into an unfamiliar-context task.

### fy2-6 (fi, en, fi-easy: the same finding in all three; pedagogy)
3. **The slot goal "ympäristövaikutuksiin liittyviä suuruusluokkia" has no activity in the lesson** [fix if a named source can be verified, otherwise teacher]. Target: `lesson.md` "Vertailun kriteerit" ("**Ympäristö:** päästöt, maankäyttö, luonto ja jätteet", emissions deferred to a later chapter) and the Tutki data. Evidence: the inquiry compares production and power only; emission factors in g/kWh and cost per MWh first appear in exercises L2-07 and L3-05, defined in the task text only. The reviewer did not check whether the next chapter teaches them. Proposed fix: one emission (or land-use) magnitude row in the Tutki data with a named source, or move the goal wording to the next chapter (a curriculum change: the teacher).

### fy2-6 exercises
4. **L1-09 and L1-10 are level-2 tasks in level 1** [fix] (pedagogy). Target: `exercises.json` `fy2-6-L1-09`, `fy2-6-L1-10`. Evidence: L1-10 (read from the file) needs a MAFY lookup of the peat heating value, E = Pt and then m = E/H, with an hour converted; L1-09 is a four-step estimate (33 % of 3,0 MW, E in kWh over 8760 h, divided by 5000 kWh, nearest option). Level 1 is "one formula or step, values given". Proposed fix: move both to level 2 (level 1 then keeps 8 simple tasks, above the minimum); counts and ids stay.

### fy2-7 lesson (recurs from sample 2 where marked; #989 is changing fy2-7)
5. **The evidence that tests Ennuste 2 is only in the optional "Lisää tutkittavaa" box** [fix]. Target: `inquiry.json` Tutki activities `jannite` and `johtopaatos`. Evidence: the data-file order is `kl`, `sahko`, `jannite`, `johtopaatos`; the page's Tutki keeps the first and folds the rest behind "Lisää tutkittavaa · 3 tehtävää" (`inquiry.py` `tutki_split`, reviewer's 390 px capture). The core task `kl` (district heat, 9,2 %) says nothing about why the voltage is high. Proposed fix: make `jannite` part of the core Tutki path (put it before `sahko`, or reorder so the split falls after it).
6. **"sisäenergiaksi" is used in an FY2 lesson without a definition** [fix]. Target: `lesson.md` lines 59, 189, 198 ("Siirtohäviössä sähköenergiaa muuttuu johtimissa sisäenergiaksi"), `inquiry.json` lines 335–345 (`check-c2` options and feedback), `exercises.json` L1-06 correct option and feedback. Evidence: `CLAUDE.md` and `docs/physics-guardrails.md`: the "sisäenergiaksi, joka siirtyy lämpönä" wording is for FY3 onward, "FY2 keeps MAOL's lämpöenergia"; the curriculum puts internal energy in FY3; the glossary has the term but chapter fy2-7's own glossary list does not. No other FY2 lesson text uses it (grep over `fy2-*/lesson.md`). Proposed fix: use "lämpöenergia" in the lesson, the check and the exercise; keep a wrong option's own wording.
7. **L2-10 (Fingrid) is not supported by the lesson** [fix] (the lesson report and the exercise report both; recurs from sample 2). Target: `exercises.json` fy2-7-L2-10, `solutions.md` L2-10. Evidence: four parts at level 2 where only b) (11,6 GWh) is checked; c) and d) ask about balancing, imports and the annual mix, which neither the lesson nor the exercise brief teaches; the model answer for c) and d) uses Fingrid readings at 1:00 and 10:00 (7639 MW, 12 791 MW, 5885 MW) that the task's table does not show, so a student cannot reproduce it. Proposed fix: cut it to a) and b) with the hourly values in the table, or move it to level 3 with the lesson content it needs.

### fy2-7 exercises
8. **L3-04 b) and c) use a fixed-percentage network loss that contradicts the lesson** [fix] (science, B). Target: `exercises.json:398` and `solutions.md:290`. Evidence (task text read from the file): the district-heat network "häviö on 9,0 % lähtevästä energiasta"; b) asks how much less energy the plant must feed, c) asks "miksi lämpölaitoksen säästö on suurempi kuin talon säästö". Within the stated model 6,0 MWh : 0,910 = 6,6 MWh is arithmetically consistent, but the lesson and this set's own L2-05 solution (`solutions.md:242`) teach that pipe loss depends on the temperature difference and the pipe length, not on the heat delivered; physically the plant saves about 6,0 MWh and the c) justification teaches the opposite. Proposed fix: state the assumption in the task ("oletetaan, että verkon häviö pysyy 9,0 %:na lähtevästä energiasta") and rewrite c) to say it is a simplification, or change b) to the saving of energy sent.

Not Major, but objective and fixed with the Majors of the same item (plain errors): fy2-7 `solutions.md:363` L2-10 a) never gives the asked import share (about 1,8 %) and `solutions.md:367` says "nettovienti 2142 MW" for 12 791 − 10 647 = 2144; fy2-6 L2-02 stores 8750 while its solution gives 8800 and fy2-7 L2-09 stores 12,5 while its solution gives ≈ 13 (both accepted only by tolerance); fy2-1 `lesson-answers.py` / fy2-7 `lesson-answers.py:35-36` keys for exit-ticket questions that no longer exist; fy2-6 L3-02's reasonableness check reads ≈2,8 against the answer 2,7; fy2-6 fi-easy check titles "2. Laskutehtävä" and "3. Selitä ja vertaile" repeat numbers 2 and 3 (fi has 4 and 5); fy2-6 en table header "Weather--dependent" (the source `Weather-&shy;dependent` has a real hyphen plus a soft hyphen).

## Minor (not fixed unless listed above; the raw reports hold the quotes)
Recurring themes by area:
- **Figures and layout** (visual; any change to a drawing waits for the teacher): fy2-1 figure 2 (two stray strokes by the lightning bolt, nuclear arrows in the acceleration orange) and figure 3 (captions float away from the icons); fy2-7 figure 4 labels tight against the pumped-storage shape; fy2-6 `fi-bars` labels "fossiiliset" and "aurinko" shorter than the text; hyphenation breaks in narrow first table columns at 390 px ("Sää-riippu-vainen", "Perusvoi-ma", "Sähköverk-ko", "Kaukolām-pöverkko").
- **Wording and terms** (visual, pedagogy): fy2-1 "alle viidesosa" for 120/840 (about one seventh); fy2-7 a closing "ja" before the next chain in L3 SIJOITUS and an unrounded 222,95 + 22,05 MWh check row; fy2-6 a circular sentence about the distance between points on the logarithmic axis ("pisteiden välimatka kertoo, montako kertaa kymmenen teho kasvaa"); fy2-6 exercise 6-21 uses the letter O as a subscript (`o_O`, `P_O` for Olkiluoto); fy2-6 fi-easy leaves "suuruusluokka", "perusvoima", "sääriippuvainen", "hukkalämpö" and "merkitsevää numeroa" unexplained (NOTES §12.3); en "renewable energy" is not in `glossary.json`.
- **Pedagogy**: fy2-1 check-3 criterion 4 asks something the prompt does not, pred-1 is easy and exp-1 hints its result; fy2-1 written exercise parts without observable criteria and L3-04 uses an invented country; fy2-1 core path near the upper end of one hour; fy2-6 hook lists nuclear first and wind as "vähän", cueing ennuste-1; fy2-6 L2-08 duplicates the Tutki task data-fi; four fy2-6 level-1 tasks are the same E = Pt; "Esimerkkinä oleva tuulivoimala" can be read as the worked example's turbine; fy2-7 exit ticket repeats Ennuste 2 and a correct option is the longest.
- **Science (Minor only)**: fy2-1 Koe 1 says potential energy "decreases" while the student's table goes 63 → 862 J; the data task calls ball and floor isolated and leaves out the air; the Etsi virhe feedback says the thermal energy (rather than its increase) equals the car's kinetic energy; fy2-1 L1-07 solution names the answer "ensimmäinen" while options are shuffled; fy2-6 rounding reason "three significant figures like 1600 MW" (1600 has four) and tarkistus-3 "kumpaakaan ei voi säätää nopeasti" where "nostaa" is meant; fy2-6 L2-07 IPCC median factors unnamed; fy2-7 tarkistus-1 does not say the two pipes are otherwise equal, the heat store is said to lose by "muunnos" though it loses through insulation, and the storage figure says "lämpö" for "lämpöenergia"; sources of the Energiateollisuus 2024 and Tilastokeskus 2024 figures were not checked externally.

## What held (no finding)
Every numeric answer, mistake value, tolerance and rubric sum recomputed independently by the science reviewers agrees with the stored values (largest gaps: fy2-6 L3-05 2,4 % against tolerance 3 %, L1-08 1,8 % against 2 %). The fy2-6 en and fi-easy files carry every answer, tolerance, mistake value, correct-option flag and data cell of the fi file unchanged (scripted parity check; only translated labels differ, plus fi-easy's correct leap-year "366"). The to-scale figures are to scale (fy2-1 bar figure, fy2-6 `fi-bars` and the logarithmic positions, fy2-7 Sankey bands 96/4 and 91/9 within about 1 px). All deterministic checks ok.

## The three most valuable corrections
1. fy2-1 L3-04 c) and fy2-7 L3-04 (Major 1, 8): two level-3 tasks whose "explain with the law" or "justify the saving" part teaches a wrong or contradictory mechanism.
2. fy2-7 Ennuste 2 (Major 5) and "sisäenergiaksi" (Major 6): put the evidence that tests the chapter's key prediction on the core Tutki path and use FY2's own word.
3. Exercise levels (Major 2, 4, 7): fy2-1 L3-01/02, fy2-6 L1-09/10 and fy2-7 L2-10 sit at the wrong level; moving or trimming them fixes the levels without new tasks.

## Method note (for the coordinator)
Packets: `review_packet.py` with `scope` patched to full for every role (`scratchpad/force.py`, not committed; science and pedagogy lesson packets with `audit=True`), exercise packets forced the same way; captures `screenshot.py --if-stale` (fi, en and fi-easy of fy2-6). Agents: visual-editorial-reviewer Sonnet medium (3 runs, one per chapter), pedagogy-reviewer Sonnet medium (3), science-reviewer Opus medium (3); each run covered the lesson and its exercise set (fy2-6 also en and fi-easy) and wrote to the raw folder instead of `review/`, so the PASS reports stay untouched. Subagent tokens (final contexts): visual 51 k + 65 k + 82 k, pedagogy 106 k + 109 k + 144 k, science 146 k + 134 k + 169 k, about 1 006 k in all (not split per audited id; the 350 k per id limit is not exceeded: six audited fi items and two translations). `round.py` rewrote two `review/checks.txt` files as a by-product; both were restored, so no content file is changed.
