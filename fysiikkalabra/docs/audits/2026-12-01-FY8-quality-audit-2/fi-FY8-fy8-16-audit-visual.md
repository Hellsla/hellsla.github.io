# Visual audit: fy8-16 Maailmankaikkeuden kehitys (fi), 2026-12-01

## Lesson (content hash 654af870bbc83a6b at start and end; full audit, round 1)

### Blocking (Critical/Major)
None found.

### Findings
- [Minor] lesson.md `### Ensimmäiset ytimet`, capture `fy8-16-theory-1280-2`: the aikajana figure floats right beside the "Yhden hypoteesin..." paragraph, and the next heading is left standing about 100 px above its text with a tall empty gap beside the figure. Evidence: heading at y≈567, text only from y≈681. Fix in the shared float/clear rule, not per lesson.
- [Minor] lesson.md pysahdy (Hubblen vakio, b) and figure `hubble` (`fig-8-390`): the figure's dashed guide lines mark exactly 14 000 km/s and 200 Mpc, the answer of the b) check beside it. The student sees the answer before acting. Move the guide to another point or remove it.
- [Minor] lesson.md "Kosminen taustasäteily": "kosmisena mikroaaltotaustana" next to the glossary term "kosminen taustasäteily" is a second name for the same thing; use the glossary term. "Fotonit olivat aiemmin sironneet ... Sironnan harveneminen..." repeats the scattering idea twice in one paragraph.
- [Minor] figure `alkuaineet` (`fig-5-390`): the orange label "fuusio tähdissä" sits very close to the low-A data points; cramped at 390 px. Move the label right or down.
- [Minor] sim (`sim-390`): the "1" label of the plotted galaxy touches the ring, and the "Galaksi" select and the "Suoran kulmakerroin H0" slider label are tight on one row at 390 px. Usable.

### Checked
top-390, intro-1280, fig-1 to fig-9 and fig-11 at 390 px, example-390-1, sim-390, sim-1280, theory-1280-2. Not opened one by one: the later stage captures at 390 px and the opened-state captures (the deterministic layout checks passed in every state; relying on them).

### Scores
Dimension 7 (illustrations) 4 · Dimension 8 (typography) 5 · Dimension 9 (Finnish) 4 · Dimension 10 (accessibility, responsive) 4

---

## Exercise set (content hash e67d3a96cd21c869 at start and end)

### Blocking (Critical/Major)
None found.

### Findings
- [Minor] exercises.json `fy8-16-L2-06`, capture `open-exercises-L2-1280-5`: the student's quote is opened with a straight `"` and its closing `.”` falls alone on a line below the display chain, so the quotation reads as broken. Use Finnish quotes ”…” and keep the chain's closing in the same sentence (for example the chain's result followed by the question, closing the quote before the chain's end).
- [Minor] exercises.json `fy8-16-L1-05`, `L2-02`: units "10⁻³ eV" and "10⁹ a" are plain Unicode in the `unit` field; the task text asks for the unit in LaTeX. The field is shown beside the answer box only; confirm that it renders consistently with the maths elsewhere (captures show upright text, acceptable).
- [Minor] `fy8-16/hubble-t` (`fig-9-390`, `fig-11-390`): the figure is clear (axes with units, ticks every 50 Mpc and 3000 km/s, grid, markers distinct from the line). The grid point through which the line passes is not marked, as the task asks the student to find it; fine. The description gives the same information.

### Checked
open-exercises-1280-1 (level 1, solution layout), open-exercises-L2-1280-5 (L2-06) and -8 (L2-08), open-exercises-L3-1280-6 (L3-04 and the start of L3-05), fig-9-390 and fig-11-390. The remaining level 1–3 captures were not opened; the deterministic layout checks cover them.

### Scores
Dimension 7 (illustrations) 4 · Dimension 8 (typography) 5 · Dimension 9 (Finnish) 4 · Dimension 10 (accessibility, responsive) 4
