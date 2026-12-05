# Pystysuuntaiset kaaviot sarakkeisiin: selvitys ja yksi esimerkki (2026-12-05)

Opettajan huomio (2026-12-05, kuvakaappaus luvusta *Lämpö*): "nämä on liian pystysuunnassa skrollattavia - pitäisikö
nämä olla esim kahdessa tai kolmessa sarakkeessa?" Opettaja valitsi A: selvitys ja yksi esimerkki. Tämä PR ei muuta
sivustoa: vain tämä raportti ja kuvat. Esimerkin koodi on erillisessä haarassa
`claude/pystykaaviot-sarakkeet-esimerkki` (ei PR:ää, ei yhdistettäväksi).

## 1. Mitä löytyi

Haku: kaikki `content/` (fi, en, fi-easy), `jaksot/`, `kertaus/`, `tyokalut/`, `yo/`, `tips/`, `kortit/`,
`templates/` ja `assets/pics/`: jokainen upotettu SVG, jonka korkeus on vähintään leveyden suuruinen ja yli 440
yksikköä; lisäksi `FIGURES`-nimet kaikista `lessons/**/figures.py`-tiedostoista ja `site.css`:n komponentit.

**Tulos: vastaavia kaavioita on yksi perhe**, FY9:n kertausjaksojen tunnistuskaavio `kartta`
("mistä tunnistan lain?"): 14 jaksoa × 3 kieltä = 42 kuvaa. FY1–FY8:n luvuissa, tutkimuksissa, TVT-ohjeissa ja
`jaksot/`-kansiossa ei ole yhtään korttipinoa, päätöspuuta tai vuokaaviota tässä muodossa, eikä HTML-komponenttina
tehtyä pystykaaviota.

- Tyyppi: upotettu SVG (`role="img"`, yksi `aria-label`, tekstit KaTeX `foreignObject`-elementeissä), ei HTML-komponentti.
- Tuottaja: `lessons/units/<jakso>/figures.py` → `kartta()`; `python3 scripts/units.py figures <jakso>` kirjoittaa
  kuvan tiedostoon `content/<kieli>/units/<jakso>/unit.md` (käännökset `figures.json`). Apufunktiot `_layout`,
  `_cards` ja `_pic` on kopioitu jokaiseen 14 tiedostoon.
- Rakenne: leveys 380 yksikköä, ylhäällä kysymyslaatikko, vasemmalla runkoviiva, kortit allekkain; jokaisessa kortissa
  tunnusmerkki, valinta, lain pilleri ja tilannekuva (työjono 44.7).
- Sivulla: `.fig-row.stack`, kuva luonnollisessa koossaan (`figsize.py`, 380 px) keskellä 608 px:n lukupalstaa;
  1280 px:llä palstan oikealla puolella on lisäksi 544 px tyhjää.

| Jakso (`content/*/units/…/unit.md`) | Kortteja | viewBox | Korkeus 360 px | Korkeus 768 ja 1280 px |
|---|---|---|---|---|
| fy9-mittaaminen | 8 | 380 × 1868 | 1556 | 1811 |
| fy9-kokeellisuus | 7 | 380 × 1706 | 1421 | 1654 |
| fy9-liike | 7 | 380 × 1676 | 1396 | 1625 |
| fy9-voimat | 9 | 380 × 2134 | 1778 | 2069 |
| fy9-energia | 8 | 380 × 1928 | 1606 | 1869 |
| fy9-sailymislait | 8 | 380 × 1958 | 1631 | 1898 |
| fy9-ympyraliike | 8 | 380 × 1958 | 1631 | 1898 |
| **fy9-lampo** (esimerkki) | 7 | 380 × 1736 | 1446 | 1683 |
| fy9-kaasut | 9 | 380 × 2180 | 1816 | 2114 |
| fy9-aallot | 9 | 380 × 2150 | 1791 | 2084 |
| fy9-sahkokentta | 8 | 380 × 1898 | 1581 | 1840 |
| fy9-tasavirta | 9 | 380 × 2090 | 1741 | 2026 |
| fy9-magnetismi-valo | 9 | 380 × 2210 | 1841 | 2143 |
| fy9-moderni | 9 | 380 × 2180 | 1816 | 2114 |

Leveys on 328 px (360), 380 px (768 ja 1280). fy9-lampo on mitattu selaimessa (esikatselu, istunnon oma Chromium);
muiden korkeudet on laskettu samasta mittakaavasta viewBoxista (kaikilla sama leveys ja sama kehys). en ja fi-easy:
samat mitat. Kuva vie siis 2–2,7 ruudullista 1280 × 800 -näytöllä ja pienin teksti on 360 px:llä noin 14 px.

**Ei kuulu perheeseen** (korkeita, mutta fysiikan kuvia, ei korttipinoja; ei muutosta): fy9-liike `kuvaajat`
(440 × 650, kaksi kuvaajaa samalla aika-akselilla), fy9-sailymislait `tormays` (420 × 560), tvt-tyoselostus (600 × 730).
Rajatapaus: fy9-ympyraliike `tilanteet` (380 × 690, kolme voimakuviota allekkain) voisi olla rinnakkain, mutta se on
eri asia ja pieni.

## 2. Suositus

**SVG-generaattori, kaksi asettelua samoista riveistä; CSS näyttää toisen.** Ei HTML-ruudukkoa.

- Yksi jaettu funktio (esim. `scripts/tunnistuskaavio.py`: `kaavio(fid, aria, kysymys, rivit, sarakkeet)`) korvaa 14
  kopiota `_layout`/`_cards`/`_pic`. `kartta()` palauttaa kaksi SVG:tä: yksi sarake (358 yksikköä) ja kaksi saraketta
  (716 yksikköä). Kortti on kummassakin sama 342 yksikköä leveä, joten teksti ei pienene.
- Raja: kaksi saraketta, kun kuvalle on vähintään noin 730 px. Nykyisellä sivupohjalla se toteutuu 1024 px:stä
  ylöspäin (`main.lesson` levenee 64 rem:stä); kuva saa silloin ylittää 608 px:n lukupalstan vasemmasta reunasta
  alkaen (uusi sääntö `site.css`:ään; `.fig-row.stack .fig svg` rajaa nyt 32 rem:iin). Alle 1024 px yksi sarake.
  Tabletilla 768–1023 px kaksi saraketta mahtuisi täydessä koossa (teksti 16–17 px) vain, jos kuva saa ylittää
  lukupalstan molemmin puolin; se on päätettävä (kohta 5).
- Runkoviiva pois; tilalle kortin vihreä yläviiva. Numerointia en suosittele: kortit ovat rinnakkaisia tunnusmerkkejä,
  eivät vaiheita, ja numero väittäisi järjestystä. Ylin kysymys koko leveydellä.
- Puhelin hyötyy myös: ilman runkoviivaa kuva on 358 yksikköä leveä, joten 390 px:n puhelimessa se on täydessä koossa
  (pienin teksti 15,4 → 16,3 px; 360 px:llä noin 14 → 15 px). Korkeus puhelimessa ei lyhene (yksi sarake).
- Miksi ei HTML-ruudukko: se muuttaisi `unit.md`:n muodon, käännösten `figures.json`-polun, zoomauksen, tulosteen
  (`print_book.py`, vihkot), `figcat.py`:n ja lintin, ja tilannekuvat olisivat silti SVG:tä. Hyöty (teksti ei
  skaalaudu, sarakemäärä vapaa) ei ole tämän yhden perheen takia sen arvoinen. Jos korttipinoja tulee muualle, asia
  kannattaa arvioida uudelleen.

**Vaikutus muihin kuviin:** ei mitään; muutos koskee vain `kartta`-kuvia ja yhtä uutta CSS-sääntöä.

**Esteettömyys ja lukujärjestys:** kuva on yksi `role="img"`, jonka `aria-label` luettelee kortit järjestyksessä;
sarakkeet eivät muuta sitä. Piilotettu asettelu on `display:none`, joten ruudunlukija ja ääneenluku saavat tekstin
kerran. Silmälle järjestys on riveittäin (1 2 / 3 4), sama kuin DOM-järjestys; korttien järjestys säilyy.
Tulosteeseen valitaan kahden sarakkeen asettelu (säästää noin sivun per jakso).

**Tarkistukset, jotka muutos koskee:**
- `check_layout.py`: `svg`- ja `svg-text`-tarkistus käy läpi kaikki `main svg` -elementit; piilotettu asettelu pitää
  ohittaa (`checkVisibility`), muuten nollakokoinen kuva antaa vääriä virheitä. "Tyhjä palsta kuvan vieressä" ja
  ylivuoto mitataan uudella leveällä kuvalla kaikilla kahdeksalla leveydellä.
- `figsize.py` / `test_figsize.py`: kummallekin asettelulle oma `width`; `test_fig_row.py`: leveä `stack`-kuva.
- `svgids.py` / `test_svgids.py`: kahdella SVG:llä eri id-etuliite. `figcat.py`: luettelossa yksi kuva, ei kahta.
- `test_figimage.py`: ei koske (kartta ei ole kuvatiedoston päälle piirretty), ajetaan silti.
- `reviews.py`: `unit.md` muuttuu, joten jakson katselmukset vanhenevat; opettajan hyväksymä kuva kantaa luokalla
  `teacher-figure` (`approve-figures`), asettelu tarkistetaan (`/figure-fixes`).
- `check_i18n.py`: en ja fi-easy saavat samat kaksi asettelua samoista käännöksistä.

## 3. Esimerkki: fy9-lampo

Samat rivit, tekstit, fonttikoot ja tilannekuvat kuin nykyisessä kuvassa; vain asettelu muuttuu. Mitattu
esikatselusivulta, johon nykyinen kuva on vaihdettu (istunnon Chromium, ei CI:n kuva).

| Leveys | Ennen (l × k) | Jälkeen (l × k) | Kuvat |
|---|---|---|---|
| 1280 px | 380 × 1683 | **716 × 1029**, kaksi saraketta (−39 %) | [ennen](2026-12-05-pystykaaviot-sarakkeet/ennen-1280.png) · [jälkeen](2026-12-05-pystykaaviot-sarakkeet/jalkeen-1280.png) |
| 768 px | 380 × 1683 | 358 × 1675, yksi sarake | [ennen](2026-12-05-pystykaaviot-sarakkeet/ennen-768.png) · [jälkeen](2026-12-05-pystykaaviot-sarakkeet/jalkeen-768.png) |
| 390 px | 358 × 1583 | 358 × 1675, yksi sarake, teksti suurempi | [ennen](2026-12-05-pystykaaviot-sarakkeet/ennen-390.png) · [jälkeen](2026-12-05-pystykaaviot-sarakkeet/jalkeen-390.png) |
| 1280 px, vaihtoehto | 380 × 1683 | 1074 × 788, kolme saraketta (−53 %) | [vaihtoehto](2026-12-05-pystykaaviot-sarakkeet/vaihtoehto-3-saraketta-1280.png) |

Ei vaakavieritystä millään leveydellä. Yhdeksän kortin jaksoissa kaksi saraketta antaa noin 1280 px (nyt 2026–2143)
ja kolme saraketta noin 790 px.

![Jälkeen 1280 px, kaksi saraketta](2026-12-05-pystykaaviot-sarakkeet/jalkeen-1280.png)

Esimerkissä vajaa viimeinen rivi (7. kortti) on vasemmalla; sekarivillä lyhyempi kortti venyy rivin korkuiseksi ja
tilannekuvat ovat samalla tasolla.

## 4. PR-jako ja arvio

| PR | Sisältö | Arvio |
|---|---|---|
| 1 (jaettu, yksin, ensin) | `scripts/tunnistuskaavio.py`, `site.css`-sääntö, `figsize`/`check_layout`/`svgids`/tuloste, testit; pilottina fy9-lampo (fi, en, fi-easy) | yksi työistunto, noin puoli päivää |
| 2 | 6–7 jaksoa uuteen funktioon (kopiot pois), kuvat opettajalle ennen/jälkeen | yksi istunto |
| 3 | loput 6–7 jaksoa | yksi istunto |

PR 2 ja 3 peräkkäin (sama kurssi FY9). Fysiikka ja tekstit eivät muutu, joten tiede- ja pedagogiikkakatselmus
kantavat; visuaalinen tarkistus ja opettajan kuvahyväksyntä tarvitaan.

## 5. Päätettävät

1. Kaksi vai kolme saraketta leveällä näytöllä? Suositus: kaksi 1024 px:stä; kolme vasta 1280 px:stä, jos opettaja
   haluaa kuvan yhdelle ruudulle (kuva on silloin koko sisältöalueen levyinen, 1074 px).
2. Tabletti 768–1023 px: yksi sarake (suositus, ei poikkeusta lukupalstaan) vai kaksi saraketta niin, että kuva
   ylittää lukupalstan molemmin puolin (teksti pysyy 16–17 px:ssä)?
3. Yläviiva (suositus) vai numerointi runkoviivan tilalle?
4. Saako kuva ylittää 38 rem:n lukupalstan (CLAUDE.md "One reading column")? Kaksi saraketta vaatii tämän poikkeuksen.
5. Tulosteessa kahden sarakkeen asettelu?

## 6. Lisäys: kehysten määrä (opettaja 2026-12-05, "näissä on ihan turhaan monia kehyksiä")

### Kehykset nyt
Tilannekuvan ympärillä on **neljä sisäkkäistä kerrosta**, kuten opettaja laski:

| # | Kerros | Mistä tulee | Nyt |
|---|---|---|---|
| 1 | Koko kaavion ulkokehys | `site.css` `article svg` | valkoinen pohja, 1 px reuna, pyöristys 12 px, reunus |
| 2 | Kortti | `figures.py` `_cards` | 2 px tumma reuna, pyöristys 10 |
| 3 | Piirroslaatikon reuna | `figures.py` `_pic` | 1,5 px reuna, pyöristys 8 |
| 4 | Piirroslaatikon oma tausta | `figures.py` `_pic` | täyte `#fbfaf6` |

Lisäksi rinnalla: kysymyslaatikko (hiekkatäyte, 2,5 px reuna), erotinviiva kortin otsikon alla, runkoviiva haaroineen ja
lain pilleri (täytetty). Yhdessä kortissa on siis viisi viivaa tai reunaa ennen kuin katse on itse piirroksessa.

**Muut vastaavat:** kaikki 14 jakson `kartta`-kuvat (× 3 kieltä) käyttävät samoja kopioituja apufunktioita, joten
rakenne ja kehysten määrä on kaikissa täsmälleen sama. Kävin läpi jokaisen suomenkielisen sisällön upotetun SVG:n
(reunallinen suorakulmio toisen sisällä): muualla ei ole kortteja, joissa on kehystetty pienoiskuva, eikä muita
päätöspuita tai jäsennyskaavioita. Kolme osumaa (fy6-1, fy7-2 ja fy10-kondensaattori, kaikki `hero`) ovat kuvituksen
esineitä, eivät kehyksiä.

### Suositus
| Kerros | Ehdotus | Peruste |
|---|---|---|
| 1 Ulkokehys | pois, **PR #1119 tekee tämän** (kaikki piirretyt kuvat); tässä työssä siihen ei kosketa | ei päällekkäistä muutosta |
| 2 Kortti | jää ainoaksi kehykseksi: valkoinen (`--surface`), 1 px `--line`, pyöristys 10 | kortti ryhmittää tunnusmerkin, lain ja kuvan; ilman sitä kaksi saraketta sekoittuu |
| 3 ja 4 Piirroslaatikko | reuna ja tausta pois, piirros suoraan kortilla | kortti rajaa jo kuvan; piirrokset on tehty lähes valkoiselle pohjalle, joten ne eivät muutu |
| Erotinviiva otsikon alla | pois, väli riittää | yksi viiva vähemmän |
| Runkoviiva ja yläviiva | pois kokonaan | tämä korvaa kohdan 2 yläviivaehdotuksen: kun kortti on kevyt, yläviivaakaan ei tarvita |
| Kysymyslaatikko | sama kuin *Lisää ennusteita* (`details.fold`): täyte `color-mix(--accent-soft 55 %, --bg)`, 1 px `--line` | sama tyyli kuin #1112:n suljetuilla laatikoilla |
| Lain pilleri | ennallaan | se on kaavion tulos, ei kehys |

Sisäkkäisiä kerroksia jää **yksi** (kortti) neljän sijasta. Värit kirjoitetaan SVG:hen muodossa
`style="fill:var(--surface);stroke:var(--line)"`, jotta teemoitettu kurssi pitää sävynsä; `figlib.rect` tarvitsee tälle
pienen lisän (jaettu tiedosto, kuuluu PR 1:een).

**Suhde muihin avoimiin töihin:** #1119 (`claude/kuvakehys-pois`) muuttaa vain `article svg` -säännön; tämä työ muuttaa
vain `kartta`-kuvien generaattorin ja lisää yhden säännön leveälle `stack`-kuvalle, joten rivit eivät osu päällekkäin.
#1119 kannattaa yhdistää ensin: kortit on suunniteltu sivun `--bg`-pohjalle, ja valkoisella ulkokehyksellä valkoinen
kortti ohuella reunalla erottuisi heikosti. #1112 (`details.opt`, `.theory-box`, `.prior`, `.level`) ei koske kuvia;
siitä otetaan vain tyyli.

### Esimerkki: sarakkeet ja kehysten vähennys yhdessä (fy9-lampo)
Jälkeen-kuvissa ulkokehys on poistettu kuten #1119 tekee.

| Leveys | Ennen | Jälkeen | Kuvat |
|---|---|---|---|
| 1280 px | 380 × 1683, 4 kerrosta | **716 × 1004**, kaksi saraketta, 1 kerros (−40 %) | [ennen](2026-12-05-pystykaaviot-sarakkeet/ennen-1280.png) · [jälkeen](2026-12-05-pystykaaviot-sarakkeet/jalkeen-kehykset-1280.png) |
| 768 px | 380 × 1683 | 358 × 1676, yksi sarake | [ennen](2026-12-05-pystykaaviot-sarakkeet/ennen-768.png) · [jälkeen](2026-12-05-pystykaaviot-sarakkeet/jalkeen-kehykset-768.png) |
| 390 px | 358 × 1583 | 358 × 1676, yksi sarake, täysi koko | [ennen](2026-12-05-pystykaaviot-sarakkeet/ennen-390.png) · [jälkeen](2026-12-05-pystykaaviot-sarakkeet/jalkeen-kehykset-390.png) |
| 1280 px, vaihtoehto | 380 × 1683 | 1074 × 760, kolme saraketta | [vaihtoehto](2026-12-05-pystykaaviot-sarakkeet/vaihtoehto-3-saraketta-kehykset-1280.png) |

![Jälkeen 1280 px: kaksi saraketta, yksi kehys](2026-12-05-pystykaaviot-sarakkeet/jalkeen-kehykset-1280.png)

Kun ulkokehyksen reunus on poissa, 390 px:n puhelimessa kuva on täsmälleen suunnitellussa koossa (teksti 17–19 px;
nyt pienin 15,4 px). Puhelimessa korkeus ei lyhene: se vaatisi pienemmät tilannekuvat, mikä on eri päätös.

### PR-jako ja päätettävät, päivitys
PR-jako (kohta 4) ei muutu: kehysten vähennys tehdään samassa jaetussa funktiossa, joten se tulee PR 1:n mukana eikä
lisää PR:iä; PR 1 odottaa #1119:n yhdistämistä. Päätettävän 3 (yläviiva vai numerointi) tilalle:

3. Kevyt kortti ilman yläviivaa ja ilman piirroslaatikkoa (suositus, kuvat yllä), vai jääkö jokin kehys?
6. Kysymyslaatikko *Lisää ennusteita* -tyylillä (suositus) vai nykyisellä hiekkatäytteellä?

## 7. Opettajan päätökset (2026-12-05)

Koordinaattorin välittämä, opettajan sanat: **"kuvitus 1a, 2a,3a ja 4a"**. Koordinaattori kirjaa hyväksynnän
tiedostoon `docs/hyvaksynnat.md` (B-rivi); tämä raportti ei ole hyväksyntä.

| # | Päätös | Kuka |
|---|---|---|
| 1a | Leveällä näytöllä **kaksi saraketta** (1024 px:stä; ei kolmea) | opettaja |
| 2a | Tabletilla 768–1023 px **yksi sarake** | opettaja |
| 3a | **Yksi kerros**: valkoinen kortti (`--surface`), 1 px `--line`; pois piirroslaatikon reuna ja tausta, otsikon erotinviiva, runkoviiva ja yläviiva | opettaja |
| 4a | Kysymyslaatikko ***Lisää ennusteita* -tyylillä** (`details.fold`) | opettaja |
| – | Tuloste: **yksi sarake** | koordinaattori, ellei opettaja muuta |
| – | #1119 (ulkokehys pois) yhdistetään **ennen** PR 1:tä | koordinaattori |

Seuraus päätöksestä 1a: kahden sarakkeen kuva (716 px) ylittää 608 px:n lukupalstan 1024 px:stä ylöspäin. Se on
poikkeus sääntöön "One reading column" (`CLAUDE.md`) ja kirjataan sinne PR 1:ssä; tabletilla ja puhelimessa poikkeusta
ei tule (2a). Vastaa kuvia `jalkeen-kehykset-1280.png`, `-768.png` ja `-390.png`; kolmen sarakkeen vaihtoehto jää pois.

### Työjonokohta valmiiksi liitettäväksi (koordinaattori lisää; numero N vapaa)

```markdown
## N. FY9:n tunnistuskaaviot: kaksi saraketta ja yksi kehys (opettaja 2026-12-05 koordinaattorin chatissa: "kuvitus 1a, 2a,3a ja 4a"; selvitys `docs/audits/2026-12-05-pystykaaviot-sarakkeet-selvitys.md`, esimerkki haarassa `claude/pystykaaviot-sarakkeet-esimerkki`)
Koskee 14 kertausjakson `kartta`-kuvaa × fi, en, fi-easy (42 kuvaa). Päätökset: leveällä näytöllä (1024 px →) kaksi saraketta, sen alla yksi; yksi kehys (valkoinen kortti, 1 px `--line`), piirroslaatikko, erotinviiva, runkoviiva ja yläviiva pois; kysymyslaatikko `details.fold`-tyylillä; tulosteessa yksi sarake. Tekstit, kaavat, tilannekuvat ja `aria-label` eivät muutu. Edellytys: #1119 (52.1, ulkokehys pois) on yhdistetty.
- **N.1 (jaettu, yksin, ensin; `/figure-fixes`)**: jaettu funktio `scripts/` (yksi- ja kaksisarakkeinen SVG samoista riveistä; korvaa kopioidut `_layout`, `_cards`, `_pic`), `figlib.rect` värit `style="fill:var(--…)"`; `site.css`: leveä `stack`-kuva saa ylittää lukupalstan 64 rem:stä, asettelun valinta, tuloste yksi sarake; `CLAUDE.md` "One reading column" -poikkeus; `check_layout.py` ohittaa piilotetun asettelun, `figsize.py`, `svgids.py`, `figcat.py` ja testit (`test_figsize`, `test_fig_row`, `test_svgids`, `test_check_layout`); pilotti fy9-lampo (3 kieltä), ennen/jälkeen 390, 768 ja 1280 px. Opettajan kuvahyväksyntä (`approve-figures`, `teacher-figure`).
- **N.2**: fy9-mittaaminen, -kokeellisuus, -liike, -voimat, -energia, -sailymislait, -ympyraliike uuteen funktioon (3 kieltä), kopiot pois; ennen/jälkeen-kuvat, opettajan kuvahyväksyntä.
- **N.3**: fy9-kaasut, -aallot, -sahkokentta, -tasavirta, -magnetismi-valo, -moderni samoin. N.2 ja N.3 peräkkäin (sama kurssi).
```
