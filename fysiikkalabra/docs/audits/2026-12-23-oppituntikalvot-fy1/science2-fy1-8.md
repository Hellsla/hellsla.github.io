VERDICT: FAIL

# Science review 2: slide deck fy1-8 (all 16 rendered slides, new figures)

## Must fix
1. Slides 4 `hypoteesi`, 5 `pysahdy-hyp` and 16 `virhekasitys` (figures `hypothesis` and `mismatch`): the axes carry numbers (2, 4 and 1, 2) but the labels are only `t` and `s`, without units. In both `_Ax` calls write `r"t\ (\text{s})"` and `r"s\ (\text{m})"`, as in the figure `uncertainty`. The line is then v = 0,5 m/s, a sensible toy car.
2. Slide 11 `pysahdy-eps` (figure `uncertainty`): the slide asks for a relative uncertainty of at most 2,0 % (answer t ≥ 10 s), but the green area marks ε ≤ 5 %, t ≥ 4 s and has no label. It suggests that 4 s is enough. Draw a variant for this slide: green area from t = 10 s, ε from 0 to 2 %, with the label `\varepsilon \le 2{,}0\,\%`, and only the point (10 s; 2,0 %). That figure shows the answer, so reveal it with the answer (or leave the figure out).

## Polish
3. Slide 10 `epavarmuus`: the green area has no label here either (it is correct). Add the chapter's label `\varepsilon \le 5\,\%`.
4. Slides 12 `esim1` and 13 `ratk1` (figure `setup`): "matka s: muutettava" belongs to slide 6. In the example s is the unknown. Use a variant with the labels "matka s_min = ?" and "Δt = 0,2 s", v = 0,42 m/s.
5. Slide 6 `muuttujat`: "tekijä valitsee arvot" comes right after "suure tai tekijä", where "tekijä" means a factor. Write "**Muutettava:** kokeen tekijä valitsee arvot (matka $s$)."
6. Slide 9 `poytakirja` (figure `notebook`): the aria-label promises a remark ("huomio"), but the table has no such column. Write "Mittauspöytäkirjan taulukko: matka ja kolme mitattua aikaa.", or add the chapter's column "huomio" ("vaikea ajoittaa" on the 0,50 m row).
7. Slide 14 `raportti`: the first line does not say what makes repeating possible. Write "Raportin perusteella toinen voi toistaa tutkimuksen ja arvioida johtopäätöksen."
8. Slide 2 `herate` (figure `title`): the floor lines run past both edges of the picture onto the white slide. Clip the inner svg to the picture (`overflow="hidden"` on the outer svg). Slide 1 is not affected.
9. Slides 4, 5 and 16: a vertical grid line runs through the labels "s = vt" and "ennuste". Give them the white background used in `uncertainty`.

## Checked
- Recomputed: 0,2 s/0,050 = 4 s; 0,2 s/0,020 = 10 s; 0,42 m/s · 4 s = 1,68 m, rounded up to 1,7 m; notes 0,50 m/(0,42 m/s) = 1,19 s and 0,2/1,19 = 16,8 %, about 17 %.
- `uncertainty`: the curve is 20/t in per cent; (1; 20), (4; 5,0) and (10; 2,0) lie on it.
- `hypothesis`: the line goes through the origin, (2; 1) and (4; 2), so doubling s doubles t. `mismatch`: the points curve upwards and clearly miss the prediction, as the slide says.
- `setup`: the dimension line runs from the start line to the finish line; v points in the direction of motion.
- `notebook` equals the chapter's table. `cycle`, `checklist`, `report` and `battery` agree with their slides and the chapter.
- Definitions, the fair test, the LIGO caption and the misconception agree with the chapter. No label is cut off.
