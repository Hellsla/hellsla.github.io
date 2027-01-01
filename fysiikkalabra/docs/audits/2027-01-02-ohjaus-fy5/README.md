# 115.B: FY5:n henkilökohtainen oppimisen ohjaus

Kartta on tiedostossa `tavoitteet/fy5.json` (17 lukua, 51 tavoitetta, jokainen tehtävä vähintään yhdessä tavoitteessa).

- `linkit.md`: mihin teoriaan, simulaatioon ja esimerkkiin kukin tavoite vie, ja tehtävien määrät.
- `nimet.md`: tavoitteiden lyhyet nimet (fi, selkosuomi, en). **Odottaa opettajan hyväksyntää.**
- `ohuet.md`: 13 tavoitetta, joilla on alle 3 päätehtävää.
- `ehdotukset.md`: 22 uuden tehtävän luonnokset. **Odottaa opettajan hyväksyntää.**
- `kuvat/`: viiden tehtäväluonnoksen kuvat (PNG 390 px:n leveydellä, SVG ja lähdekoodi `piirra.py`). Luonnoksia.
- `paneeli-1280.png`, `paneeli-390.png`: luvun 3 tavoitepaneeli.

## Tarkistukset

- `python scripts/tavoitteet.py`: ei virheitä. Varoitukset ovat alle 4 päätehtävän tavoitteita sekä kaksi selkosuomen kohtaa
  (fy5-9-t1 ja t2: «Lue teoria» vie jakson alkuun).
- Sivut rakennettiin repon väliaikaisessa kopiossa (`build.py --all`), johon ehdotetut nimet oli lisätty. Paneelin kaikki
  593 linkkikohdetta löytyvät rakennetuilta sivuilta suomeksi, englanniksi ja selkosuomeksi.
- FY5-sivu 1280 ja 390 px:n leveydellä kolmella kielellä: ei vaakavieritystä eikä JavaScript-virheitä. Tarkistus kattoi
  luvun 3 paneelin ja «Tänään sinulle» -osan.

## Ennen yhdistämistä

Ilman `harjoittelu.g_fy5-*`-nimiä `lang/*.json`-tiedostoissa paneeli näyttää nimien kohdalla tyhjää. Kartta yhdistetään
siksi vasta nimien kanssa tai niiden jälkeen.
