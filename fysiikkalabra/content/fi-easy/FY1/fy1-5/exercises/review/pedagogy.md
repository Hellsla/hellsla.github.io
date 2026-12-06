VERDICT: PASS
CONTENT-HASH: f65f193ec6270d68
SCOPE: delta added-exercise from 6a399b982c551e10 base a8afc1694213

## Blocking
(none)

## Polish
- exercises.json fy1-5-L2-09, option 10^3 feedback — "36 · 60 ≈ 2 · 10^3" is hours converted to minutes (2160 min), not seconds; say "tunnit on muunnettu minuuteiksi (36 · 60 = 2160) ja luku on luettu sekunneiksi".
- Reason 4 ("5 m/s") can go with the correct option 10^5; the feedback already says the reasoning is wrong, but one clause such as "vaikka vastaus 10^5 voi sattua oikeaksi" would make the point explicit.
- Solution "Mallivastaus: Aika saadaan matkasta ja vauhdista. Lasku tehdään vaihe vaiheelta." is filler; could be dropped.

## Checked
- Round 2 fixes verified: 10^7 option now "0,08 km/h" (180 km / 2160 h = 0,083); reason 4 no longer claims a link to 10^4 and computes 3,6·10^4 s = 10 h, 5 m/s = 18 km/h.
- Each wrong option has a nameable error: 10^3 (unit conversion by 60), 10^4 (car speed 50 km/h gives 1,3·10^4 s), 10^7 (double conversion 7,8·10^6 s); feedback computes the consequence.
- R1: reference mantissa 1,3 (not 2,5...3,5). R2: 4...6 km/h gives 1,08...1,62·10^5 s, always 10^5.
- Reasons: t = sv (unit km²/h), missing 3600, speed unit confusion; each a real misconception with repairing feedback.
- Level 2 fits (assumption, two-step conversion, order of magnitude); no repeat of the Voyager example or other exercises; kind mix in set good.
- Solution has the seven stages, symbolic first, check with the 4...6 km/h range.
- Options are short for 360 px; reasons are one to two lines.
