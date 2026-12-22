VERDICT: PASS
CONTENT-HASH: 7e315e390e900f6e

## Blocking
- none

## Polish
- [Minor] fi-easy situation texts where the motor gives energy — the parenthesis separates "hyötyenergiaa" from its value; a separate sentence after the value would read more easily.
- [Minor] fi, fi-easy "ruutujen suhde" — clearer: "nuolten paksuuksien (ruutujen) suhde".

## Checked
- /tmp/claude-0/s/715967074895/scratchpad/vis/fy2-r-energiavirta-360.png and fy2-r-energiavirta-1280.png (fi | en | fi-easy, solutions open).
- Delta `git diff HEAD~1 -- content/fi-easy`: the added "(energiaa, jonka haluamme saada)" wraps cleanly in the captured variant; no clipping or overflow seen.
- Captured fi-easy variant: the question text; the changed "antaa hyötyenergiaa" situation texts were read in the diff only. Figure and labels legible at both widths.
