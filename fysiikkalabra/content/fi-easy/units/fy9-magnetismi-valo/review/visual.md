VERDICT: PASS
CONTENT-HASH: 7bddc94e2f58dc55

Scope: delta visual-editorial review of the added Sovella tasks s10–s16 (easy Finnish version) only. unit.md and s1–s9 are unchanged against origin/main (git diff confirmed) and were not re-judged. No SCOPE line: the earlier passed version is not in git history. Built the unit (preview/), opened each task with hints and solutions open (?ratkaisut=1) at 360 and 1280 px.

## Blocking
- none

## Polish
- [Minor] s11 b and s13 a, Sijoitus blocks at 360 px: the long sum chains (s13 a: "… + 1,50 · 1,37 + 2,00 · 2,84 …", s11 b: the square-root line) are wider than the card and scroll sideways inside their white box, so the right end is cut off until the student scrolls. Nothing is lost and the page has no horizontal overflow; same mechanism as s1–s9. A visible scroll cue or one more line break at a "+" would help.
- [Minor] Task cards s10–s16 are long when everything is open (about 14 000 px at 360 px); fine because they are collapsed rows by default.

## Checked
- All of s10–s16 at 360 px and 1280 px, every hint and solution open: no page-level horizontal overflow (scrollWidth equals viewport), no overlap, 1280 px has no clipped formulas.
- s11 task text with the data table (h, U_max): fits the phone width, units in the header cells, decimal comma. s13 tables fit too.
- s11 b and s13 a solution blocks (Kaava, Muunnokset, Sijoitus, Vastaus): order principle, equation, substitution, result, interpretation is kept; scrolling boxes as described above.
- KaTeX typography (thin-space SI units, \cdot, fractions, subscripts) consistent with s1–s9; task figures in s10, s11 and s14 render within the card.
- Not checked: Finnish wording beyond skimming; the science of the figures and numbers (science reviewer).
