# Työjonon 107: kalvojen lukutila, pienet kuvat

Mitattu 24.12.2026 yhteisjuna-11:n päästä: kaikki 256 kalvosarjaa (fi ja en), 3530 kuvaa 3418 dialla (vastausvaihtojen pikkukuvat ja simulaatiot pois).
"Pienin teksti" on kuvan pienimmän nimiön koko näytöllä.

| Lukutila 1280 px | nyt | luonnos |
|---|---|---|
| kuvan leveys, mediaani | 283 px | 507 px |
| kuva alle 150 px leveä | 342 | 0 |
| kuva alle 250 px leveä | 1320 | 10 |
| pienin teksti alle 14 px (kuvia) | 121 | 0 |
| pienin teksti alle 10 px (kuvia) | 33 | 0 |

Puhelin 390 px: nyt kunnossa (kuvan leveys noin 288 px; alle 12 px:n teksti 2 kuvassa, alle 14 px:n 26 kuvassa). Luonnos ei koske sitä.

Syy: lukutilassa dialla ei ole kiinteää korkeutta, joten kuvapalsta saa korkeudekseen tekstipalstan korkeuden ja kuva kutistuu siihen.

Luonnoksessa 215 kuvaa pienenee (mediaani 0,8-kertaiseksi, pienin 0,53), koska leveys rajataan 26em:iin ja korkeus 380 px:iin; niissäkin pienin teksti on vähintään 17 px.
Esitystila ei muutu: kaikki säännöt ovat `.kv-read`-rajattuja.

Kuvat: `nyt-uusi-1.png`, `nyt-uusi-2.png`. Erikseen havaittu, ei tähän kuuluva: fy7-2 dian 13 sana "ilmaisin" leikkautuu alareunasta jo nyt.

## Toteutus (24.12.2026, B 1019)

Säännöt: `assets/shared/oppituntikalvot/oppitunti.css` ("107") ja `nimiot.js`; testi `test_oppituntikalvot.py` (`BIG`). Kuvat: `toteutus-nyt-uusi.png`. Yllä oleva taulukko on ensimmäisen luonnoksen mittaus; toteutuksessa (1280 px):

- SVG-kuvien pienin nimiö alle 14 px: 121 → 0; leikkautuvia nimiöitä 117 (98 diaa) → 0.
- Kuvan mediaanileveys 280 → 517 px. 122 kuvaa ei näkynyt lukutilassa lainkaan (korkeus 0); nyt näkyvät.
- Pienenee 2 kuvaa: fy8-8 dia 2 (650 → 597 px) ja en fy6-9 dia 5 (650 → 645 px), koska kuvaa levennettiin, ettei nimiö leikkaudu.
- 390 px ja esitystila: ennallaan.

Havaittu, ei korjattu: puhelimella (390 px) 501 dialla nimiöitä leikkautuu tai menee päällekkäin, samoin ennen tätä muutosta (esim. fy1-3 dia 7).
