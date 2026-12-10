# 71.8b: oppituntipohjan toteutus (TSC Lesson 2 ensin)

Toteutus suunnitelmasta `../README.md` (71.8a) opettajan päätösten B 355 mukaan ("1A 2A 3 OK 4 ei tarvetta").

Kuvat: `lesson2-<leveys>-ylos-ennen/jalkeen.png` (ensimmäinen ruutu), `lesson2-<leveys>-koko-ennen/jalkeen.jpg` (koko sivu),
`mission-projects-*-jalkeen.png` (toinen TSC-sivu; **ei muuttunut**, joten sillä ei ole "ennen"-kuvaa erikseen: sama sivu kuin
71.8a:n `nykytila/`-mittauksessa, 6 890 px / 390 px). "Ennen"-kuvat ovat 71.8a:n nykytilakuvat samasta sisällöstä.

| Lesson 2 | ennen | nyt |
|---|---|---|
| 390 px | 29 247 px | 21 540 px (−26 %) |
| 1280 px | 18 213 px | 14 070 px (−23 %) |

Sisältöä ei poistettu: sivun 753 tekstijonoa ovat samat ennen ja jälkeen (tarkistettu lohkojen tekstien monijoukkona; testi
`test_jaksot.py` varmistaa, että jokainen `jakso.json`:n teksti on renderöidyssä sivussa). Ainoa rakennemuutos tiedostossa:
"Essential question" -lohkon kaksi viimeistä kappaletta ovat omia `kappale`-lohkojaan (samat sanat, sama järjestys), jotta
kysymys voidaan erottaa omaksi laatikokseen.

Rajaus: tämä PR sisältää mallin ja TSC Lesson 2:n. TSC:n muut neljä sivua (yleiskatsaus/polku, 71.8b-4) ja muut kurssit jäävät
myöhemmäksi; sivu ilman `stages`-kenttää piirtyy kuten ennen. Automaattista `"open": "auto"` -sääntöä ei toteutettu: kirjoittaja
merkitsee suljetut lohkot itse (`"open": false`).
