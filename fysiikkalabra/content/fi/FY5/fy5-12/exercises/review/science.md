VERDICT: FAIL
CONTENT-HASH: 22e530fcc46a501b

## Blocking
- solutions.md:112 (L3-02, Vastaus) — **A**: "kaksi merkitsevää numeroa kuten taajuuksissa 10,0 Hz ja 14,0 Hz ja nopeudessa 24 cm/s" is false after the change: 10,0 Hz and 14,0 Hz have three significant figures (a decimal number's trailing zeros count). The limiting data are the speed and the frequency difference — fix: "kaksi merkitsevää numeroa kuten nopeudessa 24 cm/s ja taajuuksien erotuksessa 4,0 Hz".

## Polish

## Checked
- Delta review, round 1: only the diff since 1fdc5783415d5536 was judged.
- L3-02: Δs = 24/(14,0 − 10,0) = 6,0 cm; ratios 2,5 and 3,5, and 3,0 at 12 Hz; there is no other rest frequency between them, as the new sentence says. The key 6.0 is unchanged.
- L2-05: the signed path difference d − 2x changes by one wavelength between neighbouring minima, also across the midpoint, where |d − 2x| does not; the correction is right. Δx = 0,250 m, f = 680 Hz; the difference 1,25 m has three figures.
- L3-05: s₁ = 4,2122 m, s₂ = 4,0128 m, Δs = 0,1994 m, f = 852,6 Hz; at the second point 5,3217 m, 4,7223 m, 0,5994 m, 850,9 Hz. The printed distances now give the printed differences.
- L3-05: "kasvaa koko ajan" is right; the growth is not uniform.
- answers.py: only a comment changed.
- Hash 22e530fcc46a501b at the start and the end.
