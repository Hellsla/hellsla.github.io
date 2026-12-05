VERDICT: FAIL
CONTENT-HASH: d161bcd6b910c57d

## Blocking
- exercises.json fy1-1-L1-11, option 10^4 feedback: "Tarkista, ettei kymmenpotenssien eroa (viisi askelta) ole luettu väärin" tells the student the gap is five steps. The right answer 10^6 comes from -4 - (-10) = 6 steps (hair 7·10^-5 rounds up to 10^-4). The feedback therefore pushes a student who got it right towards 10^5, which is the wrong answer, and contradicts the model answer. Fix: name the real error, e.g. "Tämä saadaan, jos hiuksen suuruusluokaksi otetaan 10^-6 tai lasketaan askeleet väärin; hius 7·10^-5 m on lähempänä 10^-4 m:ä, jolloin askelia on kuusi."
- exercises.json fy1-1-L1-11, wrong options: none of them gives a nameable reasoning error. 10^2, 10^4 and 10^8 only state which atom size they would need. The plan requires feedback that names the faulty reasoning and computes its consequence. The most common error is missing: taking 7·10^5 as 10^5 and ignoring the rule that a mantissa over 3 rounds up. Fix: replace 10^2 or 10^8 with 10^5 ("lukumäärä 7·10^5 on suuruusluokkaa 10^5: unohdettu pyöristys, kerroin 7 on yli 3, joten 10^6"). Give 10^4 and 10^8 a named cause, e.g. a mistake in the exponent subtraction or dividing the wrong way round.
- solutions.md, Järkevyys of fy1-1-L1-11: "atomi on noin 10^5 kertaa pienempi kuin hius: viisi kymmenpotenssin askelta" contradicts the answer 10^6 and the mental estimate 10^-4 : 10^-10. Fix: "hius on noin 10^6 kertaa atomin paksuinen (7·10^5, kuusi askelta suuruusluokissa)".

## Polish
- 10^8 feedback: "melkein ytimen kokoisen" is wrong, because 7·10^-13 m is still about 100 times a nucleus (10^-15…10^-14 m). Write "ytimen kokoluokkaa lähellä".
- Level 1 has `kind` "reasoning" but no reasons. The `model` kind is enough.
- The "Oletukset" paragraph in the solution is one long sentence. Split it.

## Checked
- The data (hair 7·10^-5 m, atom 10^-10 m) is defensible and the task is level 1. It is a division and an order-of-magnitude rounding, distinct from the worked example and from L1-04, L1-05 and L1-08.
- The correct answer is consistent: 7·10^5, mantissa 7 > 3, so 10^6. R1 holds.
- R2 holds: with hair 5·10^-5…10^-4 m and atom 0,9…1,1·10^-10 m, N is 4,5·10^5…1,1·10^6, always 10^6.
- The text states the situation first and the question last. The Finnish reads well.
- The calculation shows the formula in symbols, then the substitution.
- The options are short, so they should fit 360 px. I did not open the captures.
