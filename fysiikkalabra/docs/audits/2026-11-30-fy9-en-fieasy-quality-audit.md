# FY9 en and fi-easy quality audit (report only) — 2026-11-30

`/quality-audit` without `--fix`, in English and in selkeä suomi (fi-easy), the sample of `2026-11-30-fy9-quality-audit.md`. Teacher chose this in the coordinator's chat 2026-11-30 ("Audit en and fi-easy FY9"). Only this report and the reviewers' raw reports (`2026-11-30-fy9-en-fieasy-quality-audit/raw/`, captures in `minikoe-shots/` and `kasitteet-shots/`) are added; no content, `lang/`, script or template file is changed.

## Scope
| item | en hash | fi-easy hash | what |
|---|---|---|---|
| `fy9-aallot` | `8fe89f76d0aefc29` | `9c23ec6ec989bf25` | review unit (the earlier Finnish audit's sample) |
| `fy9-koe` | `55cb1064d827b4e7` | `23ca61e4623cbca8` | exam-technique unit (the earlier sample) |
| `fy9-liike` | `88d0b27454005691` | `80035050b94d69e0` | extra unit (not in the Finnish audit) |
| `fy9-sahkokentta` | `2c8e64e6c3a1c418` | `d9905d1974ec269d` | extra unit (not in the Finnish audit) |
| `fy9-minikoe-m30-aihe-4`, `-m30-osa1-1` | built pages | built pages | visual only, 390 and 1280 px before and after "Start the exam / Aloita" |

Eight unit versions, each audited in full by all three reviewers: visual & editorial first (4 agents, Sonnet medium), then pedagogy (4 agents, Sonnet medium) and science (4 agents, Opus medium); an agent covered two units of one language. Current PASS reports were not relied on (packets forced to full mode by a scratch script, not committed; the reports were redirected to `raw/`, the gate reports `review/*.md` are untouched). Not sampled: the other 12 units, the practice exam.

Limits stated by the reviewers: figure-only content of the Sovella graphs (`fy9-aallot-s3-T`, `s3-lin`, `fy9-koe-s2-graph`) was not seen at readable size by any reviewer (no capture shows them); Sovella and teacher captures were mostly judged from contact sheets; two minikoe captures per language were not opened full size. The fi-easy visual reviewer could not see the key-concepts block (`#kasitteet`) in the standard captures; I took captures of it (`kasitteet-shots/`) and the pedagogy reviewers judged it (renders cleanly at 390 and 1280 px; one note below).

## Preconditions
- **`main` and the other worker.** Audited `main` is `dd0ef725` and did not move during the audit; the content hashes above were the same at the start and end of every review. The latest completed `fysiikkalabra-ci` run on `main` before this was a success (`5bed5364`); the run for `dd0ef725` was still queued. Not a red `main`. Open #950 ("Työjono 43: FY9-auditin Major-korjaukset") fixes the Finnish Majors of the earlier audit in fy9-koe and fy9-aallot; it is **not** in `main`, so this audit judges the English and fi-easy texts as they are now: all four inherited Majors below are still present in both translations, and the translations will need the same rewrite after #950 lands (translate only the changed text).
- **Deterministic checks.** `check_i18n.py en fi-easy`: 0 errors both; `units.py check` ok (77 units); `practice.py check`: all 12 audited task sets ok (fy9-koe 4 tasks, 61 points). Gate state of all 8 versions: science, pedagogy and visual reports PASS at the current hashes (`units.py status`). `check_layout.py` was run in the session but its output was lost with the background task; layout findings below are from the captures only.

## Result

| item | lang | visual & editorial | pedagogy | science |
|---|---|---|---|---|
| fy9-aallot | en | PASS (0 / 6 Minor) | PASS (0 / 9) | PASS (0 / 2) |
| fy9-koe | en | **FAIL** (1 Major, inh.) | **FAIL** (4 Major, inh.) | **FAIL** (2 Major, inh.) |
| fy9-liike | en | PASS (0 / 5) | PASS (0 / 7) | PASS (0 / 2) |
| fy9-sahkokentta | en | **FAIL** (1 Major) | PASS (0 / 7) | PASS (0 / 4) |
| minikoe ×2 | en | PASS (0 / 4) | — | — |
| fy9-aallot | fi-easy | **FAIL** (2 Major) | **FAIL** (3 Major) | PASS (0 / 3) |
| fy9-koe | fi-easy | **FAIL** (2 Major) | **FAIL** (3 Major, inh.) | **FAIL** (3 Major) |
| fy9-liike | fi-easy | **FAIL** (2 Major) | PASS with 3 Major (§12) | PASS (0 / 2) |
| fy9-sahkokentta | fi-easy | **FAIL** (2 Major) | **FAIL** (5 Major) | PASS (0 / 1) |
| minikoe ×2 | fi-easy | PASS (0 / 4) | — | — |

"inh." = inherited from the Finnish audit. An audit FAIL does not unpublish content and is not a gate report (it never replaces the PASS that publishes a unit). Findings are counted per reviewer and not de-duplicated, so the same defect found by two reviewers appears in two rows.

**Critical 0.** The English versions carry no defect of their own that is Major: their Majors are the Finnish ones, copied faithfully (the English matches the Finnish field by field: ids, options, correct flags, answers, tolerances, mistake values, points). **fi-easy has the new Majors**, and almost all are one kind: Selkeä suomi (NOTES.md §12) not met — difficult words not explained at first use, over-long sentences, fragment lead-ins — plus one science error introduced by simplifying (fy9-koe s3 a). No simplification changed a number: the science reviewers recomputed every answer of both languages (50 for aallot+koe fi-easy, 87 for sahkokentta fi-easy, 119 for en aallot+koe, about 60 each for the two other en units) and found no mismatch.

### Scores (1–5, only where a reviewer gave one)
| item | reviewer | scores |
|---|---|---|
| aallot en | visual | illustrations 4, typography 4, language 4, accessibility 4 |
| aallot en | pedagogy | dim 2 = 4, 3 = 4, 4 = 4, 5 = 4, 6 = 5 |
| aallot en | science | no numeric scores given |
| koe en | visual | 3 / 4 / 4 / 4 |
| koe en | pedagogy | dim 2 = 4, 3 = 3, 4 = 4, 5 = 4, 6 = 5 |
| liike en | visual | 4 / 4 / 4 / 4 |
| liike en | pedagogy | clarity 5, effectiveness 4, exercises 5, YO readiness 5, experimental reasoning 5, phone 4 |
| liike en | science | physics 5, data and uncertainty 5 |
| sahkokentta en | visual | 4 / 3 / 4 / 4 |
| sahkokentta en | pedagogy | 5 / 4 / 5 / 5 / 5 / 4 (as liike) |
| sahkokentta en | science | physics 4, data and uncertainty 5 |
| minikoe en | visual | typography 4, language 4, accessibility 4 |
| aallot fi-easy | visual | 4 / 4 / Finnish 3 / 4 |
| aallot fi-easy | pedagogy | clarity 4, effectiveness 4, exercises 3, YO 4, experimental 5, Selkeä suomi 3 |
| aallot fi-easy | science | dim 1 = 4, dim 4 = 5, dim 6 = 5 |
| koe fi-easy | visual | 3 / 4 / 4 / 4 |
| koe fi-easy | pedagogy | 4 / 3 / 4 / 4 / 5, Selkeä suomi 4 |
| koe fi-easy | science | dim 1 = 4, dim 4 = 4, dim 6 = 4 |
| liike fi-easy | visual | 5 / 4 / Finnish 3 / 4 |
| liike fi-easy | pedagogy | 4 / 4 / 4 / 4 / 4, §12 language 3,5 |
| liike fi-easy | science | physics 5, experimental reasoning 5 |
| sahkokentta fi-easy | visual | 4 / 4 / Finnish 3 / 4 |
| sahkokentta fi-easy | pedagogy | 4 / 4 / 5 / 4 / 4, §12 language 2,5 |
| sahkokentta fi-easy | science | physics 5, experimental reasoning 5 |
| minikoe fi-easy | visual | typography 4, language 4, accessibility 4 |

(Dimensions 7–10 were not scored by any report. Reviewers' score sets differ between roles; see the raw reports.)

## Critical
None.

## Major

### A. Inherited from the Finnish audit, present in both translations (en and fi-easy)
All four are already known and being fixed in Finnish by #950; the translations follow after it. Evidence is the same as in `2026-11-30-fy9-quality-audit.md`, confirmed word for word in both languages.
1. **fy9-koe hook discloses its answer** (pedagogy, en and fi-easy). `inquiry.json` `hook`: Eetu's steps are listed before the question "Mitä fysiikan vastauksessa pitää olla…". en: "Eetu writes what is known, which law applies and why, solves the formula…". Fix as in Finnish: show the two answers without the list, ask why the points differ.
2. **fy9-koe hook contradicts the Tutki task** (pedagogy, science, en and fi-easy). Hook "Both end up with the number 71" / "luvun $71$"; Tutki Vastaus B "$7{,}1\,\text{N}$", whose model answer calls B's number wrong. Fix: the hook becomes the scooter situation of the Tutki task.
3. **fy9-koe slope figure against text** (visual, pedagogy, science, en and fi-easy). Text "$k = \Delta y/\Delta x$", Δx horizontal; figure `graph` labels the vertical leg "Δx = 2,48 m", the horizontal "Δt = 4,0 s", "k = Δx/Δt ≈ 0,62 m/s". Fix: say in the text that for an (t, x) graph the slope is Δx/Δt ("pysty per vaaka"), or draw the figure with y and x.
4. **Duplicate pendulum task** (pedagogy, en; fi-easy as Minor/inherited): `fy9-aallot-s3` and `fy9-koe-s2` are the same task in both languages. Fix: replace one (a spring, a log-log graph).

### B. fi-easy only: Selkeä suomi (NOTES.md §12) not met
5. **fy9-sahkokentta `## Ydinajatus` opening** (visual, pedagogy). "Kondensaattori varastoi energiaa levyjensä väliseen kenttään. Puolijohdekomponentit ja sähköturvallisuus liittyvät samoihin suureisiin: jännitteeseen, virtaan ja kenttään, jonka eriste kestää." Kondensaattori, potentiaalienergia, eriste, puolijohde(komponentti) are never defined anywhere in the unit (pedagogy grepped unit.md, inquiry.json, tasks.json). Fix (visual, pedagogy): short sentences with one gloss each, e.g. "Kondensaattori on komponentti, joka varastoi sähköenergiaa kahden metallilevyn väliin"; "Eriste on aine, joka ei johda sähköä".
6. **fy9-sahkokentta key concepts** (pedagogy). The 5 key concepts use unexplained words ("kapasitanssi: kuinka paljon varausta kondensaattoriin mahtuu", "potentiaali: … potentiaalienergian…", "läpilyöntilujuus: eriste alkaa johtaa") and the chapter's own concept, kondensaattori, is not one of them. (Science adds a Minor: "mahtuu" suggests a container with a fill limit; proposed "kuinka suuri varaus levyille siirtyy yhtä volttia kohti".)
7. **fy9-sahkokentta `## Yleisiä virheitä` lead-ins are fragments** (visual, pedagogy): "**Energia $QU$.**", "**Etäisyys ilman neliötä.**", "**Eriste irrotetussa kondensaattorissa.**", "**Etuvastus ilman LEDin jännitettä.**". A reader may take "Energia $QU$." for a rule. Fix: "**Virhe: kondensaattorin energia on $QU$.** Oikein on $\tfrac12 QU$. …".
8. **fy9-sahkokentta many unglossed words and a 90-word "missä" sentence** (pedagogy). läpilyöntilujuus (defined 50 lines after use), kapasitanssi before its definition, suhteellinen permittiivisyys, kynnysjännite, maksimitehopiste, kosketusjännite, polarisoituminen, tyhjäkäyntijännite, oikosulkuvirta, nimellisjännite, ominaiskäyrä; `### Varaus, voima ja kenttä`: one sentence of about 90 words with 14 symbols and six validity conditions. Fix: a symbol list plus a "Muista:" sentence per condition.
9. **fy9-liike `### Kaksi kappaletta ja mittausaineisto`** (visual, pedagogy): "Mittauspisteisiin sovitetaan suora tai toisen asteen polynomi $x = At^2 + Bt + C$. … $a = 2A$." polynomi, kerroin, sovittaa unexplained (also in task s6); $a = 2A$ has no unit. Fix: "Sovitus tarkoittaa, että piirretään käyrä, joka kulkee mahdollisimman lähellä mittauspisteitä. … $a = 2A$ ($\text{m/s}^2$)".
10. **fy9-liike `## Ydinajatus` is a dense paragraph with no concrete example; "Alaspäin / Ylöspäin" are fragment lead-ins with an unexplained metaphor** (visual, pedagogy): one 120-word paragraph introduces nine to ten terms (koordinaatisto, origo, paikka, siirtymä, nopeus, kiihtyvyys, etumerkki, matka, kulmakerroin, pinta-ala); the hero's tram is never used. Fix: three short paragraphs and one tram sentence ("Raitiovaunu on paikassa $x = 200\,\text{m}$ …"); "Kun siirrytään kuvaajasta $(t,x)$ …".
11. **fy9-liike several terms with no gloss** (pedagogy): hetkellinen, puolisuunnikas, hidastuvuus, keskivauhti/vauhti against nopeus, epävarmuus, diskriminantti.
12. **fy9-aallot unexplained terms** (visual, pedagogy). Tutki "Kaksi pahviputkea": "Puhelimen taajuusanalyysisovellus näytti äänen spektrissä neljä selvää piikkiä" (taajuusanalyysisovellus, spektri, piikki, the table header "Piikki" relies on it); in unit.md also moduuli, pitkittäinen paineaalto, huojunta, ominaistaajuus, kupu — the pedagogy reviewer confirmed all eight. Key concept intensiteettitaso explains itself with "logaritminen" and "intensiteetti", also unexplained. Fix (visual): "Puhelimen sovellus näytti äänen taajuudet kuvaajana. Kuvaajassa oli neljä korkeaa kohtaa eli piikkiä. Jokainen piikki kertoo yhden taajuuden."
13. **fy9-koe fi-easy terms** (pedagogy, listed under unexplained terms; the reviewer counted the three Majors above): "sovite" used six times with no gloss; kaavaeditori, kuvakaappaus, aineisto, virhelähde, oletus unexplained; key-concept glosses clumsy ("millä mitalla", "sovitteelta eli sovitetulta suoralta"). Treat as Major under §12 together with 12 (pedagogy gave no separate severity).

### C. fi-easy only: a physics error introduced by simplifying
14. **fy9-koe s3 a, `sovella/solutions.md` line 176, Periaate** (science): "Nettona tarkoittaa, että molempiin suuntiin siirtyvä energia lasketaan yhteen." Net transfer is the difference between the two directions, not their sum; the Finnish has no such gloss ("siirtyy nettomääräisesti lämpimämmästä kylmempään"). Fix (science): "Nettona tarkoittaa, että lämpimästä kylmempään siirtyvästä energiasta vähennetään kylmästä lämpimään siirtyvä energia."

### D. en: a symbol clash found by one reviewer, rated Minor by another
15. **fy9-sahkokentta en, figure `kartta`** (visual Major; science Minor, Finnish-source). The recognition chart has "$E = F_E/Q$" (field strength) and "$E = \tfrac12 CU^2$" (capacitor energy): E twice in the one chart that exists for choosing the right law, while the formula section writes the energy as $W$; and "$\Sigma\Delta V = 0$" where the derivation writes $U - RI - U_\text{D} = 0$. No relation in the chart is false (science), but a student copying it into an exam answer gets the wrong symbol (visual). The Finnish chart has the same symbols, so this is a Finnish-source finding that also holds for fi-easy (not separately judged there). Fix, both languages: $W = \tfrac12 CU^2$ and $U - RI - U_\text{D} = 0$.

## Minor

### en (translation-specific; Finnish-inherited ones are in the Finnish audit)
- **Notation left from Finnish, one decision needed** (all four en units): subscripts L, H, h (aallot, Doppler and beat), k/ka (liike), s (sahkokentta `F_s`), R for the lorry (liike s1 c hints). The reviewers propose either an explaining clause once ("L = lähde, source") or the English MAFY forms (`\text{av}`, `F_E`); a project-wide notation choice for the teacher. Within a unit: liike has four subscripts for average velocity (`v_k`, `v_ka`, `v_av`, `v_mean`) and sahkokentta uses q and Q for the test charge.
- **"p" for points** in exercise lists and task headings ("15 p", "Problem (6 p.)") in every en unit: a shared interface string (`lang/en.json`: "pts"); not per unit.
- Soft hyphens from the Finnish hyphenation list break English words wrongly: "phe-nomenon", "measure-ments" (fy9-koe command-word table).
- **fy9-koe teacher.md (en and fi-easy; not in the Finnish)**: "The chapters of FY7 are not on the site yet, so the feedback of the FY7 questions names only the module" is false (testi-19…21 link fy7-10, fy7-5, fy7-4); the line is gone from the Finnish teacher.md. Delete it in both. Also "at 13.00" reads as a decimal number in English.
- "MAFY" left untranslated in fy9-sahkokentta unit.md ("not in the MAFY tables"); dielectric strength vs "breakdown strength of air" in s2 b, s4 b hints; "Hint 2: what is the connection" and similar hint headings (shared strings); chart title "how do I tell the law?" in lower case; "moments" for "instants" in the liike Tutki; literal idioms in the Key idea ("The tasks of the lesson start from the same idea").
- Colon as division sign in liike (`$8\,\text{m} : 2\,\text{s}$`, in feedback and Reasonableness lines); liike tarkistus-1 correct-answer feedback does not match its question; liike s3 a hint 2 gives away the two-phase observation; sahkokentta s4 b wording "up to what length of air gap breakdown is certain" reverses the reading and uses rms 12 kV where breakdown depends on peak (about 16 kV); s5 b conclusion stronger than the data; Investigate task of sahkokentta repeats diagnostic 3 and s7 c.
- Visual: aallot `lt-5` option feedback has a display equation mid-sentence with the full stop on a new line; Sovella option "… because the distance between the peaks is 0.40" has no unit (the raw visual report shows a shell-expansion artifact "/bin/bash.40" for "$0.40" — the artifact is in the report only; check the source before changing it); a five-digit number "110363 N/m" without a thin space; `levyt` figure low-contrast grey potential labels and a label touching a field line (sahkokentta); the inline stacked unit fraction for k = 8,988·10⁹ N·m²/C² is cramped; liike Tutki graph caption "Example data." is a provenance badge the 2026-11-13 read-through rule removes (check the Finnish page; shared template).
- Science Minors, Finnish-source, in both languages: sahkokentta s6 c asks how much the speed "changes" when the satellite is raised, but the 349 m/s is the thrust Δv alone (a higher circular orbit is slower) — the solution and rubric say so, ask for "Δv of the thrust alone"; sahkokentta common mistake "the other half turns into internal energy" holds only for charging from a constant-voltage source; beat frequency symbol `f_H` against `f_h` in s1 c.

### fi-easy (in addition to the Majors)
- Sentence length is fine in prose (no student-facing sentence over 25 words) except the "missä …" symbol sentences: aallot 27–28 words, the Kaava "missä" paragraph 8–11 sentences, sahkokentta 90 words (Major 8).
- Key-concepts block: 5 concepts and 9–19 words each in aallot and koe (rule met); renders cleanly at 390 and 1280. Pedagogy note: at 390 px the heading is under the sticky stage bar in the capture (check `scroll-margin`), and the lead sentence "Voit kirjoittaa niiden merkitykset sinulle vahvimmalla kielellä" has no visible place to write (NOTES.md §12 rule 9 puts notes elsewhere): check that the sentence is true.
- fy9-liike: "Yleisiä virheitä" lead-ins state the misconception as a fact ("Lakipisteessä kiihtyvyys on nolla.", "Negatiivinen kiihtyvyys luetaan aina hidastumiseksi.") — prefix "Virhe:"; "Tutki-tehtävän raitiovaunu" awkward; "$7{,}0\,\text{m/s}$ ja" renders as "m/sja" in the Potkulauta solution (missing space after `$`); s7 totals 14 points while the other tasks have 15; s7, s8 are close to textbook drill.
- Science, liike: `tangentti` feedback "nopeus on kaksi kertaa keskinopeus" for a body accelerating from rest holds only for constant acceleration (add "tasaisesti"; Finnish has the same gap); `kartta` row "matka nopeuskuvaajasta → pinta-ala" should say siirtymä (area equals the distance only without reversal).
- Science, aallot: splitting a sentence attached the condition "kun ääni ei heijastu" to the sphere area $A = 4\pi r^2$ (pure geometry; the condition belongs to $I = P/(4\pi r^2)$); "Jakso on kahden huipun väli" should say "peräkkäisen".
- Science, koe: the Finnish caveat that the exam structure varies is dropped from fi-easy unit.md; "energia kuluu olomuodon muutokseen" / "energia kuluu jään sulamiseen" (testi-9, s3 d: energy "used up", also in the Finnish and not flagged then); the Finnish-audit Minors (s3 c "6 h" as a two-figure value, s4 c repeats against the 0,001 kWh resolution, mains "pöytälamppu" with a multimeter, s2 b gives no credit for a (√L, T) graph, point totals 15/16/14/16 against the 15 or 20 the page teaches) all hold in fi-easy and en.
- Visual: sahkokentta Tutki graph ticks about 11 px at 390 and no "esimerkkiaineisto" label (the liike graph has one); etuvastus circuit labels about 12 px and the source U has no voltage arrow while U_D has; hint 2 wording "Sano ensin sanoin, …" awkward; koe `steps` figure grey descriptions about 9 px at 390 and the Tutki Pisteytysohje about 60 words in one paragraph; "20 : 3,6 : 5 = 1,11" chains two colons; aallot `pilli` figure leaves a tall empty column at 1280; `ominais` legend "S solmu, K kupu" bare abbreviations.

### minikoe (both languages; all four are the Finnish audit's findings)
"30 min", "10 p." in the intro line in plain text (interface string); the title "Osa I (1)" does not say what the set contains; aihe-4 has no instruction line while osa1-1 says to answer 5 of 6 (fi-easy: "5 kohtaan 6:stä" is hard — "Valitse 5 tehtävää kuudesta ja vastaa niihin."; "palautteet" awkward); the "FY5 · 3/3" task tags are unexplained and mean nothing to an S2 reader; the en set title "Oscillations and Waves" differs from the unit's "Oscillation, waves and sound". Layout held in all four captures sets: no overflow at 390 or 1280, the sticky timer bar covers no text, units upright.

## What held (no finding)
All numeric answers, mistake values, rubric sums and point totals of the 12 task sets were recomputed independently by the science reviewers (en: 119 values aallot+koe, 24+6 and 30+6 answers liike and sahkokentta; fi-easy: 50 aallot+koe, 87 liike+sahkokentta) and agree with the text and the Finnish. The pendulum fits reproduce the solutions. en and fi-easy keep activity ids, option positions, correct flags, tolerances and part points identical to the Finnish. No text says energy "muuttuu lämmöksi"; field, potential and energy are never mixed up in fi-easy sahkokentta. `check_i18n.py` reports 0 errors for both languages.

## The three most valuable corrections
1. **fi-easy first-use glossing pass** for fy9-sahkokentta (Ydinajatus, key concepts, Yleisiä virheitä, the 90-word "missä" sentence), fy9-liike (polynomi/sovitus, Ydinajatus with the tram) and fy9-aallot (taajuusanalyysisovellus, spektri, piikki …) — Majors 5–13, all §12; one fi-easy-only PR per course, translations kept in step with the Finnish.
2. **Fix the one wrong definition** in fy9-koe fi-easy s3 a ("Nettona … yhteen") — Major 14 — and delete the false FY7 line in fy9-koe `teacher.md` (en and fi-easy).
3. **Carry #950's Finnish rewrite into en and fi-easy** (hook, slope figure, duplicate pendulum task) as soon as it merges; and give the teacher one decision on subscripts and the points abbreviation in English (shared `lang/en.json` strings and the L/H/k/s notation).

## Method note (for the coordinator)
Packets: `review_packet.item_packet("units/<u>-sovella", lang)` with the unit's visual status forced to non-PASS (else mode none), `practice.packet("units/<u>", role, lang)` for pedagogy and science; each packet's report path was rewritten to `raw/audit-<role>-<lang>-<unit>.md` so no gate report was touched (scratch script, not committed). `/quality-audit` still has no route for `units/` ids (shared-file change, not done). The fi-easy key-concepts block is in none of the standard captures (`screenshot.py` stops before `#kasitteet`): add a capture. Cost: 12 reviewer agents, subagent tokens reported about 112–124 k each for visual (4 agents, 460 k), 99–204 k for pedagogy (4 agents, 595 k) and 240–318 k for science (4 agents, 1,15 M), about 2,2 M in all; per audited unit version the packets are about 40–60 k tokens per role. The two-units-per-agent split kept every agent under 350 k.
