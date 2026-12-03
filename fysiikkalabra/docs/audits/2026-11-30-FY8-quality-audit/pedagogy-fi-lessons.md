# FY8 quality audit, pedagogy, Finnish lessons (2026-11-30)

Role: pedagogy. Lessons fy8-3 (hash 6cec3f9be57d96fd), fy8-9 (b2e495e2487ce941), fy8-14. Round 1, full audit from the packets and the 390 px sim captures. No content file was changed. Findings use the standard's severities; where a number is quoted it was recomputed.

## fy8-3 Vetyatomin energiatasot ja Bohrin malli

VERDICT: PASS (no Critical, one Major).

Strengths: three predictions that the model values can refute (ennuste-1 distractors quote 170/52/24 nm differences, all recomputed correctly); a stochastic-free but non-trivial sim with absorption/ionisation; seven-stage example; exit ticket tests the core idea; L2-05 (linearising f against 1/n²) and L3-05 are strong data tasks.

| # | Sev | Target | Evidence | Fix |
|---|---|---|---|---|
| 1 | Major | lesson.md, second `pysahdy` of Kaava | "$\lambda = hc/\Delta E \approx 1240\,\text{eV nm}/0{,}967\,\text{eV}$": 1240 eV nm appears nowhere before it; the example converts to joules and computes hc in J m | Either give $hc \approx 1240\,\text{eV nm}$ with its derivation in the Kaava text, or write the check in the same J route as the example |
| 2 | Minor | lesson.md vs sim, absorption paragraph | Text: "täsmälleen jonkin tasoparin erotus"; sim model box: tolerance 0,03 eV and "jokainen liukusäätimen arvo välillä 13,20–13,55 eV ... absorboituu" | Add one sentence at the point of use (ennuste-3 feedback or Teoria) that near the ionisation limit levels are so dense that the sim absorbs; otherwise a student probing 13,4 eV meets a contradiction |
| 3 | Minor | exercises L1-08 | `"kind": ["data"]` on "Tasolla n = 2 ... absorboi fotonin ... Kuinka suuri on energia", no data given; also near-duplicate of L1-02 | Drop the tag or replace with a table task |
| 4 | Minor | exercises L2-05 solution | Fitted line is given by two points "(0,0300; 723,3 THz) ja (0,1100; 460,2 THz)" the student cannot see how to choose | Show how two points are read from the drawn line, or fit by least squares and give the slope with its uncertainty |
| 5 | Minor | exercises L2-05 / L3-05 / lesson | Same line is 656,7 nm (L2-05), 656,3 nm (L3-05, L2-09) and 656 nm (lesson) | One value, with a one-line note on air vs vacuum |
| 6 | Minor | exercises L3-05 | Task says only "lähteen oma valo on suodatettu pois"; the solution needs that the 4→1 line (same wavelength) is filtered | State in the task that every line at the source wavelength is removed |

## fy8-9 Hajoamislaki ja puoliintumisaika

VERDICT: PASS (no Critical, two Major).

Strengths: the random-vs-law paradox is staged well (hook, sim, three experiments, 20 vs 1600 nuclei), tarkistus-1 distractors are real misconceptions, "Etsi virhe" (λ = 1/T½) is exact, the fit task checked: numeric fit of the 21 points gives C = 0,010127 s⁻¹, B = 5,54, T½ = 68,4 s, matching the key.

| # | Sev | Target | Evidence | Fix |
|---|---|---|---|---|
| 1 | Major | lesson.md Kaava, exercises L1-08, L2-10, L3-01 | The lesson never solves for t; L1-08 ("pienentynyt 10,0 %:iin") needs $t = T_{1/2}\ln(A_0/A)/\ln 2$ and is level 1 ("one formula, values given") | Add a short staged step (or `johda` fence) "ratkaise aika logaritmilla" in Kaava, or move L1-08 to level 2 |
| 2 | Major | sim, simulaatio / koe-1 | At t = 0 the 390 px capture already shows the dashed law curve and the T½ and N₀/2 guide lines; ennuste-1 asks for N at 2·T½ | Hide the law curve and guide lines until the student has logged the table (a toggle after min records), so the experiment can disagree with the student's prediction rather than show the answer |
| 3 | Minor | inquiry ennuste-2 feedback | Quotes "$7$, $12$, $13$, $7$ ja $10$" (five series) while koe-2 requires `min` 3 | Quote only series 1–3 or require five |
| 4 | Minor | johtopaatos criterion 4 | "Kutsun simulaation lukuja mallin arvoiksi enkä mittauksiksi" is not asked by the prompt | Move to the model answer, not the criteria |
| 5 | Minor | tarkistus-3 | Model: "1460 puoliintumisaikaa"; criterion 3: "satoja puoliintumisaikoja" | Write "tuhansia" |
| 6 | Minor | exercises L2-09 vs Sovella task | Same data: two-point answer 70,9 s, fit 68,4 s, no comment; L2-09 uses a single noisy point (58 at 200 s) | Add a sentence to the L2-09 solution naming the fit as the better method |
| 7 | Minor | exit ticket Q1 / second `pysahdy` | Both use "2 h, 6 h" (and 8000 nuclei) | New numbers in the exit ticket |
| 8 | Minor | lesson.md Puoliintumisaika | "kahden puoliintumisajan kuluttua jäljellä on neljäsosa eikä mitään" | "eikä ei mitään": write "eikä tyhjää" or "ei siis ole tyhjää" |
| 9 | Minor | exercises L1-01 | Same structure as the worked example (Tc/I capsule, A₀ → A) | Replace with a different type (e.g. find t from a ratio after fix 1) |

## fy8-14 Säteily lääketieteessä ja teknologiassa

VERDICT: FAIL until Major 1 is resolved (no Critical).

Strengths: the layered-attenuation example is well built (3,59 recomputed), L2-06, L3-04 and L3-05 are authentic data tasks (all recomputed: 51 %, 10 mSv, 12 mm), the safety text separates justification from optimisation.

| # | Sev | Target | Evidence | Fix |
|---|---|---|---|---|
| 1 | Major | lesson.md, whole chapter; inquiry | One chapter holds X-ray production, CT, SPECT, PET (with time of flight), radiotherapy, sterilisation, paper gauge, smoke detector, carbon dating, law and shielding; the investigation covers only PET | Cut to the three `learn` goals for the one-hour frame: move industry/radiocarbon to a short box or to another chapter |
| 2 | Major | sim koe-1 / johtopaatos criterion 2 | sim-spec: "sama N antaa saman kuvan" (one seed); N = 10, 20, 50, 200 gives 18; 4,0; 1,4; 0 cm, monotone. Criterion: "pienillä määrillä tulos vaihtelee sattumalta" | The student cannot observe variation. Add a "arvonta" selector (as in fy8-9) or drop the claim from the criteria |
| 3 | Major | inquiry ennuste-1 | Needs "two opposite 511 keV photons" and coincidence; neither in `prior` nor hook; wrong-option feedback is the first place it appears | Add a prior item (positron annihilation) with its retrieval, or have the sim show the photons before the prediction |
| 4 | Minor | sim parameters `ilmaisu`, `kohde` | koe-1 locks both; no experiment contrasts single photons with coincidence | Add a short koe-2 (ilmaisu varied) or remove the controls |
| 5 | Minor | tarkistus-2 | "Laske annihilaatiofotonin taajuus" ($E = hf$) tests none of the three `learn` goals | Test layered attenuation or the ToF distance instead |
| 6 | Minor | exercises L2-08 | Asks to read $d_{1/2}$ from the graph, but 3,4 cm and 1,1 cm are in the lesson and the answer is their ratio | Give a graph with different material, or ask a question that needs the curve |
| 7 | Minor | exercises L3-02 | "keskimääräinen energia noin 20 keV. Oletetaan ... 30 keV" | State plainly that the table values for 30 keV are used |
| 8 | Minor | exercises | L1-02, L1-05, L2-01, L2-06, L2-09, L1-09 and the Siirto task reuse the decay law of the previous chapter | Swap two for layered attenuation, dose or PET localisation |
| 9 | Minor | lesson.md paragraphs | Opening X-ray paragraph is about 120 words; PET and ToF paragraph (about 110) mixes coincidence, ToF, positron range, reconstruction and the cyclotron | Split at "Nykyaikaiset PET-laitteet" |
| 10 | Minor | lesson.md Annihilaatio | "noin 150 000-kertainen näkyvän valon fotoniin" (511 keV / 2 eV is about 250 000) | "satojatuhansia" |

## Scores

| Dim | fy8-3 | fy8-9 | fy8-14 | Reason |
|---|---|---|---|---|
| 2 Conceptual clarity | 5 | 4 | 4 | fy8-3 and fy8-9 explain the central ideas without gaps (fy8-9 lacks solving for t); fy8-14 spreads over ten topics |
| 3 Pedagogical effectiveness | 4 | 4 | 3 | Staged, predictions can be refuted; fy8-9 sim shows its law early; fy8-14 overloads one lesson and has an unprepared ennuste-1 |
| 4 Exercise quality and variety | 4 | 4 | 4 | All three have 22-23 tasks with data, error and graph kinds; level-1 mismatch (fy8-9 L1-08), recycled decay law (fy8-14) |
| 5 YO readiness | 4 | 4 | 4 | Symbolic-first solutions, graph reading, authentic data; fy8-14 shielding and dose tasks are exam-like |
| 6 Experimental reasoning | 4 | 3 | 3 | fy8-3 refutable and varied; fy8-9 curve disclosed and the 5 fit data are simulated; fy8-14's variation claim not observable |
