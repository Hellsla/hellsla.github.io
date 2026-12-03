VERDICT: PASS
CONTENT-HASH: bf95125481c53fd0
MODE: audit (full), item fy2-7 (fi)

## Blocking
(none)

## Polish
- [Minor] fy2-7-stage-tutki-390-1 — table headers carry units as plain text: "Energia (TWh)", later "Lähtö (TWh)", "Osuus (%)", while the numbers beside them are KaTeX — convention says units in LaTeX (untouched reviewed text) — set the header units as `$\text{TWh}$`, `$\%$`.
- [Minor] fy2-7-fig-3-390 (district) — the label "paluuvesi" sits below the two orange loss arrows, far from the blue return pipe, so it reads as belonging to the arrows; "menovesi" sits right above its pipe — move "paluuvesi" next to the blue pipe or add a leader line like the one for "eriste".
- [Minor] fy2-7-theory-1280-2/3 — the sankey figure sits beside the "missä …" paragraph but the next paragraph "Kuvassa virran leveys…" is pushed down, leaving a tall gap in the text column (about 70 px) beside the figure — acceptable, but a tighter flow would help.
- [Minor] fy2-7-fig-4-390 (storage) — "potentiaali-/energia" is hyphenated over two lines in a narrow column and "yläallas"/"alaallas" crowd the pump drawing; legible but cramped at 390 px.

## Checked
Opened: top-390, fig-1…fig-5 (390), example-390-1/-2, theory-1280-2/-3, stage-ennusta-390-1, stage-tutki-390-1, open-tarkista-1280-1, and exercise captures open-exercises-1280-1, L2-5, L3-4 (read as the exercise set's; reported separately). Not opened: simulation (the chapter has none), the other open-state captures; judgements on those rest on the source text.
Notes: the aria-label descriptions match the figures; sankey 96/4 and 91/9 shares are drawn to scale; colours consistent (green useful, orange loss, red/blue pipes). Worked example presentation order is correct, aligned rows read well at 390 px, the "Lisäksi" check renders as its own block.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
