# FY9:n EN+FI-kalvojen sanastopalkki (työjono 122)

14 jaksoa, 209 kalvoa, 390 termiriviä, 159 eri termiä, 107 uutta sanaparia `sanasto.json`:n lopussa (vanhoja ei muutettu).
Koejaksoilla (`fy9-koe`, `fy9-harjoituskoe`) ei ole kalvoja. Vain `kalvot_sanasto.json` ja `sanasto.json` muuttuivat; suomen- ja englanninkieliset kalvot ovat ennallaan.

## Kuvat
`<jakso>-kaikki.jpg`: EN+FI-kalvot kaikki vaiheet näkyvissä. `suomennos-T-fy9-moderni-ennuste.png`: T-näkymä. Termit: `termit.md`.

## Luvut ja testit (`test_oppituntikalvot.py --deck`)
| jakso | kalvoja | palkillisia | termejä | ilman palkkia | testi |
|---|---|---|---|---|---|
| fy9-aallot | 15 | 12 | 29 | aallot, tunnista, kooste | 750 passed, 0 failed |
| fy9-energia | 14 | 12 | 23 | tunnista, kooste | 707 passed, 0 failed |
| fy9-kaasut | 16 | 13 | 29 | simulaatio, tunnista, kooste | 766 passed, 0 failed |
| fy9-kokeellisuus | 15 | 12 | 30 | suunnitelma, tunnista, kooste | 726 passed, 0 failed |
| fy9-lampo | 15 | 13 | 34 | tunnista, kooste | 732 passed, 0 failed |
| fy9-liike | 13 | 10 | 22 | mallit, tunnista, kooste | 646 passed, 0 failed |
| fy9-magnetismi-valo | 15 | 13 | 35 | tunnista, kooste | 726 passed, 0 failed |
| fy9-mittaaminen | 16 | 13 | 25 | tunnista, virhe-akselit, kooste | 766 passed, 0 failed |
| fy9-moderni | 15 | 12 | 26 | sateily, tunnista, kooste | 726 passed, 0 failed |
| fy9-sahkokentta | 15 | 12 | 29 | kentta, tunnista, kooste | 726 passed, 0 failed |
| fy9-sailymislait | 16 | 13 | 33 | tunnista, simulaatio, kooste | 766 passed, 0 failed |
| fy9-tasavirta | 15 | 12 | 23 | suureet, tunnista, kooste | 726 passed, 0 failed |
| fy9-voimat | 14 | 11 | 25 | voimat, tunnista, kooste | 686 passed, 0 failed |
| fy9-ympyraliike | 15 | 12 | 27 | simulaatio, tunnista, kooste | 747 passed, 0 failed |

Kaikki kalvot käytiin silmämääräisesti läpi koontikuvista (pienennös 640 × 360): päällekkäisyyttä tai leikkautumaa ei näkynyt.

## Jätetyt palkit ja miksi
- **`kooste` (kaikki 14):** yhteenvetolista paljastuu rivi kerrallaan. Palkin termi alusta asti pysäyttää rakentamisen (termi ennen omaa askeltaan), ja termin sitominen lohkoon yhdistää listan vaiheet yhdeksi, jolloin testi "vaiheet kuten suomenkielisessä" epäonnistuu. Korjaus vaatisi muutoksen yhteiseen koodiin.
- **`tunnista` (kaikki 14):** koko kalvo on tiheä kaavio; palkkia ei yritetty.
- **Symboliluettelokalvot** (aallot `aallot`, liike `mallit`, moderni `sateily`, sahkokentta `kentta`, tasavirta `suureet`, voimat `voimat`): palkin kanssa teksti pieneni 33,8 px:iin (raja 36 px).
- **Muut:** `simulaatio` (kaasut, sailymislait, ympyraliike) jätettiin ilman, jotta simulaatio pysyy täysikokoisena; kokeellisuus `suunnitelma` (termi näkyy vain yhdessä lohkossa, ja yhden termin palkki sekoitti testin istutetun vian tarkistuksen); mittaaminen `virhe-akselit` (ei tarpeellista termiä).
- Lisäksi karsittu: aallot `varahtelija` kahteen termiin, lampo `lampomaarat` kolmeen (palkki 17 %).

## Viiva yksin rivin lopussa
Termi ja suomennos rivittyvät niin, että "–" jää ensimmäisen rivin loppuun (8 kalvoa): fy9-kaasut `kone`, fy9-kaasut `virhe-ylipaine`, fy9-kokeellisuus `esim`, fy9-lampo `kasitteet`, fy9-lampo `siirtyminen`, fy9-liike `kaksi-toimintoa`, fy9-sahkokentta `otsikko`, fy9-sahkokentta `kondensaattori`. Korjautuisi yhteisellä tyylillä tai jättämällä yhden termin pois.

## Epävarmat
- **Sama englanti, kaksi suomea** (tahallista, eri asiayhteys; yhdistäjän hyvä tietää): displacement: `displacement` poikkeama (aallot) ja `displacement-motion` siirtymä (liike); gravity: `gravity-force` painovoima ja `gravitation` gravitaatio (ympyraliike); tension: `tension` jännitysvoima ja `rope-tension` narun kireys (aallot, jakson oma sana).
- `constant velocity – vakionopeus` (sailymislait `pysahtyminen`): kalvon teksti sanoo "constant speed", joten termiä ei korosteta tekstissä.
- `speed – vauhti` (sailymislait, liike): suomenkieliset kalvot voivat samassa kohdassa sanoa "nopeus".
- Englanninkieliset sanat ovat englanninkielisten kalvojen omia; fysiikan englannin tarkistusta riippumattomalla arvioijalla ei tehty.
