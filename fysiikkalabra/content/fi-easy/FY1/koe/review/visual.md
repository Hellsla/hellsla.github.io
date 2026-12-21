VERDICT: PASS
CONTENT-HASH: e09d13778089672d

## Blocking

## Polish
- [Minor] solutions.md fy1-k1 i) — the display chain ends `$$...$$.` with the full stop after the block, so the sentence "Molempien nopeus on siis [chain]. Ajatus…" breaks into a display block mid-sentence — put the chain after "siis:" as its own block and leave the full stop out of it, or write it inline.
- [Minor] fy1-k3 c) — the Mallivastaus paragraph on relative uncertainty is about 110 words with the percentages in brackets; splitting it before "Syy on se, että" would help S2 readers.
- [Minor] Method limit: the screenshot tool captures Finnish only, so the fi-easy page was judged from the Finnish captures and the built HTML. The text is cut the same way (same figures, same paragraph breaks), and no KaTeX error appears in the fi-easy build.

## Checked
- review/shots/contact-1.png from content/fi/FY1/koe (top, instructions, Osa 1 tasks, opened model answers at 390 px): layout holds, no clipping.
- fig-3-390 (Elina/Aaro graph): axes, units, ticks and labels are legible, and the intersection is marked. The fi-easy figure labels are the same LaTeX labels as in the Finnish version.
- preview/fi-easy/FY1-koe.html: 0 katex-error, 5 figure aria-labels read (they give values and say what is shown), headings consistent.
- tasks.json and solutions.md (fi-easy): script scan found no plain number+unit outside maths and no paragraph over 110 words except the k3 c) one above. Decimal comma, `\cdot` and colon division are used consistently. Choice texts explain "suuruusluokka", "perussuure", "epävarmuusväli" and "paikkansa pitää" where they first appear.
- check_layout.py for fi-easy at 360 and 768 px: OK (reported by the caller, not repeated).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
