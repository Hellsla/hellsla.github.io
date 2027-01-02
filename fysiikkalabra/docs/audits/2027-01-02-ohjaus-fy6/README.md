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

## Katselmoinnin korjaukset (B 1271)

Koordinaattori hyväksyi nämä valtuutuksella B 910. Oikeat vastaukset, luvut ja vaihtoehtojen järjestys eivät muuttuneet. Samat muutokset on tehty käännöksiin (en, selkosuomi).

| Tehtävä | NYT | UUSI |
|---|---|---|
| fy6-1-L1-11, kuvan vaihtoehtoinen teksti | yläsivulla kytkin, | yläsivulla kytkin, jonka vipu on toisesta päästä irti, |
| fy6-6-L2-10, Annettu | lämpötila hetkillä $t = 600$ s ja $t = 900$ s $56$ °C | lämpötila $56$ °C hetkillä $t = 600$ s ja $t = 900$ s |
| fy6-10-L1-11 | piste P | piste $P$ (kaavana kaikkialla tehtävässä ja ratkaisussa) |
| fy6-10-L2-12 | negatiivinen testivaraus | negatiivinen varaus |
| fy6-11-L2-09, tehtävä | lähemmäs positiivista levyä kaukana levyjen reunoista. | lähemmäs positiivista levyä. Pallo on koko ajan kaukana levyjen reunoista. |
| fy6-11-L2-09, palaute | Myös kauempana olevat varaukset vaikuttavat, ja niiden voimat ovat mukana kentässä. | Myös kauempana olevat varaukset vaikuttavat palloon, joten niidenkin voimat on otettava huomioon. |
| fy6-11-L2-09, palaute | Sama suunta ei vielä takaa samaa suuruutta. | Suunnasta ei voi suoraan päätellä suuruutta. |
| fy6-16-L2-10, tehtävä | liitoksen kosketusresistanssi on $0{,}20\,\Omega$ | liitoksen kosketusresistanssi $R_\text{k}$ on $0{,}20\,\Omega$ |
