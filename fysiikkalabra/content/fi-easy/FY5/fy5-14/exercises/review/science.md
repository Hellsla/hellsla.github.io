VERDICT: PASS
CONTENT-HASH: 089bb944e1a97cda

## Blocking
None.

## Polish
None.

## Checked
- Delta only: exercises.json captions (provenance badge removed, data unchanged), L2-07 text, new L2-09; solutions.md Kaava steps; answers.py L2-09.
- Kaava rows: the source files hold `aligned` blocks (the diff shows them flattened). Every row is correct: each Doppler derivation starts from f = v/λ, λ = (v ± v_L)T_0 or v_rel = v + v_H, and L3-04 from f_1, then f. They give the same final formula as before, so no answer changes.
- L1-04 reasonableness: (415 − 397)/415 = 4,34 % → 4,3 %, a correct fix. L2-02 "3,70 or 3,7" is right for the box.
- L2-07: the student's formula is now f = f_0(v + v_H)/v, the chapter's moving-listener formula with v_H. It is unambiguous: the student put the car's 30,0 m/s in the listener's slot (500·370/340 = 544,1 → 544 Hz, as the task says). The solution says what the error is (a moving-listener formula used for a moving source) and finds 500·340/310 = 548,4 Hz with v_L. This matches the chapter's notation.
- L2-09 recomputed: λ = v/f gives 343/432 = 0,79398 m → 0,794 m (the box, tolerance 2 %) and 343/440 = 0,77955 m → 0,780 m. Δλ = 1,44 cm. Δf/440 = 1,82 % and λ ratio 1,85 %. The beat frequency is 8 Hz. 8/25 = 0,32 of a semitone; a log check gives 31,8 cents out of 101 cents, so "noin kolmannes" holds. Light/sound frequency ratio about 1,3·10^12 ("noin 10^12-kertainen") is right. answers.py lines agree.
- L2-09 physics: sound speed does not depend on frequency; the frequency stays and λ shifts with temperature; the hertz is a man-made unit, so 432 is no property of nature; sound is a mechanical wave and light an electromagnetic one. All correct and within FY5's sound and wave contents. The design in d) (random groups, blinding, a measure chosen beforehand, enough subjects, peer review, replication) is sound.
- L2-09 source: I fetched the Yle article (25.1.2020). Every claim the solution gives it is in the article: a trained ear tells apart a 2 Hz change; 415 Hz is almost exactly a semitone lower; 390–460 Hz is the usual historical range; the calming and healing claims; Prince's linked site, the colour spectrum and the chakras; 103+107+109+113 and 864/86 400; the Nazi theory; "no scientific grounds". No measured data is invented.
- Hash 089bb944e1a97cda (`--lang fi-easy`) at the start and at the end.
