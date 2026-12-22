VERDICT: PASS
CONTENT-HASH: 41986d3b04e94744

Round 2 (delta). I compared HEAD~1 and HEAD field by field in fi, en and fi-easy. Only p-12, p-18 and p-28 changed, the same way in all three languages. Nothing else in the bank changed.

- **p-12:** the feedback for "Hyötysuhde on aina tasan 100 %" now says the efficiency is at most 100 % and lower in many devices. It no longer says the efficiency is always below 100 %, so the earlier A error (a resistance heater is practically 100 %) is fixed. Its second sentence ties the seller's 120 % claim to energy conservation. That matches the correct option and the solution.
- **p-18:** the feedback for the mistake 20 no longer calls it the value one step away. It says that each step multiplies by 10 and there are two steps (1 · 10 · 10). That is correct.
- **p-28:** `answer` is 1.5 and `tolerance` 0.03. I recomputed P = mgh/t = 1471,5 W. The values 1,5, 1,47 and 1,4715 kW are all accepted, and the mistake 29,4 is far away. The solution rounds to 1,5 kW and gives the reason: two significant figures.

## Blocking
None.

## Polish
- p-18: the mistake feedback for 20 could still name where 20 comes from (2 · 10).
- Polish items from round 1 that are still open: p-22 ("ja tehoa watteiksi"), p-15 Järkevyys ("hieman alle"), and the rounding reasons in p-20, p-24 and p-26.

Checked: the full diff in three languages; my recomputation of p-28 and its tolerance window; the physics in the p-12 and p-18 feedback; the content hash at the start and at the end.
