VERDICT: PASS
CONTENT-HASH: 01dec569d5ffd14a

## Blocking
None.

## Polish
1. inquiry.json line 192: "superconductor at about 20 K" can read as a critical temperature. "superconductor used at about 20 K" is exact.
2. figures.py, aspect() docstring says "the same plasma minor radius a", but the two drawings use 46 and 58.

## Checked
This was a full review of the whole unit. After the full review the fix of its one blocking finding was checked (commit 740b42750): the two small NIF bars are now 2.32 and 3.57 units wide (340 for 300 MJ; ratio 1.54), figures.py and unit.md agree, the bars look different at 360 and 900 px (rendered without KaTeX), and the aria-label "to scale ... a slightly longer sliver" is now true. Nothing else in the unit depends on the old bars.
unit.json, unit.md, inquiry.json, teacher.md and figures.py read in full; the page built from a copy in the scratch folder, figures rendered and viewed at 900 px, no page errors or KaTeX errors.
Recomputed: G 1.54, ratio 0.0105, laser efficiency 0.68 %, all five shots' gains (1.54, 1.89, 2.36, 2.44, 4.13), needed gain 144 (35 times the record), every listed mistake, ITER's R : a. Every option, feedback, model answer and criterion. Pinch figure: field, current and force directions by the right-hand rule in both pinches. Hohlraum figure. Aspect figure measured: about 3.2 and 1.7. Against Wikipedia: NIF's 300 MJ, 191 shots in FY 2014 and 8.6 MJ; SPARC's 12.2 T, 2027 and Q of about 11; Scylla I in 1958.

## Not checked
LLNL's shot list (host blocked): the 2023-2025 energies other than 8.6 MJ, and "eleven times by mid-2026". The Z-pinch article (rate-limited). The STEP, Helion, General Fusion, MIT and MAST Upgrade pages were not opened.
