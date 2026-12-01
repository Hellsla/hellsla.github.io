# FY1: laatuauditointi (vain raportti), 2026-11-30

`/quality-audit` ilman `--fix`-valintaa kurssille FY1. Tämä PR lisää vain tämän raportin ja katselmoijien raakaraportit
(`2026-11-30-FY1-quality-audit/`); sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Raportti on
luettavissa heti. Critical- ja Major-korjaukset tehdään erillisessä PR 2:ssa (työjono 43, opettaja 2026-11-30
koordinaattorin chatissa: "Audit + fix all courses"); Minor-löydökset ja kaikki uudet tai muutetut piirrokset
odottavat opettajaa (paluu 2.12.).

## Otos
`/quality-audit` ei tunne kokonaista kurssia, joten auditointi on otos. Kolme lukua, yksi kurssin kolmanneksesta:
fy1-2 (alku), fy1-5 (keski), fy1-7 (loppu). Jokaisesta sekä oppitunti että tehtäväsarja. fy1-5 on lisäksi
**en**- ja **fi-easy**-versiona (fi-easy myös NOTES.md §12:n mukaan). Lisäksi Sovella itsenäisesti ja Esimerkkikoe (fi).
Kaikki kolme katselmoijaa tehtiin täysinä auditteina (voimassa olevia PASS-raportteja ei luotettu), visual & editorial
ensin. fy1-1 ja fy1-8 jätettiin pois, koska avoin PR #935 muuttaa niitä; fy1-3, fy1-4 ja fy1-6, englannin ja
fi-easyn muut luvut sekä en/fi-easy-Sovella eivät kuulu otokseen.

| kohde | kieli | hash | visual | science | pedagogy |
|---|---|---|---|---|---|
| fy1-2 oppitunti | fi | `afa411dcc776f0f4` | PASS | **FAIL** (1 Major) | **FAIL** (3 Major) |
| fy1-2 tehtävät | fi | `763ab4659971eb79` | PASS | **FAIL** (1 Major) | **FAIL** (5 Major) |
| fy1-5 oppitunti | fi | `1814c2be4d581b22` | PASS | PASS | **FAIL** (2 Major) |
| fy1-5 tehtävät | fi | `15b6140af100a90a` | PASS | PASS | **FAIL** (1 Major) |
| fy1-7 oppitunti | fi | `a982cf33325d2acc` | PASS | PASS | **FAIL** (1 Major) |
| fy1-7 tehtävät | fi | `6f84f2c00e8197fd` | PASS | PASS | **FAIL** (2 Major) |
| Sovella itsenäisesti | fi | `c1ca060ba10bd4ef` | PASS | PASS | **FAIL** (2 Major) |
| Esimerkkikoe | fi | `26b1711cf5753b06` | PASS | PASS | **FAIL** (1 Major) |
| fy1-5 oppitunti | en | `149d9f8c6d577024` | PASS | PASS | **FAIL** (3 Major) |
| fy1-5 tehtävät | en | `2ccd524b645fe8c9` | PASS | PASS | **FAIL** (2 Major) |
| fy1-5 oppitunti | fi-easy | `1d7c1d40a93f5836` | PASS | PASS | **FAIL** (4 Major) |
| fy1-5 tehtävät | fi-easy | `87f70b122b0e9621` | PASS | PASS | **FAIL** (2 Major) |

Audit-FAIL ei poista sisältöä sivustolta eikä ole portin raportti (se ei koskaan korvaa julkaisevaa PASSia).
Deterministiset tarkistukset (`round.py fy1-2,fy1-5,fy1-7`): kaikki kolme lukua ok, kaikki kolme katselmointia jo PASS
nykyisillä hasheilla (siksi täydet audit-paketit pakotettiin skripteillä, ks. Menetelmä).

**Löydökset: Critical 0 · Major 30 · Minor 162** (laskettu katselmoijan raporteittain, ei yhdistetty: sama löydös
toistuu fi-, en- ja fi-easy-raporteissa, ja sama Major on usein kahden katselmoijan raportissa). Yhdistettynä
lähdetiedostojen mukaan Majoreita on **16 erillistä** (kohta "Major").

### Pisteet (1–5; tyhjä = ei pisteytetty)
| kohde | science (dim 1 / 6) | pedagogy (dim 2 / 3 / 4 / 5 / 6) | visual (kuvitus / typografia / suomi / saavutettavuus) |
|---|---|---|---|
| fy1-2 oppitunti | 3 / 4 | 3 / 3 / 4 / 4 / 3 | 4 / 5 / 4 / 4 |
| fy1-2 tehtävät | 3 / 4 | 4 / 3 / 3 / 4 / 3 | 4 / 5 / 5 / 4 |
| fy1-5 oppitunti | 4 / 4 | 4 / 3 / 4 / 4 / 3 | 4 / 4 / 4 / 4 |
| fy1-5 tehtävät | 4 / 5 | 4 / 4 / 4 / 4 / 4 | 3 / 4 / 5 / 4 |
| fy1-7 oppitunti | 4 / 4 | 4 / 3 / 4 / 3 / 3 | 4 / 4 / 5 / 4 |
| fy1-7 tehtävät | 4 / 4 | 4 / 4 / 3 / 4 / 4 | 4 / 4 / 5 / 4 |
| Sovella | 5 / 5 | 4 / 3 / 3 / 3 / 4 | 4 / 4 / 5 / 4 |
| Esimerkkikoe | 4 / 5 | 4 / 3 / 3 / 4 / 4 | 4 / 4 / 5 / 4 |

En- ja fi-easy-version pisteet ovat raakaraporteissa (`en-…`, `fi-easy-…`). Ulottuvuuksia 7–10 ei pisteytetty muuten kuin
visual-katselmoijan neljällä luvulla.

Rajoitukset, jotka katselmoijat itse mainitsivat: visual ei avannut kaikkia kaappauksia täysikokoisina (tehtäväsarjoissa,
Sovellassa ja kokeessa vain muutaman, kuvaajat kuvauksista); pedagogy-katselmoijat saivat paketit, joissa kaappauslista oli
"none yet", joten kuvien luettavuutta ja puhelinasettelua ne eivät arvioineet; en-tehtäväpaketin "exercise brief" -lohko
oli tyhjä (pedagogy en-tehtävät).

## Critical
Ei yhtään.

## Major
Yhdistetty lähdetiedostojen mukaan; "(fi, en, fi-easy)" = sama löydös kaikissa kolmessa kielessä, korjaus fi:ssä ja carry.
Merkintä **[PR 2]** = korjataan PR 2:ssa; **[opettaja]** = vaatii päätöksen, uuden piirroksen tai jaetun muutoksen.

### fy1-2
1. **Merkitsevien numeroiden sääntö on ristiriitainen** (science, lesson ja tehtävät). `lesson.md:147`: sama kappale sanoo
   "Kokonaisluvun loppunollat ovat epäselviä: 384 400 km" ja "mitatun tai nimellisarvon loppunollat ovat merkitseviä"; Kuun
   etäisyys on mitattu, joten nollat laskettaisiin. Tehtävän `fy1-2-L1-02` ratkaisu sanoo samaa lukua "tarkaksi arvoksi" (kolmas
   sääntö). Vastaus 384,4 Mm on oikein, perustelu ei. Ehdotus: lessonissa esimerkiksi "tämän kirjan tehtävissä mitatun arvon
   loppunollat luetaan merkitseviksi, ellei toisin sanota"; L1-02:n ratkaisussa "muunnoskerroin 1 km = 10⁻³ Mm on tarkka,
   joten tulosta ei pyöristetä". **[PR 2]**
2. **Voyager-taulukko paljastaa ennusteen 1 vastauksen ennen koetta** (pedagogy). Toiminnot `simulaatio`, `koe-1`,
   `voyager-malli`, `koe-2`; ennuste-1 paljastuu koe-2:n jälkeen, mutta `voyager-malli`-taulukko näyttää jo `t (h)` = 16,5 / 18,3 / 20,1 / 21,9
   (vastaus "kymmeniä tunteja"). Ehdotus: siirrä `voyager-malli` koe-2:n jälkeen tai pudota `t`-sarake. **[PR 2]**
3. **Tutki vahvistaa laskutoimituksen eikä voi yllättää** (pedagogy). Ennuste-2 antaa "33 s matkalla 10⁷ km" ja kysyy 10⁹ km;
   koe-1:n simulaatio näyttää t = d/c; ennuste-1 sanoo "yli sata kertaa kauempana". Ehdotus: yksi ennuste jostakin, mitä pitää
   perustella (kumpi yksikkö antaa Voyagerille pienimmän luvun), koe-1 yhdistetään koe-2:een. **[PR 2, vain tekstiosat; simulaatiota ei
   muuteta]**
4. **Yksikkötarkastelua ei opeteta, mutta neljä tehtävää vaatii sitä** (pedagogy, lesson ja tehtävät). L1-08, L1-09, L2-07, L3-04
   (L3-04: eksponentit yksiköistä). Ehdotus: lyhyt alaosio Kaava-osaan "Yksikkö kertoo kaavan oikeellisuuden" yhdellä
   esimerkillä (m/s · s = m). **[PR 2]**
5. **L1-03 toistaa oppitunnin esimerkin** (pöytä 1,85 m × 0,92 m, kaikilla tasoilla vastaus näkyy sivulla). Uudet luvut, esim. 2,35 m ja
   0,80 m. **[PR 2]**
6. **L2-07:n kuva on ristiriidassa tehtävän kanssa**: tehtävä "12 l:n ämpäri", kuvan kuvaus "puoliksi täynnä". Ehdotus: "tyhjän 12 l:n
   ämpärin" tehtävätekstissä (kuvaa ei piirretä uudelleen). **[PR 2 tekstillä; piirroksen muutos [opettaja]]**
7. **L2-08 on tason 3 tehtävä tasolla 2 ja nojaa ulkoisiin sivuihin; vain osa b tarkistetaan** (kaksi BIPM-sivua, 25 µg ulkoisella sivulla).
   Ehdotus: lainaa data tehtävässä, siirrä taso 3:een, lisää itsetarkistus osille a, c, d. **[PR 2]**
8. **L3-01 ja L3-02 ovat sijoitustehtäviä tasolla 3** (L3-01: kaikki vakiot annettu, vastaus "63 000 AU" jo ennusteen
   palautteessa). Ehdotus: lisää päätös tai perusteltava vertailu. **[PR 2]**

### fy1-5
9. **Tutkimuksessa ei ole mitattua tai kohinaista dataa; ennuste 1 ei voi kumoutua** (pedagogy, fi, en, fi-easy). Simulaatio laskee
   s = s₀ + vt; kuka tahansa fy1-4:n tehnyt valitsee "nouseva suora". Tavoite "graafinen ja lineaarinen malli" ei toteudu Tutkissa.
   Ehdotus: yksi koe, jossa sovitetaan suora kohinaiseen sarjaan (kuten L2-05), tai ennuste 1 koskemaan ordinaattaleikkausta.
   Kohinaisen datan interaktio on uusi kuva tai sisältö: **[PR 2 vain jos taulukkona; muuten opettaja]**
10. **Esimerkin yksikkövaihe on vaikein eikä sitä selitetä** (pedagogy fi; en: stage 7 sisältää neljä asiaa). Ketju
    `15,341 · 1/149 597 870,7 AU : (1/86 400 vrk)`. Ehdotus: muunna ensin km/s → km/vrk → AU/vrk; vertailu JPL:ään omaan vaiheeseen
    tai `tarkistus-3`:een. **[PR 2]**
11. **L3-01 on esimerkki toisella tuntemattomalla** (pedagogy fi, en, fi-easy). Samat 119,0 AU ja 15,341 km/s, sama muunnos
    0,0088602 AU/vrk. Ehdotus: eri sondi ja data tai harkintakysymys. **[PR 2]**
12. **Suuntaa ja (etumerkillistä) nopeutta ei opeteta, mutta L2-08 vaatii negatiivista nopeutta** (pedagogy en, fi-easy; fi:ssä
    Minor). Ehdotus: kaksi virkettä ja yksi `pysahdy` laskevasta paikasta, tai poista etumerkki palautteesta. **[PR 2]**
13. **fi-easy: sanat keskivauhti / keskinopeus / nopeus; vaikeita sanoja selittämättä** (pedagogy fi-easy, lesson ja tehtävät):
    "kumoavat", "täsmäävät", "videoanalyysillä", "suhteellinen epävarmuus", "kuvausväli". Ehdotus: yksi lause "tasaisessa liikkeessä
    nopeus on sama kuin keskivauhti"; "eli"-selitykset ensimmäisellä käytöllä (NOTES §12, S2). **[PR 2]**

### fy1-7
14. **Tutki on vain luettavaa; kuvaajaa ei koskaan piirretä** (pedagogy). `interpret`-kohdat antavat valmiit taulukot. Ehdotus:
    "Tuntematon metalli" kuvaajatehtäväksi (viisi pistettä, suora origon kautta, kulmakerroin). Vaatii uuden piirretyn tai
    interaktiivisen osan: **[opettaja]**; tekstiosuus (opiskelija piirtää paperille ja lukee kulmakertoimen) **[PR 2]**.
15. **L2-09 ja L2-10 ovat tason 3 tehtäviä tasolla 2 ja nojaavat ulkoisiin lähteisiin; taso 3 on ohut** (pedagogy). Siirto tasolle 3
    tai kahteen osaan upotetulla datalla; L3-01 ja L3-02 yhteen harkintaosaan. **[PR 2]**

### Sovella ja Esimerkkikoe
16. **Sovella: kaksi samanlaista laboratoriotehtävää, siirto jää ohueksi; tehtävänannot paljastavat löydettävän** (pedagogy).
    "sovita siihen malli niihin pisteisiin, joihin se sopii" (s1 a), "selitä, miksi suora ei kulje origon kautta" (s1 d), "neljä
    merkittävää puutetta" (s2 a); sama päättely pisteytetään kahdesti (s1 a/b). Sanamuotojen korjaus **[PR 2]**; kolmas, ei-laboratorio-
    tehtävä (esim. tiheys tai suhteellisuus tuoteselosteesta) on uusi tehtävä: **[opettaja]**.
17. **Esimerkkikoe: Osa 3:n molemmat tehtävät (fy1-k6, fy1-k7) ovat mittausaineistotehtäviä; Osa 2:ssa kuvaajaa ei voi välttää
    valitsematta k6/k7** (pedagogy). Ohjeen mukaan kahden tehtävän tulee erota lajiltaan ja kahden valinneen opiskelijan tulee
    kohdata kurssin ydin. Ehdotus: lisää fy1-k5:een (V, m) -kuvaajaosa tai muuta toinen Osa 3 -tehtävä harkintatehtäväksi. Uusi
    tehtävä: **[opettaja]**; kuvaajaosa fy1-k5:een **[PR 2, jos kuva on olemassa tai taulukko riittää]**.

Kaikki Majorit ovat pedagogy-katselmoijan, paitsi kohta 1 (science, kaksi raporttia). Visual-katselmoija ei löytänyt Majoreita.

## Minor (yhteenveto; yksityiskohdat ja todisteet raakaraporteissa)
Minor-löydökset eivät kuulu PR 2:een; ne odottavat opettajaa. Pääteemat:
- **Yksiköt ja kaavat visual:** pystysuorat murtoyksiköt ovat noin 6 px:n kokoisia 390 px:llä (fy1-7 kuva 2, koe kuva 4); selkeät yksiköt
  proosassa (fy1-5 "yksikkö on metri sekunnissa", L1-08/L1-09 "m/s", "km"); epätasaiset rivit kaava-lohkoissa (fy1-5 L1-04, L2-07, L3-05).
- **Kuvien ja tekstin yhteensopivuus:** moottoritien valojuovakuva fy1-5:ssä ei opeta mitään (en, fi, fi-easy kaikki); kuvaajan
  sovitussuora jatkuu yhtenäisenä havaintojen yli (Sovella kuva 1, koe kuva 2); fy1-5 `two-friends` näyttää jalankulkijan, tehtävä
  sanoo pyörä (**piirros, opettaja**).
- **Pedagogia:** lopun sanamuodot ("sormenjälki"-vertaus), toistot (Voyager-konteksti seitsemässä fy1-2-tehtävässä, s₀ ≠ 0 -virhe kuusi kertaa fy1-5:ssä), `kertaus`-tehtävän akselit (s, t) vs. (t, s), `tarkistus-2` ilman kuvaajaa, kuusi kysymystä yhdessä
  `johtopaatos`:ssa (kuusi kysymystä yhdessä).
- **Tiede (kaikki oikein, sanamuoto):** merkitsevien numeroiden perustelut (fy1-5 L3-04, L1-09 `answer` 2,9646 vs. "3,0 km", Sovella,
  koe k5 c), Voyager 2:n 119,0 AU vs. kurssiohjeen 119,7 AU (`curriculum.json`, jaettu tiedosto, vain tiedoksi),
  "tähtitieteellinen" vs. "astronominen yksikkö", massa/paino (fy1-7), 142,5 vs. 142,6 AU (fy1-2 vs. fy1-5), `lesson-answers.py` kattaa vain yhden
  luvun fy1-7:ssä. En-version desimaalipilkut simulaation ja `pick-vt`-kuvan akseleilla (jaettu koodi ja piirros: opettaja).
- **Sovella ja koe:** pisteytetty rubriikki aukoilla ("Hyväksytään myös" puuttuu k5 d, s1 b), `answer`-kenttä ei vastaa osan kysymystä
  (s2 b), kaavan perustelu kurssin ulkopuolella (k4 b Järkevyys).

## Mikä piti (ei löydöstä)
Science-katselmoijat laskivat kaikki numeeriset vastaukset itsenäisesti uudelleen (fy1-2: 20 vastausta, fy1-5: 22, fy1-7: 25;
Sovella ja koe: kaikki osat) eikä yksikään vastaus ollut väärin. Ennusteiden, tarkistusten ja virhekohtien vaihtoehdoilla on tasan
yksi oikea vastaus ja jokaisen vääräkin palaute nimeää oikean syyn. Simulaatioiden tilat (`simState`) erottavat muuttujat
(koe-1 ja koe-2 eristävät yhden muuttujan). Mallien rajat ja ehdot on sanottu (vakionopeus, 1 AU:n vertailutarkkuus,
astiamassa ordinaatan leikkauksena, ekstrapolaation raja). Kaikki testidata on merkitty esimerkkiaineistoksi. Visual: KaTeX,
rivitetyt ketjut ja pilkkudesimaalit renderöityvät puhtaasti; ei vaakasuuntaista ylivuotoa; ei leikkautuneita kaavoja tai nimiöitä
avattujen kaappausten perusteella.

## Kolme arvokkainta korjausta
1. fy1-2: yhdenmukaista merkitsevien numeroiden sääntö oppitunnissa ja L1-02:ssa (Major 1) ja opeta yksikkötarkastelu (Major 4);
   kumpikin korjaa kahden katselmoijan Majorin.
2. fy1-2 ja fy1-5 Tutki: poista ennusteen paljastava taulukko (Major 2) ja korvaa laskutoimitusta vahvistava ennuste väitteellä, joka voi
   osoittautua vääräksi; fy1-5:een kohinainen data (Major 9, 10).
3. Toistuvat sijoitustehtävät tasolla 3 (fy1-2 L3-01/02, fy1-5 L3-01, fy1-7 L3-01/02) ja kahden tason väärin sijoitetut aineistotehtävät
   (fy1-2 L2-08, fy1-7 L2-09/10).

## Ehdotuksia (ei toteutettu)
Toistuva löydös: tehtäväsarjat toistavat oppitunnin esimerkin tai toisen luvun tehtävän (fy1-2 L1-03, fy1-5 L3-01, fy1-7
L2-05, Voyager seitsemässä fy1-2-tehtävässä). Ehdotan opettajalle tarkistusta `EDITORIAL_QUALITY_STANDARD.md`:iin: "tehtävä ei
saa käyttää oppitunnin esimerkin lukuja"; ei ole pakotettu.

## Menetelmä (koordinaattorille)
- `round.py` palautti mode none (kaikki PASS), joten täydet audit-paketit tehtiin scratch-skripteillä (ei commitattu): science- ja
  pedagogy-lesson-paketit `review_packet.py --role <r> --audit`; muut (tehtäväsarjat, visual, en, fi-easy) kutsuttiin
  `review_packet.scope` pakotettuna täyteen; Sovella ja koe `practice.py packet FY1[/koe]` ja `item_packet` pakotettuna.
  Katselmoijille kerrottiin ohjeessa raporttipolku `audit-<rooli>.md` portin raportin sijaan. Raakaraportit ovat kansiossa
  `2026-11-30-FY1-quality-audit/` (nimi `<kieli>-<id>[-ex]-audit-<rooli>.md`).
- `/quality-audit` ei tarjoa reittiä tehtäväsarjojen `--audit`-paketeille eikä visual-täydelle pakotukselle: jaettu muutos (`review_packet.py`);
  tässä ei tehty.
- Kulutus (subagenttien raportoima, ei jaettu id:ittäin): visual noin 318 k, science noin 640 k, pedagogy noin 484 k; yhteensä noin
  1,44 M tokenia (kolme katselmoijaa × kolme ajoa).
- Avoimet PR:t tarkistettu: #935 muuttaa fy1-1:tä ja fy1-8:aa (ei otoksessa); mikään avoin PR ei muuta fy1-2:ta, fy1-5:tä, fy1-7:ää, Sovellaa
  tai koetta; PR 2:ssa tarkistetaan uudelleen. `main`-CI oli ajossa tarkistushetkellä (ei punainen).
