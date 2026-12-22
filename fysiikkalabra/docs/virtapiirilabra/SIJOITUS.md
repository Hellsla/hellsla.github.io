# Virtapiirilabran paikka sivustolla (työjono 72.2)

Opettaja valitsi 2026-12-22 vaihtoehdon A (B 561); tämä on päätöstä edeltänyt vertailu. Kuvissa vaihtoehto on lisätty nykyiseen sivuun vain
selaimessa (punainen katkoviiva, LUONNOS). Kuvien tekstejä ei ole hyväksytty.

## Labra sellaisenaan

| 390 px | 1280 px |
| --- | --- |
| <img src="sijoitus/labra-390.jpg" width="240"> | <img src="sijoitus/labra-1280.jpg" width="560"> |

## A. Oma sivu, linkki FY6:n kurssisivulta (suositus)

`virtapiirilabra.html`; FY6-sivun loppuruutuihin yksi ruutu lisää. Myöhemmin samaan sivuun voi linkittää luvuista.

| 390 px | 1280 px |
| --- | --- |
| <img src="sijoitus/A-kurssisivu-390.jpg" width="240"> | <img src="sijoitus/A-kurssisivu-1280.jpg" width="560"> |

- **Opiskelija**: löytää sen FY6-sivulta. Labra saa koko leveyden, joten työpöydälle mahtuu isompi kytkentä.
- **Lukujen katselmoinnit**: eivät vanhene, koska lukuihin ei kosketa.
- **Työ**: yksi jaettu PR (`build.py`, `lang/`, CI), joka ajetaan yksin. Labralle omat kolme katselmointia.
- **Haittapuoli**: ei näy sillä hetkellä, kun opiskelija tekee lukua.

## B. FY6-luvun lisätyökalu

Suljettu laatikko luvun oman simulaation alla (Tutki), esimerkiksi luvuissa 2, 4, 5 ja 8.

| 390 px | 1280 px |
| --- | --- |
| <img src="sijoitus/B-luku-390.jpg" width="240"> | <img src="sijoitus/B-luku-1280.jpg" width="560"> |

- **Opiskelija**: labra on siellä, missä asiaa opitaan, ja sen voi avata valmiiksi luvun kytkennällä.
- **Haittapuoli**: lukupalsta on kapea (noin 650 px), ja puhelimessa labra on pitkä: komponentit ja painikkeet vievät
  ensimmäisen ruudullisen ennen työpöytää. Luvussa on jo oma simulaatio, joten niitä olisi kaksi.
- **Lukujen katselmoinnit**: todennäköisesti jokainen muutettu luku katselmoidaan uudelleen.
- **Työ**: suurin. Jaettu muutos (toinen simulaatio samalle sivulle) ja sen päälle sisältö-PR.

## C. Opettajan työkalut

Kortti sivulla `tyokalut.html`, itse labra kansiossa `tyokalut/`.

| 390 px | 1280 px |
| --- | --- |
| <img src="sijoitus/C-opettaja-390.jpg" width="240"> | <img src="sijoitus/C-opettaja-1280.jpg" width="560"> |

- **Opettaja**: valmis luokkanäytölle demonstrointiin.
- **Opiskelija**: ei käytännössä löydä sitä.
- **Työ**: pienin. Silti jaettu muutos (`build.py`, `lang/`).

## Suositus

**A.** Se antaa labralle tilaa, ei vanhenna yhdenkään luvun katselmointeja, ja opiskelija ja opettaja käyttävät samaa
osoitetta (opettajan työkaluista voi linkittää sinne). Jos labraa käytetään tunneilla, lukuihin 2, 4, 5 ja 8 voi
lisätä myöhemmin pelkän linkin, joka avaa oikean valmiin kytkennän. Se on oma päätöksensä ja oma PR:nsä.

## Tehtävä ennen julkaisua, valitaan mikä tahansa

- Tekstit `strings.fi.js`:stä ja `index.html`:stä `lang/fi.json`:iin (`sims.virtapiirilabra`), käännökset en ja
  fi-easy. A:ssa ja B:ssä ne tarvitaan; C:ssä pelkkä suomi voi riittää aluksi.
- `ui.test.js` CI:hin. Se on Noden Playwright-testi, joten se joko saa oman CI-askeleen tai käännetään Pythoniksi.
- Kolme katselmointia sekä opettajan hyväksyntä teksteille ja kuville.
