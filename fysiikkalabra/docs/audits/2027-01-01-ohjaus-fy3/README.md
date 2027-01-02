# Oppimisen ohjaus FY3:lle (työjono 115.B, 2027-01-01)

Uusi tiedosto on `tavoitteet/fy3.json`: 48 tavoitetta 16 luvussa, ja jokainen luvun tehtävä on vähintään yhdessä tavoitteessa. Tehtäviä, oppituntitekstejä tai yhteistä koodia ei muutettu tässä PR:ssä.

- [linkit.md](linkit.md): mihin kunkin tavoitteen linkit vievät.
- [ohuet.md](ohuet.md): 11 tavoitetta, joilla on alle 3 päätehtävää, ja tehtäväidea kullekin.
- [nimet.md](nimet.md): alkuperäiset nimiehdotukset. Hyväksytyt nimet (B 1248) ovat `lang/`-tiedostoissa ja eroavat näistä osin.
- [ehdotukset.md](ehdotukset.md): luonnokset uusiksi tehtäviksi (odottaa opettajan hyväksyntää).

## Yhteiset muutokset

Nimet, paneelin otsikon kaava ja käännösten teoria-ankkurit korjattiin PR:ssä #2281. Jos käännöksen osassa on eri määrä kappaleita kuin suomeksi, «Lue teoria» vie osan alkuun (`tavoitteet.py` varoittaa).

## Tarkistukset (paikallinen koonti)

- `python scripts/tavoitteet.py`: 0 virhettä.
- fi, en ja selkosuomi, 1280 ja 390 px: 16 lukua, kunkin paneelissa 3 tavoitetta, ei vaakaylivuotoa eikä sivuvirheitä. Luvuista fy3-1, fy3-7 ja fy3-11 avattiin jokainen paneelin linkki selaimessa.
- Kaikki 1869 linkkikohdetta (teoria, simulaatio, esimerkki, tehtävät) löytyvät kootuilta sivuilta.
- Ennen #2281:n yhdistämistä tehty koko sivuston vertailu: vain 51 FY3-sivua muuttui, FY4 oli tavulleen sama.
- #2281:n jälkeen: yhdeksän lisätyn teorialinkin kohde näkyy kaikilla kolmella kielellä ja molemmilla leveyksillä; `test_harjoittelu.py` läpi.

![Luvun paneeli 1280 px](paneeli-1280.png)

![Luvun paneeli 390 px](paneeli-390.png)
