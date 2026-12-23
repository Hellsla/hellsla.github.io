# Review packet: TSC Mission Log rows and wrap-up questions (work queue 98.15)

Built pages are in site/ (transatlantic-lesson-N.html, transatlantic-mission-log.html); sources jaksot/transatlantic/lessons/.
English only (British), students 16-19, non-native speakers, 75-minute lessons. Brief section 17
(docs/briefs/tsc-pedagoginen-kehitys-2026-12-16.md): printable, no login, no data collection; lesson-specific questions; one entry
about 3-5 minutes; no writing the same answer twice; document first plan, measurements, international feedback, prototype changes,
personal learning. The change is a delta: judge only the new rows and the three changed questions below and how they fit their
lessons (check the row's claim about what the student has produced by that point against the lesson). Lesson 14 is out of scope.
Screenshots (390 and 1280 px, print in black and white) are in this folder.

## Uudet ja muutetut tekstit (vanha → uusi)

### Uudet rivit (otsikko "Add this to your Mission Log" ja linkki "Open the Mission Log" ovat valmiita käyttöliittymätekstejä)
| Oppitunti | Teksti |
|---|---|
| 1 | Keep your introduction sentences and your research question for your first entry. |
| 2 | Measurement results for your entry: your cooling graph and your claim. |
| 3 | Results for your entry: your orbit table and your claim about the image pair. |
| 4 | Partner contact: keep your introduction card with your two questions. Add the answers when you get them. |
| 5 | Keep your test log: it is the evidence for this lesson's entry. |
| 6 | Your first plan: keep your proposal and the feedback that you got on it. |
| 7 | Your first prototype: a photo or sketch of what you built and your first result with its unit, or where the check failed. |
| 8 | Measurements and partner contact: your test record and the question you wrote for your partner team. |
| 9 | Measurement results for your entry: your table and your graph, with units. |
| 10 | Evidence for your entry: your energy budget table and why you gave some systems more than their minimum. |
| 11 | Evidence for your entry: your Innovation Canvas and cost table. Mark what is still a guess. |
| 12 | Prototype changes: your before-and-after table and a picture of each version (objects only, no people). |
| 13 | Feedback for your entry: the peer review that you got and your section as you changed it after the review. |
| 15 | Feedback for your entry: one comment from your partner or reader. If it has not arrived yet, add it later. |
| 16 | When you get a question about your work, note it and your answer for your final entry. |

### Wrap-up-kysymykset
- L8: What was the biggest failure, and what did we change? One sentence with “because”. → What was the biggest failure, what did we change, and what was my part? One or two sentences, with “because”.
- L12: Did the change help the user, what did it cost and what do we do next? One or two sentences. → Did the change help the user, what did it cost, and what would I do differently next time? One or two sentences.
- L16: What did we learn about our own work from the questions and the feedback? One or two sentences. → What did we learn about our own work from the questions and the feedback, and what did we learn from another team? Two sentences.

### Vain avainmerkinnät vaaditaan (päätös 7 / B 542; ei vielä mainissa tätä kirjoitettaessa)
Arvosanasta ei puhuta opiskelijalle.
- Mission Control -kortti: What to write down after each lesson, ready to print. → What to write down, and after which lessons, ready to print.
- Mission Log, How to use it: After each lesson, write the entry for that lesson while it is fresh. → The key entries are those after Lessons 7, 8 and 12 and your final entry in Lesson 16: always write them, while the work is fresh. The other entries are optional, even if the end of a lesson tells you to write one.
- Mission Log, Your entries: One entry for each lesson. Date, what you did, what you learned and your evidence. → Date, what you did, what you learned and your evidence. Write the entries for Lessons 7, 8, 12 and 16; the others are optional.
- L7 wrap-upin otsikko: Wrap-up: Mission Log entry 1 → Wrap-up: Mission Log entry
- L7 wrap-up: Write your first Mission Log entry in your notebook. → Write your Mission Log entry in your notebook. (L1 sanoo jo "first entry".)

## Katselmoinnit (commit 6a7e8c0a, korjaukset sen jälkeen)
Tiede PASS, pedagogiikka PASS, ulkoasu FAIL (2 P1: L1- ja L4-rivi pyysivät jotain, mitä ei vielä ollut). Korjattu: L1-rivi siirretty haasteen jälkeen, L4, L5, L6, L7, L8, L10, L12, L13, L15 ja L16 sanamuodot, L8:n kysymys.
Avoin P2 (jaettu, ei tässä PR:ssä): `templates/site.css` `.ml-add` on 1280 px:llä noin 1090 px leveä, lukupalsta 700 px. Tulostuksen viimeiselle sivulle jää pelkkä alatunnisteen logo.
