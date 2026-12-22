VERDICT: PASS
CONTENT-HASH: b74a67ef4721de80

## Blocking
- none

## Polish
- [Minor] fi-easy situation texts — the parenthesis separates "hyötyenergiaa" from its value; a separate sentence after the value ("Hyötyenergia on energia, jonka haluamme saada.") would read more easily.

## Checked
- /tmp/claude-0/s/715967074895/scratchpad/vis/fy2-r-hyotysuhde-360.png and fy2-r-hyotysuhde-1280.png (fi | en | fi-easy, solutions open).
- Delta `git diff HEAD~1 -- content/fi-easy`: the added "(energiaa, jonka haluamme saada)" wraps cleanly in the captured variant; no clipping or overflow seen.
- Captured fi-easy variants: motor situation (360), kettle with the question text (1280); the other changed texts were read in the diff only.
