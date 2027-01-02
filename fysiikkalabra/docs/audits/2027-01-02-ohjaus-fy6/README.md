# Oppimisen ohjaus FY6:lle (työjono 115.B, 2027-01-02)

Uusi tiedosto on `tavoitteet/fy6.json`: 48 tavoitetta 16 luvussa, ja jokainen luvun tehtävä on vähintään yhdessä tavoitteessa. Tehtäviä, oppituntitekstejä tai yhteistä koodia ei muutettu tässä PR:ssä.

- [linkit.md](linkit.md): mihin kunkin tavoitteen linkit vievät.
- [ohuet.md](ohuet.md): 7 tavoitetta, joilla on alle 3 päätehtävää.
- [nimet.md](nimet.md): paneelin lyhyiden nimien ehdotukset fi, selkosuomi ja en (odottaa opettajan hyväksyntää, ei `lang/`-tiedostoissa).
- [ehdotukset.md](ehdotukset.md): 10 uuden tehtävän luonnokset (odottaa opettajan hyväksyntää). Tiede- ja pedagogiikka-arvioijat lukivat ne kerran; korjattuja tekstejä ei ole luettu uudelleen. Neljän tehtävän kuvaluonnokset ovat [kuvat/](kuvat/)-kansiossa (PNG 390 px:n näytölle, SVG ja lähde `kuvat.py`).

## Huomioitavaa

- Nimet puuttuvat `lang/`-tiedostoista, joten paneeli näyttää toistaiseksi itsearvion väitteet kokonaisina.
- Myöhempään pakettiin: tavoitteella fy6-8-t3 ei ole esimerkkilinkkiä, koska luvun esimerkki laskee vain oikosulkuvirran.
- Myöhempään pakettiin: tavoitteen fy6-16-t3 nykyiset päätehtävät koskevat johdon lämpenemistä, eivät löysää liitosta. Luonnos fy6-16-L2-10 koskee liitosta.

## Tarkistukset (paikallinen koonti)

- `python scripts/tavoitteet.py`: 0 virhettä. FY6:n varoitukset koskevat vain päätehtävien määrää.
- fi, en ja selkosuomi, 1280 ja 390 px: 16 lukua, kunkin paneelissa 3 tavoitetta, ei vaakaylivuotoa eikä sivuvirheitä.
- Kaikki 3168 linkkikohdetta löytyvät kootuilta sivuilta, ja 672 ankkurihypyssä kohde näkyy.

![Luvun paneeli 1280 px](paneeli-1280.png)

![Luvun paneeli 390 px](paneeli-390.png)

## Uudet tehtävät sivulla

[sivut/](sivut/): kuvakaappaukset 390 px:n näytöllä (kuvalliset ja taulukollinen tehtävä, kolme muuta, yksi ratkaisu auki, yksi en ja yksi selkosuomi). Katselmointien jälkeen odottavat korjaukset eivät vielä näy kuvissa.
