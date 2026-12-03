# FY9 quality audit 2 (report only) — 2026-12-01

`/quality-audit` without `--fix`, second sample of the Finnish (fi) version of FY9: three units that none of the earlier audits touched (`2026-11-30-fy9-quality-audit.md`: aallot, koe; `2026-11-30-fy9-en-fieasy-quality-audit.md`: en and fi-easy of aallot, koe, liike, sahkokentta; `2026-12-01-fy9-fieasy-quality-audit-2.md`: fi-easy of voimat, energia, tasavirta, moderni). Only this report and the reviewers' raw reports (`2026-12-01-fy9-quality-audit-2/raw/`) are added; no content, `lang/`, script or template file is changed. The corrections are PR 2.

## Scope
One unit from each third of the course (chapter numbers of `unit.json`), all three reviewers, visual & editorial first, each run as a full audit (current PASS reports were not relied on):

| unit | third | version | hash (`units.py hash`) |
|---|---|---|---|
| `fy9-kaasut` (ch. 2, pressure, gases, heat engine) | early | fi | `c4d5780e8f5b63b7` |
| `fy9-ympyraliike` (ch. 3, equilibrium, circular motion, gravitation) | middle | fi | `8a4e6da4539fdb91` |
| `fy9-ympyraliike` | middle | en | `32211944e22a42fd` |
| `fy9-magnetismi-valo` (ch. 5, magnetism, induction, light) | late | fi | `601ff325f09a7007` |

Four unit versions × three reviewers = 12 agents (visual & editorial and pedagogy Sonnet medium, science Opus medium). Each unit includes its Sovella task set (nine tasks each). Not audited: the other thirteen units in fi, the fi-easy versions of these three, the minikoe pages.

Limits stated by the reviewers: the pedagogy reviewers judged from packet text only (figure bodies collapsed, no captures); the visual reviewers opened contact sheets and a part of the full-size captures, not every one; **the closed Sovella solution graphs have no captures** (`fy9-kaasut-s3-graph`, `-s3-extra`, `-s6-vaaka`, `-s6-pysty`; `fy9-ympyraliike-s3-ft`, `-s3-lin`; `fy9-magnetismi-valo-s3-B`, `-s3-lin`), so they were judged from SVG source at best. That gap recurs from the earlier audits (they all ask for a capture of the Sovella solution page, all solutions open).

## Preconditions
- **`main`**: audited at `f43c6b17`. The latest completed `fysiikkalabra-ci` run on `main` (`492f29ef`) succeeded; the run for `f43c6b17` was still in progress. Not a red `main`.
- **Open pull requests** (2026-12-01): no open content PR touches these three units (#977 is fi-easy of sahkokentta, liike, aallot; #951 is a report; the others are other courses or shared files).
- **Deterministic checks**: `round.py fy9-kaasut,fy9-ympyraliike,fy9-magnetismi-valo`: unit checks ok for all three, all reviews in all languages current ("nothing to review").
- **Method**: packets built by a scratch script (not committed): the visual packet through `review_packet.item_packet("units/<u>-sovella", lang)` with the unit's visual status forced to non-PASS, science and pedagogy through `practice.packet("units/<u>", role, lang)`. Every report was redirected to `raw/audit-<role>-<lang>-<unit>.md`; no gate report (`review/*.md`) was touched.

## Result
| unit, version | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy9-kaasut fi | 0 Critical, 0 Major¹, 5 Minor | PASS (4 Major) | PASS (0 / 6 Minor) |
| fy9-ympyraliike fi | 0 Critical, 1 Major, 5 Minor | PASS (3 Major) | **FAIL** (2 Major) |
| fy9-ympyraliike en | 0 Critical, 1 Major², 7 Minor | PASS (1 Major) | PASS (0 / 4 Minor) |
| fy9-magnetismi-valo fi | 0 Critical, 0 Major, 5 Minor | PASS (2 Major) | PASS (0 / 6 Minor) |

¹ The kaasut visual reviewer labelled one "Major, verification gap, not a defect" (the four uncaptured solution graphs); it is recorded under Limits, not as a defect. ² Refuted by the science reviewer; see "Not a finding". The verdict word is the reviewer's own; "PASS (n Major)" means the reviewer gave PASS and still listed Majors. Counts are per reviewer, not de-duplicated.

Findings after de-duplication: **Critical 0 · Major 14 · Minor about 60** (Minor listed below in short form).

### Scores (1–5, only where a reviewer gave one)
| unit | visual (illustr. / typogr. / Finnish / access.) | pedagogy | science |
|---|---|---|---|
| kaasut fi | 4 / 4 / 4 / 4 | dim 2 = 4, 3 = 3, 4 = 4, 5 = 4, 6 = 4, 10 = 4 | dim 1 = 4, 6 = 5 |
| ympyraliike fi | 4 / 4 / 4 / 4 | dim 2 = 4, 3 = 3, 4 = 4, 5 = 4, 6 = 5 | dim 1 = 3, 6 = 4 |
| ympyraliike en | 4 / 4 / 4 / 4 | dim 2 = 4, 3 = 4, 4 = 4, 5 = 5, 6 = 5, 10 = 4 | dim 1 = 5, 4 = 4, 6 = 5 |
| magnetismi-valo fi | 4 / 4 / 4 / 4 | dim 2 = 4, 3 = 4, 4 = 4, 5 = 5, 6 = 4, 10 = 4 | dim 1 = 4, 6 = 4 |

(Dimensions 7–9 were not scored by any report.)

The numbers (every answer, mistake value, rubric sum and point total: kaasut, ympyraliike 142 p, magnetismi-valo 137 p) were recomputed by the three science reviewers with their own scripts; no mismatch with `answers.py`, the text or the solutions, except the two roundings in Major 5 and 6.

## Critical
None.

## Major

### fy9-kaasut (fi)
1. **Three meanings of `W` in the Kaava section** (pedagogy). Target: `unit.md` "Kaava", "Kaasun työ ja lämpövoimakone", and the Sovella tasks. Evidence: the formula line gives "kaasun tekemä laajenemistyö / kaasuun tehty puristustyö :: W = p\Delta V"; the next paragraph "ΔU = Q + W, missä W on kaasuun tehty työ" and "W = −pΔV"; the `johda` block uses W for the machine's work (`W = Q_1 − Q_2`); the tasks (`tyo`, `manta`, s1) use `W_\text{k}`, which the theory never introduces (the science reviewer's Minor on s9 d, ΔU = Q − W, is the same symptom). Proposed fix: define `W_\text{k}` once in the theory and use it in `W_\text{k} = p\Delta V`, `ΔU = Q − W_\text{k}`; mark the machine's work separately.
2. **The opening question is never committed to** (pedagogy). Target: `inquiry.json` `hook`, `lt-1…lt-6`. Evidence: the hook asks "Mitä mittari näyttää aamulla…" with no answer step, and "miksi lukema muuttuu suhteessa enemmän kuin kelvinlämpötila" already says that it changes more; the six Ennusta items are retrieval questions; the answer is in the theory ("noin 185 kPa"). Proposed fix: a committed choice in the hook ("yli 20 % pienempi / noin 14 % / ei muutu") that the Ydinajatus calculation resolves; drop the hint from the question text.
3. **Sovella s8 and s9 repeat guided inquiry tasks** (pedagogy). Evidence: s8 a uses `fy3-10/pt-suorat` and asks the gas amount, 0,0602 mol, as `aineisto` (0,06017 mol); s9 a uses `fy3-11/pv-isobaari`, 250 kPa and 1,0→4,0 l, answer 750 J, as `tyo`. Proposed fix: other data or other first parts (s8: direction of the extrapolation; s9: ΔU from parts c and d).
4. **Rubric points for what the question does not ask** (pedagogy). Evidence: s5 b asks to name the error sources and their direction, the rubric gives `uncertainty` 2 p for "10 kPa pienempi ylipaine antaisi 27 g/mol"; s3 d asks how the line and the zero estimate change, the rubric gives 2 p for "noin 11 K". Proposed fix: ask for the magnitude in the question, or move it to "hyväksytään myös" and the points to the direction.

### fy9-ympyraliike (fi; 5 to 8 also in en unless noted)
5. **s3 d, a lower limit rounded down** (science, FAIL). Target: `tasks.json` s3 d `units_precision` and `solutions.md` s3 d. Evidence: "$T_\text{min} \approx 0{,}49\,\text{s}$"; exact 0,4937 s; at 0,49 s the thread force is 1,95/0,49² ≈ 8,1 N > 8,0 N. The house rule rounds a minimum up. Proposed fix: "≈ 0,50 s" in criterion and solution (the tolerance 0,04 already accepts it). The task data are shared with en; the en audit did not report it.
6. **`puhelin`, an upper limit rounded up** (science, FAIL). Target: `inquiry.json` `puhelin` solution. Evidence: "$v \approx 28\,\text{km/h}$"; exact 27,6 km/h; at 28 km/h the needed μ is 0,41 > 0,40, so the phone slides; the Järkevyys sentence says 20–30 km/h keeps the phone on "juuri ja juuri", but it slides at 30. Proposed fix: "≈ 27 km/h" (a maximum is rounded down) and reword the reasonableness sentence.
7. **Tutki graph too small at 390 px** (visual). Target: the `v(r)` graph of the `tutki` stage (capture `stage-tutki-390-1`; figure from the FY5 catalogue `fy5-6/vr`). Evidence: ticks and the labels "ISS", "GPS", "geostationaarinen" come out at about 6–8 px, and reading the GPS point is the task. Proposed fix: larger text and fewer ticks. The figure is shared with FY5: if the fix is in the catalogue figure it is a shared change and goes to "Opettajalle palattuaan" in PR 2.
8. **The only reasoning question of Tutki is not assessed** (pedagogy). Target: `inquiry.json` `aineisto`. Evidence: "Mieti ensin, miksi käyrä laskee: miksi kauempana kiertävä satelliitti liikkuu hitaammin, vaikka sen rata on pidempi?" but only the GPS period is asked; the solution says only "kauempana rata on pidempi ja vauhti pienempi". Proposed fix: a choice or explain item before the number whose feedback names the mechanism (weaker gravity, smaller $v^2/r$ suffices).
9. **The hook question is never worked by the student** (pedagogy). Evidence: hook "Mikä määrää, kuinka kaukana Maasta sen on kierrettävä?"; $r \approx 42\,200\,\text{km}$ stated without derivation; the graph has a geostationary point nobody asks about. Proposed fix: ask T of the geostationary point as part b of `aineisto`.
10. **The 75-minute plan does not fit** (pedagogy). Target: `teacher.md`. Evidence: "Neljä monivalintaa pareittain (noin 6 min), sitten neljä laskua yksin" in 20 minutes, about 3 min per calculation, after six predictions, aineisto, theory and the exit ticket; nine tasks (36 parts) are homework. Proposed fix: name a minimum (puhelin plus one multiple choice) and move the rest home, or drop a near-duplicate.
11. **`g` given in N/kg** (en pedagogy Major, fi science Minor; the same sentence in both). Target: `unit.md` Gravitation. Evidence: "$g$ ($\text{N/kg}$ eli $\text{m/s}^2$)"; the house rule is m/s² only. Proposed fix: "$g$ ($\text{m/s}^2$)", keep "voima massayksikköä kohti" in words.

### fy9-magnetismi-valo (fi)
12. **Tutki's reasoning is not acted on** (pedagogy). Target: `inquiry.json` `aineisto`. Evidence: "Pohdi ensin, miksi metalliputket hidastavat magneettia … ja miksi rako muuttaa tuloksen. Vastaa alla kupariputken luvulla." Only the power number is graded and the text already gives "putoaa lähes koko matkan tasaisella vauhdilla". Proposed fix: a committed choice about the slotted copper tube before the number; the constant-speed inference to the student.
13. **Notation clashes in the formula block** (pedagogy; science Minor). Target: `unit.md` `kaavat` Valo. Evidence: `n` is both the refractive index and the grating order in one `missä` paragraph ("$n = 0, 1, 2, \ldots$ kertaluku", "$2nd$"), while the inquiry and tasks use $d\sin\theta = k\lambda$; peak voltage is `u_0` (formula), `e_0` (tarkistus-1, s1), `U_0` (lue-kuvaaja). Proposed fix: say once that the order is k in exam answers or align the tasks to the formula; one symbol for the peak voltage.

### Not a finding
- **`aineisto` tolerance in en** (visual Major, `fy9-ympyraliike` en): the visual reviewer worried that tolerance 0.07 means ±0.07 h. The science reviewer checked `scripts/inquiry.py:127` and `templates/virhe.js flJudge`: the tolerance is relative (±7 %, ±0.84 h), and every plausible reading of the graph (T 11.3–12.4 h) is accepted. Not a defect. The related hint-3 versus solution mismatch (3.9 against 3.87 km/s) is Minor below.

## Minor (not de-duplicated; objective ones go to PR 2 only when cheap, the rest for the corrections batch)

### fy9-kaasut
- Visual: units without numbers plain in the Kaava prose ((Pa), (N), (m²), (m³), (mol), (kg/m³), (J)) while $Q_1$, $W$, $Q_2$ use `$\text{J}$`; the heat-engine paragraph repeats the Pysähdy box and says "selvästi alle 100 %:n" without support; stiff "kiertyvät yhden suureen ympärille", "kaasulait ovat verrannollisuuksia…"; `kartta` and `kone` figures leave an empty area beside them at 1280 px; small labels (9–11 px) in `rengas` and `kartta` at 390 px; weak orange heat labels in `kone` (about 4:1); "2,0 l" reads as "2,0 I".
- Pedagogy: the tyre example in Ydinajatus is not staged; Tutki `aineisto` is only a lookup and a calculation; workload high (teacher.md gives 14 min for four calculations); s7 depends on a live web page; s2 and tarkistus-2 close in kind.
- Science: s2 b and s6 b ask three figures from two-figure data; the `pallo` solution's two-figure argument (100 kPa, 2800 m³) contradicts the trailing-zero rule; s9 d writes ΔU = Q − W with W the gas's work (see Major 1); s4 b's "no law broken" lacks the Carnot limit (6 % below 23 K : 276 K ≈ 8 %); s2 b "kymmeniä omakotitaloja" understates (about a hundred); s9 heating a gas slowly to about 900 °C is unrealistic and the reasonableness check does not say so.

### fy9-ympyraliike (fi and en)
- Visual: teacher plan "Palaa Pohdintaan kuvan geo avulla." shows a figure id; `geo` label "6 h myöhemmin" sits on the dashed orbit and "r ≈ 6,6 R" runs over it, and the figure is taller than its paragraph at 1280 px; "missä" stands alone above the γ display and "on gravitaatiovakio" follows below; units in radicals and fractions tiny, newtonmetre written `Nm` and `N·m`; `tilanteet` blocks hover above their arcs, `\overline{G}` sits on the panel divider, the fraction touches the `m`; en: "normal acceleration" and "centripetal acceleration" for one quantity, en `teacher.md` stage names differ from the page's, plain "0–5 min", `fy5-4/kuvaaja` feedback quotes 2.0 and 8.0 m/s² that the ticks (every 3) do not mark.
- Pedagogy: duplicates across layers (puhelin, s8 c and the unit derivation; tiedesatelliitti and s2 a; weightlessness five times; moment equilibrium in five tasks); s8 hint 3 gives the whole method; s7 d, e off theme and dependent on a NASA page (print the excerpts); s2 d prompt gives away both reasons; carry-forward parts have no fallback value; ISS period 92 min in s7, 93 min in two solutions; "kierrosaika / kiertoaika / jaksonaika"; "Etenemisen suhteen" odd; `lue-kuvaaja` answerable from the formula; s9 a uses the `graph_read` key for a length and an angle; s3 a model answer uses a period of 1,20 s not in the data table; s1 and s6 have no figure.
- Science: "ylimmässä ja alimmassa kohdassa tangentin suuntaista voimaa ei ole" reads as if $a_\text{n} = v^2/r$ held only there (fix: "joka hetki", vertical circle, no friction or drive); s3 "Hyväksytään myös" 0,197–0,198 kg excludes a fit through the origin (0,1995 kg); `aineisto` hint 3 (3,9 km/s, 11,90 h) against the solution (3,87 km/s, 11,98 h): read r ≈ 26,5 and v ≈ 3,9 km/s in both; s4 a rubric needs M, γ, R that the task does not give (accept $g(R/(R+h))^2$); teacher.md says question 5's 1/r² error returns in *Tiedesatelliitin kiertoaika* but it returns in s2 b.

### fy9-magnetismi-valo
- Visual: `rajakulma` figure label "α₁ > α_r" far from its angle, the second ray's arc unlabelled, an unexplained pink stub; `kartta` leaves an empty strip at 1280 px; the airplane-wing solution uses a plain *l* where the unit uses *ℓ* and mixes "m/s" with a stacked fraction; the heavy stacked "Vs/Am" for μ₀ in running text.
- Pedagogy: `missä` paragraphs of 110–190 words; lt-5 gives the critical angle; in `virhe-siirto` the correct option is the longest; nine long tasks (137 p) for a 75-minute lesson (the teacher plan handles it); s1 and s2 are directed chains with formulas in the hints; s7 depends on a live English CERN page; the `aineisto` solution's aluminium-versus-copper remark can confuse; the s1 criterion says 565 V then 570 V; polarisation and the force on a conductor are only in inquiry checks, not in the Sovella set.
- Science: s3 source note "noin 11 µT:n vakiokenttä" gives away part d's answer, and the return leads also give a constant background (add to "Hyväksytään myös"); thin-film rule omits the no-inversion case; s2 b's 0,7 µs delay is for a step-index multimode fibre, `answers.py` calls the values single-mode; the wing task's wrong value 0,1095 V uses 14 µT rounded (exact 0,112 V); s8 c "taittokulma" against "taitekulma"; `e_0`/`u_0` and `l`/`ℓ` as in Major 13.

## What held (no finding)
All three units: every answer, tolerance, mistake value, rubric sum and point total recomputed by the science reviewers equals the text (ympyraliike 142 p, magnetismi-valo 137 p); every choice item has exactly one correct option with right feedback; no centrifugal force and no velocity drawn as a force in `kaarre`, `tilanteet`, `geo` (to scale within 3 %); the NASA data of s7 was checked live and are in the source; the s3 fits reproduce (kaasut −264,5 °C and −294,4 °C; ympyraliike k = 1,950, b = 0,034; magnetismi-valo b = 10,5 µT explained in the task). Force red, velocity blue and acceleration orange hold throughout; KaTeX renders without red source and without horizontal overflow in the captures opened.

## The three most valuable corrections
1. **The two unsafe roundings of fy9-ympyraliike** (Major 5, 6): a limit value that violates its own limit in a physics task is the only Major the science reviewers classed as blocking; both fixes are one number each.
2. **Uncommitted openings and unassessed reasoning questions** (Major 2, 8, 9, 12): kaasut hook, ympyraliike and magnetismi-valo `aineisto`; one committed choice each before the number.
3. **fy9-kaasut `W` and the s8/s9 repeats** (Major 1, 3, 4): one symbol convention, own data for s8 and s9, rubric and question in step.

## Method note (for the coordinator)
Cost: 12 reviewer agents; subagent tokens reported about 80–125 k per visual and pedagogy agent and 180–210 k per science agent, about 1,7 M in all. The Sovella solution graphs have no captures in any audit so far (recurring limit); `reviews.py hash units/<id>-sovella` fails with "no lesson folder", so reviewers quote the packet's hash, and `review_packet.py` returns mode none for a unit whose reviews are current (the packet was forced through a scratch script).
