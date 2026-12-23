VERDICT: PASS
CONTENT-HASH: a4e70f78f226044f

## Blocking
- Ei estäviä. Edellisen kierroksen kohta (s16 d, 2. kriteeri) on korjattu ja vastaa nyt 1. kriteeriä ja mallivastausta.

## Polish
- `solutions.md` s16 d: testaus vertaa vain ehjään putkeen, mutta 4. kriteeri vaatii myös muoviputken ajan. Lisää muoviputki mallivastaukseen.
- `inquiry.json` putki-ennuste, 3. vaihtoehto: palaute voisi sanoa, että vastusvoima voi olla painon suuruinen, mutta silloin nopeus on vakio eikä nolla (sovella s16 b).

## Checked
Delta: putki-ennuste (myös 6591e86b0b: tasan yksi oikea vaihtoehto, 3. vaihtoehto fysikaalisesti väärä ja sen palaute oikein), aineisto kolmella putkella (18,7 mW; 35 mW; 0,15 mJ; 118 mJ), s16 b (0,147/2,2 = 6,6 % ≈ 7 %), s16 d, teacher.md. Raollinen rengas (selitystehtävä) on eri tapaus ja oikein.
