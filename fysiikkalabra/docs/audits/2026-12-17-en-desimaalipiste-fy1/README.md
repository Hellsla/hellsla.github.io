# en-sivun desimaalipiste, fy1-1, fy1-3, fy1-5, fy1-6 (B 478)

`tx()` (fy1-1: myös `OBJ[].lat`) käyttää sivun kielen `format.decimal`-merkkiä, kuten fy1-2 ja fy1-4. Kuvat: `fy1-N-en-{390,1280}-{before,after}.png`
(esikatselu, en-sivu; "before" ajaa saman sim.js:n `DEC = '{,}'`). Pilkkuja `\d,\d` sivun tekstissä (katex mukana), 1280 px:

| sim | ennen | jälkeen |
|---|---|---|
| fy1-1 | 14 | 0 |
| fy1-3 | 40 | 0 |
| fy1-5 | 16 | 0 |
| fy1-6 | 10 | 0 |

fi ja fi-easy: `format.decimal` on pilkku, ei muutosta. Konsolivirheitä ei. `test_sims` ei ajettu tässä sessiossa: sim.js:n muutos tekee
luvuista katselmoinnit vanhentuneiksi (`reviews.py impact`: tiede ja pedagogiikka full, visuaalinen delta), joten sivuja ei rakenneta `site/`en.
