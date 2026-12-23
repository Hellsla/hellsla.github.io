VERDICT: PASS
CONTENT-HASH: fda5f071b98d91d9

## Blocking
None.

## Polish
- `inquiry.json:15`: the opening question already states that the pressure rises, which weakens the "Paine pysyy samana" option of Ennuste 1. Fix: "Mitä renkaan sisällä olevalle ilmalle tapahtuu, kun se lämpenee, ja miksi rengas silloin tuntuu kovemmalta?"
- `inquiry.json:109`: a prediction refers to evidence not yet seen. Fix: "Kenen selitystä odotat kokeen 1 tukevan?"
- `inquiry.json:118`: constant particle size is a model assumption, so experiment 1 cannot by itself refute Aino. Fix: "Mallissa hiukkasten koko on oletettu vakioksi, ja silti paine kasvaa pelkän nopeuden muutoksen vuoksi. Kaasun hiukkaset eivät todellisuudessakaan laajene lämmetessään."
- `inquiry.json:135`: no task uses the speed histogram. Fix: add "Katso myös, miten nopeusjakauma ja keskinopeus muuttuvat lämpötilan mukana."
- `lesson.md:105`: the figure in step 1 of the example already shows p = 0 at −270 °C. Fix: move it to the "Tulos" step, or show only the measured points in step 1.

## Checked
- Path: phenomenon, predictions, experiment, conclusion, theory, example, checks; the tyre question is answered and the slot goals are covered, no more.
- Experiment 1 records measured pressure from hits and mean speed, so it separates a factor 2 from 1.41; volume is locked.
- Simulation captures at 390 and 1280 px: controls, readout, histogram and locked slider understandable; settling state shown as text.
- Theory figures sit with their paragraphs and are legible on a phone; the example is staged in seven steps.
- Transfer and check items use misconception-based distractors with repairing feedback; the exit ticket tests the core idea.
- Core workload fits one lesson (secondary items optional).
- Simulation not moved by hand (no Playwright here); judged from captures and the passed tests.
