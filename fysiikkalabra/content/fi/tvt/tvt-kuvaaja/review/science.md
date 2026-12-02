VERDICT: PASS
CONTENT-HASH: fa2a1aac62cab77e

## Blocking
None.

## Polish
- Step 5: for a calculated quantity such as $T^2$, the bar's half-width does not come straight from the repeats of $T$. It follows from $\Delta T$, roughly $\Delta(T^2) \approx 2T\,\Delta T$, or from the spread of the calculated $T^2$ values. "Laske epävarmuus ensin" does not say anything wrong. One clause, or a link to the uncertainty guide, would stop a student from entering $\Delta T$ as the error bar of the $T^2$ column. Not blocking (C).
- From the earlier audit (still open, not blocking): "riippuvuus on tasainen" (Tavallisimmat virheet) can be read as "constant". "Säännöllinen" would be clearer.

## Checked (full review of the guide, focus on the 2026-11-30 changes)
- Step 1: the screenshot (`assets/pics/tvt/ga-taulukko-kuvaaja.png`) shows the $m\ (\text{g})$ button beside the vertical axis and the $V\ (\text{cm}^3)$ button under the horizontal axis. This matches the text, and the new note says correctly that its data ($V$, $m$) is not the text's $l$, $T^2$ example.
- Step 3 scale example: I recomputed it with my own model $T^2 = 4\pi^2 l/g$. At $l = 0{,}78\,\text{m}$, $T^2 = 3{,}14\,\text{s}^2$, so "suurin $T^2$ on $3{,}1\,\text{s}^2$" is consistent with $g = 9{,}81\,\text{m/s}^2$. Upper limits of $0{,}8\,\text{m}$ and $3{,}5\,\text{s}^2$, with divisions of $0{,}1\,\text{m}$ and $0{,}5\,\text{s}^2$, give 8 and 7 equal divisions, and the points fill about $98\,\%$ and $89\,\%$ of the axes. That is a sound choice. The hand-drawing sentence is right.
- Step 5 metrology: the bar runs from $y-\Delta y$ to $y+\Delta y$. Half the range of repeats (with "esimerkiksi") is the usual upper-secondary estimate. For a single reading, the reading accuracy or the estimated determination accuracy is right. A common value or a value per point in its own column is correct and agrees with the program's error-bar options. The link to the slope uncertainty is consistent.
- `good-bad` figure: I read it again from the SVG coordinates. Lower panel $T^2$ = 0,86; 1,14; 1,66; 1,97; 2,50; 2,76 $\text{s}^2$ at $l$ = 0,2…0,7 m, within about $\pm0{,}15\,\text{s}^2$ of $4\pi^2l/g$, and marked as example data. The text's claims about the upper panel (scale to 20, polyline, "?" axes) hold.
- Axis choice ($T^2$ against $l$; $F$ against $x$), the reciprocal slope when the axes are swapped, the reasons for showing or not showing zero, and points vs. lines are unchanged and still correct.
- The hash was the same at the start and the end (`guides.py hash`: fa2a1aac62cab77e).
