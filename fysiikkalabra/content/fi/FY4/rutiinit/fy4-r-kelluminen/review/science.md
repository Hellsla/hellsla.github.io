VERDICT: PASS
CONTENT-HASH: 5df54db1cbe4738a

## Blocking

None.

## Polish

- The Principle line could introduce the symbols: "the buoyant force $F_\text{b}$ and the weight $G$ are equal".
- Context `muovi` (from the earlier review): 851–899 kg/m³ is low for common solid plastics; 900–960 would be more typical.

## Checked

- Round 2. The blocking item of round 1 is resolved: the English picture `rutiini-kelluminen.en.webp` (commit 563c832cb3) labels the buoyancy arrow $\overline{F}_\text{b}$, the symbol the solution uses. Compared by pixels with `origin/main`, the picture differs only in the area of that label.
- Picture viewed: buoyancy up to the bottom surface, weight down from the centre, equally long; $V$ and $V_\text{sub}$ marked correctly.
- Delta: `origin/main` gives hash 5294da1d13cef50d, the version passed earlier; the only difference in the template texts is `F_\text{buoyancy}` → `F_\text{b}` in the two Formula lines of the English file.
- $F_\text{b}=G$ as magnitudes, $\rho_\text{water}V_\text{sub}g=\rho Vg$, and both solved forms are right. The symbol agrees with English fy4-17. Finnish and easy Finnish keep $F_\text{noste}$.
- Round 1: the answers of all 600 rows recomputed with exact fractions, 0 differences. Error values not recomputed (unchanged; checked in the earlier review).
- Hash the same at the start and the end.
