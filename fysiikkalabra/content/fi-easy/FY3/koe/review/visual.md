VERDICT: PASS
CONTENT-HASH: 197cb827194b98f6

## Blocking

## Polish
- [Minor] solutions.md fy3-k1 d) — the display chain ends `$$.` and the sentence "joten [chain]. Vaihtoehto…" breaks mid-sentence (same in the approved Finnish) — put the chain after "joten:" as its own block, or write it inline.
- [Minor] solutions.md fy3-k6 e) — the third bullet also holds the closing paragraph ("Koska virhelähteet vaikuttavat samaan suuntaan… Tulosta parantaisivat…"), so the conclusion reads as part of the pooled-water error — move it after the list as its own paragraph.
- [Minor] tasks.json fy3-k6 e) — the second criterion is about 110 words in one item; split it before "Lämpenemisvaiheessa" for S2 readers.
- [Minor] tasks.json fy3-k7 d) "uusiin ikkunoihin" and k7 d) "Vuodessa se on noin … vuodessa" — "vuodessa" is doubled; write "Säästö on noin … vuodessa".
- [Minor] Method limit: the screenshot tool captures Finnish only, so the translation was judged from the source files, the Finnish preview and its figures.

## Checked
- tasks.json, solutions.md and figures.json (fi-easy) against content/fi/FY3/koe: script comparison finds all 252 maths fragments in tasks.json and 369 in solutions.md identical, in the same order.
- Keys, ids, points, correct options, answers, tolerances, tags and criterion keys are identical; the structure has no extra or missing key.
- figures.json: the four aria-labels (k1 b, k1 g, k2 graph, k6 graph) keep every value and are split into short sentences. The SVG bodies in solutions.md are the Finnish ones, with the aria-label text translated.
- preview/FY3-koe.html: 0 katex-error. Headings and format labels (Annettu, Kysytty, Periaate, Kaava, Sijoitus, Vastaus, Järkevyys) match the Finnish.
- Script scan: no plain number+unit outside maths, no sentence over 32 words, no paragraph over 85 words except the k6 e) criterion above, no "Tämä tarkoittaa" or "On tärkeää huomata".
- Full read of every task text, all the criteria and the solutions for k1–k7: natural Finnish, one voice. Terms are explained where they first appear (hydrostaattinen paine, absoluuttinen nollapiste, sovita suora, kokonaispaine, absorboi, virhekäsitys, nesteytyy).
- Delta 88.4b (fy3-k5 d, B 535): diff against the base shows only the three approved edits (Sijoitus 51,8 m; Vastaus 51 m; rubric units_precision), LaTeX units and decimal comma correct. Järkevyys (35 m + noin 17 m = 51,8 m) stays compatible; no other mention of 52 m remains; `practice.py check FY3/koe` OK for all three languages.

## Scores
illustrations 4 · typography 4 · Finnish 5 · accessibility 4
