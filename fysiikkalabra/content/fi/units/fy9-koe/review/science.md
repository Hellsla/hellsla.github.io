VERDICT: PASS
CONTENT-HASH: 25bf2f22fc6f4336

Delta-katselmointi 2026-12-23 (muutokset fe83f213 → fd6c6703); muuta sisältöä ei arvioitu uudelleen.

## Blocking
- Ei estäviä.

## Polish
- Ei huomautettavaa.

## Checked
- testi-19 laskettu itse: sin 48,0° = 0,74314; 0,74314 / 1,33 = 0,55876; β = 33,970° ≈ 34,0°. Vastaus oikein.
- Virhearvot: arcsin(1,33 · sin 48,0°) = 81,26° (kertominen) ja 48,0° / 1,33 = 36,09° (kulman jakaminen). Jälkimmäinen poikkeaa 6,2 %, joten sen palaute näkyy. Palautteet oikein.
- Ohje, vihje 3 ja ratkaisu käyttävät kulmaa 48,0°; vanhoja lukuja (40,0°; 28,9°; 58,75°; 30,08°) ei jäänyt jaksoon. Luvut ovat samat kolmessa kielessä.

**Toinen delta (fd6c6703 → 79a4b6f0)**
- teacher.md: templates/lesson.js tallentaa kenttiin syötetyt vastaukset selaimen localStorageen (ruukkilabra:vastaukset:<sivu>) ja palauttaa ne sivun avautuessa, joten uusi lause ”tallentaa vain opiskelijan omaan selaimeen” pitää paikkansa (luettu koodista, ei ajettu). Vanhaa väitettä ei jäänyt jaksoon.
