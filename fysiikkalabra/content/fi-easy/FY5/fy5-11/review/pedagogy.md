VERDICT: FAIL
CONTENT-HASH: 9a20bb6c44bd5a90

## Blocking
- content/fi-easy/FY5/fy5-11/lesson.md:43 (figure koysi, free end, after) — the label moved to x=419 but the painted picture (assets/pics/fy5/fy5-11-koysi.webp) was not regenerated: the v now sits on the arrowhead and hides the direction of the reflected pulse — set that one label back to x=407, or keep x=419 with width=21; check the rendered figure.

## Polish
None.

## Checked
- Delta: the diff of c8e480ef46 (two label positions in figure koysi; pulse position in figures.py).
- Rendered the figure from lesson.md (fi, en): the fixed-end label is clear; the free-end one covers the arrowhead.
- Text, inquiry, exercises of the lesson unchanged since the last PASS; previous polish carried over.
