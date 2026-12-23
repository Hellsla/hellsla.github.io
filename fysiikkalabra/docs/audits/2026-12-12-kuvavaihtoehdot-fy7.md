# Kuvavaihtoehdot, FY7: tarkka lista (työjono 61.7)

Perusta: `2026-12-06-kuvavaihtoehdot-suunnitelma.md` ja edellisten kurssien listat (`…-fy1.md`, `…-fy4.md`, `2026-12-10-kuvavaihtoehdot-fy5.md`,
`-fy3.md`, `-fy2.md`, `-fy6.md`). Päätökset: luvun monivalinnat ja tehtäväpankki; perustelulliset ja samaa kuvaa vastaavat
vaihtoehdot jäävät tekstiksi (B 288); vanhat FY7-tehtävät ennallaan (fy7-2-L2-08, fy7-7-L1-09). Sääntö: **kuvavaihtoehtoisessa
monivalinnassa on aina 4 vaihtoehtoa** (opettaja 2026-12-07).

Luettu: FY7:n kaikki monivalinnat, 126 kpl: luvun `inquiry.json` (fy7-1…fy7-16) ja tehtäväpankin `exercises.json`. Jokaiselta kysyttiin
suunnitelman kolme ehtoa (piirrettävä ero, eri kuva joka vaihtoehdolle, kuva ei kerro vastausta). Vaihtoehdon teksti, järjestys,
`reveal`, `justify` ja palautteet eivät muutu; poikkeus on tehtävä 8. Kuvat ovat luvun omissa `lessons/FY7/<id>/figures.py`-tiedostoissa
(`opt-…` luvun tehtäville, `pick-…` tehtäväpankin tehtäville), kuvatekstit kolmella kielellä.

## Valitut: 12 tehtävää, 48 kuvaa (rivit 5, 10 ja 11 ovat tehtäväpankin tehtäviä; kuvat ovat uusia piirroksia)

| # | Tehtävä | Vaihtoehdot ja kuvat | Miksi sopii |
|---|---|---|---|
| 1 | fy7-1 `pred-2` (kompassi sauvamagneetin vieressä) | länteen · etelään · pohjoiseen · itään | sama magneetti ja kompassi, vain neulan suunta vaihtuu |
| 2 | fy7-2 `ennuste-2` (radan säde, kun vauhti kaksinkertaistuu) | r/2 · r · 2r · 4r | sama kammio ja alkuperäinen rata katkoviivalla, vain uuden radan säde vaihtuu (mittakaavassa) |
| 3 | fy7-3 `tarkistus-1` (kompassit pystysuoran johtimen ympärillä) | tangentti vastapäivään · myötäpäivään · poispäin johtimesta · kaikki samaan suuntaan | sama johdin ja neljä kompassia, vain neulojen suunnat vaihtuvat |
| 4 | fy7-3 `ennuste-2` (kenttä käämin päässä) | yhtä suuri · noin puolet · lähes nolla · suurempi | neljä kuvaajaa samoilla akseleilla |
| 5 | fy7-4 L2-08 (johtimeen kohdistuva voima) | oikealle · kohti katsojaa · poispäin katsojasta · nolla | sama magneetti, virta ja kenttä, vain voiman merkintä vaihtuu |
| 6 | fy7-9 `ennuste-huippu` (spektrin huippu, kun T kaksinkertaistuu) | puolittuu · kaksinkertaistuu · pysyy, käyrä korkeammalla · neljäsosa | sama akseli ja alkuperäinen käyrä; uusi huippu merkitään pystyviivalla, käyrän muotoa ei väitetä (fysiikkatarkistus) |
| 7 | fy7-10 `ennuste-1` (säde ilmasta veteen) | normaalia kohti · suoraan · normaalista poispäin · **heijastuu takaisin (uusi 4. vaihtoehto)** | sama pinta ja tuleva säde, vain jatkava säde vaihtuu |
| 8 | fy7-12 `ennuste-kuori` (kuitu: ilma vai kuorilasi) | ilmassa pysyy, kuorilasilla vuotaa · päinvastoin · molemmissa pysyy · kumpikaan | kaksi samaa kuitua allekkain, vain säteen kohtalo vaihtuu |
| 9 | fy7-12 L2-08 (säde akvaarion vedenpinnassa) | osa taittuu, osa heijastuu · kaikki heijastuu · kaikki taittuu · kulkee pintaa pitkin | sama tuleva säde ja pinta, vain lähtevät säteet vaihtuvat (vaihtoehdon väite) |
| 10 | fy7-14 `check-1` (missä heijastus kääntyy: ilma–vesi–lasi) | molemmissa · vain ylä · vain ala · ei kummassakaan | samat kerrokset ja säde, vain λ/2-merkit vaihtuvat |
| 11 | fy7-14 L1-06 (saippuakalvo ilmassa) | kummassakin · vain ala · vain ylä · kummassakaan | kuten 10, yhteinen piirtofunktio |
| 12 | fy7-15 `ennuste-kierto` (analysaattorin kierto) | lineaarisesti nollaan · aluksi hitaasti, sitten nopeammin (cos²) · vakio · heti puoleen | neljä kuvaajaa samoilla akseleilla |

Uusi neljäs vaihtoehto vain tehtävässä 7 (fy7-10 `ennuste-1`, 3 → 4; teksti ja palaute fi, en ja fi-easy, viimeiseksi, muu ennallaan;
tekstimuutos tarvitsee opettajan hyväksynnän). Vaihtoehtojen kuvat ovat vaihtoehdon väitteitä: tehtävän 9 taittunut säde on
skemaattinen (kulmaa, jolla taittuminen olisi mahdollinen, ei ole).

## Hylätyt tai epäselvät (ryhmittäin)

| Ryhmä | Tehtävät | Syy |
|---|---|---|
| Lukuarvot, laskennalliset, suuruusluokat | fy7-1 `pred-1`, fy7-2 `kertaus`, fy7-8 `ennuste-jannite`, fy7-13 L2-08, fy7-14 L2-09, fy7-16 `ennuste-etaisyys` ja `ennuste-kuitu`, lähes kaikki pankin L1-09/L2-10/L2-11 | vaihtoehdot lukuja |
| Syy, väite, virhe, selitys | kaikki `virhe`- ja `tarkistus`-tehtävät, `models`-asettelu (fy7-16 `ennuste-kattila`), fy7-1 L1-06 ja L1-07, fy7-6 L1-07, fy7-8 L1-06 | vaihtoehdot eroavat selityksellä |
| Kaksi vaihtoehtoa saisi saman kuvan (B 288) | fy7-2 L1-06 (kaksi "kasvaa"), fy7-3 L2-07 (kaksi "liian pieni"), fy7-13 L1-06 (kaksi "levenee"), fy7-10 `ennuste-2`, fy7-6 L1-06 | tekstiksi |
| Kuva olisi liian lähellä oikeaa | fy7-10 `ennuste-2` (kaksinkertaistuva taitekulma 44° vs oikea 41°) | tekstiksi |
| Kolme vaihtoehtoa, neljäs keinotekoinen | fy7-5 `ennuste-sisalla` ja `ennuste-vauhti`, fy7-6 `ennuste-putket`, `ennuste-rako`, check-1 ja L2-08, fy7-9 `ennuste-huone`, fy7-11 `ennuste-vari` ja `ennuste-kaari`, fy7-12 `ennuste-kulma`, fy7-13 `ennuste-tiheys`, fy7-14 `ennuste-ohut`, fy7-15 `ennuste-kolme`, fy7-2 `ennuste-1` ja `ennuste-3` | koordinaattorille: tekstiä ei muuteta kuvan takia |
| Annetun aineiston lukeminen | fy7-1 check-2 (kuva tehtävänannossa) | kuva toistaisi tehtävänannon |
| **Sopii, ei tehty (kuluarvio)** | fy7-4 L1-06 (voiman suunta pohjoinen/itä/ylös/alas; vaatii kolmiulotteisen piirroksen), fy7-9 L1-06 (sähkömagneettisen aallon rakenne, kolmiulotteinen), fy7-16 `ennuste-kela` (kelan koko) | seuraava PR, jos koordinaattori haluaa; arvio noin 3 tehtävää |
| Jo kuvina (ennallaan) | fy7-2 L2-08, fy7-7 L1-09 | vanhat tehtävät |

Avoimet kohdat: ratkaisukaavan leikkautumista (61.4a) ei havaittu yhdessäkään valitussa tehtävässä (`check_lesson.py` 360, 390, 768 ja
1280 px), joten yhtään tehtävää ei jätetty pois sen takia. Mitta-arvio: suunnitelman arvio FY7:lle oli 10–14 tehtävää; valitut 12 ovat arviossa.

## Katselmoinnit

- **Visuaalinen:** fi, en ja fi-easy, erä kuudelle muuttuneelle luvulle ja tehtäväpankeille (kierros 1: löydöksiä fy7-2, fy7-10, fy7-14 ja
  käännettyjen kuvatekstien merkintöjen puutteita; korjattu; kierros 2: PASS kaikilla kielillä).
- **Fysiikka:** kuvien oikeellisuus tarkistettu erikseen (`2026-12-12-kuvavaihtoehdot-fy7-fysiikka.md`): yksi Blocking (fy7-10 heijastussäde
  piirretty tulosäteen suuntaan) ja yksi Major (fy7-9 spektrikäyrät leikkasivat); molemmat korjattu. Viralliset luvun ja tehtäväpankin
  tiede- ja pedagogiikkakatselmoinnit (`reviews.py`) vanhenevat, kun kuva muuttuu: ne siirtyvät `carry.tsv`:hen (`teacher-figure`),
  kun opettaja on hyväksynyt kuvat (`approve-figures`); fy7-10:n uusi teksti tarvitsee oman katselmoinnin ja tekstihyväksynnän.

Kuvakaappaukset ennen ja jälkeen (360 px ja 1280 px, vastaukset kiinni): `2026-12-12-kuvavaihtoehdot-fy7-kuvat/` (jälkeen) ja
`2026-12-12-kuvavaihtoehdot-fy7-kuvat/ennen/` (ennen; sama sivu ilman vaihtoehtokuvia). Kuvat ovat uusia piirroksia: opettajan hyväksyntä (B)
ja sen jälkeen `reviews.py approve-figures` kunkin luvun ja tehtäväpankin osalta. Ei merkitty hyväksytyksi.

## Muutokset hyväksynnän (B 386) jälkeen: tarvitsevat uuden hyväksynnän

Viralliset tiedekatselmoinnit löysivät kaksi kuvaa, jotka olivat fysiikaltaan virheelliset. Ne piirrettiin uudelleen B 386:n jälkeen, joten
`approve-figures` ei kata niitä ja ne (luvut fy7-3 ja fy7-9) ovat luonnoksia, kunnes opettaja on hyväksynyt uudet kuvat:

- **fy7-3 `ennuste-2`** (4 kuvaajaa): käyrä 1 + (e − 1)x² laski käämin keskeltä liian aikaisin (0,875 puolivälissä, mallikäämillä 0,98).
  Nyt käyrä seuraa mallikäämin omaa kenttäprofiilia: pysyy keskellä lähes tasaisena ja taipuu vasta päädyn lähellä arvoon 1 / 0,5 / 0,05 / 1,4.
  Kuvatekstit kolmella kielellä muutettu ("pysyy keskellä lähes tasaisena ja …").
- **fy7-9 `ennuste-huippu`** (4 kuvaa): pystymerkki on nyt kaikissa vaihtoehdoissa alkuperäisen 3000 K:n huipun yläpuolella (kuumempi kappale
  säteilee jokaisella aallonpituudella enemmän; aiemmin merkki oli yhtä korkealla, mikä ei sopinut luvun tekstiin); y-akseli korotettu ja selite
  siirretty, ettei merkki osu selitteeseen. Kuvatekstit kolmella kielellä muutettu.

Uudet kuvat (360 ja 1280 px): `2026-12-12-kuvavaihtoehdot-fy7-kuvat/fy7-3-ennuste-2-*.png` ja `fy7-9-ennuste-huippu-*.png`. Hyväksynnän jälkeen
`approve-figures fy7-3` ja `fy7-9`, `round.py fy7-3,fy7-9`, visuaaliset, tiede- ja pedagogiikkakatselmoinnit uudelleen kolmella kielellä.
Muut seitsemän lukua (fy7-1, 2, 4, 10, 12, 14, 15) ovat `reviewed`; fy7-10:n tiede- ja pedagogiikkakatselmointi on carry (`teacher-figure`,
`teacher-text`).
