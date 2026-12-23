VERDICT: PASS
CONTENT-HASH: 99ecd8bba072ba20

Delta-katselmointi 2026-12-23 (muutokset fe83f213 → fd6c6703); muuta sisältöä ei arvioitu uudelleen.

## Blocking
- Ei estäviä.

## Polish
- Ei huomautettavaa.

## Checked
- s5 e: valaisin näyttää olevan todellisen paikkansa yläpuolella. Oma lasku: näennäinen syvyys on kohtisuoraan katsottuna 2,40 m / 1,33 = 1,80 m ja vinosti katsottuna vielä pienempi. Uusi Kysytty-rivi ja pisteytys sopivat kysymykseen ja mallivastaukseen; vanhaa sanaa ”matalammalla” ei jäänyt tähän tehtävään.
- s9 a: ohje pyytää nyt sen, mitä kriteerit pisteyttävät (jatko 6,0 km:iin, vakioiden merkitys; 6 p). Oma sovite T = 17,11 °C/km · z + 6,67 °C, josta T(6,0 km) = 109,4 °C; mallivastaus selittää molemmat vakiot, ja kuvaajassa on katkoviivajatko.
- unit.md ja teacher.md: templates/koetila.js laskee pisteet yhteen ja tallentaa vain selaimen muistiin, kuten uudet lauseet sanovat (luettu koodista, ei ajettu). Vanhoja väitteitä ei jäänyt jaksoon.

**Toinen delta (fd6c6703 → 79a4b6f0)**
- teacher.md: templates/lesson.js tallentaa kenttiin syötetyt vastaukset selaimen localStorageen (ruukkilabra:vastaukset:<sivu>) ja palauttaa ne sivun avautuessa, joten uusi lause ”tallentaa vain opiskelijan omaan selaimeen” pitää paikkansa (luettu koodista, ei ajettu). Koetila tallentaa vastaukset ja pisteet samoin omalla avaimellaan.
- s5 e, pisteytys: ”valaisimen todellisen paikan yläpuolelta” on oikein (näennäinen syvyys kohtisuoraan 1,80 m < 2,40 m) ja sama kuin fi-easy-versiossa ja mallivastauksessa.
