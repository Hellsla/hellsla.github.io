VERDICT: FAIL
CONTENT-HASH: dbb608bd40d14824

## Blocking
- content/fi/FY1/fy1-2/exercises/exercises.json:354 (fy1-2-L2-09, the reason "$s = c\cdot3{,}2$") — A: the feedback says $9{,}6\cdot10^{8}\,\text{m}$ is "yli kolmanneksen etäisyydestä Kuuhun". The Moon is $3{,}84\cdot10^{8}\,\text{m}$ away, so the distance is about 2,5 times the Earth–Moon distance. — Write "noin kaksi ja puoli kertaa Maan ja Kuun etäisyys".

## Polish
- solutions.md:299 (L2-09, Järkevyys) — "noin kymmenen senttimetriä on prosessorin piirin mittaluokkaa": a processor die is about 1–3 cm across, so 9 cm is several die widths, about the size of the package or board. Say "vain muutaman piirin mitan" or "emolevyn mittaluokkaa".
- solutions.md:287 — "Jos prosessori olisi tavallinen nopeampi tai hitaampi" is garbled. Write "Tavallisen prosessorin taajuus on välillä …".
- exercises.json (L2-09, reason "$s = cf$") — the unit argument is right ($\text{m/s}^2$). The bare number $9{,}6\cdot10^{17}$ adds nothing; you could drop it.

## Checked
- Recomputed: $s = c/f = 2{,}998\cdot10^{8}/3{,}2\cdot10^{9} = 0{,}0937\,\text{m}$, mantissa 9,37 → $10^{-1}\,\text{m}$. The extremes 2,5 and 4,0 GHz give 0,120 m and 0,075 m, both $10^{-1}$ (R2). R1 holds. answers.py runs and its asserts hold.
- Distractors, each tied to a named error: kilometres instead of metres gives $9{,}4\cdot10^{-5}$ → $10^{-4}$; G = $10^{10}$ gives $9{,}4\cdot10^{-3}$ → $10^{-2}$; G = $10^{8}$ gives 0,94 m → $10^{0}$. All right.
- Reasons: exactly one correct ($s = c/f$). Unit check for $cf$ right. $t = 1/f = 3{,}1\cdot10^{-10}$ s right, 94 mm right.
- Diff solutions.md:252: dropping "= 3,2·10⁹ Hz" changes nothing.
- Layout at 360 px passed in the deterministic checks.
- The hash was dbb608bd40d14824 at the start and at the end.
