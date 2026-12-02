# FY1: laatuauditointi, toinen otos (vain raportti), 2026-12-01

`/quality-audit` ilman `--fix`-valintaa kurssille FY1, toinen otos. Tämä PR lisää vain tämän raportin ja katselmoijien
raakaraportit (`2026-12-01-FY1-quality-audit-2/`); sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Major-korjaukset
tehdään erillisessä PR 2:ssa (työjono 43, opettaja 2026-11-30 "Audit + fix all courses"; 2026-12-01 "lisää työntekijöitä").
Ensimmäinen otos: `2026-11-30-FY1-quality-audit.md` (fy1-2, fy1-5, fy1-7, Sovella, koe).

## Otos
Kolme lukua, joita ensimmäinen otos ei kattanut, yksi kurssin kolmanneksesta: **fy1-1** (alku), **fy1-6** (keski), **fy1-8** (loppu).
fy1-1 ja fy1-8 jäivät ensimmäisestä otoksesta pois avoimen PR #935:n takia; se on nyt yhdistetty. Jokaisesta sekä oppitunti että
tehtäväsarja suomeksi; fy1-6 lisäksi **en**- ja **fi-easy**-versiona (fi-easy myös NOTES.md §12:n mukaan). Kaikki kolme katselmoijaa
tehtiin täysinä auditteina (voimassa olevia PASS-raportteja ei luotettu), visual & editorial ensin. fy1-3, fy1-4, englannin ja
fi-easyn muut luvut sekä Sovella ja Esimerkkikoe eivät kuulu tähän otokseen.

| kohde | kieli | hash | visual | science | pedagogy |
|---|---|---|---|---|---|
| fy1-1 oppitunti | fi | `0b14d45a02a7a7b2` | PASS (Minor) | PASS | PASS |
| fy1-1 tehtävät | fi | `52b2f576c5d9dea2` | PASS (Minor) | PASS | PASS |
| fy1-6 oppitunti | fi | `7fd2046853f3baf4` | PASS (Minor) | PASS | PASS, **1 Major** |
| fy1-6 tehtävät | fi | `3adb43b8f927fac3` | PASS (Minor) | PASS | PASS |
| fy1-8 oppitunti | fi | `8ef566f4528f6157` | PASS (Minor) | PASS | PASS, **1 Major** |
| fy1-8 tehtävät | fi | `c768525a69b2d6df` | PASS (Minor) | **FAIL** (1 Blocking, Major) | PASS |
| fy1-6 oppitunti | en | `c0491df37fb81267` | PASS (Minor) | PASS | **FAIL** (1 Major) |
| fy1-6 tehtävät | en | `bfb82ec10be5d89c` | PASS (Minor) | PASS | PASS |
| fy1-6 oppitunti | fi-easy | `94f5035d13fe705d` | PASS (Minor) | PASS | PASS, **1 Major** |
| fy1-6 tehtävät | fi-easy | `bbb119c55d2a3d4c` | PASS (Minor) | PASS | PASS, **1 Major** |

Audit-raportin PASS/FAIL on katselmoijan oma verdikti; Major-löydös voi olla "Polish"-osiossa (katselmoija ei katsonut sitä porttia
estäväksi). Audit-FAIL ei poista sisältöä sivustolta eikä ole portin raportti. Kaikkien raporttien sisältöhashit olivat alussa ja
lopussa samat.

**Deterministinen tarkistus:** `round.py fy1-1,fy1-6,fy1-8` → fy1-1 ok; **fy1-6 ja fy1-8: FAIL `answer positions`** (`check_choices.py`):
FY1:n valintatehtävien oikeat vastaukset ovat liian usein kohdassa 3 (fy1-6: 12/24 = 50 %, fy1-8: 16/35 = 46 %, raja 45 %).
Tämä on löydös sinänsä (Major, ks. kohta 7); `main` tässä tilassa ei ole sen vuoksi kaikilta osin vihreä `check_lesson`-ajossa, vaikka
CI:n päätarkistukset menevät läpi. Pakotettu täysi audit-paketti: ks. Menetelmä.

**Löydökset: Critical 0 · Major 7 erillistä (katselmoijan raporteittain 8) · Minor noin 75** (laskettu raporteittain, ei yhdistetty).

### Pisteet (1–5; tyhjä = ei pisteytetty)
| kohde | science (dim 1 / 6) | pedagogy (dim 2 / 3 / 4 / 5 / 6) | visual (kuvitus / typografia / suomi / saavutettavuus) |
|---|---|---|---|
| fy1-1 oppitunti | 5 / 4 | 4 / 3 / 5 / 4 / 4 | 4 / 5 / 4 / 4 |
| fy1-1 tehtävät | 5 / 4 | 4 / 4 / 5 / 4 (taso / tehtävänanto / ratkaisut / suomi) | 4 / 5 / 4 / 4 |
| fy1-6 oppitunti | 5 / 4 | 3 / 4 / 4 / 5 / 4 | 4 / 4 / 4 / 4 |
| fy1-6 tehtävät | 5 / 5 | 4 / 4 / 4 / 5 / 4 | 4 / 4 / 4 / 4 |
| fy1-8 oppitunti | 5 / 5 | 4 / 4 / 4 / 4 / 5 | 5 / 5 / 4 / 5 |
| fy1-8 tehtävät | 4 / 4 | 4 / 4 / 4 / 5 (tehtävät / ratkaisut / suomi / puhelin) | 5 / 5 / 4 / 5 |
| fy1-6 en oppitunti | 5 / 5 | 4 / 4 / 4 / 4 / 4 | 4 / 4 / 4 / 4 |
| fy1-6 en tehtävät | 5 / 5 | 4 / 4 / 4 (tehtävät / suomi / puhelin) | 4 / 4 / 4 / 4 |
| fy1-6 fi-easy oppitunti | 5 / 4 | 4 / 4 / 4 / 3 / 4 | 4 / 4 / 4 / 4 |
| fy1-6 fi-easy tehtävät | 5 / 5 | 4 / 4 / 4 / 3 / 4 | 4 / 4 / 4 / 4 |

Pedagogy-raporttien tehtäväsarjoilla ulottuvuudet on nimetty eri tavoin; sarakkeet ovat raporttien järjestyksessä (raakaraportit `## Scores`).

Rajoitukset, jotka katselmoijat mainitsivat: visual-katselmoijat eivät avanneet kaikkia kaappauksia täysikokoisina (esim. fy1-6:n
`light-gates`-piirros, tehtäväsarjojen 390 px:n näkymät, osa vaiheiden kaappauksista); fy1-1:n pedagogy-katselmoija ei avannut simulaatiota
Playwrightilla; en-tehtäväpaketin "exercise brief" -lohko oli tyhjä (pakettigeneraattori ei hakenut englanninkielisen oppitunnin otetta; ei estänyt arviointia).

## Critical
Ei yhtään.

## Major
Yhdistetty; "(fi, en, fi-easy)" = sama sisältö kaikissa kielissä, korjaus fi:ssä ja carry. **[PR 2]** = korjataan PR 2:ssa;
**[opettaja]** = vaatii uuden piirroksen, jaetun muutoksen tai päätöksen.

### fy1-6
1. **Tyhjiökokeet ovat kehämäisiä: massan riippumattomuutta ei voi kumota** (pedagogy fi; sisältö sama en ja fi-easy). `inquiry.json`
   `simulaatio` / exp-1, exp-2, ennusteet pred-1, pred-2. Simulaatio laskee tyhjiössä v = gt ilman massaa (`sim-spec.md`), joten opiskelija
   vahvistaa ohjelman laskutoimituksen. Johtopäätöksen mallivastaus myöntää tämän ("toistavat kaavan"), joten ainoa todellinen todiste
   massan riippumattomuudesta on Apollo-tarina ja tavoite "kokeellisesti" jää ohueksi. Science-katselmoijan sama havainto Minorina:
   `contribution`-teksti ja exp-2:n oikean vaihtoehdon palaute sanovat kokeiden "osoittavan" asian. Ehdotus: sanamuodot "mallissa massa ei vaikuta"
   (**[PR 2]**) ja valinnaiseen `data`-kohtaan tai exp-2:n johtopäätökseen taulukko kahden erimassaisen kappaleen mitatusta tai tallennetusta
   pudotuksesta (esim. stroboskooppikuvan aikataulukko) **[PR 2, vain taulukkona; simulaatiota ei muuteta]**.
2. **exp-3: tulos on ristiriidassa johtopäätöksen kanssa** (pedagogy en; sama sisältö fi, fi-easy). `inquiry.json` `exp-3`, `johtopaatos`,
   `check-3` ja oppitunnin teoria ("massa ei vaikuta putoamiseen"). Koe vaihtaa vain massaa (kaksi samankokoista palloa), joten taulukko
   osoittaa ilmassa massan vaikuttavan nopeuteen (10,5 m/s ja 37,5 m/s, 4 s kohdalla). Johtopäätös ja teoria sanovat silti "ero johtuu ilmasta,
   ei massasta" ja `check-3` ja teoria selittävät ilmiön "leveillä, kevyillä" kappaleilla, vaikka koko ei muutu eikä simulaatiolla ole koon säädintä.
   Opiskelija voi perustellusti päätellä, että sivu on ristiriidassa oman datansa kanssa. Ehdotus: "ilmanvastus vaikuttaa sitä enemmän, mitä pienempi
   massa on samalla koolla ja nopeudella; massa vaikuttaa vain koska ilmanvastus on mukana", poista "leveä"-väite (ei kokoa kokeessa). **[PR 2]**
   (Fi-pedagogy ja fi-easy-raportit eivät nostaneet tätä; vain en-katselmoija.)
3. **L2-08 käyttää voima- ja hitausperustelua (FY2-aihe) ja nimeää sen virhekäsitykseksi vahvistaen sen silti** (pedagogy fi-easy Major; fi:ssä
   ja en:ssä Minor; sama tehtävä kaikissa kielissä). `exercises.json` fy1-6-L2-08 `reasons` ja `solutions.md` ("Maa vetää raskaampaa pallo
   voimakkaammin … kumoavat toisensa"). Oppitunti jättää syyn myöhemmille kursseille. Ehdotus: distraktori "Raskaampi pallo putoaa nopeammin, koska
   se on painavampi" ja mallivastaus perustuu "g on koetulos, sama kaikille kappaleille ilman ilmanvastusta"; voimatarina FY2:een. **[PR 2]**
4. **fi-easy: "suoraan verrannollinen" ja "rajanopeus" selittämättä** (pedagogy fi-easy, oppitunti). `lesson.md` Kaava: Vapaan pudotuksen nopeus
   (rivit 134, 171, 212) ja `inquiry.json` `simulaatio.calc`. NOTES.md §12.3: vaikea sana selitetään ensimmäisellä käytöllä. Ehdotus: "Nopeus on
   suoraan verrannollinen aikaan eli kun aika kaksinkertaistuu, myös nopeus kaksinkertaistuu."; "rajanopeus eli suurin nopeus, jota ilmanvastus ei
   enää salli kasvaa". **[PR 2]**

### fy1-8
5. **`graafi`-tehtävä paljastaa pisteen, joten kuvaajaa ei lueta** (pedagogy fi). `inquiry.json` `graafi` / `graafi-kysymys`: kysymys, vihje ja
   kuvan `aria-label` antavat pisteen $(5{,}0\,\text{s};\ 2{,}1\,\text{m})$; opiskelija jakaa 2,1:n 5,0:lla. Ehdotus: pyydä lukemaan matka suoralta
   hetkellä $t = 5{,}0\,\text{s}$ ja jätä koordinaatit pois kysymyksestä ja vihjeistä; kuvauksessa vain ruudukko. **[PR 2]** (kuvaa ei muuteta)
6. **L2-05: tehtävä sanoo "vain massa muuttuu", mutta kuva näyttää eri koon ja materiaalin pallot** (science fi, tehtäväsarja; FAIL, Blocking, B).
   `exercises.json:225` ("Hän muuttaa vain massaa"); piirros `lessons/FY1/fy1-8/figures.py:235,240`: oranssi muovipallo (säde 14) ja teräspallo (säde 18).
   Vierivässä kappaleessa ontto pallo kestää noin 9 % pidempään kuin umpinainen, joten ero ei ole vain massaa. L3-04 viittaa samaan kokeeseen.
   Ehdotus: tekstissä "kaksi samankokoista umpinaista palloa, jotka eroavat vain massaltaan" ja kuva piirretään uudelleen kahdella samankokoisella
   pallolla. Tekstikorjaus **[PR 2]**; **uuden tai muutetun piirroksen** teko **[opettaja]** (koordinaattori kirjaa PR 2:n "Opettajalle palattuaan").
   Tekstikorjaus ilman kuvan muutosta jättää kuvan ja tekstin ristiriitaan; PR 2 harkitsee tekstin, joka on tosi nykyisellä kuvalla.

### fy1 (kaikki tarkistetut luvut)
7. **Deterministinen tarkistus `answer positions` epäonnistuu** (`check_choices.py`; fy1-6 ja fy1-8). FY1:n oikea vastaus on kohdassa 3: 50 % (fy1-6)
   ja 46 % (fy1-8), raja 45 %; lisäksi pedagogy-katselmoija raportoi oikean vaihtoehdon olevan pisin 13 tehtävässä 25:stä (fy1-6, tarkistuksen WARN,
   "test-wise cue"; sama fy1-8:ssa). Ehdotus: järjestä vaihtoehdot uudelleen ja tasaa pituuksia fy1-6:n ja fy1-8:n omissa tiedostoissa. **[PR 2]**
   Ensimmäisen otoksen luvut (fy1-2, fy1-5, fy1-7) eivät ole tässä mukana.

Muut Majorit: ei. Visual-katselmoija ei löytänyt yhtään Majoria kymmenestä raportistaan; fy1-1:n molemmat osat ja fy1-6:n sekä fy1-8:n
science-raportit ovat PASS ilman Majoria (poikkeus kohta 6).

## Minor (yhteenveto; yksityiskohdat ja todisteet raakaraporteissa)
Minor-löydökset eivät kuulu PR 2:een; ne odottavat opettajaa. Pääteemat:
- **Kuvat ja kaavat:** fy1-6 `free-fall`-kuvan t = 0 -nimiö ja pidike ovat ahtaalla, `same-fall`-kuvan rivit epätasaisesti (en, fi-easy: sama);
  Kaava-lohkojen $\Delta v/\Delta t$ -murtoluku tiivis seuraavaan riviin (jaettu komponentti); fy1-1:n kuvan 8 antineutriinon `\bar{\nu}`-nimiö pieni
  ja vaaleanharmaa; simulaation canvas-nimiöt noin 9 px 390 px:llä (fy1-1, fy1-6); fy1-8 `fig-3`:n nimiöt löyhästi sijoitettu; fy1-8 L2-05:n taulukko ja
  kuva eivät ole samalla ylärivillä 1280 px:llä; ahtaat taulukot (fy1-6 en L2-05, L2-06; fy1-1 L2-05, L2-06). Laajennuspainike peittää ensimmäisen rivin
  lopun (fy1-1 1-1, fy1-6 en 6-2, 6-18) (jaettu komponentti: opettaja).
- **Typografia ja suomi:** suorat lainausmerkit ”…”:n sijaan (fy1-1 lesson.md:327, fy1-8 lesson.md:233–258 ja `inquiry.json`, fy1-8 8-15); mittayksiköt
  tekstissä ilman LaTeXia ("13,8 miljardin vuoden", "93 miljardia valovuotta", `$2000$–$100\,000\,\text{AU}$:n` jaettuna); fy1-8 lesson.md:300 jäykkä
  virke; fy1-1 Yleinen virhekäsitys jäykkä lause; fy1-1 tehtävien "muuta muokkausta"; "mittaustoisto" (fy1-8 L3-03) ei ole suomea; fy1-6 L1-03
  kömpelö ilmaus; fi-easy "kumoutuu", "sovita", "vaje", "keskinopeus", "vakio" selittämättä; fy1-6 6-17:n mallivastauksen virke katkeaa display-kaavaan.
- **Pedagogia:** fy1-1:n kokeet exp-1 ja exp-2 vain lukevat tallennettuja eksponentteja; pred-1 on jo vastattavissa; atomi–protoni-laskutoimitus toistuu
  viidessä paikassa; check-3 vaatii termejä ilman kriteeriä; `exit-ticket` ei kata kymmenpotensseja; fy1-8:n Δt tarkoittaa kahta asiaa (kellon
  0,2 s ja kolmen toiston vaihteluväli) ja rivi 1,50 m / 3,6 s / 2,8 % näyttää rikkovan 4 s -sääntöä; exit ticket 1 toistaa Pysähdy-luvut; fy1-6:n
  Esimerkki vaihe 3 "Kaava ratkaistuna" on tyhjä; fy1-6 `pysahdy 2` kysyy höyhenestä kotona "vapaassa pudotuksessa"; sim-lukema "v : t ei ole vielä
  määritelty" kryptinen; fi-easy-koukku paljastaa pred-2:n; taso 3 ohut (fy1-1 L3-01…03, fy1-6 L3-01 ja L3-03, fy1-8 L3-01 ja L3-03); fy1-6 L2-06:n
  toleranssi 0,1 arvolle 0,2 s hyväksyy 50 %:n virheen; L2-05:n avain 9,74 vs. ratkaisu 9,75; fy1-8:n kuusi tehtävää samaa ε = Δt/t -laskua.
- **Tiede (kaikki oikein, sanamuoto):** fy1-1 AU määrittelemättä (lesson.md:201), exp-2:n palaute ("jokainen seuraava rakenne" sisäkkäisinä), aria-label-suhde
  (lesson.md:159), `calc` 1/1000 vs. spec 1/2000; fy1-1 L3-05 Voyager 119,0 AU (kurssiohje 119,7 AU; sama kuin ensimmäisen otoksen Minor); fy1-1 L2-07
  "lukuväli" vs. "asteikkoväli"; fy1-6 `inquiry.json:339` `data`-ratkaisu: poikkeama "noin 0,1 m/s" vs. todellinen enintään 0,04 m/s (kaikissa kolmessa kielessä),
  L2-06 Kaava-rivi `v = kt` vs. `v = kt + b`; fy1-6 L1-09 g = 1,622 vs. 1,62 muualla; fy1-6 L3-04 ilman kriteeriä ("5 %" ratkaisussa, en);
  fy1-8 tarkistus-2 "koska", check-c2:n esimerkki, L3-02:n 0,1 K -epävarmuus annettu vain ratkaisussa, L2-04 ratkaisu puhuu epävarmuudesta, L3-04
  poikkeama jota ei ole, L3-05 `T_\text{lasku}`; en: "velocity"/"speed" sekaisin, kuvaaja `19.6 m/s : 2.0 s = 9.81 m/s²` vs. 9,8; en-simulaation lukemat desimaalipilkulla
  (jaettu koodi: opettaja).

## Mikä piti (ei löydöstä)
Science-katselmoijat laskivat kaikki numeeriset vastaukset itsenäisesti uudelleen (fy1-1: 20 tehtävävastausta ja kaikki oppitunnin luvut, fy1-6: 19–22 per
kieli, fy1-8: 17) eikä yksikään vastaus ollut väärin. Piirrokset, jotka väittävät olevansa mittakaavassa (fy1-1 akselit, fy1-6 `vt-graph`, `free-fall`,
`same-fall`, fy1-8 ε(t) ja asetelma), ovat mittakaavassa. Ilmanvastusmallin arvot (10,5 ja 37,5 m/s) täsmäävät simulaatioon. Ennusteiden ja tarkistusten vaihtoehdoilla
on tasan yksi oikea vastaus ja jokaisen väärän palaute nimeää oikean syyn. Kokeet lukitsevat kaiken paitsi muutettavan suureen. Visual: KaTeX, rivitetyt ketjut
ja pilkkudesimaalit renderöityvät puhtaasti; ei vaakasuuntaista ylivuotoa; ei leikkautuneita kaavoja tai nimiöitä avattujen kaappausten perusteella.

## Kolme arvokkainta korjausta
1. fy1-6 exp-3:n ja johtopäätöksen ristiriita (Major 2) ja tyhjiökokeiden kehämäisyys (Major 1): kaksi kolmesta kielestä nostaa jommankumman; yksi korjaus
   tekee luvun logiikan eheäksi kaikilla kielillä.
2. fy1-8 `graafi`-tehtävä (Major 5) ja L2-05:n "vain massa" (Major 6): ensimmäinen palauttaa kuvaajan lukemisen, jälkimmäinen poistaa todellisen tieteellisen ristiriidan.
3. fy1-6 L2-08:n FY2-perustelu (Major 3) ja fi-easy-selitykset (Major 4); `answer positions` (Major 7) palauttaa `check_lesson`in vihreäksi.

## Ehdotuksia (ei toteutettu)
Toistuva löydös ensimmäisessäkin otoksessa: tehtäväsarjat toistavat oppitunnin esimerkin; fy1-1 ja fy1-6 jatkavat tätä (L1-04, L1-02).
Ehdotan opettajalle tarkistusta `EDITORIAL_QUALITY_STANDARD.md`:iin ("tehtävä ei saa käyttää oppitunnin esimerkin lukuja") ja Kaava-lohkon
$\Delta v/\Delta t$ -murtolukujen väliin tiiviimpää rivinkorkeutta jaettuun komponenttiin; kumpaakaan ei ole pakotettu.

## Menetelmä (koordinaattorille)
- `round.py fy1-1,fy1-6,fy1-8 --lang fi`: fy1-1 ok (kaikki PASS, "nothing to review"); fy1-6 ja fy1-8: `answer positions` FAIL, joten round.py ei tehnyt paketteja.
  Kaappaukset `screenshot.py <id> --if-stale` (fy1-6 myös `--lang en` ja `--lang fi-easy`). Täydet audit-paketit pakotettiin scratch-skriptillä
  (`review_packet.scope` korvattu täydellä tilalla; ei commitattu): science ja pedagogy lessonille `packet(..., audit=True)`, muut (tehtäväsarjat, visual)
  `exercise_packet` ja `visual_packet` pakotettuina täysiksi. Raporttipolku ohjattiin paketin loppuun lisätyllä AUDIT OVERRIDE -ohjeella (`audit-<rooli>`-nimi,
  kansio `2026-12-01-FY1-quality-audit-2/`; nimi `<kieli>-<id>[-ex]-audit-<rooli>.md`).
- Yksi agentti ajoi sekä oppitunnin että tehtäväsarjan kullekin rooli × luku × kieli -yhdistelmälle (15 ajoa; visual & editorial ensin, sitten science ja pedagogy).
- `en`-tehtäväpaketin "exercise brief" -lohko on tyhjä (generaattorin vika `en`-oppitunnille; ei tässä korjattu, jaettu skripti).
- Kulutus (subagenttien raportoima): visual 5 ajoa noin 0,4 M; science 5 ajoa noin 0,75 M; pedagogy 5 ajoa noin 0,6 M; yhteensä noin 1,75 M tokenia.
- Avoimet PR:t tarkistettu: mikään avoin PR ei muuta fy1-1:tä, fy1-6:ta tai fy1-8:aa. PR 2:ssa tarkistetaan uudelleen. `main`-CI oli ajossa tarkistushetkellä (ei punainen).
