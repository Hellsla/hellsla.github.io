# FY9 quality audit, third sample (fi, one chapter also en and fi-easy) — 2026-12-02

`/quality-audit` without `--fix`, PR 1 (report only). Only this report and the reviewers' raw reports (`2026-12-02-fy9-quality-audit-3/raw/`) are added; no content, `lang/`, script or template file is changed. Earlier samples: `2026-11-30-fy9-quality-audit.md` (fi aallot, koe), `2026-12-01-fy9-quality-audit-2.md` (fi kaasut, ympyraliike, magnetismi-valo; en ympyraliike), `2026-12-01-fy9-fieasy-quality-audit-2.md` (fi-easy voimat, energia, tasavirta, moderni) and the en/fi-easy audit of 2026-11-30 (aallot, koe, liike, sahkokentta).

## Scope
One unit from each third of the course, units that no earlier sample covered in fi; all three reviewers, visual & editorial first, each run as a full audit (current PASS reports were not relied on):

| unit | third | version | hash (`units.py hash`) |
|---|---|---|---|
| `fy9-lampo` (ch. 2, heat and changes of state) | early | fi | `72129cac0a084efb` |
| `fy9-sailymislait` (ch. 3, mechanical energy and momentum) | middle | fi | `a309dc117dbd635f` |
| `fy9-sailymislait` | middle | en | `d26a4f3bcc899fbb` |
| `fy9-sailymislait` | middle | fi-easy | `d15ab4b683dca6af` |
| `fy9-moderni` (ch. 6, quantum phenomena, nucleus, radiation) | late | fi | `2e764754c22f5030` |

Five unit versions × three reviewers = 15 agents (visual & editorial and pedagogy Sonnet medium, science Opus medium); each unit includes its Sovella task set (8 or 9 tasks). Not audited: the other eleven units in fi, en and fi-easy of lampo and moderni, the minikoe pages.

**Method.** Packets by a scratch script (not committed): the visual packet through `review_packet.item_packet("units/<u>-sovella", lang)` with the visual status forced to non-PASS, science and pedagogy through `practice.packet("units/<u>", role, lang)`; every report was redirected to `raw/audit-<role>-<lang>-<unit>.md`, so no gate report (`review/*.md`) was touched. `practice.py hash <u>` prints the hash of empty input (`e3b0c442…`) for a bare unit id; the reviewers used `units.py hash`, and `raw/audit-pedagogy-fi-fy9-moderni.md` carries `e3b0c44298fc1c14` on its CONTENT-HASH line (the unit hash above is the right one; the raw report is left as written).

**Limits stated by the reviewers.** The pedagogy reviewers judged from packet text (no captures; the s7 and s8 figures of sailymislait were not in the packet). The visual reviewers opened contact sheets and a part of the full-size captures; the Sovella solution graphs (`fy9-lampo` s3, `fy9-moderni-s3-p` and `-s3-fit`, sailymislait `s3-sp`, `s3-lin`) have no captures and were judged from SVG source at best: the recurring gap of the earlier audits. `docs/coverage/FY9.md` does not exist, so coverage was not judged by it.
**Decimal points.** The visual reviewers read decimal commas on the built pages; no decimal-point finding is recorded (the false positives of earlier samples were avoided).

## Preconditions
- **Open pull requests** (2026-12-02): content PRs for FY9 are #1002 (kaasut, ympyraliike, magnetismi-valo: other units) and #1016 (itsearvion väittämät, several courses); neither touches the files of lampo, sailymislait or moderni that this audit's fixes would change by its file list, but check again before PR 2.
- **`main` CI**: the latest completed `fysiikkalabra-ci` run on `main` (`a72a4fce`) succeeded; runs for the two newest merges were still pending. Not a red `main`.
- **Deterministic checks**: `round.py fy9-lampo,fy9-sailymislait,fy9-moderni --lang fi,en,fi-easy`: unit checks ok for all three, "nothing to review" in all nine unit versions (every gate review is a current PASS).

## Result

| unit, version | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy9-lampo fi | PASS (0 / 5 Minor) | PASS (2 Major) | **FAIL** (1 Major) |
| fy9-sailymislait fi | PASS (0 / 5 Minor) | PASS (1 Major) | PASS (0 / 4 Minor) |
| fy9-sailymislait en | PASS (0 / 5 Minor) | PASS (2 Major) | **FAIL** (1 Major) |
| fy9-sailymislait fi-easy | PASS (0 / 5 Minor) | PASS (0 / 11 Minor) | PASS (0 / 8 Minor) |
| fy9-moderni fi | PASS (0 / 5 Minor) | PASS (1 Major) | **FAIL** (1 Major) |

An audit FAIL does not unpublish content and is not a gate report. Findings: **Critical 0 · Major 8 (7 distinct) · Minor about 65** (counted per reviewer, not de-duplicated; several repeat across the languages of sailymislait because the task data are shared).

### Scores (1–5, only where a reviewer gave one)
| unit, version | visual (illustr. / typogr. / language / access.) | pedagogy (dim 2 / 3 / 4 / 5 / 6) | science (dim 1 / dim 6) |
|---|---|---|---|
| lampo fi | 4 / 4 / 4 / 4 | 4 / 4 / **3** / 4 / 4 | **3** / 4 |
| sailymislait fi | 4 / 4 / 4 / 4 | 4 / 4 / 4 / 4 / 5 | 4 / 5 |
| sailymislait en | 4 / 4 / 4 / 4 | 4 / 4 / 4 / 4 / 5 | 4 / 4 |
| sailymislait fi-easy | 4 / 4 / 4 / 4 | 4 / 4 / 5 / 5 / 5 | 4 / 4 |
| moderni fi | 4 / 4 / 4 / 4 | 4 / 4 / 4 / 4 / 4 | **3** / 4 |

Dimensions 7–10 were not scored (dim. 10 not assessable from packets).

## Critical
None.

## Major
Numbering continues in PR 2's fix list (A = correct in the content, B = correct in the content and its translations).

1. **fy9-lampo, s5 b: the mug argument in the model solution is physically wrong** (science, Opus; A). Target: `sovella/solutions.md` s5 b "Vastaus" (line 298 of the fi file), the rubric's b conclusion detail and the "Yleisiä virheitä" row. Evidence: "Jos muki ottaisi lämpöä, … erotus 1890 J vaatisi mukilta noin 1890 J : 25,7 K ≈ 73,5 J/K lämpökapasiteetin"; 25,7 K is how far the water and the mug cool (40,0 → 14,3 °C), so the mug gives energy to the ice and leaving it out makes the group's s too small, not too large. The conclusion "muki ei selitä eroa" is right, the reasoning is not. Proposed fix: say the mug cools with the water and gives energy to the ice, so omitting it lowers the result; its small heat capacity is a second reason; align rubric and common-mistake row. Also in en and fi-easy of lampo if they carry the same sentence.
2. **fy9-lampo, s8 "Jääpalan lämmitys" repeats the Tutki task** (pedagogy; B). Target: `sovella/tasks.json` s8 and `inquiry.json` `aineisto`. Evidence: same figure `fy3-7/melting-curve`, same 0,60 kg, −16 °C, 20 kJ and c = 2083 calculation; the inquiry's model answer already gives s ≈ 333 kJ/kg. Proposed fix: replace s8 with a new situation (see 3); the inquiry text that invites looking at the model answer is Minor.
3. **fy9-lampo, coverage gaps** (pedagogy; B). Evidence: no independent task on ΔU = Q + W, on thermal expansion with α, or on deciding whether all the ice melts (unit.md and teacher.md call that "ylioppilaskokeen yleisin kompastus"; in the only calorimeter task, s5, the ice melts fully). Proposed fix: let the replacement for s8 (2) be an ice and water mixture whose end state is not known in advance (0 °C or not, all melted or not); no further extra tasks.
4. **fy9-sailymislait, s7 c: the rubric asks for what the task does not** (science en Major; the same text in fi and fi-easy; B). Target: `sovella/tasks.json` s7 c criterion 3 (1 p) and `solutions.md` s7 c. Evidence: the task asks "Laske kelkan nopeus rinteen alapäässä. Kuinka suuri nopeus olisi ilman kitkaa?"; the rubric criterion requires "Kitka pienentää nopeutta noin 21 %" and why, so a student who answers exactly the question loses a third of the points. Proposed fix: add the comparison to the task text, or make the criterion `units_precision`.
5. **fy9-sailymislait, s7 and s8 are guided calculations** (pedagogy fi Major, en Major; not reported for fi-easy; B). Evidence: s7 mostly reads two bar values and applies standard formulas, s8 a–c names each quantity ("Määritä … impulssi") and chains impulse → momentum → speed → energy → height. Proposed fix: merge s8 a–c into one question or drop the scaffold of the parts; s7: ask part d's reasoning earlier. Teacher's judgement welcome (see "Opettajalle palattuaan").
6. **fy9-moderni, rubric rounding contradicts the solutions** (science; A). Target: `sovella/tasks.json` rubrics and `solutions.md` of s1 d, s2 b, s3 c, s6 a, s6 b, s9 b. Evidence (s2 b, verified in the file): rubric "v ≈ 7,1·10³ km/s ja d ≈ 100 Mpc, kaksi merkitsevää numeroa kuten Hubblen vakio" against the solution "v ≈ 7080 km/s, kolme merkitsevää numeroa kuten aallonpituuksien erotus 15,5 nm" (v = cz does not depend on H₀); a student following the solution loses the point. s9 b gives "kaksi kuten nopeus 8400 km/s", where the trailing zeros count by rule P7; the real limit is H₀ = 72. Proposed fix: one rounding rule per quantity, in the rubric and in the solution, naming the quantity that limits the result.
7. **fy9-moderni, s8 and s9 text names the model and the formula** (pedagogy; A). Evidence: "$\dot{H} = \dot{H}_0 e^{-\mu d}$", "Hubblen lain mukaan $v = H_0 d$" in the task text (NOTES.md §9: no prompt names the model). Proposed fix: describe the situation without the law; the law stays in the solution. The titles "…Planckin vakio" (s3) and "…maailmankaikkeuden ikä" (s9) are Minor.

## Minor
The raw reports hold quotes and fixes. Only the objective ones are chosen for PR 2 (marked †).

### fy9-lampo (fi)
- Pedagogy: s7 and s8 three routine parts each; titles and prompts name the quantity (s3, s5, s7 b, s8 b); s6 d hint 2 gives the whole answer; s8 calls 4,18 kJ/(kg·K) "MAFY-taulukon arvo" while the unit uses 4190 J/(kg·K) (P9); the 75-minute plan is tight; †"lukematarkkuus" → "lukutarkkuus" and "kahden numeron tarkkuinen"; †s3 b accepted range 2,2–2,3 against tolerance 0,04 (about 2,17–2,35).
- Science: †unit.md Lämpötasapaino: says the temperature is exactly 0 °C when the heat is not enough, but not the result when all the water freezes (final temperature below 0 °C); †s6 c asks the share "joka meni ilmaan" while the 40 % is all energy that left the discs; s6 d engine braking explained by friction and cooling only (pumping losses).
- Visual: stray colon in "= 150 J:" of exit-ticket Pohdintatehtävä 1; †"Jäätä juomiin" Sijoitus stacks `\frac{J}{kg·K}` and the summands 37 800 + 334 000 + 25 140 lack units; Pohdintatehtävä 2 chain opens with a bare numeric expression; length expansion uses `l, l_0, Δl` in unit.md but `L, L_0, ΔL` in lt-6 and the Radiomasto solution (check against MAFY symbols); small serif sub-labels of `kartta` at 390 px.

### fy9-sailymislait (fi, en, fi-easy; the task data are shared)
- Science (all languages): tasks.json s7 and s8 `tolerance` values (0,5, 1,0, 0,4 …) look absolute but `practice.py` reads them as relative, so s8 c accepts any Ek from 0 to 68 J; students see no change, the deterministic check is empty. † Fix: relative 0,02–0,06. s6 "Hyväksytään myös" accepts omitting the weight term that the rubric awards a point for; teacher.md says energy "katoaa" (also fi-easy: "katosi" in s5 b); the teacher's icy-road extra question gives a reaction distance of about 19 m without the 0,86 s reaction time; the air-track inquiry answer justifies two figures by "nearly equal energies" (0,0346 J and 0,0202 J are not); unit.md "Yleisiä virheitä" lacks "samalla hidastuvuudella"/"alle nimellistehon"; en: "work–energy principle" vs "energy principle" in the chapter name of s7 and s8, "impulse-momentum theorem" vs "principle"; s5 c criterion 4 asks for a kinetic-energy comparison the task does not; fi-easy: μ in a = μg is the static coefficient at the edge of locking, s8 d average is over the distance, s2 b rubric should also accept "ei kimmoisa, 15 %", "770 N with two significant figures" is ambiguous.
- Pedagogy: s3a prompt discloses that no straight line fits; s4 text gives away the nominal-power assumption the rubric awards a point for; s5b `uncertainty` criterion describes a trend; the aineisto task never tests the spring bumper; no committed prediction before the Tutki table; workload 124 points in 8 tasks without core tasks; four of eight tasks are energy balances with a resistive force; en: untranslated `### Yleisiä virheitä` and `### Hyväksytään myös` headings in the English solutions (parser keys), "In part b," vs "In part a)"; fi-easy: the law-choice list sends "force, time known" to impulse while s6 c and s8 d need the energy principle, `P_\text{a}` never named, plain `p = mv` in a key concept, the s5 title "Katoaako liikemäärä?" names the model, s4 c "word" part needs a calculation, s6 d omits the ground's work, a few S2 words (valoportit, ilmatyynirata, vierimisvastus, ominaislämpökapasiteetti, ekstrapoloida).
- Visual: figure alignment and width at 1280 px inconsistent (`kartta` 380 px left-aligned with an empty right column, `tormays` centred); the F–t graph of "Lue kuvaaja" is not labelled schematic; mixed `\frac{m}{s}` and `m/s` in chains (fi, en, fi-easy); fi: "41 kJ:sta 20 kJ:iin" and "kaksinkertaiselle massalle" read mechanically; en: the soft-buffer curve is dashed though measured, "A body check from opposite directions" is an odd translation, faint grey labels in the stopping-distance diagram at 390 px; fi-easy: †solutions s2 fragment "ja lopuksi $1\,\text{N} = 0{,}001\,\text{kN}$", †unit.md "…ettei sillä ole merkitystä," ends in a comma before the display formula, force-time tick numbers 10–14 px on a phone.

### fy9-moderni (fi)
- Science: s7 a, d: the Yle article says only that the experiment "kului energiaa 2,05 MJ", laser energy delivered to the target, not "polttoaineeseen tuoma"; s4 b ignores ventilation; s4 c should add "tai sironnut"; s6 b should state that every fission is U-235; s8 μ is "vaimennuskerroin" in the task, "heikennyskerroin" in unit.md.
- Pedagogy: s8 d counts "stronger source or longer stay" as a model assumption; s1 a and s2 a disconnected from later parts; s3 has no uncertainty estimate for W; s6 only calculation parts; s7 depends on an external article (link rot); 136 points all set as homework in teacher.md; teacher.md "Kaikki aineistot ovat keksittyjä" contradicts s7 and s1; †s1 a solution "satakertaisesti pienempi" (about 50 times).
- Visual: †`fotonit` labels 9–10 px at 390 px, red-LED marker overlaps a tick; †"beeta miinus -hajoamisessa" breaks at a hyphen; the Tutki data table has no quantity or unit headings; the comma after the `E = hf` Pohjatiedot item is inside the underlined link.

### Shared component (not for this course's PR)
"Mikä vaihe oli vaikein?" chips appear under derivations ("Johda itse") where the steps do not apply (visual reviewers of moderni and sailymislait fi-easy). Belongs to `templates/valmentaja.js`; goes to the teacher through the coordinator.

## Three most valuable corrections
1. Lampo s5 b (1): the model solution teaches a wrong picture of the mug.
2. Rubric against solution in moderni (6) and sailymislait s7 c (4): a student who answers correctly loses points.
3. Lampo s8 and the unit's coverage (2, 3): replace a duplicate with the ice-water end-state task the exam asks for.

## PR 2 plan (Critical and Major, own FY9 files only)
Fix 1, 2+3 (one new task: needs a figure only if the existing catalog figures do not serve; otherwise **Opettajalle palattuaan**), 4, 6, 7 and, in the smallest form, 5 (merge s8 a–c; a decision to keep the scaffold goes to the teacher), with the objective Minor ones (†). Carry to every language and task set; no shared file, no new interface text.
