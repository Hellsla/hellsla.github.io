VERDICT: PASS
CONTENT-HASH: 27af25f373d5c0df

## Blocking

## Polish
- lesson.md:121 (from earlier rounds, still open) — "oli ylityksen aikaan $15{,}341\,\text{km/s}$" gives the JPL mission-status speed, which is a present-day value, not one measured at the 2018 crossing. — Remove "ylityksen aikaan" or give the JPL value its date.

## Checked
- Diff (lesson.md:176): "$0{,}45\,\text{AU}$" became "noin $0{,}5\,\text{AU}$". I recomputed it in one script with the lesson's own data ($s_0 = 119{,}0\,\text{AU}$ on 5 Nov 2018, $v = 15{,}341\,\text{km/s}$, 1 AU = 149 597 870,7 km). The model gives 142,559 AU on 15 Feb 2026 (2659 d). JPL's 143,05 AU minus that is 0,491 AU, so "noin 0,5 AU" is right and no longer suggests false precision. This closes my earlier Polish item.
- The conclusion still holds: 0,5 AU is less than the Earth–Sun offset of up to about 1 AU, and 0,34 % is "alle prosentti".
- The rest of the passage agrees with the change: lesson.md:172 (142,6 AU and 143,05 AU) and the inquiry.json explain model answer ("noin 1 AU:n tarkkuudella", "alle prosentti").
- The fi-easy lesson.md:176 has the same "noin $0{,}5\,\text{AU}$", so the language versions agree.
- The worked-example value for 5 Nov 2026 is unchanged (144,889 AU, which rounds to 144,9 AU).
- The hash was 27af25f373d5c0df at the start and at the end.
