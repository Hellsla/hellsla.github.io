VERDICT: FAIL

# Science review 2: slide deck fy1-3 (all 15 rendered slides, new figures included)

The slide texts and calculations are correct. The four must-fix items are in the newly added figures.

## Must fix
1. **`toistettavuus` (slide 7), figure `targets`.** "tarkka" is used for "results close together". The slide and the chapter call this *toistettava*; "tarkka" normally also implies closeness to the true value, so "tarkka, sivussa" contradicts itself. Replace the four labels, in drawing order:
   - "tarkka ja oikea" → "toistettava ja oikea"
   - "tarkka, sivussa" → "toistettava, ei oikea"
   - "hajanainen, oikea" → "oikea, ei toistettava"
   - "hajanainen, sivussa" → "ei kumpaakaan"

   The new labels are slightly longer: check the fit (size 28 if needed).
2. **`pyoristys` (slide 13), figure `half-step`.** The arrow labelled "Δx = 0,5 mm" points at a single position, 2,25 mm. Δx is an interval, not a point on the scale, so the figure shows the wrong thing. Draw a horizontal bracket half a division wide above the ruler, from 2 to 2,5 (x = 300 to 360), and keep the label "Δx = 0,5 mm" centred above it. Alternative: a reading arrow labelled "lukema" with a bracket of ±0,5 mm around it. The arrow's tail also touches the present label.
3. **`ratk1` (slide 12), figure `sixtimes`.** The axis has numbers but no quantity or unit. Add "t (s)", as in `threetimes`. The right end mark of the 2Δt bracket also touches the label "3,3": move the bracket and "2Δt" about 15 units down (and increase the figure height).
4. **`pysahdy-ka` (slide 6), figure `shifted`.** The text says 20 measurements, but the figure shows 5 dots labelled "kaikki tulokset". Draw 20 dots, or change the label to "tuloksia" (and the text stays as it is).

## Polish
5. **`keskiarvo` (slide 9), figure `range`.** Δt is drawn from the mean to t_max (203 units), but it is defined as half the range (200 units). This invites Δt = t_max − t̄, which is false in general (slide 12: 0,13 s, not 0,12 s). Move one dot so that the mean is exactly in the middle (340 → 360 gives mean 300), or draw a second bracket so that the range is visibly split into "Δt" + "Δt".
6. **`suhteellinen` (slide 10), figure `relative`.** The metre ruler and the 1 mm wire are drawn at unrelated scales, and nothing shows that 1 mm is the thickness. Add a thickness mark "1 mm" and the note "ei mittakaavassa". Clearer labels: "1 m ± 0,5 mm: ε = 0,05 %" and "paksuus 1 mm ± 0,5 mm: ε = 50 %".
7. **`virheet` (slide 5), figure `errors`.** The lower dashed line has no label: repeat "oikea arvo". Two results are both 2,58 s, so only 9 of the 10 dots are visible: stack the second one.
8. **`virheet` (slide 5), text.** "on joka kerta lähes sama suunta ja suuruus" says that the error *is* a direction. Use: "**Systemaattinen virhe** on joka kerta suunnaltaan ja suuruudeltaan lähes sama."
9. **`pysahdy-ero` (slide 14).** The mean is used but never stated. Add before the result: "Keskiarvo on $4{,}4\,\text{s}$."

## Checked
- Recomputed: sum 19,09 s; mean 3,1817 → 3,18 s; Δt 0,12 s; ε 3,77 → 3,8 %; 3,06–3,30 s holds 5 of 6 results; 4,4 ± 0,2 s; 47,5 g; d/2 = 0,5 mm; simulation view 2,18 − 2,40 = −0,22 s. Rounding follows the chapter's rule.
- Dot positions in `sixtimes`, `threetimes` and `errors` match their values; the data means in `errors` are 2,41 s and 2,59 s.
- `watches` (ten), `truth`, `outlier`, `ball` (now touches the ramp; the arrow is parallel to it) and `scale` are correct and match their slides.
- `targets`: the centres of the four groups agree with the intended cases.
- The simulation was seen only in its opening view; it was not run.
- The polish items of the first science review are fixed.

## Delta re-check

**PASS** (2026-12-23, commit d0893786; slides 5, 6, 7, 9, 10, 12, 13 and 14 read again as images)

- Must fix 1–4: all fixed. The target labels fit without overlap; the Δx bracket spans 2–2,5 mm; the `sixtimes` axis has "t (s)" and its bracket is clear of the labels; `shifted` shows 20 dots.
- Polish 5–9: all fixed. The mean in `range` is exactly the midpoint (300), so Δt is half the range; ε = 0,05 % and 50 % are right; all 10 dots of the systematic series are visible (mean 2,585 s, still clearly above 2,40 s).
- The changes broke nothing: no new wrong value, overlap or cut-off label. No open findings.
