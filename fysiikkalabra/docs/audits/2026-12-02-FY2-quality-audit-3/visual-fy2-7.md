# Visual audit fy2-7 (lesson), hash bf95125481c53fd0, round 1

## Findings
- [Minor] fig-4 (fy2-7-fig-4-390.png): the labels "yläallas" and "alaallas" sit tight against the pumped-storage shape (the first touches the upper basin edge); at 390 px they read as part of the drawing. Move each label a few px clear of the shape.
- [Minor] theory-1280-1/2: beside the 20 kV/figure-2 and figure-3 rows the `###` headings ("Miksi pitkä matka siirretään korkealla jännitteellä", "Siirtohäviö") are followed by a visible gap of about 60 px before the paragraph (the paragraph is pushed below the figure's height). Looks like leftover float space, not an error; the heading stays with its text.
- [Minor] Tutki table (stage-tutki-390-1/2): the first column of the "Sähköverkko ja kaukolämpö rinnakkain" table breaks "Sähköverk-ko" and "Kaukolām-pöverkko" on a phone, because the number columns take the width. Shorten the row names ("Sähkö", "Kaukolämpö") or widen the first column.
- [Minor] Esimerkki stage 7 (example-390-2): the check row shows "222,95 MWh + 22,05 MWh = 245 MWh," with the unrounded intermediate values; consistent with stage 5 but beyond the 3-figure answer. Acceptable; noted only.
- [Minor] intro Pohjatiedot item "usein lämmöksi" (intro-1280): FY2 keeps MAOL's wording, so not a finding in itself; noted for consistency with the theory's "sisäenergiaksi, joka siirtyy lämpönä".

No Critical or Major issue found. Recurrence with the 2026-12-01 audit not checked (judged first on own captures).

## Checked
fig-1…fig-5 at 390; top-390, intro-1280; theory-1280-1/2/3; example-390-1/2; stage-ennusta-390-1; stage-tutki-390-1/2; stage-sovella-390-1; open-exit-1280. Not opened: open-exercises-*, tarkista, selita parts (covered by the exercises audit and layout check).

## Scores
- Illustrations 4: consistent palette, labels LaTeX serif, all five legible at 390; label tightness in fig-4 only.
- Typography 5: KaTeX chains aligned at "=", units upright with thin space, decimal comma in text and tables, colon division.
- Finnish 4: fluent, glossary terms used (sähköenergia, siirtohäviö, kaukolämpö); one repeated sentence pattern around "häviö".
- Accessibility 4: alt text present in the inventory, readable 17–18 px text, no clipping seen; narrow table first column breaks words.
