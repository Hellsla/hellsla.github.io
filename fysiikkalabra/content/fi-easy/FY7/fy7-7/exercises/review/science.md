VERDICT: PASS
CONTENT-HASH: 9504f73fe260955f

## Blocking

## Polish
- solutions.md:84 (fy7-7-L2-01, Järkevyys) — the new symbol $\text{r/min}$ appears nowhere else in this selkeä suomi set; the task text and Annettu row say "kierrosta minuutissa". It is correct, but an S2 reader may not know it — write "$1200$ kierrosta minuutissa" or explain r/min the first time it appears.
- solutions.md (deviation row, part b of the frequency-doubling task) — the factor $\cdot 100\,\%$ still begins its own aligned row in the Kaava step. Unchanged from the previous round.

## Checked
- Hash `9504f73fe260955f` (with `--lang fi-easy`) at the start and the end. It matches the packet.
- The only change: the Järkevyys of fy7-7-L2-01 now gives the rotation speed $1200$ with its unit r/min. This is a correct unit for the task's "1200 kierrosta minuutissa" (exercises.json line 131). The physics and numbers are unchanged.
- Recomputed: $f = 1200 : 60\,\text{s} = 20\,\text{Hz}$; $e_0 = NBA \cdot 2\pi f = 150 \cdot 0{,}25\,\text{T} \cdot 0{,}0048\,\text{m}^2 \cdot 2\pi \cdot 20\,\text{Hz} = 22{,}62\,\text{V}$, so the answer is $23\,\text{V}$. The claim "60-kertainen" checks out: $e_0 \propto f$ and $1200 : 20 = 60$.
- Rough estimate: $150 \cdot 0{,}25 \cdot 0{,}005 = 0{,}1875 \approx 0{,}19\,\text{Wb}$ and $2\pi \cdot 20 = 125{,}7 \approx 125\,\text{1/s}$. Their product is about $23\,\text{V}$, so it agrees.
- Nothing else in the exercise set changed. The rest stands as passed in the previous round.
