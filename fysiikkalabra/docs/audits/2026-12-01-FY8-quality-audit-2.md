# FY8 quality audit, second sample (report only) — 2026-12-01

`/quality-audit FY8 --audit-only`, second sample (teacher 2026-11-30 "Audit + fix all courses", 2026-12-01 "lisää työntekijöitä"). Only this report and the reviewers' raw reports (`2026-12-01-FY8-quality-audit-2/`) are added; no content, `lang/`, script or template file is changed. Critical and Major findings of class **C** are corrected in a second pull request; class **T** and every Minor wait for the teacher.

## Scope (a sampling)
The first sample (`2026-11-30-FY8-quality-audit.md`, PR #958) covered fy8-3, fy8-9, fy8-14 (fi; fy8-9 also en and fi-easy), the Sovella set and the exam. This sample covers three other chapters, one from each third, lesson and exercise set, all three reviewers as full audits (visual & editorial first; current PASS reports not relied on; packets forced to mode full with a scratch script, not committed):

| item | what | hash (lesson / exercises) |
|---|---|---|
| `fy8-6` fi | LEDin valo ja Planckin vakion mittaaminen | `a3dea478ae5c304c` / `7a46917d3f0bf707` |
| `fy8-12` fi | Ionisoiva säteily ja elimistö | `bf9d8cb844f7a5a2` / `fb46aec0512cf1e0` |
| `fy8-16` fi | Maailmankaikkeuden kehitys | `654af870bbc83a6b` / `e67d3a96cd21c869` |
| `fy8-12` en | English version | `09416bd473bec29b` / `4334b85dabe8a52a` |
| `fy8-12` fi-easy | Easy-Finnish version | `cf7b1ed5b2d296a8` / `6559f6723de456c3` |

Not sampled by either audit: fy8-1, 2, 4, 5, 7, 8, 10, 11, 13, 15; also en and fi-easy of fy8-6 and fy8-16. Limits the reviewers stated: every visual reviewer opened a sample of the captures, not all (none opened every exercise capture; fy8-12 fi-easy's `Ennusta`, exit-ticket and most exercise states were seen only on contact sheets); the fy8-12 fi pedagogy and en pedagogy packets had no captures, so they did not judge figure legibility or the phone layout; the fy8-6 and fy8-16 pedagogy reviewers opened two or three captures and did not run the simulations; the fy8-12 fi-easy pedagogy reviewer opened two captures.

## Preconditions
- **`main` CI**: the latest `fysiikkalabra-ci` run on `main` (2026-12-01 07:30) was still running when the audit started; no red `main` was reported. Not a gate here.
- **Open pull requests**: #971 (FY8 Major fixes of the first sample: fy8-3, fy8-9, fy8-14, Sovella, exam) does not touch fy8-6, fy8-12 or fy8-16; it adds `docs/fy8/kaavanimet.tsv` rows. #938 (FY8 simulation interface) is closed and its work is on `main`; this audit judges `main` (`5b00a218`) with it.
- **Deterministic checks**: `round.py` for fy8-6, fy8-12, fy8-16 and fy8-12 en and fi-easy: checks ok, "no review needed: every PASS holds for the current content". Captures made.

## Result

| item | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy8-6 | PASS (4 + 2 Minor) | PASS (3 Major) | PASS (4 Minor) |
| fy8-12 | PASS (4 + 2 Minor) | PASS (3 Major) | PASS (5 Minor) |
| fy8-16 | PASS (5 + 3 Minor) | PASS (4 Major) | PASS (1 Major, 3 Minor) |
| fy8-12 en | PASS (4 + 3 Minor) | PASS (3 Major) | **FAIL** (1 Blocking of Minor severity, 3 Minor) |
| fy8-12 fi-easy | PASS (6 + 4 Minor) | PASS (3 Major) | PASS (6 Minor) |

An audit FAIL does not unpublish content and is not a gate report. The en science FAIL rests on one missing condition (`B`, Minor severity) that the Finnish text shares.

Findings: **Critical 0 · Major 14 as listed below (counted per reviewer; several are the same finding in two reviewers or two languages) · Minor about 85**. Every numeric answer of every exercise set, the worked examples, the transfer tasks and the simulations' model values were recomputed by the science reviewers (and the pedagogy reviewers where they say so) and agree with the keys, except the items below. The raw reports hold the quotes and recomputations.

### Scores (1–5; blank where a reviewer gave none)
| item | pedagogy 2 / 3 / 4 / 5 / 6 | science 1 / 6 | visual 7 / 8 / 9 / 10 (lesson; exercises) |
|---|---|---|---|
| fy8-6 | 4 / 3 / 4 / 4 / 4 | 5 / 4 | 4 5 5 4; 4 4 5 4 |
| fy8-12 | 4 / 3 / 3 / 4 / 4 | 5 / 5 | 4 5 4 4; 4 5 5 4 |
| fy8-16 | 3 / 4 / 4 / 4 / 4 | 4 / 4 | 4 5 4 4; 4 5 4 4 |
| fy8-12 en | 4 / 4 / 3 / 4 / 5 | 4 / 4 | 4 4 4 4; 4 4 4 4 |
| fy8-12 fi-easy | 4 / 4 / 3 / 3 / 4 (see the raw report for the dimension names) | 5 / 5 | 4 5 4 4; 4 5 4 4 |

## Critical
None.

## Major
Fix class: **C** = content fix in FY8's own files (to PR 2); **T** = needs the teacher, a new figure or a shared/simulation change (only recorded).

### fy8-6 (fi)
1. **The slot goal "spektrejä vertaileva mittaus laserdiodilla" has no student activity** (pedagogy). Target: `lesson.md`, `inquiry.json`. Evidence: the comparison is a schematic figure and a paragraph; only the optional exercise L2-07 has spectrum data. Fix proposed: add data to the existing activity, or recognise the goal in the slot. Adding an activity is a restructuring. **T**
2. **`koe-1` reveals the prediction after three rows** (pedagogy). Target: `inquiry.json` `koe-1` (`min` 3). Evidence: red, orange and yellow already light up, so a student can open the reveal without testing the blue and violet options the prediction is about. Fix: raise the minimum so a blue/violet row is required, or state which rows are needed. **C** (the `min` value; if it needs sim code, **T**)
3. **L2-06: the "wrong" reading is closer to the accepted h than the "right" one** (pedagogy). Target: `exercises.json` L2-06, `solutions.md`. Evidence: Salla's reading gives +3,65 %, Eero's −4,5 %; the solution explains this only after the answer. Fix: make the task's question say what "deviation" is judged against, or choose readings whose order is unambiguous. **C**

### fy8-12 (fi; en and fi-easy share them unless noted)
4. **The investigation does not act on the hook's first half** (pedagogy, fi). Target: `inquiry.json`, sim `koe-1..3`. Evidence: the sim and `koe-1..3` test only stopping and attenuation; why alpha is harmful inside the body and the ionisation-density goal appear only in the theory text, `tarkistus-1` and the optional `pohdi`. Fix: a restructuring of the investigation. **T**
5. **Exit ticket q2 adds new content and nothing tests penetration or attenuation** (pedagogy, fi). Target: `exit-ticket.json`. Evidence: q2 asks whether sterilised supplies become radioactive and its answer introduces new matter. Fix: replace q2 with a question on penetration or attenuation that uses the lesson's existing material. **C**
6. **Exercise levels are miscalibrated** (pedagogy, fi, en, fi-easy). Target: `exercises.json` L3-03, L1-05, L1-07, L1-09, L2-08, L3-07. Evidence: L3-03 is one E = hf ratio, the calculation of L2-08 b; L1-05, L1-07, L1-09 carry level-2 work; L2-08 has four parts with one checked, part d is level-3 reasoning; L3-07 is L2-09 with another ratio. Fix: re-level (`level` field) or replace the weakest by a task of its level; ids are kept. **C** (re-levelling; a replacement task is new content and follows the exercise rules)
7. **The English solutions use the Finnish decimal comma** (pedagogy, en). Target: `content/en/.../exercises/solutions.md` L2-09, L3-07 (`2{,}5`, `141{,}42`, `0{,}17678`, `67{,}73`). Fix: decimal point, same numbers. **C**
8. **fi-easy: too much for the slot, and an unexplained term** (pedagogy, fi-easy). Target: `lesson.md` "Fotonin kolme vuorovaikutusta". Evidence: the section goes beyond the slot's goals for one hour and says pair production is why lead stops X-rays, but the reason is the photoelectric effect. Fix: correct the wrong reason (**C**); cutting the section is a restructuring (**T**).
9. **fi-easy: difficult words not explained at first use** (pedagogy, fi-easy; NOTES.md §12 rule 3). Target: `lesson.md`, `inquiry.json`. Evidence: "vaimentaa", "kantama" (before its definition), "pienempienergisenä", "ohutikkunaista", "tuikeilmaisimet", "radionuklidin", "aktiivisuudesta", and in the sim's boxes "jarrutussäteily", "kuollut aika". Fix: a short explanation at the first use. **C**
10. **en science FAIL: misconception box limited to what is true** (science, en; same text in fi `lesson.md:299`). Target: `lesson.md` Common misconception. Evidence: "the radiation used in conventional sterilisation … and in medicine … its energy is not enough to change nuclei" holds for diagnostic X-rays and Co-60 (1,17 and 1,33 MeV) but not for radiotherapy linacs at 15–18 MV, above the lead (γ,n) threshold of about 7,4 MeV; the chapter's own L3-06 uses a 20 MeV photon. The fi science reviewer did not flag it; the en reviewer rated it Blocking with Minor severity. Fix: limit the sentence to sterilisation and X-ray imaging (or "below about 10 MeV"), in all three languages. **C**

### fy8-16 (fi)
11. **Two different "typical" photons of the cosmic microwave background** (pedagogy and science). Target: `lesson.md` first `pysahdy` of "Kosminen taustasäteily"; exercises L1-05, L2-03. Evidence: the pause question gives 0,7 eV at release (which becomes 6·10⁻⁴ eV now); the lesson text and the exercises call the 1,06 mm photon typical and get 1,17·10⁻³ eV now and 1,29 eV at release. Recomputed: 0,7 eV is the mean photon energy at 3000 K (2,70 kT = 0,698 eV); the 1,06 mm photon is the Wien-peak photon (966 nm, 1,28 eV at release); the two differ by a factor 1,84. Fix: use the peak-wavelength photon in the pause question (about 970 nm, about 1,3 eV, about 1,2·10⁻³ eV now), or call 0,7 eV the mean and say why it differs. **C**
12. **Doppler reading told wrong** (pedagogy). Target: `lesson.md` ("kuten ääntä") against L1-06. Evidence: the lesson says redshift can be read like sound (Doppler); L1-06 marks the Doppler option wrong. Fix: word the lesson so the Doppler picture is named as a picture of the effect, not of its cause (the stretching of space), or accept it in L1-06 with the reason. **C**
13. **The third `learn` goal has only an optional check and the exit ticket** (pedagogy). Target: `inquiry.json`, `exit-ticket.json`. Evidence: the early-universe goals (where H, He and heavier elements formed, dark matter and energy) are theory text only; the only check is the optional `tarkistus-3`. Fix: make a `tarkistus` item test the goal, using existing material; a new activity is **T**. **C/T**
14. **`pysahdy` in Ydinajatus uses H₀, Mpc and v = H₀d before "Kaava" defines them** (pedagogy). Target: `lesson.md`. Fix: move the pause question after the Kaava section, or name the quantities where it uses them. **C**

### Class T items for the teacher
Major 1, 4, 8 (cutting), 13 (a new activity) and, if the sim must change, 2.

## Minor (not fixed in PR 2; the teacher decides)
The full lists with evidence and fixes are in the raw reports. One line per group.

### fy8-6
- Pedagogy: the sim builds thresholds from hc/(eλ) minus about 0,1 V, so the experiments confirm the model; ennuste 2 nearly answered by the hook and ennuste 1; tarkistus-2 tolerance 3 % against a reading error of about 5 %, L2-10 differences of near-equal numbers; blue is 450 nm in the first pause box, 470 nm in the sim; L3-02 is level 3 but only arithmetic; the cause list of the lower measured threshold has no direction; exit-ticket q1 repeats L2-01; one Finnish slip (corrected sentence in the report); L1-03's answer is stored as 461000000000000.0; core path tight for one hour.
- Science: L2-09 solution claims three significant figures from a reading with two (`solutions.md:470`); "mitattu kynnysjännite on yleensä hieman pienempi" stated for violet and blue devices more generally than the data (`exit-ticket.json:4`, `solutions.md:119`); the opening scene says parallel LEDs have the same voltage at every moment, with no resistors (`inquiry.json:19`); L1-04 red at 1,8 eV against 2,0 eV elsewhere (`solutions.md:72`).
- Visual: "Jännite U = 2,00 V" shown twice in the sim; spectrum figure overlap at 390 px; "U_k" label without a leader; blue LED without glow in the opening picture; L3-04 aligned block crowded; `ryhma` grid labels small.

### fy8-12
- Pedagogy: 4762 "rounded down" where 4761,9 gives 4761, and a bound that the W ≈ 34 eV paragraph contradicts; `tuntematon` reused three times with d½ = 12 mm; near-duplicate task types (L2-06/L3-04, L2-03/L3-02); dense photon-interaction paragraph, pair production belongs to the standard-model chapter; "Läpäisykyky" treats gamma as losing energy gradually; L3-06 table with decimal points; ennuste-2 close to retrieval, weak distractor; blank lines inside `$$` in L1-05 and L3-01 solutions; the μ paragraph is practised by no task.
- Science: "hieman enemmän" for broad-beam build-up (`lesson.md:238`); W > ionisation energy explained by "irronneiden elektronien liike-energia" (`lesson.md:61`); the GM meter "muuntaa … annosnopeudeksi" needs a calibration (`lesson.md:130`); 9 alpha counts "taustan tasoa" at mean 4 (`inquiry.json:64`, P(N ≥ 9) = 2,1 %); stored answers 5.34, 141.4, 3.978 against 5,3, 140, 4,0 in the solutions (tolerances accept both); lead-apron transfer task uses a maximum energy as one energy (en reviewer).
- Visual: `jaljet` labels cramped; sim controls uneven at 390 px; grey "1,7–3,3 eV" label low contrast; the dashed 0,125 guide without a y label; `tuntematon` axis steps of 200 against a finer grid; 12-16 selected-wrong colour to check.

### fy8-16
- Pedagogy: ennuste 2 cannot be refuted by the experiment and its distractors are weak; `siirto` mistake value 84,3 lies inside the 2 % tolerance of 86,0 (lower bound 84,28) so its feedback is unreachable; L3-02, L3-03 are level 2; the z → v → d chain repeats in six places and the 250 Mpc, 18 000 km/s reading in three; `pending` says "Teoriatiivistelmän"; exit ticket "minuuteista $3$ minuuttiin $20$", "varatut ytimet", does not test Hubble's law.
- Science: the binding-energy figure's aria-label puts the peak at iron-56 where the text says nickel-62; the transfer task names "about 100 Mpc" for the nearest large clusters (Virgo 17 Mpc, Coma 100 Mpc); L2-05 solution says 65–72 against the 5 % window 65,0–71,9; L2-05 and L3-04 call invented data "mitattu" without "Esimerkkiaineisto:".
- Visual: heading "Ensimmäiset ytimet" 100 px above its text beside the floated figure; the dashed guides of `hubble` mark the answer of the b) check beside it; "kosminen mikroaaltotausta" next to the glossary's "kosminen taustasäteily"; `alkuaineet` label crowding; sim "1" label touches the ring; L2-06 quote's closing `.”` alone on a line; plain Unicode in the `unit` fields "10⁻³ eV" and "10⁹ a".

### fy8-12 en and fi-easy
- en: colon as division in English; "None" distractor weak; μ and the interactions table go beyond the slot; exit ticket skips the opening question; L2 solution label "c)" stranded; unit 1/s as a stacked fraction in 12-23; the "pulses / min" axis label of figure 9 in plain text; the packet's copy of `sim.js` is older than the live file (see the method note).
- fi-easy: the GM-tube paragraph holds six ideas; "Heikennyslaki", "järjestysluku", "geometrinen hyötysuhde" unexplained; 12-22 uses T for the transmitted fraction; 12-25 graph data not labelled illustrative; mixed quotation marks in 12-17; a 120 px gap beside the Geiger–Müller figure; "Siksi lyijy vaimentaa röntgensäteilyä…" follows the pair-production sentence (the splitting made the Finnish source's wording worse); L1-07 justifies three significant figures "kuten taustassa 90"; the hero's shaded 3D look; the Este menu says "lyijy" while the readout says "ei estettä".

## What held (no finding)
All exercise answers, mistake values and tolerances not named above recompute: fy8-6 20 answers, fy8-12 21 answers, fy8-16 19 answers; the fy8-12 half-value table (5,50 / 11,99 / 34,4 / 39,1 / 80,9 mm, NIST XCOM) and the three simulations (the fy8-12 and fy8-6 model values come out of the sim's own generator in Node; fy8-16's fit gives 69,8). English and fi-easy of fy8-12 carry exactly the Finnish numbers.

## The three most valuable corrections
1. fy8-16: one photon for the cosmic microwave background everywhere (Major 11) and the Doppler contradiction (Major 12).
2. fy8-12: the exercise levels (Major 6), the exit ticket (Major 5) and the misconception box's condition in all three languages (Major 10).
3. fy8-6: the `koe-1` reveal and the L2-06 wording (Major 2, 3).

## Method note (for the coordinator)
`round.py` first failed for lack of `markdown` and `playwright` (`pip install -r requirements-ci.txt`). Because every PASS is current, the packets came from a scratch script that forces `scope` to full (science and pedagogy: `review_packet.packet(..., audit=True)`, which includes the exercise files; visual: `visual_packet` for the lesson and the exercise set); it is not committed. The agents wrote raw reports here, never to `review/`. Observed problems: `screenshot.py --if-stale` failed in the build step (`FileExistsError` copying `preview/tyokalut`) for one agent, who ran it with `--no-build`; the fi-easy visual packet had no captures, an agent had to run `screenshot.py fy8-12 --lang fi-easy`; the en science reviewer found the packet's copy of `sim.js` out of date (hard-coded Finnish interface text where the live file reads `lang`), which `review_packet.py` may pick up from an older copy. The pedagogy packets of fy8-12 fi and en carried no screenshots. Cost (subagent tokens): visual 56 k + 65 k + 90 k + 61 k + 100 k, pedagogy 121 k + 109 k + 119 k + 105 k + 132 k, science 161 k + 177 k + 164 k + 152 k + 161 k, about 1,9 M in all.
