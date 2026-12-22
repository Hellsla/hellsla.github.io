VERDICT: FAIL
CONTENT-HASH: 9906fca414d3693c

## Blocking
- **A, figure (`fy9-rutiini-tukivoima-alas.webp`, tv-alas).** The acceleration points down, so $N<G$, as the solution says. The figure draws $\overline{N}$ about twice as long as $\overline{G}$ (about 233 px against 115 px), the same arrows as in the upward figure. The drawn net force is upwards, against $\overline{a}$ and against step 7. This is the very error `tv-alas-merkki` corrects. Fix: draw $\overline{N}$ shorter than $\overline{G}$.

## Polish
- tv-k: $a=N/m-g$ is a difference of nearly equal numbers, so three figures from three-figure data are not justified when $a$ is small. Example: 551 N and 54,5 kg give 0,300, but rounding of the data alone allows about 0,28–0,32. 78 of 300 rows have $a<1{,}00$. Recommended: `vastaus >= 1.00`.
- tv-k step 7 calls the acceleration small compared with $g$; at the maximum 3,00 m/s² it is 31 % of $g$. Real lifts stay near 1–1,5 m/s². A narrower upper limit would suit both.
- Upward figure: $N\approx2G$ means $a\approx g$. The direction is right, the proportion exaggerated (data: $N/G$ at most 1,31).
- Acceleration is drawn red and solid like a force; the convention is thin orange with an open head.
- Feedback and tv-k step 7 say "hissi" also in the nostin context.

## Checked
- `rutiini-hash` was the same at the start and the end: 9906fca414d3693c.
- All 12 tests recomputed: all match.
- All 900 rows recomputed, answers and both error values: 0 mismatches.
- Ranges: tv-ylos 212–999 N, tv-alas 148–811 N, tv-k 0,300–3,00 m/s².
- Newton's second law, signs and symbolic solutions are right in all variants; in tv-k $N>mg$ in every row, so "kiihtyvyys on ylöspäin" holds.
- Every feedback matches its error formula. Step 7 of tv-ylos and tv-alas is true in every row.
- fi, en and fi-easy say the same physics. `physics_phrases.py`: 0 hits.
