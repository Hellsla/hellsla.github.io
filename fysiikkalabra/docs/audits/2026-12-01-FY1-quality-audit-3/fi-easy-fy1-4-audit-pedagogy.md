VERDICT: PASS
CONTENT-HASH: 12818391684b0010

(Quality audit, fi-easy fy1-4, lesson only. Hash unchanged at start and end.)

## Blocking
None.

## Polish
1. **Major** — lesson.md "Lineaarinen malli", 1st paragraph (S2, NOTES §12.3) — one dense paragraph (~110 words) stacks fysikaalinen / graafinen / matemaattinen / kvantitatiivinen malli; "kvantitatiivinen", "origo", "systemaattisesti", "kaareutua", "kumoavat" are never explained in the sentence — split into two paragraphs; "kvantitatiivinen eli lukuarvoja antava", "origo eli piste (0; 0)", "kaareutua eli taipua käyräksi".
2. **Major** — lesson.md Esimerkki and Ydinajatus — the goal "suoran sovittaminen" is never shown as a procedure. The example gives the line ready-drawn; theory says "keskeltä" but not how to place the ruler (e.g. through the middle of the points, balanced above and below). Only the sim sliders and L2 paper tasks practise it — add one stage or a sentence on how to place the line before reading A and B.
3. **Minor** — inquiry.json `ennuste-1` — the prompt gives six numbers but no graph, and the correct option is longest and the only nuanced one; the other two are straw options after the hook. Weak to argue about — show the points as a scatter without the line, or make a wrong option more tempting (line through the last point, or through the first and last points).
4. **Minor** — inquiry.json `koe-1…3` — students minimise a number d (RMS), but theory and `pysahdy` speak of "ylä- ja alapuolen poikkeamat kumoavat toisensa" and never name d; the link between "suora keskeltä" and d is left to the closed Laskennan selitys — one sentence in the reflect prompt (`pohdi`) tying d to "lähellä kaikkia pisteitä".
5. **Minor** — lesson.md Esimerkki stage 4 — the kelvin remark is outside FY1 and adds load for S2 — drop it. Also `ennuste-2`, wrong option 3 feedback is a long calculation (63 g vs experiment 61 g) — shorten.

## Checked
- Path: hook → retrieval → 2 predictions → 3 experiments → conclusion; opening question answered in the theory and `pohdi`.
- Experiments can refute their predictions (d ≈ 0,12 m vs 0,44 m; m = 0 g gives d ≈ 61 g); variables locked correctly; koe-3 shows a pattern for a model that fails.
- Workload fits one lesson: retrieval, siirto, reflect, tarkistus-3 optional.
- Figures: scatter, slope, kettle, cyclist legible at 390 px; descriptions give data, not the answer. Sim readable at 390 and 1280 px (controls, closed boxes).
- Staged example has seven stages, symbolic first, sensible check.
- Checks and distractors are misconception-based; feedback repairs. Exit ticket tests b and k.
- key_concepts: 4 terms, plain.

## Scores
- Conceptual clarity (2): 4 — core idea, figure and misconceptions are good; S2 term load in one paragraph and fitting by eye is unshown (Major 1, 2).
- Pedagogical effectiveness (3): 4 — real inquiry with refutable predictions; ennuste-1 is easy to guess (Minor 3).
- Exercise quality (4): not judged here (own report).
- YO readiness (5): 4 — the siirto, cyclist and check tasks need transfer; graph and communication are well covered.
- Experimental reasoning (6): 4 — labelled example data, controlled variables, model validity; uncertainty is only handled in the L3 exercises.
