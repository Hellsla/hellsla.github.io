VERDICT: FAIL
CONTENT-HASH: e2516353d15d76b5

## Blocking
- [Major] content/{fi,en,fi-easy}, variant "pidentyma", step "Annettu ja kysytty" — two sentences are glued with no full stop ("Kysytty: X Annettu: …"; en "Asked: X Given:"), and the step ends without one — it reads as one broken sentence in all three languages (seen rendered) — write "Kysytty: $X$. Annettu: … ." (en "Asked: $X$. Given: … ."; fi-easy "Kysytään $X$. Annettu: … .").

## Polish
- [Minor] shared (rutiini_sivu.py), en page — the graph rutiini-pituudenmuutos.png is used in every language, so English shows decimal commas (3,5) beside "3.0 mm"; assets/pics/fy3/rutiini-pituudenmuutos.en.png exists but is never used — the renderer should pick the .en picture.
- [Minor] answer line, variant "alfa" — α prints as 0,000023 1/K while Järkevyys uses $10^{-5}$ and the other variant $17\cdot10^{-6}$ — show as a power of ten if the generator allows.

## Checked
- Opened rev/shots fi-, en-, fe-fy3-r-lampolaajeneminen.png (360 px, solution open, one variant each), rv/lampolaajeneminen-1.png, -2.png, assets rutiini-pituudenmuutos.en.png.
- Playwright sweep, 3 languages, 360/390/1280 px, repeated draws with solutions open: overflow, page errors, picture loading.

## Scores
illustrations 4 · typography 3 · Finnish 3 · accessibility 4
