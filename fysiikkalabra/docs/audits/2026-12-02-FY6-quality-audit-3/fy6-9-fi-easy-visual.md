VERDICT: PASS
CONTENT-HASH: 2594c60d5ab9214c

## Blocking
(none)

## Polish
- [Minor] lesson.md, Esimerkki 1 stage 3 "Kaava ratkaistuna" (example-390-1) — the three equations ($U_\text{lat} - RI - R_\text{s}I - E = 0$, $I = \dfrac{\ldots}{\ldots}$, $U = E + R_\text{s}I$) are one `aligned` block on the `=` column, so row 1 starts far left and rows 2–3 are pushed right; it reads as a staggered stack, not three steps — set the three equations as separate rows or lines.
- [Minor] lesson.md, "Latauspiiri" and "Miksi lataus hidastuu lopussa" — S2 load: "Kierretään silmukka virran suuntaan", "Potentiaali nousee … laskee", "luvun yksinkertaistettu virtapiirin malli" and "ohjauspiiri" are not explained where they first appear; "Siinä on laturi… Siinä on… Siinä on myös…" is a stack of identical openings. Add one plain sentence ("Potentiaali on kuin korkeus: …"); vary the openings.
- [Minor] lesson.md Kaava section — "missä $Q$ on varaus (Ah tai C), $I$ virta (A) … aika (h tai s)" and "(V)", "(Ω)": unit-only abbreviations are plain text, not `\text{}` maths; the formula name "sähkökentän tekemä työ" over $W = UQ$ (stored energy) may confuse an S2 reader, because the text speaks of "akun energia". Put the units in `$\text{Ah}$` etc.; a short "tässä: akun energia" note.
- [Minor] sim-390 — the "Latauksen kesto $t = 0{,}0\,\text{h}$" slider label sits tight against the graph card's lower edge (its top looks clipped by the card shadow). Add a few px of space in the shared sim layout.
- [Minor] fig-5 (potentiaali) at 390 — the axis label "kohta" and the tick letters A, B, C are legible but small against the band labels $U_\text{lat}$, $R$, $R_\text{s}$, $E$ crowded at the top of the plot. Leave a little more space above the bands.

## Checked
Captures opened (screenshot.py, current for 2594c60d5ab9214c): fig-1…fig-6-390 (all six figures), top-390, sim-390, example-390-1, theory-1280-2, open-exercises-1280-2. Contact sheets and the other states (exercise levels 2–3, tarkista, exit ticket, inquiry stages) were not opened one by one. The built page shows decimal commas ($3{,}85\,\text{V}$, $1{,}080 \cdot 10^4\,\text{C}$), so the points seen in the source are not a defect. The figures use the palette; force/current/energy colours are distinct (current violet, energy orange, green for stored energy); labels are LaTeX; the aria-labels say "ei mittakaavassa" or "mittakaavassa". No figure shows a physically misleading situation; the graph in fig-3 has units on both axes and a shaded area with $Q = It$. Photo caption and alt text are present.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
