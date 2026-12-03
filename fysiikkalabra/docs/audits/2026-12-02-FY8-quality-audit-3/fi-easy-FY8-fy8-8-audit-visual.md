# fi-easy FY8 fy8-8 — visual audit (lesson and exercises), round 1
Packet hash 8809b63ca9adf858. No Critical or Major found.

## Critical
none
## Major
none
## Minor
- [Minor] fy8-8-fig-2-390 (spectrum) — a visible step in the background at about 1050 keV, unexplained by caption or text; a S2 reader may take it for an error. Fix: say "tausta" step is schematic in the description/caption, or smooth it.
- [Minor] fy8-8-fig-4-390 (nuclide chart) — origin "0" sits left of and below the axes' crossing; the alpha arrow at the band's end has an unexplained dot at its tail. Fix: place 0 at the corner; label the arrow's meaning in the caption.
- [Minor] fy8-8-fig-7-390 (shifts) — the gamma loop label "γ" touches the orange square and the beta labels are small (about 9 px) at 390 px. Fix: enlarge the labels or move γ out.
- [Minor] lesson.md, photo captions — "ionisoi ilmaa" is not explained for an S2 reader (NOTES.md §12: explain difficult words first time); also "kvantittunut" ("Ytimen energia on kvantittunut") is only glossed by the next sentence, and "nuklidi" is introduced in a bare sentence ("Tietyn ydinlajin nimi on nuklidi."). Fix: add short in-line explanations (ionisoi = irrottaa elektroneja atomeista).
- [Minor] exercises solutions — "Tulos on ... tarkka lukumäärä/kokonaisluku" repeated in nearly every L1 Vastaus (L1-01, 02, 03, 05, 07, 08); reads mechanical. Fix: keep it in the first, drop elsewhere.
- [Minor] exercise L1-06 Periaate — "Käydään hajoamistavat läpi." passive, vague for S2; use "Katsotaan jokainen hajoamistapa."

## Checked (captures opened)
contact-1, contact-2, contact-5; fig-2, fig-4, fig-5, fig-6, fig-7 (390); theory-1280-1; sim-1280. Contact sheets show the top, hero, isotopes figure, example stages 1–7 (readable, equations aligned, decimal comma rendered, SI units upright), Ennusta, Tutki, Teoria stages, and open exercise solutions L1/L2 (calculation rows fit at 390, no clipping seen). Not opened at full size: fig-1, fig-3, fig-row, L3 exercise captures (seen only on contact sheets). Sim canvas keeps its labels in LaTeX; decimal comma fine. Note: `reviews.py hash` returned a value different from the packet hash on rerun (048c15375d56ceaf vs 8809b63ca9adf858); content may have changed since the packet — worth confirming.

NOTES.md §12: S2 requirements largely met (short sentences, concrete context, glossary terms nukleoni/isotooppi/alfa-/beeta-/gammahajoaminen used consistently, key concepts); the unexplained words above are the exceptions.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
