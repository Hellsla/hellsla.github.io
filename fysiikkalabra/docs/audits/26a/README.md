# 26a PR 1: pitkien tehtävien laskukohtien vastauskenttä (fy9-liike), ennen ja jälkeen

Kuvat: `ennen-<leveys>-tehtava.png` (main), `jalkeen-<leveys>-tehtava.png` (kentät näkyvissä), `jalkeen-<leveys>-tarkistettu.png`
(a oikein, c etumerkkivirhe: "Tarkista etumerkki ja suunta."). Leveydet 390 ja 1280 px, tehtävä fy9-liike-s1.

Kentän saavat fy9-liike:n 9 kohtaa: s1 a, s1 c, s2 a, s4 b, s5 a, s6 a, s7 a, s7 b, s7 d. Ilman kenttää jäävät listavastaukset (s2 b, s2 d, s7 c, s8 a),
toleranssi yli 5 % (s3 b, s3 c, s6 b), jatkokohdat (s1 b, s2 d, s3 c, s6 b, s6 c, s8 b, s8 c) sekä graph-, word- ja choice-kohdat.


# PR 2: loput FY9-yksiköt (yhteensä 102 kenttää, 13 yksikköä)

Kuvat: `pr2-390-fy9-voimat-s1.png`, `pr2-390-fy9-tasavirta-s2.png` (390 px, kentät näkyvissä). Ei koetta (fy9-koe) eikä harjoituskoetta (fy9-harjoituskoe); tasks.json ei muutu, katselmoinnit pysyvät voimassa.
Jatkokohdat, joita teksti tai Annettu-rivi ei paljasta, ovat `practice.LONG_CHECK_SKIP`-listalla (10 kohtaa: aallot s6 c, kaasut s1 c / s2 c / s9 c, säilymislait s2 c / s6 c / s6 d, voimat s8 c / s8 d, ympyräliike s6 b); `"check": false` tasks.json:iin muuttaisi yksikön sisältötiivistettä ja pudottaisi sivun.

| Yksikkö | Kenttiä | Kohdat | Jätetty (syy) |
|---|---|---|---|
| fy9-aallot | 12 | s1 c, s2 a, s2 b, s2 c, s3 c, s5 a, s6 a, s6 b, s6 d, s7 b, s7 d, s8 a | jatkokohta: s3 d, s6 c, s8 b, s8 c; toleranssi yli 5 %: -; lista- tai moniosainen vastaus: s1 a, s1 b, s7 a; muu laji (graph, word, choice): 11 kohtaa |
| fy9-energia | 8 | s1 a, s2 a, s2 c, s5 a, s6 a, s8 b, s8 d, s9 c | jatkokohta: s1 b, s3 c, s6 b, s8 c, s9 d; toleranssi yli 5 %: s3 b; lista- tai moniosainen vastaus: s2 b, s6 c, s7 a, s7 b, s8 a, s9 a, s9 b; muu laji (graph, word, choice): 13 kohtaa |
| fy9-kaasut | 12 | s1 a, s2 a, s4 b, s5 a, s6 a, s6 b, s7 a, s8 a, s8 b, s8 c, s9 a, s9 b | jatkokohta: s1 b, s1 c, s2 b, s2 c, s3 b, s3 c, s7 c, s9 c; toleranssi yli 5 %: -; lista- tai moniosainen vastaus: s7 b; muu laji (graph, word, choice): 10 kohtaa |
| fy9-kokeellisuus | 4 | s2 c, s5 a, s7 b, s8 a | jatkokohta: s4 b, s6 c, s6 d, s8 b; toleranssi yli 5 %: s4 c, s5 b; lista- tai moniosainen vastaus: s3 b, s7 c, s8 c; muu laji (graph, word, choice): 17 kohtaa |
| fy9-lampo | 7 | s1 a, s2 a, s5 a, s6 a, s7 a, s8 a, s8 b | jatkokohta: s1 b, s2 b, s2 c, s3 b, s5 b, s6 b, s6 c, s7 b, s7 c, s8 c, s8 d; toleranssi yli 5 %: s3 c; lista- tai moniosainen vastaus: -; muu laji (graph, word, choice): 10 kohtaa |
| fy9-magnetismi-valo | 7 | s2 c, s3 c, s6 a, s7 a, s7 b, s8 a, s8 c | jatkokohta: s1 c, s3 d, s6 d, s7 c, s9 b; toleranssi yli 5 %: -; lista- tai moniosainen vastaus: s1 a, s1 b, s2 a, s2 b, s5 a, s6 b, s6 c, s7 d, s8 b, s9 a; muu laji (graph, word, choice): 12 kohtaa |
| fy9-mittaaminen | 3 | s2 a, s2 b, s7 a | jatkokohta: s2 c, s3 e, s7 c, s8 b; toleranssi yli 5 %: s1 b; lista- tai moniosainen vastaus: s1 a, s3 c, s3 d, s6 c; muu laji (graph, word, choice): 17 kohtaa |
| fy9-moderni | 12 | s1 a, s1 b, s2 a, s5 a, s6 c, s6 d, s7 c, s8 a, s8 b, s8 d, s9 a, s9 c | jatkokohta: s1 c, s1 d, s2 c, s3 c, s8 c, s9 b; toleranssi yli 5 %: -; lista- tai moniosainen vastaus: s2 b, s3 d, s6 a, s6 b, s7 b; muu laji (graph, word, choice): 12 kohtaa |
| fy9-sahkokentta | 5 | s1 a, s3 c, s6 a, s7 a, s8 c | jatkokohta: s1 b, s1 c, s1 d, s6 b, s7 b, s7 c, s7 d; toleranssi yli 5 %: s3 d, s8 a; lista- tai moniosainen vastaus: s2 a, s2 b, s2 c, s5 a, s6 c, s8 b, s8 d; muu laji (graph, word, choice): 9 kohtaa |
| fy9-sailymislait | 6 | s1 a, s1 c, s2 a, s2 b, s5 a, s6 a | jatkokohta: s2 c, s6 c, s6 d; toleranssi yli 5 %: s7 a, s7 d, s8 a, s8 b; lista- tai moniosainen vastaus: s1 b, s3 c, s3 d, s6 b, s7 b, s7 c, s8 c, s8 d; muu laji (graph, word, choice): 9 kohtaa |
| fy9-tasavirta | 9 | s2 a, s2 b, s5 a, s6 a, s6 b, s6 c, s6 d, s7 c, s8 a | jatkokohta: s1 b, s1 d, s2 d, s3 c, s3 d, s7 d; toleranssi yli 5 %: s7 a; lista- tai moniosainen vastaus: s1 a, s2 c, s3 b, s8 b, s8 c; muu laji (graph, word, choice): 9 kohtaa |
| fy9-voimat | 7 | s1 b, s1 c, s2 b, s5 a, s6 a, s7 c, s8 a | jatkokohta: s2 c, s6 b, s7 b, s8 b, s8 c, s8 d; toleranssi yli 5 %: s3 d; lista- tai moniosainen vastaus: s3 b, s7 a; muu laji (graph, word, choice): 14 kohtaa |
| fy9-ympyraliike | 10 | s2 b, s3 c, s5 a, s6 a, s7 a, s7 b, s7 d, s8 a, s9 a, s9 c | jatkokohta: s1 b, s1 c, s3 d, s6 b, s8 b, s8 c, s9 b; toleranssi yli 5 %: -; lista- tai moniosainen vastaus: s1 a, s2 a, s2 c, s6 c; muu laji (graph, word, choice): 14 kohtaa |
