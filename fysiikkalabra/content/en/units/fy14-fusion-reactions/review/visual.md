VERDICT: FAIL
CONTENT-HASH: 8d21cf926a279f1e

## Blocking
- [Major] unit.md line 13 (Essential background, under "The proton–proton chain") — both inline formulas are written with doubled backslashes: `${\\Delta m = E_\\text{b}/c^2}$` and `${Q = \\Delta m \\cdot c^2}$`. Every other inline formula in the unit uses single backslashes (`$\frac{3}{2}kT$`); in LaTeX `\\` is a line break, so this renders as broken maths (a break plus the word "Delta", `\text` lost) at the very point the paragraph introduces the notation — fix: write `$\Delta m = E_\text{b}/c^2$` and `$Q = \Delta m \cdot c^2$` (single backslashes; the `${...}$` brace form is for figure labels). I could not render the page to confirm, so rebuild and look at it after the fix.

## Polish
- [Minor] unit.md line 13 — the sibling chapter (fy14-binding-energy) calls the binding energy $B$, here it is $E_\text{b}$; the paragraph is otherwise clear and reads well as a short lead before the figure, but the symbol should match or be named once ("also written $B$").
- [Minor] the paragraph is one dense block of about 110 words before the figure; splitting it after "$E_\text{b}/c^2$" would help a phone reader.

## Checked
- No captures could be made (scripts/screenshot.py needs playwright, not installed). Judged from git diff origin/main and the source files only. The new paragraph and the inquiry.json changes were read; I compared its formula syntax with the rest of unit.md.
