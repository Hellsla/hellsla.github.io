VERDICT: PASS
CONTENT-HASH: 8d898876e414eb71
SCOPE: delta (source only, git diff origin/main)

## Blocking
(none)

## Polish
- [Minor] unit.md, table "Your station": the 4-column table has long cells. It could not be viewed. site.css stacks a table wider than its box (`tbl-stack`, each cell labelled by its heading), so it should be readable at 360 px. Open one capture of it at 360 px when captures are available.
- [Minor] unit.md, table "Your visit in three steps": its cells name sections in italics (*Predict*, *Investigate*, *Theory summary*, *Apply*). The "Where on this page" column is not tied to the exact headings. "At the laboratory: lab worksheet" and "What the stations show" do match. Check that the italic stage names match the page's stage headings.

## Checked
- Diff of unit.md, inquiry.json, teacher.md and unit.json, plus the heading list of unit.md. No rendered captures, so this is a source review only.
- Headings: the new h2 `Visit`, then h3 `Choose your stations`, then h2 `Stations`. The hierarchy is valid and the capitalisation matches the others. The rename "At the laboratory: lab worksheet" matches teacher.md and the table.
- Markup: both pipe tables are well formed (3 and 4 columns, header separator present).
- Numbers: the only quantity is `$7\ \text{min}$`, in LaTeX with its unit, and `$e/m$` is in LaTeX.
- inquiry.json: the new `theory-visit` step points at section "Visit", which exists.

## Scores
illustrations n/a · typography 4 · Finnish n/a (English text) · accessibility 4
