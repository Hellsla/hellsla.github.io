VERDICT: FAIL
CONTENT-HASH: 3b8c0c8a43cd0326

## Blocking
- [Major] solutions.md fy3-6-L3-03 Formula / fy3-6-open-exercises-L3-1280-4 — on wide screens the row reads "c_s m_s ΔT = c_w m_w ΔT(Q = cmΔT)": the reason has no gap and abuts ΔT — it reads as a further factor multiplying the right side (ambiguous notation) — `join_wide` (scripts/mathlayout.py) treats a row starting `& \qquad` as a continuation, rejoins it and drops the `\qquad`. Fix: write the new row as `&{}\qquad (Q = c m \Delta T) \\`, which is not rejoined and stays on its own row at every width; rebuild, then recapture at 1280 and check 360 px.

## Polish
- none

## Checked
- Delta: fy3-6-L3-03 (7-23), fy3-6-open-exercises-L3-1280-3 and -4 (current captures); layout around it intact, KaTeX renders.
- Cause confirmed by running `join_wide` on the Finnish block (same source structure in all three languages).
- No phone capture of the opened solution; 360 px relies on the packet's layout check.

## Scores
illustrations 5 · typography 3 · Finnish 5 · accessibility 4
