AUDIT (not a gate review). VERDICT: PASS
CONTENT-HASH: 2d8bc437a6bc72e9

## Blocking (Critical / Major)
- none

## Findings
- [Minor] solutions.md fy6-s1-graph (fig-2-390, stage-fy6-s1-390-3) — fitted line is solid from I=0,075 A to ~0,77 A, so it runs past the last data point (0,60 A) without a dashed extrapolation; only the stretch to the y-axis is dashed (svg lines 52–53 and aria-label say only "jatkettu katkoviivana pystyakselille"). Fix: dash the line beyond 0,60 A or end it at the last point.
- [Minor] tasks.json criteria + solutions.md (page-1280-6, stage-fy6-s2-390-9) — inline `\dfrac` in running text (s1b, s1d, s2a, s2c, s3 …) makes tall stacked fractions that push line spacing apart and, at 390 px, touch the previous line (s2a "I = E/R ratkaistuna…"). House rule: `\tfrac` inline. Fix: use `\tfrac` in inline sentences.
- [Minor] solutions.md fy6-s1 d) "Ryöminnän suuruus" (page-1280-6) — one paragraph of ~140 words with four ideas (definition, comparison with drift speed, new measurement, calculation). Fix: split into definition / numbers / worst-case estimate.
- [Minor] solutions.md s3 b) criteria "…$$aligned$$." and s3 d) (stage-fy6-s3, contact-3 #33–34) — a lone full stop/comma lands on its own line after a display block. Fix: put the sentence end inside the maths or drop it.
- [Minor] solutions.md fy6-s1 b) — Vastaus gives E ≈ 4,6 V (2 s.f.) while Sijoitus and the next part use 4,60 V; the justification covers only the reading precision. Fix: say once that 4,60 V is carried as an intermediate value.
- [Minor] fig-1/fig-3 circuit figures (fig-1-390, fig-3-390) — current arrows are purple (momentum colour in FY4); in a circuit it is neither v, a nor F, so it is harmless but not in the "one meaning each" list. Fix (optional): note the use in the figure notes. Lamp ratings (muted grey, ~11 px at 390) are small.
- [Minor] fy6-s2 d) task text — four requests in one sentence run; "Laske myös lamppujen jännite" comes last after the justification request. Fix: put the numeric asks first, justification last.

## Checked
top-1280, top-390, fig-1…fig-4-390 (circuit s1, graph, circuit s2, field s3), stage-fy6-s1-390-1 and -3, stage-fy6-s2-390-9, page-1280-6, contact-1 and contact-3 (contact-2, 4–11 not opened). Source read in full (tasks, solutions). No s4 figure (none needed).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
