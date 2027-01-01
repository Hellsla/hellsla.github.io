# Oppimisen ohjaus FY3:lle (työjono 115.B, 2027-01-01)

Uusi tiedosto on `tavoitteet/fy3.json`: 48 tavoitetta 16 luvussa, ja jokainen luvun tehtävä on vähintään yhdessä tavoitteessa. Tehtäviä, oppituntitekstejä tai yhteistä koodia ei muutettu.

- [linkit.md](linkit.md): mihin kunkin tavoitteen linkit vievät.
- [ohuet.md](ohuet.md): 11 tavoitetta, joilla on alle 3 päätehtävää, ja tehtäväidea kullekin.
- [nimet.md](nimet.md): ehdotetut lyhyet nimet (odottaa hyväksyntää).

## Tarvittavat yhteiset muutokset (ei tässä PR:ssä)

1. **Ennen yhdistämistä:** `g_fy3-*`-nimet `lang/`-tiedostoihin. Ilman niitä «Tänään sinulle» näyttää tyhjän nimen («Harjoittele: »), kuva [tanaan-390.png](tanaan-390.png).
2. Paneelin otsikko näyttää luvun nimen kaavan raakana (`$G = mg$`): fy3-1, fy3-6 ja fy3-10. Nimi tulee `scripts/build.py`:n `guidance_module`-funktiosta ja `templates/ohjaus.js` kirjoittaa sen tekstinä.
3. `scripts/build.py`:n `theory_anchors`: kun käännöksessä on osassa eri määrä kappaleita, ankkuri menee otsikon perään. `##`-otsikossa tämä kaataa koonnin (`KeyError: 'Ydinajatus'`). Siksi yhdeksän tavoitteen (fy3-5-t1…t3, fy3-8-t3, fy3-10-t1…t3, fy3-12-t1, fy3-16-t3) `theory` on `null`, ja «Lue teoria» vie Teoria-vaiheen alkuun. Korjauksen jälkeen kappaleankkurit voi lisätä.

## Tarkistukset (paikallinen koonti)

- `python scripts/tavoitteet.py`: 0 virhettä.
- fi, en ja selkosuomi, 1280 ja 390 px: 16 lukua, kunkin paneelissa 3 tavoitetta, ei vaakaylivuotoa eikä sivuvirheitä. Luvuista fy3-1, fy3-7 ja fy3-11 avattiin jokainen paneelin linkki selaimessa.
- Kaikki 1869 linkkikohdetta (teoria, simulaatio, esimerkki, tehtävät) löytyvät kootuilta sivuilta.
- Koko sivuston vertailu `main`-haaran koontiin: vain 51 FY3-sivua muuttui, FY4 on tavulleen sama.

![Luvun paneeli 1280 px](paneeli-1280.png)

![Luvun paneeli 390 px](paneeli-390.png)
