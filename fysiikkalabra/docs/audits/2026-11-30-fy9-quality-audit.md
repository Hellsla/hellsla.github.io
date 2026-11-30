# FY9 quality audit (report only) — 2026-11-30

`/quality-audit FY9` without `--fix`. Only this report and the reviewers' raw reports (`2026-11-30-fy9-quality-audit/`) are added; no content, `lang/`, script or template file is changed. The teacher reads the report after returning (2 Dec); corrections only after that.

## Scope (a sampling)
`/quality-audit` has no route for a whole course or for `units/` ids (its table lists lessons, investigations, TVT guides and Sovella sets). The audit is therefore a sample of three items, all three reviewers (visual & editorial first, then pedagogy and science), each run as a full audit (current PASS reports were *not* relied on):

| item | what | hash (`units.py hash`) |
|---|---|---|
| `fy9-aallot` | an ordinary review unit (with its Sovella task set) | `ec8da88d3fa0d031` |
| `fy9-koe` | the exam-technique unit (with its task set) | `4ee92e3c158fc60b` |
| `fy9-minikoe-m30-aihe-4`, `-m30-osa1-1` | minikoe pages (exam mode, cards cut from the unit pages) | none (built pages); visual review only |

Not sampled: the other 13 units, the English and fi-easy versions (`--lang`), the practice exam. `fy9-liike` was left out on purpose (see below).
Limits stated by the reviewers: figures were not part of the science and pedagogy packets (judged from the captures by the visual reviewer only); the visual reviewer did not open `fy9-aallot` ennusta/tutki/exercise captures at full size, `fy9-koe-s2-graph` or the 1280 px Sovella captures (contact sheets only), nor the minikoe 1280 px pages after the start; the minikoe captures I supplied showed only the page before "Aloita koe", the reviewer started the exam itself at 390 px.

## Preconditions
- **Open pull requests** (2026-11-30): #942 (work queue 26a PR 1, the answer field of the calculation parts of long tasks, fy9-liike), #941, #940, #939, #938, #937, #936, #935, #934 (39c, Abitti 2 link in fy9-koe), #933, #931. This audit judges the current `main` (`c5291ae4`). #942 changes only `docs/tyojono.md` so far; its template change is not yet in `main`, so the long-task template is judged as it is now. Once 26a lands, the long tasks of fy9-aallot and fy9-koe (the Sovella parts s1–s8) need a fresh look at the answer field. #934 touches fy9-koe: findings below about fy9-koe may overlap with it.
- **`main` CI**: the latest `fysiikkalabra-ci` run on `main` had not finished when checked (queued, then in progress). Not a red `main`.
- **Deterministic checks**: `round.py fy9-aallot,fy9-koe`: unit checks ok, figure catalogue up to date, all three reviews already PASS for the current hashes; `check_layout.py` ok at 360 and 1280 px for both minikoe pages (all three languages).

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy9-aallot | PASS | PASS | PASS |
| fy9-koe | **FAIL** (1 Major) | **FAIL** (2 Major) | PASS |
| minikoe (2 pages) | PASS | not run | not run |

An audit FAIL does not unpublish content and is not a gate report (it never replaces the PASS that publishes a unit).

Findings: **Critical 0 · Major 4 · Minor 35** (some Minor findings are reported by two reviewers; counted per reviewer, not de-duplicated). The raw reports in `2026-11-30-fy9-quality-audit/` hold the quotes and captures.

### Scores (1–5, only where a reviewer gave one; blank means not scored)
| item | reviewer | scores |
|---|---|---|
| fy9-aallot | pedagogy | dim 2 = 4, dim 3 = 4, dim 4 = 3, dim 5 = 4, dim 6 = 5 |
| fy9-aallot | science | dim 1 = 4, dim 6 = 5 |
| fy9-aallot | visual | illustrations 4, typography 4, Finnish 4, accessibility 4 |
| fy9-koe | pedagogy | dim 2 = 4, dim 3 = 3, dim 4 = 4, dim 5 = 4, dim 6 = 5 |
| fy9-koe | science | dim 1 = 4, dim 6 = 4 |
| fy9-koe | visual | illustrations 4, typography 4, Finnish 4, accessibility 4 |
| minikoe | visual | typography 4, Finnish 4, accessibility 4 |

(Dimensions 7–10 were not scored by any report.)

## Critical
None.

## Major
1. **fy9-koe, hook discloses its own answer** (pedagogy). Target: `inquiry.json`, activity `hook`. Evidence: "Eetu kirjoittaa, mitä tiedetään, mikä laki pätee ja miksi, ratkaisee kaavan, sijoittaa arvot yksiköineen ja vertaa tulosta pyöräilijän painoon" comes before the question "Mitä fysiikan vastauksessa pitää olla oikean luvun lisäksi, ja miksi?". The answer is given before the student acts (CLAUDE.md: "no answer is disclosed before the student has acted"), and the Tutki scoring task cannot then refute any prediction. Proposed fix: show Aino's and Eetu's answers without the list ("Aino kirjoittaa kaksi riviä, Eetu yhden sivun"), ask "Miksi pisteet eroavat?", leave the content of a good answer to the Tutki scoring task.
2. **fy9-koe, hook contradicts the Tutki task** (pedagogy). Evidence: hook "Kumpikin päätyy lukuun 71"; Tutki: A = 71,04, B = 7,1 N (wrong); the model answer says "B saa enemmän pisteitä, vaikka A:n luku on oikeampi". Proposed fix: make the hook the same scooter situation as the Tutki task, so the two answers are those the student scores later (fixes 1 and 2 together).
3. **fy9-koe, slope figure contradicts the text** (visual). Target: `unit.md` "Kuvaajat ja kaavat koneella", formula $k = \Delta y/\Delta x$, figure `graph` (capture `fy9-koe-stage-selita-1280-2`). Evidence: the text says Δy and Δx are the vertical and horizontal coordinate differences; the figure labels the vertical leg "Δx = 2,48 m", the horizontal leg "Δt = 4,0 s" and "k = Δx/Δt ≈ 0,62 m/s". Δx is horizontal in the text and vertical in the figure. Proposed fix: say in the text that for a (t, x) graph the slope is Δx/Δt, "pysty per vaaka", or draw the figure with generic y and x axes.
4. **Duplicate task across units** (pedagogy, both units; the koe report classes it Minor). `fy9-aallot-s3` and `fy9-koe-s2` are the same task: lengths 0,200–0,950 m, the same T² against l chain and slope, the same lesson (length measured to the top of the ball, offset about 1,5 cm). `fy9-koe/teacher.md` "Eriyttäminen" also names it. Proposed fix: replace one (a spring, another data-processing task or a log-log graph).

## Minor

### fy9-aallot
- Pedagogy: `lt-4` and `tarkistus-1` interference items are the same; the two decibel items repeat across `lt-5`, `kaksi-konetta`, `konsertti` and s4 a.
- Pedagogy: `tarkistus-3` prompt reveals which oscillator's period changes.
- Pedagogy: s7 and s8 are light (many easy v = fλ parts).
- Pedagogy: s1 a says the string sounds 110,0 Hz, s1 c puts it at 108,5 Hz before tightening.
- Pedagogy: `lt-6` ambulance geometry is ambiguous.
- Pedagogy: the 2 m fence in s4 b is irrelevant for houses 400 m away.
- Pedagogy: the tube-data task never asks which tube was closed.
- Pedagogy: `teacher.md` timing of the Sovella block is unrealistic.
- Visual: orphan punctuation in the Järkevyys blocks of "Auton jousitus" and "Juna ohittaa laiturin" (": kori heilahtaa…", "≈ 34,1 s;" start a new line).
- Visual: "pois päin" in the Doppler formula names should be "poispäin".
- Visual: the standing-wave figure `ominais`: string has no S/K labels, the pipes have.
- Visual: the `pilli` figure draws the pressure wave as a transverse sine with no pressure axis.
- Visual: graph `fy9-aallot-s3-T`: the model curve starts at about 0,2 s instead of the origin and is dashed over the interpolated range too.
- Science: `inquiry.json` `jousitus`, reasonableness check says "vähän yli kerran sekunnissa" but f = 1,472 Hz (about 1,5 per second); the answer itself is right.

### fy9-koe
- Pedagogy: the four tasks are worth 15, 16, 14 and 16 points; the unit's own exam split is 15 and 20 points.
- Pedagogy: the example uses other step headings (Tunnetut ja kysytty / Kaava ratkaistuna / Yksikkömuunnokset / Tulos) than the model solutions (Annettu, Kysytty / Kaava / Muunnokset / Vastaus).
- Pedagogy: the six Ennusta items are retrieval checks; the correct option is the longest in pred-1, pred-2, pred-4.
- Pedagogy: `check-2` asks for "oikea tarkkuus", which a 2 % tolerance cannot check (0,4444 and 0,44 both pass).
- Pedagogy: s1 a (3 p) and b (2 p) are one-step plug-in parts.
- Pedagogy: `teacher.md` "noin 3–4 min kukin" for a full seven-step solution is too short.
- Pedagogy: s1 e solution mentions downhill braking, not in the task.
- Pedagogy: the 12-minute theory and example slot (with the formula editor demonstration) is tight.
- Visual: Tutki "Kaksi vastausta, yksi tehtävä", Vastaus B: the last row "F = 64 kg · 1,111 m/s² = 7,1 N" sits in a bullet of its own (capture `fy9-koe-stage-tutki-390-1`).
- Visual: "juuri … juuri" in "Täydellinen ratkaisu".
- Visual: the paragraph repeats the numbered steps already in the figure beside it (capture `selita-1280-1`).
- Visual: the slope graph stands beside the Graphical Analysis paragraph, not the paragraph explaining k.
- Science: s3 c, the solution and rubric treat "6 h" as a two-figure value although the task sets the time span (exact by the house rule); the answer 1,5 W does not change (mass 0,50 kg limits it).
- Science: s4 c suggests "toistot" against the energy meter's 0,001 kWh resolution; repeats do not reduce a resolution limit, a larger energy reading does.
- Science: `testi-16` "pöytälamppu" is normally a mains lamp, with a multimeter in series; use a battery or low-voltage lamp (safety).
- Science: s2 b rubric gives no credit for a (√L, T) graph, a correct linearisation that the matching aallot-s3 accepts.
- Science: the point totals (see above) differ from the 15 or 20 points the page teaches (second reviewer, same finding).

### minikoe (m30-aihe-4, m30-osa1-1)
- Visual: "30 min", "10 p." and "5 kohtaan 6:stä" are plain text in the intro line and title (interface strings; the number-with-unit rule is for texts students read as content).
- Visual: the title "Osa I (1)" does not say what the set contains.
- Visual: inconsistent instructions: aihe-4 has no instruction line, osa1-1 says to answer 5 of 6.
- Visual: the "FY5 · 3/3" task tags are not explained on the page.

## What held (no finding)
All numeric answers, mistake values, rubric sums and point totals of both task sets were recomputed independently by the science and pedagogy reviewers and agree (scripts: `aallot.py`, `koe.py`, not committed). The pendulum fit of fy9-aallot-s3 reproduces the solution (k 4,040 s²/m, b 0,055 s², g 9,77 m/s²); the Sovella points add up to 120. The three reused figures of aallot (fy5-10, fy5-12, fy5-13) match the task data. Minikoe cards render like the unit cards (KaTeX units, aligned chains, whole-row options, no horizontal overflow). Reviewer note: `practice.py hash fy9-aallot|fy9-koe` returns `e3b0c44298fc1c14` (hash of empty input); the unit hash is `units.py hash`.

## The three most valuable corrections
1. fy9-koe hook (Major 1 and 2 together): make it the scooter situation of the Tutki task and stop listing the answer.
2. fy9-koe slope figure and text (Major 3): one convention for Δx/Δt in text and figure.
3. Replace one of the two identical pendulum tasks (Major 4), and align fy9-koe's task points with the 15/20-point split.

## Method note (for the coordinator)
`review_packet.py` returns mode none for a unit whose reviews are current, so the visual full packets were produced by calling `item_packet` with the visual status forced to non-PASS (scratch script, not committed); the science and pedagogy packets are `practice.py packet units/<id> --role <r>`. A route for `units/` ids (with `--audit` packets) in `/quality-audit` and `review_packet.py` would make a full-course FY9 audit possible; that is a shared-file change and not done here. Cost: three reviewer agents, each covering the sampled items in one run; subagent tokens reported 146 k (visual), 242 k (pedagogy), 281 k (science), about 670 k in all (not split per audited id).
