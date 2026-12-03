# FY2 quality audit, second sample (report only) — 2026-12-01

`/quality-audit` for FY2 without `--fix`, second sample (teacher 2026-11-30 "Audit + fix all courses", 2026-12-01 "lisää työntekijöitä"). Only this report and the reviewers' raw reports (`2026-12-01-FY2-quality-audit-2/`, 24 files) are added; no content, `lang/`, script or template file is changed. Major findings are fixed in PR 2; Minor findings and every new or changed figure wait for the teacher.

## Scope (a second sampling)
The first sample (`2026-11-30-FY2-quality-audit.md`) covered fy2-2, fy2-5, fy2-8, the Sovella set and the exam. This sample takes three chapters it did not cover, one from each third of the course (fy2-1 is left out: open #937 changes it):

| item | what | content hash |
|---|---|---|
| `fy2-3` + exercise set | first third (fi) | `d0c320ddc93985dc` / `9f921f95949e73e1` |
| `fy2-4` + exercise set | middle third (fi); the lesson also **en** and **fi-easy** | `0f4b3b36503527e7` / `47ad0bab5c624779` |
| `fy2-7` + exercise set | last third (fi) | `bf95125481c53fd0` / `a087415b76d715f9` |

Not sampled: fy2-1, fy2-6, the exercise sets of fy2-4 in en and fi-easy, and everything the first sample covered. All three reviewers (visual & editorial first, then pedagogy and science) judged each item as a full audit from packets whose scope was forced to full by a scratch script (not committed), so the current PASS reports were not relied on. Raw reports: `2026-12-01-FY2-quality-audit-2/<role>-<item>.md`. Limits the reviewers state: the visual reviewers did not open every capture (each report's "Checked" lists what was opened; exercise sets were judged from 1280 px open-solution captures); the pedagogy reviewers of fy2-4 en and fi-easy did not open the simulation; the packets for the fy2-4 en and fi-easy science reports had no `check_lesson.py` result behind them (it ran later and is ok, see below).

## Preconditions
- **`main` CI**: the latest completed `fysiikkalabra-ci` run on `main` that I could see (`121b2d87`) succeeded; newer runs were still pending or in progress when I started. Not a red `main`.
- **Open pull requests touching FY2** (2026-12-01): #968 (FY2 Major fixes from the first audit: fy2-5, fy2-8, Sovella, exam). It changes none of fy2-3, fy2-4, fy2-7, so PR 2 does not overlap it.
- **Deterministic checks**: `round.py fy2-3`, `fy2-4`, `fy2-7` (fi, en, fi-easy, lessons and exercises): every check ok, nothing to review, every PASS current.
- An audit report is not a gate report: it never replaces the PASS that publishes content.

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy2-3 | PASS (0 Major) | PASS (0 Major) | PASS |
| fy2-3 exercises | PASS | **FAIL (2 Major)** | PASS |
| fy2-4 fi | PASS | **FAIL (1 Major)** | PASS |
| fy2-4 en | PASS | **FAIL (1 Major, same)** | PASS |
| fy2-4 fi-easy | PASS | **FAIL (1 Major, same)** | PASS |
| fy2-4 exercises | PASS | **FAIL (1 Major)** | PASS |
| fy2-7 | PASS | PASS | PASS |
| fy2-7 exercises | PASS | PASS with 1 Major | **FAIL (1 Major)** |

Findings: **Critical 0 · Major 6 distinct (8 per report: the fy2-4 prediction finding recurs in fi, en and fi-easy; fy2-7 L2-10 and L3-04 are found by different reviewers) · Minor 98 per report** (visual 29, pedagogy 44, science 25; counted per reviewer, not de-duplicated). No reviewer found a wrong final answer: the science reviewers recomputed every numeric answer and all agree with the stored answers (one arithmetic slip in a solution's intermediate step is listed below).

### Scores (1–5, only where a reviewer gave one)
| item | visual (illustr. · typogr. · Finnish · a11y) | science (dims 1 / 4 / 6) | pedagogy (dims 2 / 3 / 4 / 5 / 6) |
|---|---|---|---|
| fy2-3 | 4 · 5 · 4 · 4 | 4 / 4 / 4 | raw report |
| fy2-3 exercises | 4 · 5 · 4 · 4 | 4 | raw report |
| fy2-4 fi | 4 · 4 · 5 · 4 | 4 / 4 / 4 | raw report |
| fy2-4 exercises | 4 · 4 · 4 · 4 | 4 | raw report |
| fy2-4 en / fi-easy | raw reports | raw reports | 4 / 3 / 4 / 4 / 3 (fi-easy Selkeä suomi 3) |
| fy2-7 | raw report | raw report | 4 / 4 / – / 4 / 4 |
| fy2-7 exercises | raw report | raw report | exercises 3, exam readiness 4 |

## Critical
None.

## Major
Marking: **[fix]** = corrected in PR 2 (FY2's own files, all languages and exercise sets); **[teacher]** = needs a new figure, a shared file or a decision.

1. **fy2-4: the required prediction and its experiment cannot refute it** [fix]. Target: `inquiry.json` `ennuste-2`, `koe-2` (fi, en, fi-easy); `ennuste-1`/`koe-1` are `optional`. Evidence (pedagogy fi, en, fi-easy): the simulation fixes each device's efficiency (its `model` box: "Kullakin laitteella on mallissa vakio hyötysuhde"), so the table must show a constant ratio whatever the student predicted; the lesson's own feedback says "simulaation malli olettaa hyötysuhteen vakioksi, joten se vain toistaa oletuksen". "Hyötysuhde pienenee, koska lamppu kuumenee" cannot be refuted by this evidence, and the only required prediction has no evidence behind it. Proposed fix: make the required prediction one the model can test (the share of a device's electricity that becomes light or useful energy, read from the Sankey diagram) and keep time-independence of η as a derivation, which the Kaava section already is.
2. **fy2-4 exercises: level 3 is thin** [fix]. Target: `exercises.json` fy2-4-L3-01, -02, -03. Evidence: only L3-04 and L3-05 need reasoning; L3-01 ("Laite A … Laite B … Kuinka moninkertainen"), L3-02 (t = E_a/(η P_o)) and L3-03 are two-step plug-in, L3-03 reads the same `fy2-4/grid` figure as the level 2 L2-09 and only adds a subtraction. Proposed fix: replace two of them with a reasoning task each (a Sankey comparison with a conclusion, a "which loss to cut" task); the science Minor on L3-04 ("lähes yhtä suuret" needs the stated condition that the cars are similar and driven alike) is fixed together.
3. **fy2-3 exercises L2-09 solution uses a term outside FY2** [fix]. Target: `solutions.md` fy2-3-L2-09 part d: "osa muuttuu varastossa ja siirrossa sisäenergiaksi, joka siirtyy lämpönä ympäristöön". FY2 keeps MAOL's "lämpöenergia"; the student has not met "sisäenergia". Proposed fix: "osa muuttuu lämpöenergiaksi, joka karkaa ympäristöön".
4. **fy2-3 exercises L2-09 is level-3 work graded on one part** [fix]. Target: `exercises.json` fy2-3-L2-09. Evidence: four parts (a, c, d written explanations; market, "välityspalkkio", a 2023 Yle article and a Fingrid page the student must open), but the answer field checks only b (−40 snt, one step E = Pt); the solution uses article figures (Oomi 0,25, Vattenfall 0,50 snt/kWh) the task text does not give. Proposed fix: move it to level 3, put the article figures in the task text so it works without the link, and say how the written parts are self-assessed.
5. **fy2-7 exercises L2-10 is level-3 work and its solution leans on data the student lacks** [fix]. Target: `exercises.json` fy2-7-L2-10 (a–d). Evidence: four parts on a live Fingrid reading (net import, energy from power, why production differs from consumption, wind and nuclear shares, "miksi hetki ei kerro vuoden rakennetta"); import and export, grid balancing and snapshot versus year are not in the lesson; the solution uses figures the student does not have (wind 7639 MW at 1:00 and 5885 MW at 10:00) and an unsourced "Olkiluoto 3:n teho" 1600. Proposed fix: move to level 3 or cut to a), b) and the share, with the figures in the task. The science Minor on the same task is fixed together: the solution's "12 791 − 10 647 = 2142" is 2144.
6. **fy2-7 exercises L3-04 b/c: an unstated model presented as physics** [fix]. Target: `exercises.json` fy2-7-L3-04 and `solutions.md`. Evidence (science): the answer 6,0 MWh : 0,910 = 6,6 MWh holds only if the network loss stays a fixed 9,0 % of the sent energy when one house saves heat; the task does not say so, and the same set's L2-05 solution says pipe losses stay large because the pipes stay hot. Proposed fix: state the assumption in the task and call the extra saving a result of this model, noting that a real pipe's loss depends mainly on temperature.

Two plain objective Minors are fixed with the Majors of the same item: the "lämpöenergiaksi" wording in fy2-3 and fy2-4 where the same chapter says "muuttuu lämmöksi" (the FY2 term is MAOL's "lämpöenergia"; per `CLAUDE.md` FY2 keeps it), and fy2-7 check-c2 "ympäröivään ilmaan" (should be "ympäristöön"). Everything else Minor waits.

## Minor (98 per report; not fixed; the raw reports hold quotes and captures)
- **Visual**: plain units in table headers (fy2-7, "(TWh)"), "paluuvesi" label placement and a cramped storage figure (fy2-7), an expand icon touching the first prompt line (fy2-7 exercises), tight fraction rows in a solution; italic subscripts in the fy2-4 lab panel; a duplicate "Assumptions of the model and explanation" box in en fy2-4 that fi and fi-easy do not have; paragraphs of about 150–180 words in fy2-4 en and fi-easy. A change to a drawing waits for the teacher.
- **Terms**: fy2-4 fi-easy leaves "verrannollinen", "supistuu", "kuorma", "polttomoottori" unexplained (NOTES §12); "Ei osu."/"Osuu." feedback is idiomatic; fy2-4 E_a/E_o/E_h subscripts unexplained; one Finnish slip "ylemmäs altaaseen" (fy2-7).
- **Pedagogy**: fy2-3 lesson table lacks the toaster and 10 W lamp the figures and simulation use; fy2-7 "same power, higher voltage, smaller current" asserted, the `jannite` question does not make the student compute; correct predictions are the longest options; fy2-7 exercises L3-01…L3-03 plug-in and level-1 near-duplicates.
- **Science (Minor only)**: fy2-3 L3-04 "satoja megawatteja" for a hydro plant (about 200 MW at most) and a question the data cannot fix; fy2-3 L1-04 calls a 500 W device a microwave; fy2-3 L2-07 and L3-05 invented readings not labelled "Esimerkkimittaus"; fy2-4 en/fi-easy "3 W + 57 W = 60 W" called energy; fy2-4 L3-02 2083 s with two significant figures; fy2-4 L1-05 ignores reflection; fy2-7 `lesson-answers.py` still computes `exit-1`, `exit-3` for exit-ticket questions that no longer exist; fy2-7 L2-05 "paljon vähemmän" for 35 % against 48 %, L2-06 ideal data called measured.

## What held (no finding)
Every numeric answer, mistake value and tolerance recomputed by the science reviewers agrees (scripts outside the repository). The en and fi-easy fy2-4 files carry the physics of the Finnish file unchanged. All deterministic checks are ok for the three chapters in all three languages.

## The three most valuable corrections
1. fy2-4 prediction and experiment that can actually be refuted (Major 1), in all three languages.
2. Level placement of fy2-3 L2-09 and fy2-7 L2-10, and thin level 3 of fy2-4 (Major 2, 4, 5).
3. The unstated model in fy2-7 L3-04 and the out-of-scope "sisäenergia" in fy2-3 L2-09 (Major 3, 6).

## Method note (for the coordinator)
Packets: `review_packet.py` with the scope forced to full by a scratch script (not committed). Agents: visual-editorial-reviewer Sonnet medium (2 runs, 8 reports), pedagogy-reviewer Sonnet medium (2, 8), science-reviewer Opus medium (2, 8); visual first, then pedagogy and science in parallel; each wrote to the raw folder instead of `review/`. Subagent tokens (final contexts, as reported): visual 127 k + 101 k, pedagogy 190 k + 158 k, science 245 k + 254 k, about 1 075 k in all over nine audited items (under the 350 k per id limit).
