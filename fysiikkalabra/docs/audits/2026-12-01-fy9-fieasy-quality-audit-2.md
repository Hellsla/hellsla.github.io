# FY9 fi-easy quality audit 2 (report only) — 2026-12-01

`/quality-audit` without `--fix`, in selkeä suomi (fi-easy), for the FY9 units that neither `2026-11-30-fy9-quality-audit.md` (Finnish: aallot, koe) nor `2026-11-30-fy9-en-fieasy-quality-audit.md` (en and fi-easy: aallot, koe, liike, sahkokentta) covered. The coordinator's task (2026-12-01): four units, all three reviewers. Only this report and the reviewers' raw reports (`2026-12-01-fy9-fieasy-quality-audit-2/raw/`) are added; no content, `lang/`, script or template file is changed. The corrections go to the next batch.

## Scope
| unit | fi-easy hash | what |
|---|---|---|
| `fy9-voimat` | `85343cad525f8a4a` | forces and motion review unit |
| `fy9-energia` | `b58d852a2eedc3a6` | energy review unit |
| `fy9-tasavirta` | `97024b7e8bc1482a` | direct current review unit |
| `fy9-moderni` | `3636de61f06855aa` | modern physics review unit |

Four unit versions, each judged in full by all three reviewers (12 agents: visual & editorial and pedagogy Sonnet medium, science Opus medium; one agent per unit and role). Not audited: en, the other units (fy9-sailymislait, fy9-ympyraliike, fy9-lampo, fy9-kaasut, fy9-magnetismi-valo, fy9-mittaaminen, fy9-kokeellisuus, fy9-harjoituskoe), the minikoe pages.

Limits stated by the reviewers: the pedagogy reviewers judged from the packet text and did not open captures (phone layout is not judged by them); several closed Sovella solution graphs were not rendered by the visual reviewers (no browser in some agents: `fy9-voimat-s3-graph`, `fy9-moderni-s3-p`, `s3-fit`, `fy9-energia-s3-graph`); the fi-easy key-concepts block (`#kasitteet`) is in no standard capture (as already noted in the 2026-11-30 audit).

## Preconditions
- **`main`**: audited at `5b00a218`. The latest completed `ruukkilabra-deploy` run on `main` succeeded; the `fysiikkalabra-ci` run for the newest `main` commit (`ccfab0c1`) was still pending, so not a red `main`.
- **Method**: packets built by a scratch script (not committed): the visual packet through `review_packet.item_packet("units/<u>-sovella", "fi-easy")` with the unit's visual status forced to non-PASS, science and pedagogy through `practice.packet("units/<u>", role, "fi-easy")`; every report was redirected to `raw/audit-<role>-fi-easy-<unit>.md`, so no gate report (`review/*.md`) was touched. The gate state of all four units is PASS in all three roles at the hashes above; an audit FAIL does not unpublish content and is not a gate report.
- `practice.py hash` of a unit set prints the hash of empty input; every reviewer used `units.py hash <u> --lang fi-easy`.

## Result
| unit | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy9-voimat | PASS (0 / 7 Minor) | PASS (5 Major) | PASS with 1 Major |
| fy9-energia | PASS (0 / 5) | PASS (3 Major) | **FAIL** (1 Major) |
| fy9-tasavirta | PASS (0 / 5) | PASS (3 Major) | PASS (0 / 8) |
| fy9-moderni | **FAIL** (2 Major) | **FAIL** (1 Critical, 5 Major) | PASS (0 / 7) |

The verdict word is the reviewer's own; "PASS (n Major)" means the reviewer gave PASS and still listed Majors under the standard's classification. Counts are per reviewer, not de-duplicated.

### Scores (1–5, only where a reviewer gave one)
| unit | visual (illustr. / typogr. / Finnish / access.) | pedagogy | science |
|---|---|---|---|
| voimat | 4 / 4 / 4 / 4 | path 4, activities 4, form 4, exercises 4, Selkeä suomi 3,5, key concepts 3,5 | definitions 5, models 4, causality 5, quantitative 5, consistency 4, assessment 4, §12 fidelity 5 |
| energia | 4 / 4 / 4 / 4 (provisional) | path 5, activities 5, exercises 4, solutions 5, §12 terms 3, §12 length 4, examples 5, key concepts 4 | definitions 5, models 4, causality 4, quantitative 5, consistency 4, assessment 4, §12 fidelity 5 |
| tasavirta | 4 / 4 / 4 / 4 | path 4, activities 4, form 4, exercises 4, variety 4, workload 3, Selkeä suomi 3 | definitions 5, models 4, causality 5, quantitative 5, simplifications 5, consistency 3, assessment 4 |
| moderni | 4 / 4 / 3 / 4 | path 3, activities 4, form 3, exercises and workload 2, Selkeä suomi 3, key concepts 3, inquiry 4, feedback 4, phone 3 | definitions 4, models 5, causality 5, quantitative 5, simplifications 5, consistency 4, assessment 5 |

The numbers (every answer, mistake value, rubric sum and point total) were recomputed by the science reviewers with their own scripts in all four units: no mismatch with the text or with the Finnish; every choice item has one correct option; fi-easy keeps answers, tolerances, points and correct options identical to the Finnish.

## Critical
1. **fy9-moderni workload** (pedagogy): nine matriculation-style Sovella tasks worth 136 points with three to five chained parts each, for a 75-minute fi-easy lesson; `teacher.md` itself sends seven of the nine home. Tasks s1, s6, s7 are the heaviest. The same pattern, one grade milder, is Major below for voimat (8 tasks, 131 p) and tasavirta (8 tasks, 125 p), and in the earlier audit's units. Fix: mark core versus optional tasks (a shared presentation decision for the teacher) or cut the set.

## Major

### A. Selkeä suomi (NOTES.md §12) not met, fi-easy only
2. **fy9-voimat unglossed words and a circular gloss** (pedagogy, visual Minor): unit.md:123 "lähtökitka, eli täysin kehittynyt lepokitka" explains one abstract term with another and the key concept "lepokitka" does not mention lähtökitka; unit.md:106 "dynamiikan peruslaki" unexplained; vetoaisa, vierimisvastus, "vinon voiman" (unit.md:92, 110; tasks.json:437 s3 d) with no gloss at first use.
3. **fy9-voimat fragment lead-in** (pedagogy): unit.md ~128 "Joskus pintaa vastaan kohtisuorassa vaikuttavat vain paino ja tukivoima." — "Joskus" refers to nothing (visual: make it "Jos … niin").
4. **fy9-energia unglossed terms** (pedagogy): "tunnusmerkin" (unit.md:108, points to a recognition table the student text never introduces); keskiteho, hukkalämpö, yhteistuotanto, kaukolämpö used in the unit text before the tasks explain them. Task statements of s1, s2, s3, s4, s7 pack the situation and all data into one dense paragraph.
5. **fy9-tasavirta dense paragraphs and glosses** (pedagogy; visual and science Minor): unit.md:133 (Kytkennät) and :142 (Teho) are 8–11 sentence blocks, and the closing "Siksi" does not follow from what precedes; potentiaali, jännitehäviö, oikosulkuvirta (unit), pihtivirtamittari, virheraja, ominaislämpökapasiteetti, sulake, maadoitettu (tasks.json), resistiivisyys used before the task explains it; virtalaki and jännitelaki without a link to Kirchhoffin lait (visual).
6. **fy9-moderni density and fragments** (pedagogy, visual): Ydinajatus (unit.md:11) is a ~12-sentence paragraph that ends on the fragment "Ytimessä massa ja energia liittyvät toisiinsa:" followed by a block that does not complete it; the "Kaavoissa …" paragraphs (unit.md ~118–125, 148–165) are 110–130 words with 8–10 ideas and verbless sentences ("Vedyllä $E_n=\ldots$ …"); key concept "nukleoneiksi" unexplained, "sidosenergia" abstract with no example.
7. **fy9-moderni Tutki "Kolme tuntematonta lähdettä"** (visual; inquiry.json:163): the working order is one run-in paragraph "Tee näin: 1. … 4." (§12 rule 6: clear instructions, one action per sentence). Fix: a list.
8. **fy9-moderni task data and sources** (pedagogy): s5 has a 76-word group conclusion and unglossed terms (isotooppigeneraattori, GM-putki, taustasäteily); data lists over 40 words with annoskerroin, efektiivinen annos, painevesireaktori, ominaislämpökapasiteetti, Hubblen vakio, Mpc, vaimennuskerroin, syaani; s7 depends on an external Yle article (with a correction note) and gives no excerpt.

### B. Science
9. **fy9-voimat s7 d and the `aineisto` activity** (science; type B, missing condition): a heavier skydiver is said to have the same drag constant $k$ "because position and gear are the same"; $k$ also depends on body size, a rubric point rewards this reason, and it contradicts s6 c in the same unit (the father's air resistance is larger because he is bigger). Fix: "oletetaan, että $k$ on sama" in the task and the criterion. Shared with the Finnish and en versions (not fi-easy only; check `content/fi` before editing).
10. **fy9-energia s8 c rubric "reasonableness"** (science, FAIL): average friction 59 N is about 13 % of the skater's weight, and rubric and solution call that a reasonable rolling-and-bearing friction; real rolling resistance is about 1–3 %. The numbers come from the shared FY2 figure `fy2-1/kitka-pylvaat`, so fixing the data touches that figure and the Finnish task; the cheaper fix is to change the reasonableness criterion (a board with a skater braking by foot, or "friction here also includes …").

## Minor (not de-duplicated; for the corrections batch)
- **voimat**: "vuorovaikutukset eli ne kappaleet" (unit.md:14); "menee pisteitä" (:19); `kalteva` and `hihna` figures: arrowheads touch the box and labels; `teacher.md` "75 min" not in LaTeX; tarkistus-2 does not say the boxes slide; tarkistus-3 and s1 c criteria ask for assumptions the question does not ask; chart `F ≤ F_μ0` with F undefined; "rajanopeus" = "suurin nopeus" only from rest; vinoveto "noin 15 %" is 17 %; unused `T_start` in answers.py; key-concept entries voimakuvio and tukivoima start with fragments; s1 c "Luiskan kaltevuuskulma voisi olla suurempi" vague.
- **energia**: figure `ketju` labels "500 MW" and "450 MW" side by side; pale "sähkö" label low contrast in the energy-flow figure; the rounded labels of the energy-chain figure do not add stage by stage (450 − 248 ≠ 203) although the text says it is to scale; aineisto solution says every bar top is on a gridline (P₃ = 140 MW is not); lataus feedback treats charger power as battery power although efficiency < 1; the Yleisiä virheitä bullet on combined heat and power gives the wrong reason why the two efficiencies cannot be compared (also in the Finnish); s7 b "energy per kilometre is a force" gives an upper estimate only; s2 c 29 % called "noin kolmannes"; s6 c significant figures vs the rubric (290 vs 289 MWh); figurative lead-ins unit.md:98–100, "aikayksikössä", key concepts kilowattitunti (fragment) and hyötysuhde (subscripts), "Kertaa tarvittaessa" repeated, "Vastauksessa on kaksi merkitsevää numeroa" formulaic.
- **tasavirta**: $E$ for energy in inquiry.json:13, :389, :406 and tasks.json while unit.md:137 says energy is $W$ because $E$ is the source voltage; solutions.md:14 italic $l$ reads as the digit 1 (the lesson uses $\ell$); hook "vain vuorokauden" vs 22 h and the whole 100 Ah assumed; "tangentin" heavy for S2; lt-2 "ei ole jännitettä" should say "melkein"; s6-b rubric "vähän alle sata wattia" vs 2 %; s6-c rubric asks for the 7,0 h the part does not ask for; s5-c 2 V range assumes a spec the task never gives; s3-a residual "0,01 V" (largest 0,017 V); s6-b "one month of hot water" assumes a full tank reheated daily; key concept "teho" starts with a fragment; some hints pack several steps; the title "Noudattaako vastus Ohmin lakia?" names the model; lt-6 distractor feedback awkward.
- **moderni**: Hubble sentence inside the radiation paragraph; "kvantittunut energia" and "nukleonit" unglossed; stacked 1/s fractions tiny in the calculations; "ln(1 : 0,720)"; tarkista binding-energy graph has an unnamed A axis and truncated axes; small grey labels in the `fotonit` figure at 390 px; "Esimerkkiaineisto." label unclear; binding-energy Δm defined as the mass lost in a reaction and reused in $E_B = \Delta m c^2$ (unit.md:166); nuclear level energies "millions of eV" (unit.md:11) vs the figure "keV to MeV"; teacher.md:33 "all data are invented" but s7 uses real Yle/LLNL figures; μ is "vaimennuskerroin" in s8 and "heikennyskerroin" in the theory; s6 a/b significant figures (solution three, rubric two); s4 b radon steady state leaves out ventilation; "aineisto" solution says "from the table" for a value given in the text; inquiry lt-4 stray ". " after the aligned block; hook "yli 30 000-kertainen" without the division.

## What held (no finding)
All four units: every answer, tolerance, mistake value, rubric sum and point total (voimat 131, energia, tasavirta 125, moderni 136) recomputed by the science reviewers and equal to the text and the Finnish; every choice item has exactly one correct option with correct feedback; no text says energy "muuttuu lämmöksi"; the fi-easy inline mathematics of unit.md and solutions.md is identical to the Finnish; the tasks' contexts are concrete and authentic, distractor feedback names and repairs real misconceptions, the staged solutions and rubrics are specific. Figures read by the tasks (fy4-14, fy4-16, fy2-1, fy6-3, fy6-4 figures) hold the values the tasks use; `kalteva` is to scale; the tasavirta circuit and lamp-curve graphs are correct.

## The three most valuable corrections
1. **fi-easy first-use glossing and splitting pass** for fy9-moderni, fy9-tasavirta, fy9-voimat and fy9-energia (Majors 2–8): one fi-easy-only PR per unit, as for the first batch (#977); moderni first (Critical and the three Majors of the same kind).
2. **The two science Majors** (9 voimat s7 d `k`, 10 energia s8 c reasonableness): both live in the Finnish source too, so one change per unit in `fi` with the translations following; the energia fix avoids the shared FY2 figure.
3. **A decision from the teacher on the Sovella workload** (Critical 1 and the Major workload notes): 8–9 tasks and 125–136 points for a 75-minute lesson; mark core tasks or cut. A shared presentation or structure change, never per unit.

## Method note (for the coordinator)
Cost: 12 reviewer agents, subagent tokens reported about 39–106 k each for the pedagogy and visual agents and 168–187 k for science, about 1,3 M in all. The visual agents saw the closed Sovella solution graphs only when they could render with Playwright (`?ratkaisut=1`); a capture of every solution graph would remove this recurring limit (as the 2026-11-30 audit already said).
