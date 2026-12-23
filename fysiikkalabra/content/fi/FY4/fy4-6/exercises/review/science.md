VERDICT: PASS
CONTENT-HASH: a9f1604339563d0d

## Blocking

## Polish
- solutions.md:410 (L1-10 Periaate) — "suurimman lepokitkan $F_{\max} = \mu_0 N$": use the lesson's term and symbol, "lähtökitkan $F_{\mu 0} = \mu_0 N$", as L1-07 does (carried over).
- exercises.json L1-10, option $10^{1}\,\text{N}$ feedback — could say that $0{,}014$ is a sliding coefficient (steel on ice), unlike the fridge's static case (carried over).

## Checked
- Delta only: L1-07 data to three figures ($50{,}0\,\text{kg}$, $0{,}450$), answer $230 \to 221\,\text{N}$, tolerance $0{,}05 \to 0{,}02$.
- Recomputed: $\mu_0 mg = 0{,}450 \cdot 50{,}0 \cdot 9{,}81 = 220{,}7\,\text{N}$; an "at least" value rounds up to $221\,\text{N}$ (P7). exercises.json, solutions.md and answers.py agree.
- Three figures are justified by $m$, $\mu_0$ and $g$; the tolerance accepts the unrounded $220{,}7\,\text{N}$.
- Physics: horizontal push on a horizontal floor, so $N = mg$; in the limiting case $a = 0$ and the push equals the lähtökitka.
- Force diagram spec: $G = N = 490{,}5\,\text{N}$, $F = F_\mu = 220{,}7\,\text{N}$, $a = 0$; it matches the text and equations.
- Hash a9f1604339563d0d at start and end.
