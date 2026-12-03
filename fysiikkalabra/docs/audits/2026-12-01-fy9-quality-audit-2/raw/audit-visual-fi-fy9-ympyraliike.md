# Visual audit: fy9-ympyraliike (unit, fi), round 1, mode audit (full)
CONTENT-HASH: 8a4e6da4539fdb91 (packet; the `units.py hash` command was not run, only the packet's hash is quoted)

## Critical
- none found.

## Major
- Tutki graph (v(r), unit.json inquiry `tutki`, capture stage-tutki-390-1) — at 390 px the whole graph is scaled to the column, so ticks (10, 20, 30, 40; 2, 4, 6, 8), the labels "ISS", "GPS", "geostationaarinen" and the curve label come out at about 6–8 px; the reader must read the GPS point (r, v) from this graph, which is the task. Evidence: capture shows the plot area ~230 px wide with tick numbers barely legible. Fix: larger font and tick sizes in the SVG (viewBox narrower, or text 14+ px in viewBox units), fewer ticks, labels set apart from the curve.

## Minor
- Hook/teacher text — "Palaa Pohdintaan kuvan geo avulla." (Opettajalle, Tuntisuunnitelma 25–35 min) shows a figure id to the reader. Fix: "Palaa Pohdintaan geostationaarisen radan kuvan avulla."
- `geo` figure, capture selita-1280-2 — label "6 h myöhemmin" sits on the dashed orbit and the dashed radius line; at 1280 px the figure is taller than the paragraph beside it, leaving an empty gap under the text. Fix: move the label inside the orbit or give it the white backing used on "r ≈ 6,6 R"; put the figure under the paragraph.
- Kaava, gravitaatiovakio — source "missä $$ γ = … $$ on gravitaatiovakio": "missä" stands alone above a display equation (captures selita-1280-4), the sentence is broken in two. Fix: inline the value in the sentence or end the sentence before the display.
- Solutions, Sijoitus rows — units inside radicals and fractions are tiny (`\sqrt{0{,}40 \cdot 9{,}81\,\tfrac{\text{m}}{\text{s}^2}\cdot 15\,\text{m}}`, γ with `\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}`); also `Nm` (momentti) beside `N\cdot m` (γ unit). Fix: `\text{m/s}^2` inline, one form of newtonmetre.
- Figure `tilanteet`, capture selita-390-3 — the nyppylä and satellite sketches float above the dashed arc without touching it, and G and N are not on one line; harmless but reads as a body hovering. Fix: rest the block on the arc.

## Checked
Contact sheets 1 and 3; top/intro-1280; opening at 390 (via contact); stage selita 390 parts 1, 3, 4, 9 and 1280 parts 1–4 (figures kartta, geo, tilanteet, kaarre, kaavat, derivation boxes); tutki-390-1 (graph); sovella-1280-3, 4, 7, 8 (worked solutions, hints); teacher-390-1. Not opened at full size: the s3 graphs of sovella/solutions.md (`fy9-ympyraliike-s3-ft`, `-lin`), the remaining sovella and tarkista parts, 1280 teacher; judged only from contact sheet 3.

## Comments
Figure palette is consistent (force red, velocity blue, acceleration orange), vectors with overlines, labels in LaTeX, Finnish natural and uses the glossary terms (normaalikiihtyvyys, keskeisvoima). Maths layout in solutions is aligned and the answer is set apart.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
