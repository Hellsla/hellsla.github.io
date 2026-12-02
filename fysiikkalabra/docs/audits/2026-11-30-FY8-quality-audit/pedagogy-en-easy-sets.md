# FY8 audit, pedagogy: fy8-9 (en), fy8-9 (fi-easy), Sovella set, Esimerkkikoe

Method: full fresh read of each packet; numbers recomputed with Python (decay law, fit, rubric sums, point totals); captures opened: en contact sheet 1 only. Nothing assumed; nothing in content/ changed.

## 1. fy8-9 (en), hash 37809b21af7c6c0d

Verdict: PASS (no Critical). Shared pedagogy of the Finnish lesson holds: staged 7-step example, two refutable predictions (ennuste-1 reveal after koe-1 min 3; ennuste-2 after koe-3 min 2), three controlled experiments (one varied parameter each, the rest locked), conclusion `explain` with observable criteria, find-the-error, TVT fit task, 3 checks, exit ticket. Verified: example 97.6 MBq, 138/69 MBq, lambda 3.20e-5 /s, 0.6931/0.004564 = 152 s, error-item 4.3e10 vs 6.2e10 (31 % low), tarkistus-3 ratios (44 000; 1460 half-lives; 97 % Cs left), fit answer 68.4 s (C=0.01013), every exercise answer (L1-01 92.8, L2-02 7.3e14, L3-01 7960 a, L3-02 5.05, L3-03 6.97, L3-05 4.96, L2-05 149 s, L2-09 70.9 s). Captures #1-#12 legible at 390 px.

| # | Severity | Target | Evidence | Proposed fix |
|---|---|---|---|---|
| E1 | Major | lesson.md worked example "Reasonableness"; Fitting section; exercises/solutions.md (5 solutions at least) | "$550\,\text{MBq} : 4 \approx 138\,\text{MBq}$", "$\left(\tfrac{1}{2}\right)^{144\,\text{a} : 28.8\,\text{a}}$", "$0.6931 : 0.004564$" | The colon as division is the Finnish convention; in English it reads as a ratio, and inside an exponent it is opaque. Use `\div` or a fraction in the en text and solutions (en-only change, same numbers). |
| E2 | Minor | inquiry.json `simulaatio.howto`, experiment `names.sarja` | "*Draw* chooses one of five random series"; "draw: series 1" | "Draw" reads as "to draw a picture". Rename "Random run" or "Sample run", in lang/en and the experiment names. |
| E3 | Minor | lesson.md hook, table, captions, inquiry hook | "isotope department of a hospital", "isotope imaging", "radiation meter" | Calques of isotooppiosasto/-kuvaus/säteilymittari. Use "nuclear medicine department", "nuclear imaging", "radiation detector / Geiger counter" (glossary of the en site). |
| E4 | Minor | inquiry.json `sovitus` | needs Graphical Analysis Pro; answer 68.4 s only checkable with it | Hint 3 gives C = 0.0101, so the task stays solvable; add that any least-squares exponential-plus-constant fit (spreadsheet) gives the same C, since the slot's TVT goal is the method, not the product. |

## 2. fy8-9 (fi-easy), hash 10e59ab40e812232

Verdict: PASS (no Critical). Structure, activity ids, reveal and min settings, correct-option positions and all numeric answers/tolerances are identical to the en/fi version (compared by script: no differences except the two text answers translated). Reading level: sentences are short, "Isotooppi tarkoittaa saman alkuaineen ydintä, jossa on tietty määrä neutroneja" and "Sovitus tarkoittaa sitä, että ohjelma etsii käyrän..." are explained at first use, and the GA step list has Finnish menu names. That meets the intent of NOTES.md section 12 for the lesson text; the weaker parts are the tasks.

| # | Severity | Target | Evidence | Proposed fix |
|---|---|---|---|---|
| F1 | Major | lesson.md "Hajoamisvakio ja aktiivisuus" | "Hajoamislain voi kirjoittaa myös luonnollisen eksponenttifunktion avulla ... $\lambda T_{1/2} = \ln 2$" | $e$, "luonnollinen eksponenttifunktio" and $\ln$ appear with no explanation; an S2 reader has no way to read "ln 2 ≈ 0,693". Add one sentence: "$\ln$ on luonnollinen logaritmi; laskimessa on painike $\ln$. Se kertoo, mihin potenssiin $e \approx 2{,}718$ pitää korottaa." |
| F2 | Minor | exercises.json fy8-9-L1-06 correct option and solution | "koska kumpikin puoliintumisaika poistaa puolet silloin jäljellä olevista" | "kumpikin" means "both of two" and is wrong in the generic claim (en: "each"). Write "jokainen puoliintumisaika". |
| F3 | Minor | L2-07 c, L3-04, L3-05 (easy) | "Vaihtelun suuruus on $\pm\sqrt{N}$"; "radionuklidia", "pitkäikäisemmän nuklidin", "efektiivinen puoliintumisaika" | Terms undefined for an S2 student. Add a one-line gloss at first use ("nuklidi = tietty ydinlaji, esim. jodi-131"). L3-05 does explain T_eff in part a; the other two do not. |
| F4 | Minor | lesson.md terms "verrannollinen", "merkityksettömiä" | "aktiivisuus on suoraan verrannollinen ... satunnaiset poikkeamat laista ovat merkityksettömiä" | Gloss or replace ("kaksi kertaa isompi näyte, kaksi kertaa isompi aktiivisuus"; "niin pieniä, ettei niillä ole väliä"). |

(The en-only colon division does not occur in the Finnish/easy text: there it is the national convention.)

## 3. FY8 Sovella itsenäisesti, hash 2eca79ed0e1b7452

Verdict: PASS. Totals recomputed from tasks.json: s1 15 (4+3+4+4), s2 20 (4+4+4+4+4), s3 17 (5+5+3+4), s4 16, s5 16 = **84 p**; every part's rubric sums to its points (no mismatch). All answers recomputed: s1 296 nm, 1190, 1107 nm; s2 5.59 MeV, 3.52 kg (83 %), 1790 W / 98 W, 0.57 mSv; s3 d ≈ 1.31 cm (least squares), K = 3.16e4, r = 36.3 cm; s4 7.16, 136 s, 271 s (4.5 min); s5 3.67 %, 3.49 a, 83 000 half-lives. Situations are authentic (aurora, MMRTG, GM tube, BBN neutrons, Oklo), no heading names a model, solutions follow the 7-step form, mistakes are plausible and specific, parts rise in demand, topics vary.

| # | Severity | Target | Evidence | Proposed fix |
|---|---|---|---|---|
| S1 | Major | fy8-s3 b criterion `graph_read`, acceptance range | "luettu ... suoran kahdesta kaukana toisistaan olevasta pisteestä"; accepted d "1,0–1,6 cm" | Recomputed: reading the intercept from two *data* points gives d = 1.27 cm for (2, 20) cm but 2.4 cm for (10, 20) and 3.4 cm for (14, 20): outside the accepted range although the criterion's wording allows them. Say "luettu sovitetun suoran kahdesta pisteestä, jotka ovat välin ääripäissä (esim. r = 2 ja 20 cm)" and add to Yleisiä virheitä: d from two nearby data points is unreliable. |
| S2 | Minor | fy8-s3 a/b | a: "...Todennäköisin syy on, että mitattu etäisyys $r$ ei ole etäisyys putken havaintokohtaan"; b: "Malli voi olla pätevä, jos etäisyydeksi otetaan $r + d$" | Part a's conclusion criterion asks for the cause that part b then hands over; part b names the corrected model. The independent step (find the offset) is removed. Let a's criterion accept "jokin oletus ei päde, esim. etäisyys" and ask in b only "Mikä korjaus mallin etäisyyteen selittäisi poikkeaman?" without the formula r + d. |
| S3 | Minor | fy8-s4 intro text | "Sen jälkeen neutronien ja protonien määrien suhde muuttui vain vapaiden neutronien hajotessa ... lähes kaikki jäljellä olevat neutronit päätyivät helium-4-ytimiin." | The task text lays out the whole model; parts b-d are guided arithmetic. Keep the facts but drop one of the two modelling sentences so that the student infers "heliumin massaosuus kertoo neutronien osuuden". |
| S4 | Minor | fy8-s2 c rubric | task: "Miksi ... valitaan plutonium-238? Perustele ... jokaisen muun aineen kohdalla" | The positive justification for Pu-238 has no criterion of its own (criteria cover Po, U, Co, safety). Merge into the Co-60 criterion explicitly ("ja toteaa, että Pu-238 on pitkäikäinen ja alfasäteilijä") or add the point. |
| S5 | Minor | fy8-s1 a text | "Näiden kolmen tason välillä on mahdollinen vielä yksi siirtymä." | Gives the transition count; fine as an entry step, but s1 a-b are routine E = hc/λ and 5000 eV / 4.19 eV; the demand rises only in c-d. Optional: drop the hint sentence. |
| S6 | Minor | fy8-s5 d solution | "tätä uraania on löytynyt samoista kohdista" | A factual claim about Oklo measurements with no source in note or solution. Add the source (Meshik 2005 is already in the source note) or phrase it as the inference the student should draw. |

docs/coverage/FY8.md: every cell claims "Ei aukkoja", but the table shows chapter practice of graph-building from data "0 / 0 / 0" and "itsenäisesti" 0 for concept, graph, experiment and communication. The gap is real: the only graph-from-data tasks needing paper construction are s3 a and b; s3 c is the only experiment part. Major: **C1** (docs/coverage/FY8.md "Aukot"): the file states no gap while Sovella is the only place the skill is exercised; either add one chapter-level graph-construction exercise (fy8-6 or fy8-9) or state the dependency under "Aukot". Workload 84 p (about 2.5 h) fits a 2 op course; split across sittings.

## 4. FY8 Esimerkkikoe, hash 46ac8e1c30d0df71

Verdict: PASS. Structure matches the brief: Osa 1 ten items × 2 = 20; Osa 2 four × 15, choose 2 = 30; Osa 3 two × 20, choose 1 = 20; max 70, offered 120. Rubric sums recomputed: k2 5+4+4+2, k3 5+3+4+3, k4 3+4+4+4, k5 4+4+4+3 = 15 each; k6 and k7 = 20 each. Recomputed and matching: h = 6.81e-34 (fit), extreme lines 6.18e-34 to 7.37e-34, k3 T½ 3.18 min and λ 0.218, k4 28.3 / 17.59 MeV / 3.4e14 J/kg, k5 656.5 / 121.6 nm / 2.8 eV, k6 µ 0.1134 /mm, d = 31.4 mm, 3.9 %, k7 0.321, 1540 MBq, 5.32 mSv, 2.7 TBq. Osa 1 distractors are real misconception/unit errors, each solution explains the tempting wrong option; correct positions spread 2/3/3/2. Osa 3 tasks differ in kind, first part accessible, no model named.

| # | Severity | Target | Evidence | Proposed fix |
|---|---|---|---|---|
| K1 | Major | fy8-k3 c answer tolerances | λ tolerance 0.05, N tolerance 0.08; b tolerance 0.06 | N depends on λ through exp(-15λ): recomputed, a valid reading T½ = 3.3 min (inside b's 6 %) gives N = 34, outside the 8 % window (28.1-32.9); the solution's own "Hyväksytään myös N = 28–34" contradicts the box. Widen N to 0.15 or compute N from the student's own λ; align the "Hyväksytään myös" line. |
| K2 | Minor | tasks.json `skills` / intro | intro: "Koe kattaa koko moduulin"; skills union misses fy8-4 and fy8-16 | Chapters "Valo ja elektroni aaltoina ja hiukkasina" and "Maailmankaikkeuden kehitys" are not tested anywhere (the LOPS goal reaches "kosmologiaan"). Replace one Osa 1 item (for example the second of two on the same chapter) with a wave-particle and a cosmology item, or drop "koko moduulin". |
| K3 | Minor | Osa 2 selection | brief: "A student who chooses any two still meets the course's core" | k4 + k5 is a legal choice with no graph, no data, no uncertainty and no decay law (only Osa 1 g). Make k5 contain a short data/uncertainty part, or note the combination in the design. |
| K4 | Minor | fy8-k7 text | "Merkkiaine valmistetaan syklotronilaitoksessa, ja siitä kuljetetaan sairaalaan" | Subject drops: "ja se kuljetetaan sairaalaan". "injektio tapahtuu 4,5 h valmistuksen jälkeen" repeats the previous sentence; delete. |
| K5 | Minor | fy8-k6 d | workers in the next room judged against "väestön annosraja" | Ambiguous for a student who knows the worker limit is 20 mSv; the task states the design requirement, but add "(huoneessa ei ole säteilytyöntekijöitä)". Also d assumes GM count rate ∝ dose rate; e mentions only extrapolation. |
| K6 | Minor | fy8-k6 c criterion | "$(0;\ 4{,}78)$ ja $(24\,\text{mm};\ 2{,}05)$" | Recomputed ln R: 4.79 and 2.07 (net 120.1 and 7.9 1/s). Correct the example points. |

## Scores (dimensions 2, 3, 4, 5, 6 of the quality standard; 1-5)

| Item | 2 Activities | 3 Lesson form | 4 Exercises/solutions | 5 Language | 6 Phone/usability |
|---|---|---|---|---|---|
| fy8-9 en | 5: predictions refutable by the simulation, controlled experiments, fit task | 4: staged example, figures beside text; "Draw" label | 4: all answers verified; colon division throughout solutions | 3: colon division, calques (E1, E3) | 4: contact sheet #1-#12 legible |
| fy8-9 fi-easy | 5: same sequence, identical mechanics | 4: same form | 4: task terms undefined (F3), "kumpikin" slip | 4: short sentences, glossed isotope and fit; ln and e missing | 4: not separately opened, same layout as en |
| Sovella | 4: authentic and varied; s3-s4 partly over-guided | n/a | 4: totals and sums exact; s3 b range inconsistency (S1) | 4: clear Finnish, no slips found | n/a (packet has no captures) |
| Esimerkkikoe | 4: balanced, differing Osa 3; two chapters untested | n/a | 4: all numbers verified; k3 c tolerance trap (K1) | 4: one grammar slip (K4) | n/a |
