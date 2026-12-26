# Loppuraportti (luonnos): korjauslista ja simulaatioiden viimeistely (työjono 110 ja 111)

Haara `claude/juna-110` (luonnos-PR #2150). Mitään ei ole yhdistetty `main`-haaraan.

## Lyhyesti

Korjauslistan 272 kohtaa (`docs/AUDIT_PROGRESS.md`): **korjattu 150**, **jo kunnossa 92**, **ei aihetta muutokseen 4**, **vaatii päätöksen 26**. Kesken ei ole yhtään. ”Jo kunnossa” ja ”korjattu” eivät tarkoita, että kaikki sisältö olisi luettu: rivin perustelu kertoo kattavuuden.

## Tehdyt muutokset

| Alue | Mitä | Missä tarkemmin |
|---|---|---|
| FY1–FY8:n sisältö (110.1–110.8) | P0-korjaukset (B 1030, B 1042), muut FYn-kohdat, ulkoisen arvion varmat virheet, B 1027–1028 (merkitsevät numerot) | `FY1.md`–`FY8.md`, `P0.md` |
| Kielen ja merkintöjen yhtenäisyys | Kahden lukukierroksen (`STYLE-FY1-4.md`, `STYLE-FY5-8.md`) tekstikorjaukset kurssihaaroissa | kurssien tiedostojen STYLE-osiot |
| Yhteiset osat (110.9) | Vastausruutu näytti väärän kohdan vastauksen (fy3-14-L3-04); sisäiset merkinnät pois opiskelijan teksteistä ja tarkistus niille; linkkien ja pelkkää kaavaa sisältävien vaihtoehtojen saavutettavat nimet; voimakuvioiden tekstivastineet; `inventory.py` ja `answers_shown.py` | `docs/AUDIT_PROGRESS.md` (PED, STYLE, UX, QA) |
| Selaintestaus (110.10) | Kuusi simulaatiovikaa korjattu testeineen; oranssit simulaatiotekstit tummennettu (B 1032) | `selain.md` |
| Simulaatiot (111) | FY1–FY8:n fysiikka-, käytettävyys- ja pedagogiikkakorjaukset simulaatio kerrallaan | `../2026-12-25-simulaatiot/SIMULAATIOT.md` |
| Yhdistäminen | 57 vanhentunutta simulaation esikatselukuvaa otettu uudelleen (97 sivua, 0 ongelmaa; kaikki 57 katsottu); vanhentuneet tunnettujen löydösten rivit poistettu; puuttuneet delta-katselmoinnit (FY2-, FY4- ja FY8-koe, FY8-sovella, kolme rutiinipohjaa; tiede, pedagogiikka ja ulkoasu: PASS) ja `carry-item` sivuille fy9-energia ja fy9-sailymislait | haaran commitit |

## Mitä ei tehty kokonaan

- **QA-03 (tehtävien riippumaton ratkaiseminen):** kokeet, Sovellat ja muutetut kohdat ratkaistiin; FY1:n lukujen tehtävät lähes kaikki, muiden kurssien lukutehtävät vain osin (laajimmin FY7).
- **QA-04 (kuvien silmämääräinen tarkistus):** kuvat katsottiin vain osin; järjestelmällistä kuvakierrosta ei tehty.
- **QA-05 (vastauskentät):** avaimet ja toleranssit tarkistettiin ohjelmallisesti, mutta kenttiä ei kokeiltu käsin selaimessa.
- **KOE-05 (kokeiden kuvat ja aineistot):** FY2, FY3, FY5 ja FY8 katsottiin kuvina (FY5 ja FY8 ilman KaTeXia tai selainta), FY6 osin, FY7 vain lähteestä; FY4:n kokeen kuvia ei katsottu.

## Perustellusti hylätyt ja ennalleen jätetyt

- Neljä kohtaa ”ei aihetta muutokseen” (FY5-09, FY5-15, FY5-16, FY8-32); perustelut kurssien tiedostoissa. FY8-32: fy8-16:n arvo 1,06 mm vastaa laskua b : 2,725 K.
- P0-paketissa fy2-7:n ja fy6-1:n samantapaiset lauseet jätettiin, koska ne pätevät siinä yhteydessä (`P0.md`).
- Lukukierrosten hylätyt tekstiehdotukset on perusteltu kurssien tiedostojen STYLE-osioissa (esimerkiksi fy8-1:n koenumerointi, B 635).

## Avoimet

### Odottaa opettajaa

1. FY7:n korjauslistan tekstimuutokset, joilla ei ole omaa hyväksyntäriviä (`FY7.md`).
2. fy4-14: turvallisuusteksti pää edellä avatusta varjosta.

Opettaja hyväksyi 2026-12-26 (B 1093) fy7-16:n, fy4-8:n ja fy4-17:n uudet virkkeet, fy4-13:n ja fy7-6:n kuvat ja fy4-17:n voimanuolet; fy7-16 julkaistaan kaikilla kolmella kielellä.

### Vaatii päätöksen (26 kohtaa)

| Aihe | Kohdat | Päätettävä |
|---|---|---|
| Tarkastus jäi osittaiseksi | QA-03, QA-04, QA-05, KOE-05 | Tilataanko loput: lukujen tehtävien riippumaton ratkaiseminen, järjestelmällinen kuvakierros, vastauskenttien selaintesti |
| Uusia tehtäviä tai kohtia | PED-08, PED-15, YO-05, KOE-01, LOPS-03, LOPS-06, LOPS-07, LOPS-08, SIM-04, SIM-07 | Ehdotukset ovat kurssien tiedostoissa ja `selain.md`:ssä |
| Uusia ominaisuuksia | PED-02, PED-03, PED-09, PED-10, SIM-02, KOE-10, UX-14 | Tehtävän tavoitekenttä, työmääräarvio, tavoitekohtainen suositus, mallin oletukset, monivalinnan kertauslinkit, p5:n myöhempi lataus |
| Mittaus, jota ei voi tehdä tässä | FY6-27, KOE-07, UX-02, UX-06, FY5-10 | Tukesin sivujen lukeminen, kokeen työmäärä opiskelijoilla, puhelimen nimiöiden koko, saavutettavuuden taso; FY5-10: ks. `FY5.md` |

### Muut avoimet havainnot (ei korjattu)

- Arvion ”todennäköiset” ongelmat, jotka muuttaisivat vastausta tai sisältöä: `FY2.md`, `FY3.md`, `FY8.md` (työjono 110.11).
- Toteuttamatta jääneet simulaatioiden P1–P2-tekstiehdotukset: `SIMULAATIOT.md`.
- FY8-sovella s2 b (uusi katselmointihuomio): kahden merkitsevän numeron perustelu nimeää vain polttoaineen massan, vaikka 3,5 kg lasketaan noin 2000 W:n lämpötehosta.
- FY1:n kokeen 6 d:n sijoituksesta puuttuu yksikkö.

## Testit

Ajettu paikallisesti 2026-12-26 yhdistetyssä haarassa. Ensimmäinen ajo oli commitilla `b4ddb8d168`; siinä kaatuneet ja kesken jääneet osat ajettiin uudelleen korjausten jälkeen.

| Mitä | Tulos |
|---|---|
| CI:n `checks-1`–`checks-14`, `checks-16` ja `checks-17` (työnkulussa ei ole `checks-15`:tä) | Kaikki läpi. Osat 4, 8-0, 11, 12, 13 ja 16 menivät läpi ensimmäisessä ajossa eikä niitä ajettu uudelleen |
| Rutiinigeneraattori (osat 8-1, 9-0, 9-1) | Ensimmäinen ajo keskeytyi kahden tunnin aikarajaan; uusinta-ajo läpi |
| Muuttuneiden simulaatioiden `test_sims.py` (kolme kieltä) | 0 FAIL |
| Linkkitarkistus ja `test_inquiry.py fy7-16` (B 1093:n jälkeen) | 0 FAIL; 130 läpi |
| `reviews.py verify` | Puhdas; yksikään `main`-haaran sivu ei poistu |

Kaksi testiä (`test_part_figure.py`, `test_ahjo.py`) ajettiin ympäristöön asennetulla Chromiumilla, koska Playwrightin odottamaa headless shell -versiota ei ole kontissa.

Yhdistämisestä syntyneet, tässä korjatut viat:
- Simulaation demopalkki ei mahtunut tuntikalvon simulaatiokehykseen (fy3-8): palkki piilotettu kalvojen kehyksessä (`templates/site.css`).
- Simulaatiogallerian testi ei tunnistanut laattoja uuden `bank-item`-luokan vuoksi (`scripts/test_home.py`).
- fy9-sailymislait, englanninkieliset kalvot: kuvan tekstivastineen käännösavain oli vanhentunut FY4:n värimuutoksen jälkeen.
- Kalvojen teksti ei mahtunut dialle: fy7-7 (fi, en, huippuarvon dia) ja fy8-14 (en, PET-dia). **Virkkeitä lyhennettiin**: fy7-7 ”Yksi napapari: $T = \tfrac{1}{f}$.” (en ”One pole pair: voltage frequency $f$, $T = \tfrac{1}{f}$.”), fy8-14 ”two detectors catch the photons within a few ns. The source is on the segment between them.” Kalvotekstit eivät kuulu katselmointien tiivisteeseen.

Ei tehty: koko selainajo (CI:n `layout`, `figrow` ja kaikki sivut), kokeilu oikealla puhelimella, kokeilu opiskelijoilla.
