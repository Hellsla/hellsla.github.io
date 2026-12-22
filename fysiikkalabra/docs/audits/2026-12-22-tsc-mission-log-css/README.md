# Mission Log: rivin leveys ja tulosteen viimeinen sivu (jaettu, 98.15:n jatko)

`templates/site.css`, kaksi riviä:
- `.ml-add` saa `max-width:44rem`: 1280 px:llä 1088 px → 704 px, 390 px:llä ennallaan (358 px).
- Tulostus: nimetty A4-sivu koko Mission Log -sivulle (`body:has(.ml)`), ei vain listalle. Sivunimen vaihto pakotti uuden arkin, joten alatunnisteen logo jäi yksin ja ensimmäinen ja viimeinen arkki olivat Letter-kokoa. 18 → 17 sivua, kaikki A4.

Kuvat: `l08-row-{390,1280}-{ennen,jalkeen}.png`, `tuloste-{ennen,jalkeen}.png`. Rivit ovat kuvissa #1741:n sivulta; ennen sen yhdistämistä mainissa ei ole `.ml-add`-rivejä.
