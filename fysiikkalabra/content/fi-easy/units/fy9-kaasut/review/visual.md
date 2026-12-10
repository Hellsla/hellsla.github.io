VERDICT: PASS
CONTENT-HASH: bc1af099d6f3d3dd

Re-review (delta) of the new tasks s10 and s11 only, against the rebuilt previews.

## Blocking
- none.

## Polish
- [Minor] s10 b / s11 b Substitution — some numbers are substituted without units and the s11 b `\tfrac` unit differs from the slash form elsewhere; optional.
- [Minor] s10 b reasonableness — "1,7-kertainen" breaks at the hyphen at 360 px; no fix needed.

## Checked
- preview/fi-easy/fy9-kaasut.html opened with Playwright chromium at 360, 390, 768 and 1280 px (all hints, model answers, rubrics open); s10 and s11 screenshots read at 360 px (strips); no horizontal overflow, nothing clipped, no stray markup.
- Verified fixes: en s11 c now `\rho_\text{sea}` throughout; the rewritten fi-easy short sentences and the new fi-easy s11 sentence render cleanly; fi s10 c text read in the page source.
