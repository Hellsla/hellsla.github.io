VERDICT: PASS (audit, no blocking)
CONTENT-HASH: b2a47a0e93d5bdb5 (page 2cc39b6cd0b51683; captures current)

## Blocking (Critical / Major)
None.

## Minor
- [Minor] Osa A table (capture page-390-10): six narrow columns at 390 px, header cells (N1 N2 U1 (V) ...) are tight but readable; no overflow. Optional only; no change asked.
- [Minor] Osa B in "Mittaa" (page-390-10): "Kirjaa taulukon yläpuolelle käämien kierrosluvut ja toisiojännite ilman kuormaa" is a vertical list, not a table; "taulukon yläpuolelle" is slightly unclear. Fix: "Kirjaa taulukon ylle ...". Wording only.
- [Minor] fig-3 (fig-3-390, model graph): axes are ratios (dimensionless), no unit needed; the line is the model, drawn with no data points, and the description says so. Nothing to fix. Axis tick/label text is small at 390 px but within the teacher's 11 px limit.

## Verified, not findings
- Figures only for meaning and page: fig-1 (hero) shows the set-up consistently with its description; fig-2 (setup) labels I1, I2, U1, U2, N1, N2, R, "ensiökäämi", "toisiokäämi" are correct and match the text (ammeters in series, voltmeters across the coils); fig-3 "kulmakerroin 1" matches the text. No label contradicts the text, no caption lacks a needed unit.
- Tables: decimal point check made on the rendered page; the visible tables (Osa A, Osa B) are empty templates, with no numeric cells, so no decimal-point issue exists.
- Layout: no clipping or horizontal overflow at 390 px or 1280 px in the captures; the formulas (U2/U1 = N2/N1, η = P2/P1, error formulas) are set in KaTeX, with the display formulas on their own rows. Units in the Osa A and B headers are LaTeX (V, A, W).
- Alt text: all three figures have role="img" and a full aria-label.

## Checked
- Contact sheets 1 and 2; top-390; fig-1, fig-2, fig-3 at 390; page-390-8 and page-390-10; page-1280-5 (set-up figure and formulas). The rest of the page was seen only through the contact sheets (all 390 px parts 1–18 and the first 1280 captures), which show no overflow or clipping. The closed/open Ennusta box at 1280 was not opened separately.

## Scores
figures 4 · typography 5 · Finnish 4 · accessibility 4
