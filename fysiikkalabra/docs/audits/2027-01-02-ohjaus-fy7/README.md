# Oppimisen ohjaus FY7:lle (työjono 115.B, 2027-01-02)

Uusi tiedosto on `tavoitteet/fy7.json`: 48 tavoitetta 16 luvussa, ja jokainen luvun 375 tehtävästä on vähintään yhdessä tavoitteessa. Tehtäviä, oppituntitekstejä tai yhteistä koodia ei muutettu tässä PR:ssä.

- [linkit.md](linkit.md): mihin kunkin tavoitteen linkit vievät.
- [ohuet.md](ohuet.md): 18 tavoitetta, joilla on alle 3 päätehtävää.
- [ehdotukset.md](ehdotukset.md): 32 tehtäväluonnosta (odottaa opettajan hyväksyntää).
- [kuvat/](kuvat/): 12 tehtäväkuvan luonnokset (PNG 390 px, SVG ja lähde `kuvat.py`); ei vielä `content/`-tiedostoissa.
- [nimet.md](nimet.md): tavoitteiden lyhyet nimet (odottaa opettajan hyväksyntää).

## Ennen yhdistämistä

Nimet puuttuvat `lang/`-tiedostoista. Kun kartta on `main`issa, ohjauspaneeli näkyy FY7:n sivuilla, ja ilman nimiä «Tänään sinulle»- ja «Muistatko vielä?» -rivien nimen kohta jää tyhjäksi. Nimet lisätään siksi ennen tämän yhdistämistä tai sen kanssa (yhteinen muutos).

## Huomioita

- `fy7-4-t3` (tasavirtamoottori ja kaiutin) ja `fy7-15-t1` (polarisaatio ja poikittaisuus): kummallakaan ei ole yhtään päätehtävää.
- `tavoitteet.py` varoittaa kohdista, joissa selkosuomen (tai englannin) osassa on eri määrä kappaleita kuin suomeksi. Niissä «Lue teoria» vie osan alkuun.

## Tarkistukset (paikallinen koonti)

- `python scripts/tavoitteet.py`: 0 virhettä.
- fi, en ja selkosuomi, 1280 ja 390 px: 96 paneelia (16 lukua × 3 kieltä × 2 leveyttä), kussakin 3 tavoitetta; 2838 linkkikohdetta löytyy koottujen lukujen sivuilta; ei vaakaylivuotoa eikä sivuvirheitä.
- Tavoite ilman päätehtäviä neuvoo paneelissa «Kertaa teoria ja esimerkki», vaikka esimerkkilinkkiä ei ole (`fy7-4-t3`).

![Luvun paneeli 1280 px](paneeli-1280.png)

![Luvun paneeli 390 px](paneeli-390.png)
