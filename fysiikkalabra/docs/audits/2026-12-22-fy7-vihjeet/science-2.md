VERDICT: FAIL (1 Major text in two tasks, 2 Polish)

Scope: only the added `mistakes` hints in packet 2 (fy7-9 ... fy7-16): 110 tasks, 152 wrong values, each in fi, en and fi-easy.

## Major

1. **fy7-14-L1-03, value 181.2, and fy7-14-L2-07, value 195.7 (fi, en, fi-easy).** The hint asks at *which* surface the reflected wave is inverted. In these coatings (1.00 -> 1.38 -> 1.52) it is inverted at **both**. The wrong value is d = λ/(2n), which is what a student gets by assuming one inversion (2nd = kλ, k = 1). The hint therefore supports the mistake it should correct. The same text is right in fy7-14-L1-04, L1-07 and L2-04 (one inversion); keep it there. Proposed text for these two values:
   - fi: Tarkista interferenssiehto. Tutki kumpikin pinta erikseen: kääntyykö heijastuva aalto siinä? Päättele siitä, kuinka suuri matkaero heikentää heijastusta.
   - en: Check the interference condition. Look at each surface separately: is the reflected wave inverted there? Use this to work out what path difference weakens the reflection.
   - fi-easy: Tarkista interferenssiehto. Tutki molemmat pinnat erikseen. Kääntyykö heijastuva aalto? Kuinka suuri matkaero heikentää heijastusta?

## Polish

2. **fy7-11-L1-03, value 1.619 (fi, en; fi-easy is fine).** The value is 45.0 : 27.8, the ratio of the angles. The hint says the student used the refractive index on the angles, but the index is the unknown here. Proposed first sentence (keep the second):
   - fi: Laskit taitekertoimen suoraan kulmien suhteesta.
   - en: You calculated the refractive index directly from the ratio of the angles.
3. **fy7-16-L2-01, value 0.56 (fi, en, fi-easy).** "Kierrostaajuus" / "rotation frequency" does not fit: nothing rotates in a wireless charger, and 140 kHz is the frequency of the alternating field. Proposed:
   - fi: Tarkista tekijä 2π. Taajuus ja kulmataajuus ovat eri suureita.
   - en: Check the factor 2π. The frequency and the angular frequency are different quantities.
   - fi-easy: Tarkista 2π. Taajuus ja kulmataajuus ovat eri asioita.

## Checked

- All 152 wrong values were recomputed by script from the mistake each hint names (for item 2, from the ratio of the angles); all agree within 0.2 %.
- No wrong value is within 5 % of the correct answer.
- No hint states the correct answer.
- Apart from the items above, the physics and numbers in the hints are correct, and en and fi-easy agree with fi in meaning (some fi-easy hints leave out a secondary prompt, which does not mislead).
