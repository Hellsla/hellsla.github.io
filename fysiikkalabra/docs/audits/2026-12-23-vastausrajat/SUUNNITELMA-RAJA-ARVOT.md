# Raja-arvot ja tiukat rajat: jaetun muutoksen suunnitelma (S2 ja S3)

Vain suunnitelma, mitään ei ole toteutettu. Uudet kentät ja uusi palauteteksti tarvitsevat opettajan päätöksen.

**Suositus:** kaksi vapaaehtoista kenttää, `limit` ja `tight`. Tehtävä, jossa kenttää ei ole, toimii täsmälleen kuten nyt.

## Ongelma

- **Raja-arvo (S3):** ruutu hyväksyy vähintään ±2 % molempiin suuntiin. Kun raja on enintään 20,5 A, myös 21 A kelpaa. Kiertotie on siirtää avainta, mutta silloin avain ei ole enää oikea vastaus.
- **Tiukka raja (S2):** alle 2 %:n `tolerance` ei vaikuta mitään, joten lähellä oikeaa oleva virhe hyväksytään.

## S3: kenttä `"limit": "max"` tai `"min"`

`answer` on tarkka laskettu raja, ei pyöristetty eikä siirretty.

| Opiskelijan luku | Tulos |
|---|---|
| rajan sallitulla puolella, enintään max(2 %, `tolerance`, yksi yksikkö näytetyn vastauksen viimeistä numeroa) päässä | oikein |
| rajan väärällä puolella enintään 0,05 % | oikein (pyöristämätön laskutulos, esim. 17,37 kun raja on 17,367) |
| väärällä puolella enemmän, mutta "Lähellä"-alueella | "Lähellä" ja uusi palaute |
| muut | väärin, kuten nyt |

Uusi palaute (ehdotus):
- **fi:** "Melkein – kumpaan suuntaan raja-arvo pitää pyöristää, jotta ehto täyttyy?"
- **en:** "Close – which way must the limit be rounded so that the condition holds?"
- **fi-easy:** "Melkein oikein. Mieti: pitääkö raja pyöristää ylöspäin vai alaspäin, jotta ehto toteutuu?"

**Miksi 0,05 %:** sääntö laskettiin 39 raja-arvotehtävällä (33 FY5–FY8, 6 FY1–FY4). Jokaisesta kokeiltiin turvallinen pyöristys, väärä pyöristys sekä raja neljällä ja viidellä numerolla.

| Sallittu ylitys | Väärin menneet kokeet |
|---|---|
| 0 % | 3 (oikea nelinumeroinen tulos hylätään) |
| 0,02 % ja **0,05 %** | **0** |
| 0,1 % | 4 (väärä hyväksytään, esim. 365 nm kun raja on 364,7 nm) |
| 0,2 % | 8 |

**Rajoitus:** jos opiskelija käyttää hieman eri vakiota (g = 9,8 eikä 9,81), hänen rajansa voi poiketa 0,1 %. Pyöristämätön tulos voi silloin saada "Lähellä". Turvallisesti pyöristetty vastaus kelpaa.

## S2: kenttä `"tight": true`

Hyväksytään max(`tolerance`, puolet näytetyn vastauksen viimeisestä numerosta) ilman 2 %:n alarajaa. "Lähellä" toimii kuten nyt.

**Miksi ei vain oteta alle 2 %:n arvoja käyttöön:** niitä on jo 62 ruudussa (20 tehtäväsarjoissa ja 42 FY9:ssä). Arvot on kirjoitettu ilman, että ne ovat vaikuttaneet, joten kaikki 62 kapenisivat kerralla. Ainakin yhdessä oikea vastaus alkaisi hylkäytyä (fy7-11-L2-07).
Vapaaehtoisella kentällä jokainen tiukennus on erillinen päätös.

**Tehtävät, jotka tarvitsevat sen** (kokeiltu, väärä muuttuu "Lähellä"-tulokseksi ja oikea kelpaa):

| Tehtävä | `tolerance` | Väärä, joka nyt hyväksytään |
|---|---|---|
| fy5-6-L3-01 | 0,01 | 16 695 km (oikea 17 000) |
| fy5-13-L1-09 | 0,01, ja ratkaisuun kolme numeroa | 628 Hz (oikea 639,5) |
| fy8-6-L3-05 | 0,005 | 483 nm (oikea 486) |
| fy9-aallot-s1 c | 0,005 | 110 Hz (oikea 108,5) |
| fy9-aallot-s2 c | 0,01 | 30,54 kHz (oikea 31,08) |

fy8-4-L3-02 ei kuulu tähän: vastaus 0,052 on kahden numeron pyöristys, joten kysymys kannattaa vaihtaa.

## Kaksi puutetta samaan muutokseen

1. **FY9:n pitkissä tehtävissä `exact` ei toimi.** `practice.py long_check_html` ei kirjoita `data-exact`-tietoa sivulle.
2. **FY9:n tehtäväpankissa pyöristyssääntö ei toimi.** Kaikista 237 laskutehtävästä puuttuu näytetyn vastauksen tarkkuus, koska pankin ratkaisuissa ei ole Vastaus-vaihetta. Siksi 22,5 m pyöristettynä 23 metriin saa "Lähellä". Korjaus: lue tarkkuus Sijoitus-vaiheen viimeisestä luvusta, tai anna tarkkuus omassa kentässä.
   Tämä leventää osaa pankin väleistä, joten vaikutus on laskettava ennen toteutusta.

## Mihin muutos koskee

| Tiedosto | Muutos |
|---|---|
| `templates/virhe.js` | `judgeNumber` ja `flJudge`: uudet valinnat |
| `templates/lesson.js` | lukee `data-limit` ja `data-tight`, uusi palaute |
| `scripts/build.py`, `inquiry.py`, `practice.py`, `pankki.py` | kirjoittavat ja tarkistavat kentät |
| `scripts/palautus_tasks.py`, arviointisivu | sama tulkinta opettajan sivulla |
| `scripts/lint_lesson.py` | `limit`: ratkaisun vastaus on rajan sallitulla puolella; `tight`: vaatii alle 2 %:n arvon; huomautus alle 2 %:n arvosta ilman kenttää |
| `scripts/check_i18n.py` | kentät samat kaikissa kielissä |
| `lang/*.json` | yksi uusi teksti kolmella kielellä |
| `README.md`, testit | kenttien kuvaus; uudet tapaukset tiedostoihin `test_answer_check.py`, `test_vastaus_nykykaytos.py` ja `test_long_check.py` |

**Vaikutus nykyisiin sivuihin:** ei muutosta 2735 ruudun hyväksymisväleihin ennen kuin tehtävään lisätään kenttä. Rutiinipohjat eivät muutu.
**Törmäysvaara:** luonnos #1989 muuttaa samaa `virhe.js`-tiedostoa. Se yhdistetään ensin.

## Toteutusjärjestys

1. #1989 (kymmenpotenssit) valmiiksi.
2. Jaettu PR: kentät, palaute, lint, testit ja `data-exact`. Ei sisältömuutoksia. Koko sivuston testit, koska tiedostot ovat jaettuja.
3. Pankin tarkkuus omana PR:nä, koska se muuttaa nykyisiä välejä.
4. Sisältö kursseittain: 33 + 6 raja-arvotehtävää ja FY9:n löydökset saavat `limit`-kentän. Viisi siirrettyä avainta ja kuusi vanhempaa siirrettyä avainta palautetaan tarkoiksi. Tehtäväsarjat katselmoidaan uudelleen.

FY5–FY8:n valmiit paikat voi viedä heti, ne eivät odota tätä.

## Opettajan päätökset

1. Otetaanko `limit` käyttöön, ja kelpaako palauteteksti?
2. Otetaanko `tight` käyttöön vain nimetyissä tehtävissä (suositus)?
3. Saako väärään suuntaan pyöristetty raja "Lähellä" (suositus) vai "Väärin"?
