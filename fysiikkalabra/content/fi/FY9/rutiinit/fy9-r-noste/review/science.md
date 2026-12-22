VERDICT: FAIL
CONTENT-HASH: 1cc7e760b813d144

## Blocking
- **A, figure (`fy9-rutiini-noste.webp`, all three variants).** The body hangs at rest from a string, so $F+F_\text{n}=G$ and $F_\text{n}<G$. The figure draws $\overline{F}_\text{n}$ clearly longer than $\overline{G}$ (about 166 px against 130 px): this body would rise and the string would be slack. In no-vaaka the density is at least 3,0 kg/dm³, so $F_\text{n}$ is at most a third of $G$. Fix: draw $F_\text{n}$ shorter than $G$, with $F+F_\text{n}=G$ in the lengths.
- **A, same figure.** $\overline{F}$ has no arrow, only a label beside the string, but the alt text (fi, en, fi-easy) says "narun voima F ylös". It is the force asked in no-vaaka. Fix: draw it as an upward arrow from the point where the string is attached.

## Polish
- The three force colours differ from the convention in `docs/force-diagrams.md` (forces red).
- no-f and no-v step 7, etanoli: the comparison is made with water ($10\,\text{N}$ per dm³). It is right as an order of magnitude; ethanol gives about $7{,}7\,\text{N}$.

## Checked
- `rutiini-hash` was the same at the start and the end: 1cc7e760b813d144.
- All 12 tests recomputed with my own SI formulas: all match.
- All 900 rows of the full packet recomputed, answer and both error values: 0 mismatches.
- Ranges: no-f 3,87–196 N, no-v 0,511–19,4 dm³, no-vaaka 6,57–93,4 N; densities in no-vaaka 3,0–21 kg/dm³, so every body sinks and the balance reading is positive.
- Every feedback describes the error that gives its value (missing dm³ conversion, missing $g$, weight only, buoyancy only).
- Step 7 of no-vaaka (reading below $mg$) is true in every row. Fluid densities 998 and 789 kg/m³ are right.
- fi, en and fi-easy say the same physics. `physics_phrases.py`: 0 hits.
