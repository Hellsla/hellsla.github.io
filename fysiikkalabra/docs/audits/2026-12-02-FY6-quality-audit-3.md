# FY6 quality audit, third sample (report only) — 2026-12-02

`/quality-audit` without `--fix`, work queue 43 (teacher 2026-11-30 "Audit + fix all courses"; 2026-12-02 "How to use all of it?"). The third sample of FY6 covers three chapters the first two samples ([2026-11-30](2026-11-30-FY6-quality-audit.md), [2026-12-01](2026-12-01-FY6-quality-audit-2.md)) did not: fy6-4, fy6-9 and fy6-12, one from each third of the course. Only this report and the reviewers' raw reports (`2026-12-02-FY6-quality-audit-3/`, one file per item and reviewer) are added; no content, `lang/`, script or template file is changed. Critical and Major findings are corrected in a second pull request; Minor findings, every new or changed figure and every shared-component change wait for the teacher.

## Scope

Sampled on `main` (`e3a703d8`), all three reviewers on every item, visual & editorial launched first, each a fresh full audit (the audit packets were forced to full mode with a scratch script, not committed; the gate reports `review/*.md` were never written; the audit reports `audit-<role>.md` were copied into the raw folder and removed from `review/`).

| item | what | hash |
|---|---|---|
| `fy6-4` fi | Vastusten sarja- ja rinnankytkennät (first third) | `d9d40ef1fdc0a822` |
| `fy6-9` fi | Akut ja latauspiiri (middle) | `9b94a40210b9ca99` |
| `fy6-12` fi | Potentiaalienergia ja potentiaali sähkökentässä (last third) | `5eeb820de3865f63` |
| `fy6-9` en | translation | `99e564128dd3d80c` |
| `fy6-9` fi-easy | translation (S2, also against NOTES.md §12) | `2594c60d5ab9214c` |

Not sampled: the other chapters (fy6-3, -5, -8, -10, -13, -14 were the first two samples; fy6-1, -2, -6, -7, -11, -15, -16 are still open), the English and fi-easy versions of fy6-4 and fy6-12, the Sovella set and the Esimerkkikoe.
Limits stated by the reviewers: the visual reviewers opened the figures at 390 px, the simulation and the example stages, not every capture (each report's "Checked" lists them); the pedagogy reviewers of fy6-4, fy6-9 fi, fy6-12 and the fi-easy translation judged from the packet text without captures (dimension 6 rests on the passing layout checks); the exercise sets were judged only in the visual reports where they opened exercise captures; science and pedagogy leave them to their own reviews.

## Preconditions
- **Open pull requests** (2026-12-02): none touches fy6-4, fy6-9 or fy6-12. #970 (fy6-3 en) and #1009 (fy6-13, fy6-10 Minor) are other chapters.
- **Deterministic checks**: `round.py fy6-4,fy6-9,fy6-12 --lang fi`, `fy6-9 --lang en` and `--lang fi-easy`: checks ok, generated files up to date, "no review needed" (every PASS current). The runs rewrote `review/checks.txt` of the three fi chapters in the working tree; those files are not part of this pull request.
- **Decimal separator**: the earlier samples' decimal-point findings in tables were false positives. All three visual reviewers (fy6-4, fy6-9, fy6-12) and the fi-easy one checked the built pages and saw commas everywhere (`9,0 V`, `3,85 V`, `3,0 kV`); no decimal-point finding is recorded.
- **`main` CI**: not checked as a precondition beyond the open-PR list; a red `main` was not reported.

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy6-4 fi | PASS | PASS (1 Major) | PASS |
| fy6-9 fi | PASS | PASS | PASS |
| fy6-12 fi | PASS | PASS | PASS |
| fy6-9 en | **FAIL** (1 Major) | PASS (same Major) | PASS |
| fy6-9 fi-easy | PASS | PASS | PASS |

An audit verdict is not a gate report and never unpublishes content.

Findings: **Critical 0 · Major 2 · Minor about 59** (per item and reviewer, not de-duplicated; the en Major is found by two reviewers and counts once here).

### Scores (1–5; blank = not scored)
| item | reviewer | scores |
|---|---|---|
| fy6-4 fi | science | dim 1 = 5, dim 6 = 5 |
| fy6-4 fi | pedagogy | dim 2 = 4, 3 = 3, 4 = 4, 5 = 3, 6 = 4 |
| fy6-4 fi | visual | illustrations 4 · typography 5 · Finnish 4 · accessibility 4 |
| fy6-9 fi | science | dim 1 = 5, dim 6 = 5 |
| fy6-9 fi | pedagogy | dim 2 = 5, 3 = 4, 4 = 4, 5 = 4, 6 = 5 |
| fy6-9 fi | visual | 4 · 5 · 4 · 4 |
| fy6-12 fi | science | dim 1 = 5, dim 6 = 5 |
| fy6-12 fi | pedagogy | dim 2–6 = 4 each |
| fy6-12 fi | visual | 4 · 4 · 4 · 4 |
| fy6-9 en | science | dim 1 = 5, dim 6 = 5 |
| fy6-9 en | pedagogy | dim 2–6 = 4 each |
| fy6-9 en | visual | 4 · 4 · 4 · 4 |
| fy6-9 fi-easy | science | dim 1 = 5, dim 6 = 5 |
| fy6-9 fi-easy | pedagogy | (see raw report; dim 6 not assessed, no captures) |
| fy6-9 fi-easy | visual | 4 · 4 · 4 · 4 |

## Critical
None.

## Major

1. **fy6-4 fi, the third learning goal has no worked mixed-circuit example** (pedagogy; checked in the source by the worker). Target: `content/fi/FY6/fy6-4/lesson.md` (`### Sekakytkentä`, lines 159–183; `## Esimerkki`, line 185 on) and `inquiry.json` (`siirto`). Evidence: the Sekakytkentä steps 1–5 are abstract (no numbers); the staged Esimerkki is two resistors in parallel (120 Ω and 60 Ω on 9,0 V), close to the Pysähdy item with 12 Ω and 4,0 Ω; the first numeric mixed circuit appears only in the hints of the transfer task `siirto`, and exercise L3-01 is the same 12 V circuit (a series resistor and two parallel ones), so level 3 is not a step up from the transfer task. Proposed fix: let the worked example, or a short numeric run after the Sekakytkentä list, solve a mixed circuit in the seven stages (reusing the existing `mixed` figure; no new figure), and give `siirto` or L3-01 a different circuit; carry to en and fi-easy. A new figure is not needed; if the teacher wants a new one, it waits.
2. **fy6-9 en, the Finnish unit "kertaa" on the English page** (visual and pedagogy; checked in the source by the worker). Target: `content/en/FY6/fy6-9/inquiry.json:331` (transfer task `siirto`) and `content/en/FY6/fy6-9/exercises/exercises.json:307` (fy6-9-L3-01). Evidence: `"unit": "kertaa"`; the visual capture `stage-sovella-390-3` shows `[?] kertaa [Check]` beside the answer box; the other English exercise sets of fy6-4, fy6-11 and fy6-15 have `"unit": "times"`. Proposed fix: `"times"` (check that the answer check does not depend on the unit string). The fy6-9 fi-easy files keep "kertaa", which is Finnish and right.

## Minor
(Counts in brackets; the raw reports hold the quotes, files and proposed fixes. Nothing here is fixed in the second pull request unless it is the same sentence as a Major.)

### fy6-4 (fi)
- Visual (5): "pienempi kuin pienempi vastuksista" (example, Järkevyys) reads clumsily, suggested "kuin kumpikaan vastuksista"; Kokonaisresistanssi "varaukset kulkevat jokaisen vastuksen läpi, joten …" has a weak causal link; at 390 px the speed select shares a row with the R₂ slider, so that slider is shorter than the others; tick and "sarjaan"/"rinnan" labels in the graph (`fig-4`) small on a phone; the broken lamp in the hero figure is tiny at 390 px.
- Pedagogy (4): "ainoa kulkureitti aukeaa" can be read as a new path opening (should be "katkeaa"); exit ticket question 1 is a one-step sum and neither question tests how current and voltage divide; the hook's wording is clumsy and the photo caption's "kytkentätapa ratkaisee" fits modern LED strings poorly; L3-01 and `siirto` overlap (see Major 1).
- Science (4): `lesson.md:13` voltage as the energy of "kunkin varauksen" (per charge unit); `lesson.md:103` "aina yli 100 Ω" while the graph starts at R₂ = 0 where the value is exactly 100 Ω; `inquiry.json:112` (simulation howto) "teho muuttuu sisäenergiaksi" (power is a rate); `lesson.md:78` the reason the series total is larger needs the step U = U₁ + U₂.

### fy6-9 (fi)
- Visual (4): in Pohjatiedot "onU" and "P = UI, ja" look glued together (the source has the space; link underline or math margin, shared component); step labels in the `potentiaali` figure sit a little far from their bands; check that the arrow widths in the `energia` figure follow 1,1 : 0,3 Wh; the simulation readout table is dense at 390 px.
- Pedagogy (5): `ennuste-2` "ovat kytketty" should be "ovat kytketyt"; the formula name "sähkökentän tekemä työ" (MAFY) on W = UQ clashes with "the battery stores no charge" (one clarifying sentence); the hook overstates real phone charging and the model slows from the first minute; `virhe` choice 3 says "noin 15 %" where the change is about 14 % (the same number in `en`, see below); fy6-9-L2-09 depends on an external Tukes page and its solution gives only "typical" guidelines.
- Science (3): `ennuste-2` feedback "varaustaso laskee" cannot be seen in koe 2 (time locked at t = 0); the simulation readout shows negative "Laturista"/"akkuun" energies and "η = 0 %" while the cell discharges (`sim.js`, no experiment affected); the MAFY name on W = UQ (as above).

### fy6-12 (fi)
- Visual (2): in `fy6-12-sim-390` the "500 V" tick label and the field label sit tight against the top plate and a tall empty band separates the plate diagram from the Ep/Ek bars; in the Kaava section "koska $$1{,}602 …$$. Siis $1\,\text{keV} = 1000\,\text{eV}$" has display maths inside a sentence with a full stop after it.
- Pedagogy (5): the `johtopaatos` criterion on the alpha particle cannot be met by a student who runs only proton and electron (koe-2 requires 2 rows, the intro says "mieluiten" alpha); equipotential surfaces are stated but no task uses them; exit ticket Q2 "3,0 keV joulina" repeats a worked-example step; the Revontulet wording "happi- ja typpiatomeihin ja -molekyyleihin" is clumsy and "Vihreä valo tulee hapesta" leaves out nitrogen; the plasma-ball photo introduces AC without a task.
- Science (2): `lesson.md:238` "elektroni liikkuu kohti suurempaa" lacks "levosta"; a wrong comment in `sim.js` says the Eₚ bar is green while it is drawn in ink (comment only).

### fy6-9 en
- Visual (5): "work done by an electric field :: W = UQ" heads the battery-energy formula; the Stop-and-think item says "emf $E$" where the chapter says "source voltage"; display maths in the `virhe` choice and the `tarkistus-2` hint wraps with a row starting ": 0.40 Ω" and a stray full stop; ragged row alignment in "Formula solved" and the L3 solution blocks; the graph tick "2.0" touches the red circle and the "Energy in charging" heading sits far above its text at 1280 px.
- Pedagogy (5): exit ticket tests mAh → C and disposable vs rechargeable, not the core idea; the optional retrieval item asks P = UI, not the terminal-voltage item the prediction depends on; `ennuste-1`'s correct option is the longest and names the mechanism; koe-2 intro "At what voltage does the current change direction?" cannot be answered from sliders that step 0.1 V (zero at 4.04 V); `tarkistus-3` criterion 3 accepts "the larger voltage difference" as a reason for warming.
- Science (3 besides Major 2): `inquiry.json:320` says "about 15 %" where the change is 14 % (4.57 A against 4.00 A; the Finnish source has the same number, so fi and en both need the fix); the readout "η = 0 %" while discharging (`sim.js:50`, shared with fi); the MAFY name on W = UQ.

### fy6-9 fi-easy
- Visual (5): the three equations of the worked example's stage 3 sit in one `aligned` block that reads as a staggered stack; "Kierretään silmukka", "potentiaali nousee ja laskee", "yksinkertaistettu malli" and "ohjauspiiri" are not explained where first used and "Siinä on … Siinä on …" repeats; unit-only abbreviations (Ah tai C), (A), (Ω) are plain text, not `\text{}`; the "Latauksen kesto" slider label sits tight against the graph card's edge at 390 px; the band labels in the `potentiaali` figure are crowded at 390 px.
- Pedagogy (5): koe-2 intro gives the threshold "alle ja yli 4,04 V" that the experiment asks for; the hook and the simulation disagree about the last 10 %; the exit ticket misses the core (the current falls as E rises); the MAFY name and "akkuun varastoitunut energia" are two names for one quantity; the only explanation check `tarkistus-3` is optional.
- Science (2): `lesson.md:239` shortens the guardrail wording to "ei päädy hyötykäyttöön" (fi: "ei päädy määriteltyyn hyödylliseen käyttötarkoitukseen"; the meaning holds); `lesson.md:84` the photo caption "Jännite on noin 3,7 V" dropped "nimellis-".

## What held (no finding)
Every number of the five items was recomputed independently by the science reviewers (one script per item, not committed) and agrees with the content, including the fy6-9 simulation's charging model integrated step by step; simulations implement the lessons' models and provide every value the experiments record; each experiment locks all but the parameter it varies; every choice item has exactly one correct option with correct distractor feedback; the energy-into-heat guardrail wording holds in fy6-9 fi, en and fi-easy (the one shortened sentence in fi-easy is Minor); figures that claim scale are to scale (fy6-4 graph, fy6-9 capacity, potential and energy figures, fy6-12 V(x) graph and energy bars); the fi-easy simplification only splits sentences and drops no physics.

## The three most valuable corrections
1. fy6-4: a numeric worked mixed circuit, so the third goal is taught by a stage-by-stage example, and a different circuit in `siirto` or L3-01 (Major 1), in every language.
2. fy6-9 en: the unit `times` instead of `kertaa` (Major 2).
3. fy6-9 (fi, en): the "noin 15 %" → "noin 14 %" number in `virhe` choice 3 and the "ovat kytketyt" slip (objective Minor, same files as the fixes above where they sit in `inquiry.json`).

## For the teacher on returning (not done in the second pull request)
- Shared: the "onU" / "P = UI, ja" gluing in Pohjatiedot (link underline or math margin, `templates/site.css`).
- Simulation: the readout "η = 0 %" and negative energies while the cell discharges (`assets/sims/fy6/fy6-9/sim.js`; a simulation change needs full science and pedagogy reviews, and #936 has just changed the FY6 simulations); the wrong colour comment in the fy6-12 `sim.js`.
- Figures: nothing is a new or changed figure; the small labels in the fy6-4 `fig-4` graph and the crowded band labels in the fy6-9 `potentiaali` figure would be figure changes.
- Decision: whether the MAFY formula name "sähkökentän tekemä työ" stays on W = UQ for the battery energy (all three fy6-9 versions), or gets a clarifying half-sentence.

## Method note (for the coordinator)
`round.py` finds "no review needed" for a current chapter, so, as in the earlier FY6 audits, the audit packets were made with a scratch script that forces the scope of every reviewer to full (`review_packet.visual_packet` with a patched `scope`; `packet(..., audit=True)` for science and pedagogy); the script is not committed. The agents ran on `.claude/commands/quality-audit.md`'s routing (visual and pedagogy Sonnet medium, science Opus medium). The en visual reviewer made its own captures (`screenshot.py`, 83) because the packet's list was empty; the pedagogy reviewers of fy6-4, fy6-9 fi, fy6-12 and fi-easy worked without captures. The reviewers were told that decimal points in sources may be a build artefact; none was found on a built page.
