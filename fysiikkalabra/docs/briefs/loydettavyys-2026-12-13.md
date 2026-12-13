# Toimeksianto: löydettävyys ja itsenäinen opiskelu (opettaja 2026-12-13)

Tallennettu sellaisenaan (rakenteeltaan tiivistettynä, kaikki vaatimukset mukana) työjonon kohtaa 86 varten.

**Goal:** existing resources easier to discover, navigate and use independently; student arrives with a specific physics difficulty, understands the phenomenon, practises it, leaves knowing what to study next. Preserve visual identity, pedagogy, Finnish terminology, architecture. Reuse existing functionality; inspect build system, shared components, lessons, simulations, exercise validation, self-assessment, data structures.

## 1 Global search
From homepage and main nav; placeholder "Hae aihetta, käsitettä tai kaavaa…"; covers FY1–FY8 modules, chapters, concepts/terminology, formulas and quantities, simulations, worked examples, exercises, FY9 YO preparation, Käsitetakomo; index generated automatically at build from existing content; Finnish inflections, synonyms, partial matches, symbols, common typos where practical; e.g. "paine" → "FY3 · Paine ja hydrostaattinen paine / Tutki · Teoria · Esimerkit · Tehtävät", each action links directly to the lesson section; instant client-side, keyboard navigation, accessible results, mobile-friendly, relevant results over incidental mentions, no external services, no manually maintained duplicate content, existing language versions.
Homepage resource shortcuts: Simulaatiot, Kaavat, Käsitetakomo, YO-kertaus. "Jatka siitä, mihin jäit": remembers last visited lesson and stage locally. Integrate into existing homepage design without replacing its concept or interactive elements (huom: etusivun uudistus 85.2 on käynnissä).

## 2 Simulation gallery /simulaatiot
Card with visual preview from the actual simulation, title, module and chapter, short experimental question, launch button, link to lesson, full-screen option (e.g. "Hydrostaattinen paine / FY3 · Paine ja hydrostaattinen paine / 'Miten syvyys vaikuttaa paineeseen?' [Avaa simulaatio][Koko näyttö][Siirry lukuun]"); generate lightweight static preview images from the real simulations; never load dozens of running simulations; filter by module and topic plus search field; useful for students and for teachers demonstrating; full-screen prioritises the simulation, keeps essential controls, obvious exit.

## 3 Misconception-specific exercise feedback
Help students correct own reasoning, keep chance to solve independently. Example FY3: F = 720 N, A = 0,30 m², correct p = 2400 Pa; if 216 Pa (multiplied instead of divided) give conceptual hint "Mieti, mitä paineelle tapahtuu, kun sama voima jakautuu suuremmalle pinta-alalle. Pitäisikö paineen kasvaa vai pienentyä?" instead of only "Ei aivan. Yritä uudelleen."
Reusable deterministic misconception recognition: multiplication instead of division, division instead of multiplication, wrong unit conversions, missing powers or square roots, wrong signs/directions, confusion between related quantities, wrong proportional reasoning, formula rearrangement mistakes, order-of-magnitude errors.
Progressive hints: 1st unsuccessful attempt conceptual question; further attempts more specific; additional support guidance to principle/formula/worked example. Preserve solution reveal rules; no premature numeric answer; diagnose only with sufficient evidence (several possible causes → general hint); use existing exercise parameters dynamically (randomised exercises); shared system extensible across modules; start with representative FY1–FY8 exercises and expand where structures support reliable recognition.

## 4 Self-assessment → further practice
After choosing a level show a suggested next step: Harjoittelen vielä → revisit simulation/phenomenon; Osaan osittain → guided worked example; Osaan → independent exercise; Osaan opettaa → challenging transfer problem; Ei vielä → theory/prerequisite. Use existing categories, terminology, colours. Shown directly below the learning objective, e.g. "OSAA(N) OSITTAIN / Paineen laskeminen / 'Olet jo päässyt alkuun. Harjoittele seuraavaksi, miten pinta-ala vaikuttaa paineeseen.' [Katso ohjattu esimerkki →][Harjoittele tehtävällä →]"; natural encouraging Finnish; specific to the objective, not chapter start. Reuse FY9 Valmentaja concepts/infrastructure. Scalable mapping learning objectives ↔ theory sections, simulations, worked examples, basic/independent/transfer exercises; use existing metadata; fallback without inventing content or broken links; recommendations optional; confidence is not proof of mastery; preserve assessment history, progress tracking, data export.

## 5 Mobile usability review
- **A self-assessment controls**: replace colour-only rectangles with labelled accessible controls; responsive two-column where appropriate; all five options understandable without colour; test 320, 360, 390, 430; Finnish labels visible, comfortable touch targets, obvious selected state, no overflow, existing colours keep meaning, screen readers announce selection.
- **B navigation within long lessons**: preserve seven-stage structure; compact persistent navigation: sticky current-stage indicator, compact expandable stage menu, previous/next stage, active section, remember position; not consuming vertical space or covering content; existing stage names and logic.
- **C module pages**: file management, import, export and admin controls into compact labelled menu; learning content first; all functionality preserved, essential controls discoverable.
- **D mobile simulations**: instructions, simulation, parameters, results, record buttons, tables: experiment without repeated scrolling; responsive layouts and collapsible sections; preserve accuracy, scale, aspect ratios, behaviour; portrait and landscape.

## Design constraints
Preserve warm cream, forest green, accent colours, typography, illustrations, component styles, spacing; reuse CSS variables/components; no new identity, component library, unrelated homepage redesign; no decorative elements, gamification, badges, streaks, leaderboards, distracting animation; calm academic.

## Technical
Respect architecture, modify sources and generators not output, lightweight native browser features, no unnecessary dependencies, preserve deployment/build, URLs and deep links, student data and localStorage compatibility, fi/en support, semantic accessible HTML, performance on older mobiles, no analytics/tracking/backends, do not overwrite unrelated work.

## Priorities
1 search and shortcuts; 2 mobile self-assessment labels; 3 mobile lesson navigation; 4 visual simulation gallery; 5 misconception feedback; 6 self-assessment → targeted resources; 7 broader adaptive practice FY1–FY8; complete and verify each phase before the next.

## Testing
Existing build/tests; browser automation across FY1–FY8 and FY9 at 320x568, 360x800, 390x844, 430x932, 768x1024, 1366x768, 1920x1080; verify search relevance and links, keyboard nav, touch, previews and launch, full-screen, correct/incorrect answers, misconception detection, progressive hints, self-assessment recommendations, progress persistence, import/export, fi/en layouts, overflow, accessibility, console errors, broken links; before/after screenshots.

## Final deliverable
Summary, main files/generators, screenshots, test results, extent of misconception coverage and objective-recommendation coverage, limitations/manual pedagogical review; honest about incomplete coverage. Final roadmap reconciliation: already available / improved / roadmap items advanced / completed and verified / genuinely new / duplicate development avoided / unfinished / deferred and why / next priorities; keep repository, documentation and roadmap consistent.
