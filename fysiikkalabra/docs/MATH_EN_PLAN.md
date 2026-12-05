# Upper-secondary mathematics in English (MAY, MAA, MAB): plan

The teacher asked on 2026-12-05: "suunnittele miten sivustolle kannattaa toteuttaa englanninkielinen lukiomatematiikka
may, mab ja maa". This file is the proposal. **Nothing here is approved and nothing is built before the teacher decides
the open questions at the end** (ROADMAP area D). It is not in the queue (`docs/tyojono.md`) or in the roadmap order yet.

## What it is
- The national LOPS 2019 mathematics modules, written in English as their only language at first: MAY1, MAA2–MAA12
  and MAB2–MAB9. Twenty modules, 40 credits (physics FY1–FY8 is 14).
- The same kind of chapter as in physics: the seven stages, a worked example in steps, an exercise bank on three
  levels with a complete solution for every task, module-end tasks and an example exam, three independent reviews
  before a page is published.
- Left out of the first round: Selkeä suomi, a Finnish version, concept cards, recorded read-aloud, booklets, the
  submission files and a revision coach. Each can be added later with the tools that exist.

| Module | Credits | Module | Credits | Module | Credits |
|---|---|---|---|---|---|
| MAY1 Numbers and equations | 2 | MAA7 Integral calculus | 2 | MAB2 Expressions and equations | 2 |
| MAA2 Functions and equations 1 | 3 | MAA8 Statistics and probability | 2 | MAB3 Geometry | 2 |
| MAA3 Geometry | 2 | MAA9 Economic mathematics | 1 | MAB4 Mathematical models | 2 |
| MAA4 Analytic geometry and vectors | 3 | MAA10 3D geometry | 2 | MAB5 Statistics and probability | 2 |
| MAA5 Functions and equations 2 | 2 | MAA11 Algorithms and number theory | 2 | MAB6 Basics of economic mathematics | 1 |
| MAA6 Derivative | 3 | MAA12 Analysis and continuous distribution | 2 | MAB7 Economic mathematics | 1 |
| | | | | MAB8 Mathematical analysis | 2 |
| | | | | MAB9 Statistical and probability distributions | 2 |

The names and credits above were written from memory. They, the goals and the central contents are taken from the
LOPS 2019 text itself when the modules are entered (step M0), never from this table and never from an agent.

## What the repository already gives
- **A course's id is its prefix.** `courses.LESSON_ID` already reads `may1-1`, `maa2-1`, `mab2-1` as MAY1, MAA2, MAB2;
  folders, pictures and simulations follow from the code.
- **English is a site language**: `lang/en.json` (decimal point, every interface text and stage name), the pages under
  `site/en/`, and all of FY1–FY8 translated and reviewed there.
- **A course written in English exists**: FY14 (`local-courses.json` `"language": "en"`); a page of another language
  says "This course is taught in English." and links to the English units.
- **The review system does not care about the subject**: content hashes, three reviews, carry rules, CI scope.
- **The science reviewer's brief already covers mathematics**, and `answers.py` computes every answer, which suits
  mathematics better than physics: an exact answer can be verified, not only recomputed.

## What does not fit as it is
1. **Finnish is the source language everywhere.** `courses.SOURCE_LANG = "fi"` is assumed in about seventeen scripts
   (`check_i18n.py`, `review_packet.py`, `needs.py`, `reviews.py`, `concept_cards.py`, …); the text rules of
   `lint_lesson.py`, `check_solutions.py` and `objectives.py` and the reference lesson `content/_gold/` are Finnish only.
2. **`curriculum.json` is physics.** Its `_source` is the physics material, and several lists name FY1–FY8 by hand
   (`build.py`: `SUBMISSION_CHAPTER`, `SELF_ASSESS_COURSES`, `COURSE_FILE`; `courses.codes()` means "every national
   module" on the front page, in the coverage reports, the formula names and the exercise bank).
3. **The solution form is a physics form**: units, conversions, significant figures, a physical reasonableness check.
4. **Answer checks are numeric with a tolerance** (plus choice, true-or-false, ordering). Mathematics needs exact
   answers: a fraction, several roots, an interval, a point, an expression.
5. **Physics rules that would misfire**: MAFY formula names, the physics guardrails and phrase list, force diagrams,
   the competence list (`competencies.json` has `experiment`), `exercise_levels` written for calculation tasks.
6. **Simulations are bespoke, one per chapter.** Mathematics needs many small graph applets of the same few kinds.

## Recommended design
### 1. English is the modules' source language (no Finnish original)
A module gets `"language": "en"` in `curriculum.json`, the field FY14 already uses, and the scripts ask the course for
its source language instead of the constant. The chapters live in `content/en/MAA2/maa2-1/` and are published at
`site/en/maa2-1.html`; the Finnish front page lists the module with the existing English-language note and links there.
A Finnish version later is an ordinary translation in the other direction (`"translations": ["fi"]`), with the tools
FY9 uses. Writing Finnish first and translating would need no script change, but it doubles the writing and the
reviews for a version nobody asked for.

### 2. One curriculum file, a subject per module
The mathematics modules go into `curriculum.json` with `"subject": "matematiikka"` (physics is the default) and their
own `_source`; `courses.codes(subject)` replaces the hand-written lists. The front page and the menu group the modules
by subject. `local-courses.json` is not used: these are national modules with national goals.

### 3. The chapter keeps its seven stages; the content of each is mathematical
| Stage | In a mathematics chapter |
|---|---|
| Pohdinta / Ennusta | a situation or a pattern, a retrieval of the earlier skill, a committed conjecture ("which graph", "how many roots") |
| Tutki | the evidence that fits: a table of values, a graph applet, cases to sort, a figure to measure; an applet only when moving it shows something |
| Teoria | definition, the rule with its conditions, why it holds (a short justification or proof where the module asks for one), a figure |
| Esimerkit | a worked example in steps; a second one with software where the module names software |
| Tehtävät | the three levels: 1 one technique, 2 two steps or a choice of method, 3 reasoning, proof, modelling, matriculation style |
| Testaa ja arvioi | concept check, calculation check, explanation check, exit ticket |

**Solution form** (a mathematics profile of `check_solutions.py`): (1) what is given and asked; (2) the idea and why it
applies; (3) the working line by line, each step justified, exact values kept; (4) conditions checked (domain, the
roots that are rejected); (5) the answer in exact form, a decimal only when the task asks, to the stated accuracy;
(6) a check (substitution, a graph, an estimate). A "show that" task has its own form: claim, argument, conclusion.

**Notation**: the notation of the Finnish matriculation exam and formula tables in English prose, written down once in
`docs/math-guardrails.md` (the counterpart of `physics-guardrails.md`: intervals, logarithms, number sets, vectors
with the overline the site already enforces, degrees and radians, rounding). The developer and science-reviewer
packets carry it. Every key term is given once with its Finnish name, in the chapter's key-concepts list (the fi-easy
`key_concepts` mechanism) and in `glossary.json`, because the tables and, as far as I know, the exam are not in
English.

### 4. Exact answers
`answers.py` uses exact arithmetic (`fractions`, and `sympy` added to `requirements-ci.txt`) and, beyond computing
each answer, verifies it (substitutes the roots, differentiates the antiderivative). In the browser, new answer types
beside `numeric`: a fraction or integer, a set of values in any order, an interval, a point. No expression input in the
first round: tasks whose answer is an expression are written as choice or "Olen tehnyt ratkaisun" tasks. An
expression check (comparing values at sample points, no library) is added only if the pilot shows the need.

### 5. A small graph kit, not a simulation per chapter
One shared component in `assets/shared/` (function graph with parameters, points and tangents, area under a curve, unit
circle, distribution) that a chapter configures from `meta.json`; a bespoke applet only where the kit cannot show the
idea. Static graphs come from `figures.py` helpers in the existing figure palette. No embedded GeoGebra (the site
works offline and loads nothing from outside); the software the modules require is taught in guides of the TVT kind.

### 6. MAA and MAB are separate chapters with shared parts
MAB2, MAB3, MAB5, MAB7 and MAB8 overlap MAA modules, but depth and audience differ, and a lesson id belongs to one
course. The texts are written separately; figures, applets and glossary terms are shared, and the MAB chapter's packet
names the MAA chapter to adapt from. MAY1 is common and is written once.

### 7. No new agents or commands
`/new-course`, `/lesson`, `/exercises`, `/practice`, `/exam` and the four agents stay; the packet (`review_packet.py`)
chooses the subject's rules. Model routing as in `.claude/commands/lesson.md` (Sonnet workers, Opus science review).

## Order of work
| Step | What | Files | Stops for the teacher |
|---|---|---|---|
| M0 | The LOPS 2019 mathematics text (Finnish original and the Finnish National Agency for Education's English translation) into `docs/lops2019/`; the teacher's decisions below recorded | docs only | yes |
| M1 | Subject and source language: `curriculum.json` fields, `courses.py`, the hand-written FY lists, the scripts that assume Finnish; front page grouped by subject. MAY1 entered with goals, no chapters. Physics pages must come out byte for byte the same | shared, alone | front-page texts |
| M2 | English mathematics authoring profile: lint, solution and objective rules, `docs/math-guardrails.md`, packets, the mathematics competence list, an English reference chapter | shared, alone | the reference chapter |
| M3 | Exact answer types: schema, page component, `answers.py` helpers, tests | shared, alone | no |
| M4 | Graph kit and figure helpers | shared, alone | its look, on one page |
| P | Pilot: three chapters through `/lesson`: `may1-1` (the model chapter), one with the graph kit, one MAA chapter with a proof | content | yes: the form is fixed here |
| C1 | MAY1 complete, its module-end tasks and example exam | content | per module, by merging |
| C2… | Then module by module in teaching order; a MAA and a MAB module may run at the same time (different courses), two modules of the same syllabus one after another | content | per module |

M1–M4 are shared-file changes: each runs alone and merges first (root `CLAUDE.md` rule 3), so the coordinator fits them
between the shared items already queued. Content workers count against the limit of five.

## Size
- At the physics density (8 chapters per credit) 40 credits is about 320 chapters; FY1–FY8 is 113.
- The recorded agent cost of a Finnish physics chapter (`review/usage.tsv`, 97 chapters, every round so far) has a
  median of about 14 USD and a mean of about 19 USD, without the orchestrating session. A mathematics chapter should
  cost less (fewer bespoke simulations, more that a script can verify), but that is an expectation, not a measurement;
  the pilot measures it.
- The binding limit is the teacher's time: every figure and every publication is the teacher's approval. That is the
  reason for a pilot and for building in the order the modules are taught, not all syllabuses at once.

## Open questions for the teacher
1. **Language**: English only (recommended), or Finnish first with English as its translation?
2. **Who it is for**: students who study mathematics in English at the school, or English as an extra for everyone?
   It decides how much Finnish terminology a chapter carries.
3. **Notation**: the Finnish exam's notation in English prose (recommended), or international notation?
4. **Chapters per module**: 8 per credit as in physics, or fewer and longer? The lesson slots come from the teacher.
5. **Order**: MAY1 first, then MAA2 and MAB2 side by side (recommended), or one syllabus to the end first?
6. **Front page**: mathematics as its own group on the same site, with which heading texts (new interface text needs
   permission)?
7. **Place in the roadmap**: before or after the booklets (step 16) and the items still open before them?
8. **GeoGebra and other software**: no embeds, guides only (recommended)?
