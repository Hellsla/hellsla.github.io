VERDICT: PASS
CONTENT-HASH: 2e28ff7a0d878d83

## Blocking
(none)

## Polish
- lesson.md:124 (Röntgensäteily syntyy) and :170 (PET, "Potilasta ympäröi ilmaisinrengas") — both paragraphs are about 150-170 words, over the 120-word guide; each holds two ideas (röntgen/gamma naming; PET timing/image formation) — split at "Röntgen- ja gammafotoni" and at "Koska positroni kulkee".
- inquiry.json ennuste-3 `pending` — says "Teoriatiivistelmän kohdan Sädehoito"; the stage is now called Teoria and the section is under Ydinajatus — write "Teoria-vaiheen kohdan *Sädehoito*".
- inquiry.json tarkistus-3 prompt — "vaikka röntgenkuvatun potilaan vieressä voi olla heti kuvauksen jälkeen" has no subject; "kaksi muuta keinoa" is ambiguous, since distance is already the staying-away. Fix: "vaikka hoitaja voi olla heti kuvauksen jälkeen röntgenkuvatun potilaan vieressä. Kerro ajan ja suojan vaikutus annokseen ja miksi …".
- inquiry.json tarkistus-1 — the correct option is the longest and the only one hedged ("mutta vähentää ... pieneksi"); the distractors are short and absolute. Lengthen the distractors to match.
- Goal 3 (sädehoito) is practised only by ennuste-3 and the exercises; no activity lets the student act on the multi-beam dose (for example adding up beam doses on the figure). A small task would match the weight of the topic. The lesson is wide (röntgen, TT, SPECT, PET, sädehoito, industry, safety); an hour is tight, so keep the optional items optional.

## Checked
- Learning path: the prerequisite (annos, suojautuminen) is retrieved, the hook question is answered only after the commitments, and the slot's goals are covered.
- Predictions 1 and 2 can be refuted by koe-1: N=20 gives 4,0 cm, so the "kaksi riittää" option fails; each option's feedback cites model values and names the misconception.
- Experiment setup is sound: target and detection are locked, only N varies, min 3, and the sim output is called model values. The sim readout and controls at 390 and 1280 px are understandable and the text sits behind its boxes.
- The röntgen interpret task works from a data table; I recomputed the 20 cm percentages and the distractors address real misconceptions.
- Explain criteria are observable and match the prompts (johtopäätös, tarkistus-3). Exit ticket 2 questions fit the core ideas.
- The example is staged in seven steps; the error-spotting item (adding instead of multiplying) targets the real mistake. The siirto solution (772 MBq, three figures) is now consistent.
- Figures: sim-based figures have descriptions that give a reader the data without the answer; layout checks passed.
- Finnish reads well with correct case endings after number+unit.
- The content hash was the same at start and end (2e28ff7a0d878d83). The packet I was first given was stale (1fdca860…), so I regenerated it and judged the current text.
