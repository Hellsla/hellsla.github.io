# fy8-12 visual audit (full), 2026-12-01

## Lesson
CONTENT-HASH: bf9d8cb844f7a5a2 (start and end)

### Blocking (Critical/Major)
- none.

### Minor
- [Minor] fig-3 `jaljet` (fy8-12-fig-3-390) — the white label boxes "tiheä ionisaatio, lyhyt matka" and "harva ionisaatio" sit on or against the tissue strips, and the "harvoja vuorovaikutuksia" label hangs close to the gamma strip; at 390 px they read cramped — move labels fully outside the bands.
- [Minor] sim at 390 px (fy8-12-sim-390) — the "Este" select and the thickness slider sit unevenly side by side with a gap; control grouping is untidy though nothing is clipped.
- [Minor] fig-2 `energia` (fy8-12-fig-2-390) — "1,7–3,3 eV" is grey and small below the axis at 390 px; contrast is on the low side.
- [Minor] fig-5 `vaimeneminen` (fig-5/6-390) — the third dashed guide (0,125 at 16,5 mm) has no label on the y-axis, unlike 0,50 and 0,25.

### Checked
Opened: fig-1 to fig-6 and fig-9 (390), intro-1280, theory-1280-1 and -3, example-390-1, sim-390, sim-1280, open-tarkista-1280-2. Not opened: the inquiry stage tiles, experiments, other theory parts, exit ticket. Captures were made with `--no-build` because build.py failed to copy `preview/tyokalut` (FileExistsError, environment); the page `preview/fy8-12.html` was already built for this hash.
Findings: maths renders cleanly (KaTeX, thin-space units, decimal comma, aligned substitution rows); Finnish reads naturally with glossary terms used consistently; figures are labelled in LaTeX, schematic ones say "ei mittakaavassa", graph ones "mittakaavassa"; colours follow the palette.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4

---

## Exercise set
CONTENT-HASH: fb46aec0512cf1e0 (start and end)

### Blocking (Critical/Major)
- none.

### Minor
- [Minor] task 12-23/12-25 graph `fy8-12/tuntematon` (fy8-12-open-exercises-L3-1280-12) — x ticks every 6 mm but the minor grid has no visible 12 mm emphasis and y-axis labels run only to 800 in steps of 200 against a finer grid; reading d½ = 12 mm is possible but depends on the grid lines — label the y gridlines at 100 steps or mark 400.
- [Minor] open-exercises-L2 (fy8-12-open-exercises-L2-1280-6) — answer feedback "Ei aivan" shows beside a ticked, green-looking option in the capture (selected option is styled as correct while marked wrong); verify the colour state is the selected-wrong style, not a success one.

### Checked
Opened: open-exercises-1280-2 (task 12-3 and solution), open-exercises-L3-1280-12 (graph task and solution), open-exercises-L2-1280-6 (12-16 choice with feedback). Not opened: the remaining ~30 exercise parts. The graph's description and values match the solution (800, 400 at 12 mm, 48 mm last point). Solutions follow principle, formula, conversions, substitution, answer, reasonableness; math rows aligned and unclipped.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
