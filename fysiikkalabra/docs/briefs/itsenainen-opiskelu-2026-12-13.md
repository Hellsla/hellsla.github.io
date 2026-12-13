# Toimeksianto: strateginen pedagoginen ja UX-kehitys (opettaja 2026-12-13)

Tallennettu tiivistettynä työjonon kohtaa 88 varten; kaikki vaatimukset mukana, pisin sanamuoto lyhennetty. Opettajan kysymys
toimeksiannon alla: "what would you add to ruukkilab roadmap?" Vastaus: `itsenainen-opiskelu-2026-12-13-suunnitelma.md` ja
`itsenainen-opiskelu-2026-12-13-rautalangat.html`.

**Role and task:** a comprehensive improvement plan for Ruukkilabra and an implementation roadmap in independently manageable tasks.
Read CLAUDE.md, README.md, NOTES.md, docs/ROADMAP.md, existing plans and audits first; inspect the actual implementation; identify
what exists, what is missing and what can be improved. No implementation in the planning phase. Deliverables in Finnish.

## 1 Principles to preserve
Free; student-centred; Finnish and English; Selkeä suomi; LOPS 2019; scientifically accurate; independent learning without a teacher;
no login, no student register, no central storage, no tracking or analytics, no ads; no additional teacher materials or teacher-facing
functionality; offline and static architecture; existing local progress and backup compatibility; visual identity and lesson structure.
Avoid unnecessary complexity, gamification and clutter.

## 2 Misconception-specific feedback (very high)
Audit numerical answer checking across FY1–FY8 and FY9. Preliminary figures to verify: about 7 of 2 265 numerical FY1–FY8 exercises have
authored wrong-answer feedback, 237 of 237 in the FY9 bank. Pair to examine: fy4-2-L1-07 and fy9-liike p-20 (same scooter graph, 22,5 m;
35 m gives generic feedback in FY4, a diagnosis in FY9). Progression: 1st wrong attempt the likely misconception without the answer;
2nd the principle or the relevant part of the graph; 3rd the first calculation step; on success a similar exercise with other values.
Keep access to worked solutions. Common mistakes: signs and directions, SI prefixes, unit conversions, velocity/acceleration,
displacement/distance, mass/weight, energy/power, heat/temperature, current/voltage, series/parallel, slopes and areas, forgotten squares,
roots and factors of two, conservation principles, significant figures, Celsius/Kelvin, unreasonable results. Reuse FY9 feedback where
scientifically appropriate: about 17 FY1–FY8 exercises share figure, answer and unit with FY9; verify each individually. FY4 as the pilot.

## 3 Numerical answer and unit validation (critical)
`templates/virhe.js` and its use. Reproducible: fy4-2-L1-07 (22,5 m) accepts 22.5 m, 22.5 km, 22.5 s, 22.5 kg. Requirements: bare number
still accepted; correct explicit unit accepted; incompatible dimension and wrong prefix recognised; decimal comma and point; scientific
notation and existing formats and tolerances preserved; specific feedback for unit errors; investigate accepting equivalent compatible
units (2250 cm) unless the exercise requires metres. Comprehensive regression tests before changing the shared checker.

## 4 Bilingual physics learning (very high)
About 691 matching fi/en concept card ids: verify and reuse. 4.1 optional bilingual terminology mode (term in both languages, definition,
symbol, SI unit, equation, link to lesson or simulation; reuse cards and glossary, no duplicated content). 4.2 switch the language of an
individual exercise (Suomi | English | Selkeä suomi) keeping exercise, scroll, answers, calculations, simulation state, progress, opened
hints; find the most reliable implementation. 4.3 the full-page language switch should keep the stage, exercise or section in view;
missing translations handled gracefully. 4.4 parity audit FY1–FY8 (chapters, example exams, exercises and solutions, simulations, cards,
instructions, feedback and hints, progress, accessibility); earlier finding: the FY4 buoyancy chapter and the example exams are not in English.

## 5 Homepage navigation and discoverability (high)
Keep identity, typography, colours, illustrations, module cards. Support: continue, learn a new topic, find a concept, an equation, a
simulation, practise, prepare for a module exam and for the matriculation exam. A compact bilingual search field above the module grid
("Hae käsitettä, kaavaa tai aihetta…"); four shortcuts (Etsi teoriaa, Tutki simulaatioita, Harjoittele tehtäviä, Valmistaudu YO-kokeeseen);
visibility of Kaavahakemisto, Simulaatiot, Käsitetakomo, YO-sekoitin, Valmentaja, Rutiiniharjoitukset; keep Jatka; teacher-oriented
navigation to a less prominent place without removing it. 5.1 universal bilingual client-side search from a pre-generated static index
(Finnish and English terms, synonyms, module ids, chapter titles, quantities, symbols, equations, simulations, exercise topics), results
grouped by type, nothing sent anywhere.

## 6 Self-assessment into recommendations (very high)
Audit self-assessment, progress indicators, competency maps and FY9 Valmentaja. "Mitä harjoittelen seuraavaksi?" with a next step per
level; the competency grid interactive, accessible, touch and keyboard; each objective connects to theory, prerequisites, a simulation,
a worked example, core exercises, a challenge, reassessment; use the curriculum and prerequisite maps; optional sessions of 5, 15, 30,
60 minutes; all in the browser. 6.1 distinguish effort from understanding: an exercise can count as completed after a wrong checked
answer; keep the effort measure; separate indicators (attempted, solved independently, solved with assistance, needs revision,
self-assessed); no misleading mastery scores; one correct answer never implies full understanding.

## 7 Cross-module learning paths (high)
Short thematic paths reusing existing exercises, simulations, figures. Pilot "Mitä pinta-ala kertoo?": fy3-2-L1-04 (force–distance, work),
fy4-2-L1-07 (velocity–time, signed area, displacement), fy6-6-L2-09 (power–time, energy), fy6-9-L1-05 (current–time, charge); a final
transfer question on how the axes' quantities and units give the meaning of the area; negative values. Further candidates: Kulmakerroin
fysiikassa; Säilymislait; Kun suure kaksinkertaistuu; Fysiikan yleisimmät virhekäsitykset; Onko vastaukseni järkevä?; Matematiikka
fysiikassa; Kuvaajasta fysikaaliseen malliin; Mittausepävarmuus ja kokeellisuus; Sama ilmiö eri näkökulmista; Fysiikka arjessa.

## 8 Personalised spaced revision (medium to high)
Audit the card revision system and the FY9 coach first. Extend spaced retrieval to chapter exercises and objectives (for example 1, 3, 7,
14, 30 days, adapted from local data); "Tänään kannattaa kerrata" of about five minutes; no streaks, leaderboards, notifications or pressure.

## 9 Matriculation examination preparation
Audit FY9 first. Connect FY1–FY8 to exam skills (explaining, justifying equations, graphs, assumptions, experimental methods, uncertainty,
significant figures, calculations with units, plausibility, communication, common reasons for losing points). A compact "Miten tästä saisi
täydet pisteet?" on selected exercises (principle, assumptions, model, calculation, result with units, interpretation). Use official YTL
guidance; never invent grading criteria or present estimates as official.

## 10 Privacy and local data
Communicate on the homepage: "Maksuton. Ei kirjautumista. Ei mainoksia. Edistymisesi tallentuu omalle laitteellesi." (also English and
Selkeä suomi). Investigate a shared-device mode; "Delete all my learning data" (confirmation, what is deleted, optional backup first,
localStorage and IndexedDB, learning data apart from offline resources; distinct from the existing progress reset); data portability made
understandable (what is saved, where, what each file contains, transfer, what clearing browser data does). No server-side database or sync.

## 11–12 Mobile, accessibility, pedagogy
Evaluate at the supported widths including 360 px; touch, maths, graphs, simulation controls, keyboard, screen readers, contrast,
hierarchy, cognitive load, language switching, keeping the location, reduced motion; WCAG 2.2 AA; no unnecessary JavaScript dependencies.
Evaluate against retrieval, spacing, interleaving, worked examples, fading, predict–observe–explain, conceptual change, formative
assessment, cognitive load, metacognition, transfer, multiple representations. Keep the seven-stage structure.

## 13 Deliverables
A current-state audit (implemented, partially, planned, missing, requires correction, unnecessary; evidence from source, functions, pages
and browser; verified apart from assumed). B prioritised backlog with, per task: id, description, pedagogical justification, student
benefit, reuse, technical proposal, files, dependencies, implementation and content effort, translation, science, pedagogy and visual
review needs, tests, risks, acceptance criteria, priority; what can run in parallel. C wireframes for: homepage, search, exercise
translation, progressive feedback, interactive self-assessment, recommendations, learning paths, shared-device privacy controls.
D three-month roadmap (month 1 correctness and discoverability; 2 independent learning; 3 consolidation). E FY4 pilot specification with
examples in Finnish, English and Selkeä suomi, evaluation without student data, expansion to FY1–FY8. F critical evaluation: excessive
maintenance, limited value, what to simplify, reuse, conflicts with earlier decisions, the five best returns.

## 14 Philosophy
Incremental, no redesign; reusable shared components, structured data and automated validation; static hosting and no accounts. Guiding
question: "How does this help a student who is studying physics alone at nine in the evening, has misunderstood something and has nobody
available to ask?"
