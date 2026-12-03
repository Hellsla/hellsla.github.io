VERDICT: PASS
CONTENT-HASH: a9b2752b24995173
Mode: audit (full)

## Blocking
None. No Critical issue found. The fi-easy text has the same inquiry, tasks, numbers and staged example as the Finnish lesson (checked against the packet); findings concern the S2 reading level (NOTES.md §12) and the physics design shared with the base lesson.

## Findings
- **Major** — `inquiry.json` exp-1 (shared with the base lesson): the isothermal "experiment" computes p from pV/T = vakio, so it cannot refute pred-1 or pred-3; the text says so (`calc`), but it is a confirmation of the program's arithmetic. Fix: a hit counter in the readout or a prediction-versus-syringe-data comparison before exp-1.
- **Minor** — `lesson.md` line 123 and line 234: "mittausepävarmuuden rajoissa" is not explained, and `johtopaatos` model answer uses "mittausepätarkkuuden" for the same idea. Fix: one term, explained once ("mittausten pieni hajonta").
- **Minor** — `inquiry.json` johtopaatos `model`: "hyperbelille" is not explained for an S2 reader. Fix: "kaarelle, jota sanotaan hyperbeliksi".
- **Minor** — `inquiry.json` `prior` item 3: "Ilman $\gamma = …$ vakiopaineessa" is a sentence fragment with no verb. Fix: "Ilman tilavuuden lämpötilakerroin vakiopaineessa on $\gamma = …$."
- **Minor** — `lesson.md` line 123 is a single paragraph of about 170 words (limit about 120) holding the procedure, the 1/V trick and the instruction to try the sim. Fix: split into three paragraphs.
- **Minor** — the isoterminen, isobaarinen and isokoorinen terms get their meaning only through use; for an S2 reader a one-line gloss on the prefixes (sama lämpötila, sama paine, sama tilavuus) at first use would help (line 105 gives this implicitly).

## Checked
- Simplified Finnish is used well: short sentences, "(suoran jyrkkyys)" and "(hiukkaset ovat kaukana toisistaan)" explained at first use.
- Worked example is staged in seven steps with units and a check.
- Case endings after number and unit are right (`$25\,\text{ml}$:ssa`, `$293\,\text{K}$:stä`, `$78\,\text{kPa}$:iin`).
- Wrong-option feedback repairs misconceptions; the numbers (1,07 l; 120 kPa; 160 kPa) are correct.
- `ruisku` data and its feedback are consistent (pV about 5040; the 30 ml row 5430).
- Exit ticket tests the core idea.
- I did not open the screenshots; the layout is the same as the Finnish page and was not judged here.

## Scores
- 2 Conceptual clarity: 4. Clear, but a few terms (hyperbeli, mittausepävarmuus) remain unexplained.
- 3 Pedagogical effectiveness: 4. Same strong chain; exp-1 circular.
- 4 Exercise quality (lesson-side): 4. Feedback repairs real errors.
- 5 YO readiness: 4. Careful about units and absolute pressure.
- 6 Experimental reasoning: 4. The model-versus-measurement distinction is explicit; the model computes the law.
