VERDICT: PASS
CONTENT-HASH: 5564a6e61f2b3182

## Blocking

## Polish
- content/fi/FY5/fy5-13/inquiry.json:176 — Koe 2, which tests ennuste 2 and gates the Johtopäätös, is folded with the conclusion under the closed "Lisää tutkittavaa"; a student can easily skip both — add `"core": true` to `koe-2` so it stays in view.
- content/fi/FY5/fy5-13/inquiry.json:108 — the 150 Hz feedback is muddled ("kokonaislukukertoja ... joten ... parittomia kertoja") — "Putkeen on mahduttava pariton määrä aallonpituuden neljänneksiä, joten ominaistaajuudet ovat perustaajuuden parittomia kertoja: $100\,\text{Hz}$, $300\,\text{Hz}$, $500\,\text{Hz}$."
- content/fi/FY5/fy5-13/inquiry.json:81 — the feedback does not answer "if only the driving is stronger", and the sim cannot vary drive amplitude — add "Voimakkaampi heilutus kasvattaisi poikkeamaa kaikilla taajuuksilla samassa suhteessa, eikä huippujen paikka muuttuisi."
- content/fi/FY5/fy5-13/inquiry.json:76 — "puolet suurempi" can be read as double — "Taajuudella $150\,\text{Hz}$, joka on puolitoistakertainen."
- assets/sims/fy5/fy5-13/sim.js — at 390 px the vibrator is cut at the left edge and the $0{,}60\,\text{m}$ string fills only about a third of the width, so at three loops the S/K letters drop out (node dots remain) — fit the drawing to the canvas with a small left margin.

## Checked
- Path: retrieval, two predictions, resonance search, theory, staged example (seven stages), transfer, checks; prerequisites suffice, the opening question is answered, slot goals only.
- Both predictions can be refuted: peaks emerge at 100/200/300 Hz (string) and 100/300/500 Hz (closed pipe).
- Sim moved at 390 px (string 200/300 Hz, pipes): readout, nodes and graph make sense; variables locked per experiment.
- No answer shown before commitment (beige option highlight in captures is hover).
- Theory figures sit beside or under their text and are legible; pipe figure names air displacement.
- Käsitetehtävä distractors are real misconceptions with repairing feedback and distinct figures.
- Exit ticket tests nodes/antinodes and open versus closed pipe.
- Didgeridoo and pipe-wavelength solutions are complete; hints progressive.
- Workload fits one lesson (Koe 3, reflect, error item optional).
- Exercises not judged (reviewed apart).
