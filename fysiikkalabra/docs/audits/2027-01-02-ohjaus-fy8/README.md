# Oppimisen ohjaus FY8:lle (työjono 115.B, 2027-01-01)

Uusi tiedosto on `tavoitteet/fy8.json`: 48 tavoitetta 16 luvussa, ja jokainen luvun tehtävä on vähintään yhdessä tavoitteessa. Tehtäviä, oppituntitekstejä tai yhteistä koodia ei muutettu tässä PR:ssä.

- [linkit.md](linkit.md): mihin kunkin tavoitteen linkit vievät.
- [nimet.md](nimet.md): lyhyet nimiehdotukset fi, en ja selkosuomi (odottaa opettajan hyväksyntää).
- [ohuet.md](ohuet.md): 9 tavoitetta, joilla on alle 3 päätehtävää.
- [ehdotukset.md](ehdotukset.md): 13 uuden tehtävän luonnokset (odottaa opettajan hyväksyntää).
- [kuvat/](kuvat/): kolmen tehtävän kuvaluonnokset (`kuvat.py` piirtää ne `scripts/figlib.py`:llä).

## Ennen yhdistämistä

Sivu hakee tavoitteen nimen `lang/`-tiedostoista (`g_fy8-…`). Puuttuva nimi näkyy paneelissa «Tänään sinulle» ja «Muistatko vielä?» tyhjänä. Siksi hyväksytyt nimet lisätään `lang/`-tiedostoihin (yhteinen muutos) ennen tätä PR:ää tai samalla kertaa.

## Huomiot luokittelusta

Muutama tehtävä ei mittaa mitään luvun kolmesta väitteestä. Ne ovat sivutehtävinä lähimmässä tavoitteessa: fy8-4-L1-07 ja L1-10, fy8-6-L1-08, fy8-13-L1-08, fy8-14-L1-05 ja L2-01, fy8-15-L1-05 sekä fy8-16-L3-04 (pimeä aine).

## Tarkistukset (paikallinen koonti)

- `python scripts/tavoitteet.py`: 0 virhettä. Varoitukset koskevat alle neljän päätehtävän tavoitteita ja selkosuomen teorialinkkejä: osassa lukuja (5, 6, 8, 11, 12, 14) käännöksen kappalejako eroaa suomesta, joten «Lue teoria» vie osan alkuun.
- fi, en ja selkosuomi, 1280 ja 390 px: 16 lukua, jokaisen paneelissa 3 tavoitetta. Paneelit avattuina ei vaakaylivuotoa eikä sivuvirheitä.
- Kaikki 1602 linkkikohdetta (teoria, simulaatio, esimerkki, tehtävät) löytyvät kootuilta sivuilta. Linkkejä ei klikattu yksitellen.

![Luvun paneeli 1280 px](paneeli-1280.png)

![Luvun paneeli 390 px](paneeli-390.png)
