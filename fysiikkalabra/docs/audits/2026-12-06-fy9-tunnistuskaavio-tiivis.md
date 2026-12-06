# FY9:n tunnistuskaavio tiiviiksi: nykytila, kaksi mockupia ja suunnitelma (2026-12-06)

Työjono 67.0. Opettajan palaute 2026-12-06 (kuvakaappaus kaaviosta "mistä tunnistan lain?", korteissa "voima jakautuu
pinta-alalle → paine p = F/A", "syvyys nesteessä → nesteen paine p = ρgh"): "fy09 etusivu on jotenkin sekava, samoin nuo
kuvat ovat jotenkin heikkoja ja tuo on turhan iso. pitäisi mahtua ruudulle kaikki nuo oleelliset kaavat ja pienet
kuvat". Tämä PR ei muuta sivustoa: vain tämä raportti, mockup (`mockup.html`) ja kuvat kansiossa
`2026-12-06-fy9-tunnistuskaavio-tiivis/`. **Tila: hyväksytty, B 300 (kohta 3) ja B 301 (kohta 2)** tiedostossa `docs/hyvaksynnat.md` (koordinaattorin PR
#1154; tätä kirjoitettaessa rivit eivät vielä ole `main`-haarassa, ja hyväksyntä on voimassa vasta siellä). Päätökset
ovat kohdassa 7. Tämä raportti ei itse ole hyväksyntä, eikä toteutusta (67.1) aloiteta ennen koordinaattorin
ilmoitusta.

## 1. Nykytila

**Kuvakaappauksen sivu.** Kortit "voima jakautuu pinta-alalle" ja "syvyys nesteessä" ovat vain jaksossa
**fy9-kaasut** (*Paine, kaasut ja lämpövoimakone*, sivu `fy9-kaasut.html`, luku 2.3). Kaavio on jaksosivun vaiheessa
**4 Teoria**, heti *Ydinajatus*-kappaleiden jälkeen, ei sivun ensimmäisessä näkymässä (esikatselussa 1280 px:llä noin
3 170 px sivun alusta, kun kaikki vaiheet ovat auki). Lähde: `lessons/units/fy9-kaasut/figures.py` → `kartta()`,
kirjoitettu tiedostoon `content/<kieli>/units/fy9-kaasut/unit.md`.

**Mitä "etusivu" tarkoittaa, ei selviä palautteesta.** Kaksi tulkintaa:
- kurssisivu `FY9.html` (rakentaa `scripts/build.py` tiedostosta `local-courses.json`): otsikko, *Tee lähtötasotesti*,
  kolme pikavalintaa, Valmentaja-laatta, *Oma lukusuunnitelma*, *Tietoa opintojaksosta*, *Oma eteneminen* ja *Oma
  itsearvio* ja vasta niiden alla lukujen luettelo. Sivu on 3 765 px korkea (1280 px) ja 5 131 px (360 px); lukujen
  luettelo ei näy ensimmäisellä ruudulla ([kuva](2026-12-06-fy9-tunnistuskaavio-tiivis/nyt-FY9-1280.png)). Sillä ei ole
  tunnistuskaaviota.
- jaksosivu (fy9-kaasut), jolla kaavio on.

Oletan, että palautteessa on kaksi asiaa: kurssisivu on sekava (eri työ, kysymys 1) ja kaavio on liian iso ja kuvat
heikkoja (tämä suunnitelma).

**Kaavion koko nyt** (mitattu esikatselusta, istunnon Chromium):

| Jakso | Tila | 1280 px (l × k) | 360 px (l × k) | Ruutuja (800 / 740 px) |
|---|---|---|---|---|
| fy9-kaasut, 9 korttia | vanha asettelu, yksi sarake (13 jaksoa on yhä tässä) | 380 × 2110 | 328 × 1812 | 2,6 / 2,4 |
| fy9-lampo, 7 korttia | pilotti #1131: kaksi saraketta, yksi kehys | 716 × 998 | 328 × 1481 | 1,2 / 2,0 |

Kuvat: [fy9-kaasut 1280](2026-12-06-fy9-tunnistuskaavio-tiivis/nyt-fy9-kaasut-1280.png) ·
[fy9-kaasut 360](2026-12-06-fy9-tunnistuskaavio-tiivis/nyt-fy9-kaasut-360.png). Kohdan 60 kaksi saraketta (B 279) ei
siis riitä tähän toiveeseen: yhdeksän kortin jaksossa se antaa noin 1 280 px leveällä näytöllä eikä lyhennä puhelinta
lainkaan.

**Miksi kaavio on iso ja kuvat heikkoja** (`scripts/tunnistuskaavio.py`, vanhoissa jaksoissa kopiot `_cards`/`_pic`):
- tilannekuva on piirretty 144 × 74 yksikköön ja suurennettu 1,6-kertaiseksi (230 × 118): se vie yli puolet kortista,
  ja suurennos paksuntaa viivat (2,5 → 4 px) ja jättää piirroksen ympärille tyhjää;
- piirroksissa on monta väriä eri tehtävissä (voima punainen, lämpö oranssi, työ vihreä, harmaat täytteet), joten
  kuvat eivät näytä yhdeltä sarjalta;
- kortti on 342 leveä ja 190–230 korkea, vaikka sen sisältö on kolme lyhyttä riviä; kysymyslaatikko vie 72 + 14.

## 2. Mockupit

Sisältö on fy9-kaasut-jakson yhdeksän riviä sanasta sanaan (tunnusmerkki, valinta, kaava); ei yhtään uutta tekstiä.
Kuvat on piirretty uudelleen pieniksi kuvakkeiksi (64 × 64 yksikköä, viiva 1,5, nuoli 2): paletti `#1a4b2e` (ääriviivat,
tekstit), `#d76a10` (vaikuttava suure: voima, lämpö, ilmanpaine), `#dfe6d5` (aine: neste, kaasu, kappale) ja `#7d9a86`
(toissijainen: hiukkaset, mäntä, luovutettu lämpö). Jokaisella värillisellä merkillä on myös suureen tunnus, joten väri
ei kanna tietoa yksin. Kysymys on yksi otsikkorivi ilman laatikkoa. Mockup on HTML:ää vain nopeuden vuoksi; toteutus
kohdassa 3.

| | A: laatat | B: rivit |
|---|---|---|
| Rakenne | kuvake ylhäällä (72–80 px), alla tunnusmerkki, valinta ja kaava; kevyt kortti (1 px) | kuvake vasemmalla (56–64 px), oikealla tunnusmerkki ja sen alla valinta ja kaava; ei kehystä, rivien välissä hiusviiva |
| 1280 px | 5 saraketta, **1074 × 471** | 3 saraketta, **1074 × 307** |
| 360 px | 2 saraketta, 328 × 1124 (1,5 ruutua) | 1 sarake, **328 × 694** (yksi ruutu, 740 px) |
| Kuvat | [1280](2026-12-06-fy9-tunnistuskaavio-tiivis/mockup-a-1280.png) · [360](2026-12-06-fy9-tunnistuskaavio-tiivis/mockup-a-360.png) | [1280](2026-12-06-fy9-tunnistuskaavio-tiivis/mockup-b-1280.png) · [360](2026-12-06-fy9-tunnistuskaavio-tiivis/mockup-b-360.png) |

Korkeus on mitattu kysymysrivin alusta viimeisen rivin loppuun. Nykyiseen verrattuna (fy9-kaasut): A −78 % (1280) ja
−38 % (360); B −85 % ja −62 %. Teksti on kummassakin 17 px, kaavat 17 px (A:n kaava puhelimessa 15 px, jotta pisin
kaava mahtuu 150 px:n laattaan).

![B, 1280 px](2026-12-06-fy9-tunnistuskaavio-tiivis/mockup-b-1280.png)

![A, 1280 px](2026-12-06-fy9-tunnistuskaavio-tiivis/mockup-a-1280.png)

**Suositus: B.** Se on ainoa, joka mahtuu yhdelle ruudulle myös puhelimessa, siinä ei ole yhtään kehystä (opettajan
linja kohdissa 59 ja 60), ja rivi luetaan vasemmalta oikealle kuten taulukko: tilanne, tunnusmerkki, laki. A on
kuvallisempi, mutta puhelimessa kaksi kapeaa saraketta katkoo tunnusmerkit kolmelle riville ja kaavio jää 1,5 ruutuun.

**Mitä mockup ei näytä:** muiden 13 jakson kuvakkeita (piirretään toteutuksessa), en- ja fi-easy-versioita eikä
tulostetta. Pisin kaava (fy9-sailymislait, pilleri 290 yksikköä) ja kolmen rivin valinta (fy9-voimat) menevät B:ssä
omalle rivilleen; niiden jaksojen korkeus puhelimessa on arviolta 720–780 px.

## 3. Toteutus

**SVG-generaattori säilyy** (`scripts/tunnistuskaavio.py`); HTML-ruudukkoa en ehdota samoista syistä kuin
5.12. selvityksessä (unit.md:n muoto, `figures.json`-käännökset, zoomaus, tuloste, `figcat.py`, lintti). #1131 toi jo
kaiken tarvittavan: yksi funktio, monta asettelua samoista riveistä, `LAYOUTS`, CSS joka näyttää yhden asettelun, ja
katselmointisääntö `_approved_layouts` (B 286). Tiivis kaavio on sama rakenne uusilla mitoilla:

- **Jaettu (yksin, ensin):** `tunnistuskaavio.py`: rivi- tai laatta-asettelu, kuvake 64 × 64 ilman suurennosta
  (rivin kuvafunktio piirtää suoraan lopulliseen kokoon), asettelut 1 sarake (344 yksikköä; puhelin ja tuloste), 2
  (tabletti 768 px →) ja 3 (1024 px →); kuvakepakki neljällä värillä. `site.css`: kolmas asetteluluokka ja sen raja.
  `CLAUDE.md` "One reading column": poikkeuksen leveys 716 → noin 1 060 px. `figsize.py`, `svgids.py`, `figcat.py`,
  `check_layout.py` ja testit (`test_tunnistuskaavio.py`, `test_figsize`, `test_fig_row`). Koska kuva on SVG, sen teksti
  skaalautuu kuvan mukana: 344 yksikön asettelu on 360 px:n puhelimessa 328 px leveä, joten 17 px:n teksti näkyy noin
  16 px:nä (nyt noin 14–15 px).
- **Jaksokohtainen:** jokaisen jakson `figures.py`: 7–9 kuvafunktiota piirretään uudelleen kuvakkeiksi (yhteensä 115
  kuvaketta 14 jaksossa), `kartta()` siirtyy jaettuun funktioon, `units.py figures <jakso>` kolmelle kielelle. Rivien
  tekstit, kaavat ja `aria-label` eivät muutu; `aria-label`in kuvalauseet ("Kuvassa levyä … painaa voima F alas")
  tarkistetaan kuvake kerrallaan ja pidetään tosina.
- **Katselmointi:** kuvat ovat uusia piirroksia, joten `teacher-figure` ei kanna vanhasta: opettajan kuvahyväksyntä
  (B-rivi) jaksoittain ja `/figure-fixes`-kulku; visuaalinen tarkistus aina. Fysiikka ja tekstit eivät muutu.

| PR | Sisältö | Arvio |
|---|---|---|
| 67.1 (jaettu, yksin, ensin) | generaattorin tiivis asettelu, CSS, CLAUDE.md-poikkeus, tarkistukset ja testit; pilotti yhdellä jaksolla (3 kieltä), ennen/jälkeen 1280, 1024, 768 ja 360 px | yksi istunto, noin puoli päivää |
| 67.2 | 6–7 jaksoa: kuvakkeet ja siirto jaettuun funktioon; kuvat opettajalle | yksi pitkä istunto (noin 55 kuvaketta) |
| 67.3 | loput 6–7 jaksoa | yksi pitkä istunto |

67.2 ja 67.3 peräkkäin (sama kurssi, FY9). Kuvakkeiden piirtäminen on työn suurin osa; asettelu itse on pieni.

## 4. Suhde kohtaan 60 ja muihin töihin

- **60.1 (#1131) on yhdistetty** ja on tämän pohja; mitään siitä ei pureta.
- **60.2 ja 60.3 ovat tekemättä** (13 jaksoa vanhassa asettelussa). Ne ja 67.2–67.3 koskevat samoja 13 tiedostoa ja
  samoja 39 kuvaa. Jos tiivis asettelu hyväksytään, 60.2–60.3 kannattaa **korvata** kohdilla 67.2–67.3: muuten jokainen
  jakso muutetaan, kuvataan ja hyväksytetään kahdesti. Suositus: 60.2–60.3 pysäytetään, kunnes opettaja on vastannut
  (kysymys 6).
- **B 279 ja B 282 muuttuvat:** kaksi saraketta ja pilotin fy9-lampo hyväksytyt kuvat korvautuvat; tarvitaan uusi
  B-rivi (asettelu, sarakemäärä, lukupalstan ylitys noin 1 060 px).
- **Kohta 64 (kuvien taustat)** ja **66 (Bento 3)**: tiivis kaavio piirretään suoraan sivun pohjalle (`--bg`), ilman
  omaa taustaa, joten se ei riko kumpaakaan. `site.css` on jaettu tiedosto: 67.1 ei kulje samaan aikaan 66:n PR:ien
  kanssa.
- **Nuolten värisääntö** (`scripts/fbd.py`: voima punainen ja umpikärki, nopeus sininen, kiihtyvyys oranssi ja
  avokärki) on ristiriidassa neljän värin paletin kanssa. Mockupissa kaikki vaikuttavat suureet ovat oransseja ja
  tunnuksella nimettyjä. Tämä on opettajan päätös (kysymys 4).

## 5. Riskit

- Kuvake 64 px:ssä kantaa vähemmän kuin nykyinen 230 px:n kuva: 2–3 tunnusta enintään. Monimutkaiset tilanteet
  (kuvaaja-, kytkentä- ja säteilykuvat jaksoissa fy9-liike, fy9-tasavirta ja fy9-moderni) pitää yksinkertaistaa; osa voi
  jäädä epäselväksi. Pilotiksi kannattaa siksi valita kuvaajapainotteinen jakso tai kaksi erilaista.
- `aria-label` kuvaa nykyiset kuvat; jos kuvake yksinkertaistuu, kuvalause muuttuu, ja se on tekstimuutos kolmella
  kielellä (katselmointi sen mukaan).
- Tunnusten koko kuvakkeessa on noin 11 px (nyt 11 × 1,6 = 17,6 px). `check_layout.py`:n 17 px:n raja ei koske kuvan
  sisäisiä tunnuksia, mutta luettavuus puhelimessa on katsottava pilotissa.

## 6. Kysymykset opettajalle

1. **Mitä "etusivu on sekava" tarkoittaa?** a) kurssisivu `FY9.html` (painikkeet, Valmentaja, eteneminen ja itsearvio
   ennen lukujen luetteloa) → siitä oma selvitys ja työjonokohta; b) jaksosivun kaavio, eli sama asia kuin tämä
   suunnitelma. *Oletus: molemmat, ja a tehdään erikseen.*
2. **Asettelu: A (laatat) vai B (rivit)?** *Suositus: B.*
3. **Kuinka tiheä leveällä näytöllä?** a) 3 saraketta 1024 px:stä ja 2 saraketta tabletilla (B: noin 310 px korkea;
   kuva saa olla noin 1 060 px leveä, eli poikkeus "yksi lukupalsta" -sääntöön levenee 716 px:stä); b) enintään 2
   saraketta (pysyy 716 px:ssä, B noin 430 px korkea). *Suositus: a.*
4. **Kehys kokonaan pois?** B:ssä ei ole kortteja, vain hiusviiva rivien välissä, eikä kysymyslaatikkoa (kysymys on
   otsikkorivi). *Suositus: kyllä.* Jos valitset A:n, kevyt kortti jää.
5. **Kuvakkeiden värit:** neljän värin paletti niin, että voima, lämpö ja muut vaikuttavat suureet ovat kaikki oransseja
   ja tunnuksella nimettyjä (mockup), vai pidetäänkö kuvakkeissakin sääntö voima punainen, nopeus sininen, kiihtyvyys
   oranssi? *Suositus: neljän värin paletti vain näissä kuvakkeissa; muualla sääntö ennallaan.*
6. **Valintarivi ("→ paine", "→ tilanyhtälö") säilyy?** Se on mockupeissa mukana. Ilman sitä B olisi puhelimessa noin
   60 px matalampi, mutta lain nimi katoaisi näkyvistä. *Suositus: säilyy.*
7. **Laajuus ja järjestys:** a) pilotti ensin (67.1), sitten kaikki 14 jaksoa, ja 60.2–60.3 korvataan näillä; b) kaikki
   kerralla ilman pilottia; c) 60.2–60.3 tehdään ensin ja tiivis vasta sen jälkeen. *Suositus: a.*
8. **Pilottijakso:** fy9-kaasut (kuvakaappauksen jakso, mockup valmiina) vai fy9-lampo (edellinen pilotti)? *Suositus:
   fy9-kaasut, ja sen rinnalle yksi kuvaajapainotteinen jakso (fy9-liike), jotta kuvakkeiden rajat näkyvät heti.*
9. **Tuloste ja vihkot:** yksi sarake riveinä (B, noin 700 px korkea, mahtuu yhdelle sivulle). *Suositus: kyllä.*

## 7. Opettajan päätökset (2026-12-06)

Koordinaattorin välittämä; sanatarkat vastaukset ovat B-riveillä: "mockup B kaavoille" (B 300) ja "loput suosituksin"
(B 301).

| # | Päätös |
|---|---|
| 1 | Molemmat: kurssisivu `FY9.html` selvitetään omana työnään (työjono 68, ei aloitettu); jaksosivun kaavio on tämä työ |
| 2 | **Mockup B**: rivit, ei kehyksiä |
| 3 | 3 saraketta 1024 px:stä, 2 tabletilla (768 px →), 1 puhelimessa; kuva saa olla noin 1 060 px leveä |
| 4 | Kehys kokonaan pois: hiusviiva rivien välissä, kysymys otsikkorivinä ilman laatikkoa |
| 5 | Neljän värin paletti vain näissä kuvakkeissa; muualla nuolten värisääntö (`scripts/fbd.py`) ennallaan |
| 6 | Valintarivi ("→ paine") säilyy |
| 7 | Pilotti ensin (67.1), sitten kaikki 14 jaksoa; 60.2–60.3 korvataan kohdilla 67.2–67.3 |
| 8 | Pilottijaksot fy9-kaasut ja fy9-liike |
| 9 | Tulosteessa ja vihkoissa yksi sarake riveinä |

Seuraukset: B 279:n ja B 282:n kaksisarakkeinen malli korvautuu tunnistuskaavion osalta (fy9-lampo siirtyy
riviasetteluun 67.3:ssa); `CLAUDE.md`:n "One reading column" -poikkeuksen leveys päivitetään 67.1:ssä. Koska pilotteja
on kaksi, 67.2 ja 67.3 ovat kuusi jaksoa kumpikin (kohdan 3 taulukon "6–7" sijasta). Työjonon kohdat 60, 67 ja 68 on
päivitetty tässä PR:ssä.
