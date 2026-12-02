# FY8 quality audit (report only) — 2026-11-30

`/quality-audit FY8` without `--fix`. Only this report and the reviewers' raw reports (`2026-11-30-FY8-quality-audit/`) are added; no content, `lang/`, script or template file is changed. The teacher reads the report after returning (2 Dec). Critical and Major findings are corrected in a second pull request (work queue 43); Minor findings and every new or changed figure wait for the teacher.

## Scope (a sampling)
Like the FY9 audit, a sample, not the whole course (16 chapters). All three reviewers ran as full audits (visual & editorial first; the current PASS reports were *not* relied on; the packets were forced to mode full, science and pedagogy with `review_packet.py --audit`-style packets that also include the exercise set):

| item | what | hash |
|---|---|---|
| `fy8-3` fi | Vetyatomin energiatasot ja Bohrin malli (first third), lesson and exercises | `6cec3f9be57d96fd` |
| `fy8-9` fi | Hajoamislaki ja puoliintumisaika (middle third), lesson and exercises | `b2e495e2487ce941` |
| `fy8-14` fi | Säteily lääketieteessä ja teknologiassa (last third), lesson and exercises | `b52b55099c190c30` |
| `fy8-9` en | English version of fy8-9 | `37809b21af7c6c0d` |
| `fy8-9` fi-easy | Easy-Finnish version of fy8-9 | `10e59ab40e812232` |
| `FY8-sovella` | Sovella itsenäisesti (5 tasks, 84 points) | `2eca79ed0e1b7452` |
| `FY8/koe` | Esimerkkikoe (70 points) | `46ac8e1c30d0df71` |

Not sampled: the other 13 chapters, the English and fi-easy versions of the Sovella set and the exam. Limits the reviewers stated: the visual reviewer opened a part of the captures at full size (not the contact sheets, most `stage-*`/`exp-*` captures, and almost none of the exercise captures of fy8-14, so **the fy8-14 exercise set was not judged visually**); the pedagogy reviewer of the en/fi-easy/sets run opened only the first en contact sheet and carried the fi-easy phone score from it; the first pedagogy run did not record content hashes at start and end (the other runs' hashes were the same at start and end).

## Preconditions
- **Open pull requests** (2026-11-30): among them #938 (work queue 10, FY8 simulation interface, draft), #955, #954, #953, #952, #951, #950 (audits of other courses and FY9 fixes). This audit judges the current `main` (`dd0ef725`), i.e. **without #938**. Findings about the FY8 simulations (fy8-9 `sim`, fy8-14 `sim`, the sim-capture findings) may overlap with it and are re-checked after #938 merges.
- **`main` CI**: not checked as a gate here; no red `main` was reported to this session.
- **Deterministic checks**: `round.py fy8-3` (all three languages): checks ok, "no review needed: every PASS holds for the current content". Captures made for every sampled item.

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy8-3 | PASS | PASS (1 Major) | PASS |
| fy8-9 | PASS | PASS (2 Major) | PASS |
| fy8-14 | PASS | **FAIL** (3 Major) | PASS |
| fy8-9 en | PASS | PASS (1 Major) | PASS |
| fy8-9 fi-easy | PASS | PASS (1 Major) | PASS |
| FY8-sovella | PASS | PASS (2 Major) | PASS |
| FY8/koe | PASS | PASS (1 Major) | PASS |

An audit FAIL does not unpublish content and is not a gate report (it never replaces the PASS that publishes a chapter).

Findings: **Critical 0 · Major 11 · Minor about 86** (counted per reviewer, not de-duplicated: pedagogy 19 + 16, science 10 + 7, visual 16 + 18; some are the same finding in two reviewers or in two languages). Every numeric answer, rubric sum and point total that the science and pedagogy reviewers recomputed agrees with the key (the exceptions are the Major and Minor findings below). The raw reports hold quotes, recomputations and the captures named.

### Scores (1–5, only where a reviewer gave one; blank means not scored)
| item | pedagogy 2 / 3 / 4 / 5 / 6 | science 1 / 6 | visual 7 / 8 / 9 / 10 |
|---|---|---|---|
| fy8-3 | 5 / 4 / 4 / 4 / 4 | 5 / 4 | about 4 on each (reasons in the report) |
| fy8-9 | 4 / 4 / 4 / 4 / 3 | 4 / 4 | about 4 on each |
| fy8-14 | 4 / 3 / 4 / 4 / 3 | 4 / 4 | about 4, typography 3,5 |
| fy8-9 en | table in the raw report (3–5) | 4 / 4 | 5 / 4 / 4 / 4 |
| fy8-9 fi-easy | table in the raw report (3–5) | 4 / 4 | 5 / 4 / 4 / 4 |
| FY8-sovella | table in the raw report (3–5) | 4 / 5 | 5 / 4 / 5 / 4 |
| FY8/koe | table in the raw report (3–5) | 4 / 4 | 5 / 4 / 5 / 4 (language provisional) |

## Critical
None.

## Major
Fix class: **C** = content fix in FY8's own files (to PR 2); **T** = needs the teacher or a shared/new-figure change (only recorded).

1. **fy8-3, `hc ≈ 1240 eV nm` never introduced** (pedagogy). Target: `lesson.md`, the second `pysahdy` of Kaava. Evidence: "$\lambda = hc/\Delta E \approx 1240\,\text{eV nm}/0{,}967\,\text{eV}$"; the number appears nowhere before it, and the worked example computes hc in J m. Fix: give $hc \approx 1240$ eV nm with its derivation in the Kaava text, or write the check in the same joule route as the example. **C**
2. **fy8-9, solving for t never taught** (pedagogy). Target: `lesson.md` Kaava; exercises L1-08, L2-10, L3-01. Evidence: L1-08 ("pienentynyt 10,0 %:iin") needs $t = T_{1/2}\ln(A_0/A)/\ln 2$ and is level 1 ("one formula, values given"). Fix: add a short staged step "ratkaise aika logaritmilla" in Kaava, or move L1-08 to level 2. **C**
3. **fy8-9, simulation shows the answer before the prediction** (pedagogy). Target: the sim at `koe-1`/ennuste-1. Evidence: the 390 px capture shows at t = 0 the dashed law curve and the T½ and N₀/2 guide lines, while ennuste-1 asks for N at 2·T½. Fix: hide the curve and guide lines until the table has its minimum number of rows. This is a **simulation code and (probably) sims-text change; it overlaps #938 and is left until that merges; if it needs a new interface string or shared code it is recorded for the teacher**. **C/T**
4. **fy8-14, chapter too wide for its investigation** (pedagogy). Target: `lesson.md` as a whole, `inquiry.json`. Evidence: one chapter holds X-ray production, CT, SPECT, PET, radiotherapy, sterilisation, paper gauge, smoke detector, carbon dating, law and shielding; the investigation covers PET only. Fix proposed by the reviewer: cut to the three `learn` goals, move industry and radiocarbon to a short box or to another chapter. **T** (a restructuring of a chapter; not an objective correction; recorded for the teacher).
5. **fy8-14, the sim cannot show chance variation** (pedagogy). Target: sim `koe-1`, `johtopaatos` criterion 2. Evidence: one fixed seed, N = 10, 20, 50, 200 gives 18; 4,0; 1,4; 0 cm, monotone; the criterion asks for "pienillä määrillä tulos vaihtelee sattumalta". Fix: a seed/draw selector as in fy8-9, or drop the claim from the criterion. **The selector is a sim and interface-string change (T); dropping the claim from the criterion is C and is the fix made.**
6. **fy8-14, ennuste-1 needs an idea nobody has introduced** (pedagogy). Target: `inquiry.json` ennuste-1. Evidence: needs "two opposite 511 keV photons" and coincidence; neither is in `prior` nor in the hook; the first place it appears is the wrong-option feedback. Fix: add a `prior` item (positron annihilation) with its retrieval, or have the sim show the photons before the prediction. **C (the prior item)**
7. **fy8-9 en, Finnish colon-as-division in English** (pedagogy). Target: `lesson.md` worked example "Reasonableness", the fitting section, `exercises/solutions.md` (at least five solutions). Evidence: "$550\,\text{MBq} : 4 \approx 138\,\text{MBq}$", "$\left(\tfrac{1}{2}\right)^{144\,\text{a} : 28.8\,\text{a}}$", "$0.6931 : 0.004564$" (reads as a ratio in English, opaque in an exponent). Fix: `\div` or a fraction in the en text and solutions (en only, same numbers). **C** (the same colon in the Finnish source is the Finnish convention and stays).
8. **fy8-9 fi-easy, ln and the natural exponential unexplained** (pedagogy). Target: `lesson.md` "Hajoamisvakio ja aktiivisuus" (fi-easy). Evidence: "luonnollisen eksponenttifunktion avulla … $\lambda T_{1/2} = \ln 2$"; NOTES.md §12 (S2) asks every new term explained. Fix: one sentence: ln is the natural logarithm, the calculator has the key, it tells to which power $e \approx 2{,}718$ is raised. **C**
9. **FY8-sovella, s3 b accepted range does not follow from the criterion** (pedagogy). Target: `tasks.json` fy8-s3 b criterion `graph_read`, accepted d 1,0–1,6 cm. Evidence (recomputed): reading the intercept from two data points gives d = 1,27 cm for (2, 20) cm but 2,4 cm for (10, 20) and 3,4 cm for (14, 20), outside the range although the criterion's wording allows them. Fix: "luettu sovitetun suoran kahdesta pisteestä, jotka ovat välin ääripäissä (esim. r = 2 ja 20 cm)" and a line in Yleisiä virheitä. **C** (the three languages).
10. **FY8-sovella and coverage table say "Ei aukkoja"** (pedagogy; reported as C1). Target: `docs/coverage/FY8.md`. Evidence: every cell says "Ei aukkoja" while the table shows chapter practice of graph construction from data 0/0/0 and independent practice 0 for concept, graph, experiment and communication; only s3 a and b exercise graph construction. This is a statement in a docs file, not in content; **recorded for the teacher/coordinator (T), not part of the FY8 content fix**.
11. **FY8/koe, k3 c tolerance too tight** (pedagogy). Target: `tasks.json` fy8-k3 c answer tolerances. Evidence (recomputed): N depends on λ through exp(−15λ); a valid reading T½ = 3,3 min (inside b's 6 %) gives N = 34, outside the 8 % window (28,1–32,9), and the solution's own "Hyväksytään myös N = 28–34" contradicts the answer box. Fix: widen N to 0,15 or compute N from the student's own λ; align the "Hyväksytään myös" line. **C**

## Minor (not fixed in PR 2; the teacher decides)
The full list with evidence and fixes is in the raw reports; here one line each group.

### fy8-3
- Pedagogy: absorption "täsmälleen" vs the sim's 0,03 eV tolerance and the dense region 13,20–13,55 eV; L1-08 mis-tagged `data` and a near-duplicate of L1-02; L2-05 fit from two unexplained points; Hα as 656, 656,3 and 656,7 nm; L3-05 leaves the filtering of the 4→1 line implicit.
- Science: data of L2-05, L3-04, L3-05 not labelled "esimerkkiaineisto" (L2-05's 656,7 nm matches neither air nor vacuum value); E₅ = −0,54 eV in one `pysahdy` vs −0,544 eV elsewhere; L1-01 answer field −0.85 vs model −0,850 eV.
- Visual: `bohr` leader "n = 1" crosses rings; `spectrum` labels crowded; five-digit intermediates and "620,00 nm"; a bare "Tulo" fragment; sim label "n = 1" touches the proton.

### fy8-9
- Pedagogy: ennuste-2 feedback quotes five series while koe-2 requires 3; johtopaatos criterion 4 not asked by the prompt; tarkistus-3 "1460" vs "satoja"; L2-09 70,9 s vs fit 68,4 s; exit ticket repeats 2 h, 6 h; ungrammatical "neljäsosa eikä mitään"; L1-01 mirrors the worked example.
- Science: reasonableness check in the fitting task halves the net count and compares it with gross counts; L2-05 solution √64 should be √72; (en also) L3-04 "the same" for 62,4 h vs 64,4 h; `lesson-answers.py` comment 0,17750 vs 0,17754.
- Visual: nested inline fractions tiny; `kuvaaja` dashed ⅛ N₀ line without tick label; `sovitus` not marked "simuloitu"; unit "1/s" plain beside the answer field; narrow table gap.

### fy8-14
- Pedagogy: tarkistus-2 tests no `learn` goal; L2-08 reads from a graph what the lesson gives; L3-02 "noin 20 keV … Oletetaan … 30 keV"; six exercises reuse the decay law; two paragraphs of 110–120 words; "150 000-kertainen" photon ratio.
- Science: tarkistus-3 inverse-square without "pistelähde"; 150 000 vs 2,6·10⁵; Tutki table's 1,6 % and 3,3 % not recomputable from rounded columns; L1-02 and the siirto give 2 s.f. from 3 s.f. data; L2-09 claims 3 s.f. though the reading accuracy is about 5 min.
- Visual: `rontgen` no cathode/anode label and one bone labelled; `sadehoito` leader ends in the beams; `kontrasti` red and brown close; dense paragraph after the layered-attenuation formula; tiny exponents at 390 px; sim axis tick "−15" touches the detector ring.

### fy8-9 en and fi-easy
- en: "Draw" label for sarja, calques ("isotope department", "radiation meter"), dependence on Graphical Analysis Pro; task figure descriptions listed in Finnish (alt text to be checked); L2 solution formula block with misaligned `=` rows and the same check twice.
- fi-easy: "kumpikin" for "jokainen", undefined "nuklidi" and ±√N; `\ln 2` and "verrannollinen" unexplained; small inline fractions.

### Sovella and exam
- Sovella: s3 b hands over the corrected model; s4 task text lays out the whole model; s2 c lacks a criterion for justifying Pu-238; s5 d unsourced Oklo claim; s2 b share graded under `reasonableness` (retag `calculation`); s5 c solution "Lämpöenergia" (reserved for FY2; "Tuotettu energia"); "p" alone on a line at 390 px; "Mallivastaus" twice in a row; µ in "µSv/h" looks italic.
- Exam: chapters fy8-4 and fy8-16 not tested although the intro says "koko moduulin"; the k4 + k5 choice has no graph, data or uncertainty part; k7 grammar; k6 c example points (4,78/2,05 vs 4,79/2,07); k6 d worker vs public limits; k3 d "enintään √N" (should be "tyypillisesti"); dense intro at 390 px; axis labels `\ln(R/\text{s}^{-1})`, y-axis names $U_\text{s}$ vs $U_\text{k}$.

## What held (no finding)
Every exercise answer, mistake value, rubric sum and point total outside the findings above was recomputed independently and agrees (fy8-9 fit: C = 0,010127 s⁻¹, B = 5,54, T½ = 68,4 s; both seeded simulations run in Node give the quoted values: fy8-9 1600/792/399/208, fy8-14 PET 18,4/4,0/1,4/0 cm). The Sovella set totals 15 + 20 + 17 + 16 + 16 = 84 and the exam 20 + 30 + 20 = 70 (120 offered); every part's criteria add up. The en and fi-easy versions carry the same numbers as the Finnish version.

## The three most valuable corrections
1. fy8-9: teach (or re-level) solving for t, and hide the law curve until the table is logged (Major 2 and 3).
2. fy8-14: introduce positron annihilation before ennuste-1 and make the sim and criterion agree about chance variation; the over-wide chapter (Major 4) is the teacher's decision.
3. Exam k3 c and Sovella s3 b: make the tolerances follow from valid readings.

## Method note (for the coordinator)
`round.py fy8-3` ran the checks, captures and carries (about 8 min including `git fetch --unshallow`); the other items' captures came from `screenshot.py <id> --if-stale`. Because every reviewer's PASS is current, the packets were produced with a scratch script (`scope` forced to full for lessons; `practice.status` forced for the Sovella/exam visual packet; not committed): science and pedagogy packets as `review_packet.py … --audit` plus the exercise files; visual packets as `visual_packet`/`item_packet`. Agents wrote raw reports to `docs/audits/2026-11-30-FY8-quality-audit/`, never to `review/`. Cost (subagent tokens): visual 107 k + 102 k, pedagogy 205 k + 210 k, science 324 k + 257 k, about 1,2 M in all.
