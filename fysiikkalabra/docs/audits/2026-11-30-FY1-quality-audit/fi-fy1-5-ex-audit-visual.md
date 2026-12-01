AUDIT (visual, full) fy1-5 exercises, content hash 15b6140af100a90a (unchanged at end)

## Blocking
- none

## Findings
- [Minor] fy1-5 L1-08 "Anna vastaus yksikössä m/s" and L1-09 "Anna vastaus yksikössä km" - plain units in prose - fix: $\text{m/s}$, $\text{km}$.
- [Minor] fy1-5-open-exercises-1280-2 (task 1-4, Kaava block) - "s_2 = s_1 \frac{t_2}{t_1}" has no \cdot and the four equations form one block without separating the principle (v = s/t twice, then ratio) - fix: add \cdot and one blank row or a comment between derivation steps.
- [Minor] fy1-5-open-exercises-L3-1280-8 (task 3-5, Kaava) - "v = Δs/Δt" and "L_piirros = a_mitta · k_mittakaava" share one aligned block with their equals signs not aligned and subscripts in the heading style of a formula - fix: separate rows or split into two blocks.
- [Minor] fy1-5 L3-05 solution "ja etenee vaakasuunnassa vain 0,10 cm, eli 1,0 mm" - good, but "nousee noin 30 kertaa niin paljon" - fine; no change. Only the figure ids with graphs (pick-*) were read from descriptions, not looked at.

## Checked
Captures opened: open-exercises-1280-2, open-exercises-L2-1280-8, open-exercises-L3-1280-8; all exercise texts read from exercises.json (levels 1-3). The graph figures line-read, pick-*, lightning, two-friends were not opened individually (visual verification partly incomplete: not blocking for an audit).

## Scores
illustrations 3 - graph-choice figures not opened, so only partially verified
typography 4 - clean chains; two alignment slips in Kaava blocks
Finnish 5 - situation first, question last, clear tasks
accessibility 4 - descriptions give the needed values; no gaps seen
