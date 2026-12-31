# Ohjauksen laajennus lukuihin fy4-4 … fy4-17: mittaukset (2026-12-31)

Paikallinen koko sivuston koonti, Chromium, `?ohjaus=1`.

## Sivun koko ja latausaika

| Sivu | HTML | gzip | ohjausdata (`fl-ohjaus`), gzip |
|---|---|---|---|
| `FY4.html` | 99,7 kB | 22,5 kB | 5,7 kB |
| `en/FY4.html` | 98,9 kB | 21,8 kB | 5,7 kB |
| `fi-easy/FY4.html` | 99,7 kB | 22,5 kB | 5,8 kB |

390 px, suoritin hidastettu 4×, paikallinen palvelin, mediaani viidestä (FI / EN / selkeä suomi):

| | kytkin pois | kytkin päällä (395 tehtävän merkinnät) |
|---|---|---|
| DOMContentLoaded | 416 / 440 / 422 ms | 491 / 508 / 473 ms |
| Näytä edistyminen | 89 / 87 / 82 ms | 97 / 106 / 104 ms |

## QR-siirto (raja 10 koodia)

Koko FY4 ei mahdu, kun tehtäviä on merkitty paljon. Silloin näkyy nykyinen "liikaa QR-koodeille" -ilmoitus, ja siirto toimii tiedostolla.

Satunnaiset tulokset, tavoitearviot ja tarkistetut tehtävät. "Päiviä 60" = jokaisella tehtävällä oma satunnainen päivä; "luku päivässä" = luvun tehtävät samana päivänä.

| Merkittyjä tehtäviä | päiviä 60: harjoittelutiedon kanssa / ilman | luku päivässä: kanssa / ilman |
|---|---|---|
| 69 (luvut 1–3) | 6 / 3 | 4 / 3 |
| 140 (luvut 1–6) | 10 / 5 | 7 / 4 |
| 213 (luvut 1–9) | 13 / 7 | 10 / 5 |
| 395 (kaikki) | 23 / 12 | 17 / 9 |

Harjoittelutieto (`{c, last}` tehtävää kohti) suunnilleen kaksinkertaistaa QR-paketin. Raja tulee vastaan noin 140–210 merkityn tehtävän kohdalla; ilman harjoittelutietoa noin 300–395.

Varmuuskopio tiedostoon ja palautus: 395 tehtävän merkinnät palautuivat samanlaisina (65 kB). Lukujen 1–3 vanha pilottidata säilyy sellaisenaan.

## Selaintestit

390 ja 1280 px, suomi, englanti ja selkeä suomi: kaikkien 17 luvun paneelissa on 3 tavoitetta, jokainen linkki vie olemassa olevaan kohtaan, ei vaakavieritystä, ei JavaScript-virheitä.

Löytynyt ja korjattu vika (oli jo lukujen 1–3 pilotissa): "Lue teoria" jätti teorian väliotsikon tarttuvan vaihepalkin alle. Korjaus on `templates/site.css`:ssä, testi `test_harjoittelu.py`:ssä.

## Kuvat

`tanaan-`, `paneeli-` ja `tulokset-` 390 ja 1280 px, esimerkkidata. Ruudulla luvut numeroidaan opetusjärjestyksessä: `fy4-9` näkyy lukuna 14.
