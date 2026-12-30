# Ruukkilab.fi: kaikkien lukujen arvio

Arvioin julkaistun sivuston kaikki 114 lukua (FY1–FY8). Tässä kierroksessa luin 101 lukua, joita en ollut
aiemmin lukenut; 13 lukua, FY6-esimerkkikokeen, kieliversiot, simulaatiot ja saavutettavuuden arvioin
edellisellä kierroksella, ja niiden havainnot ovat liitteessä A. Jokaisesta luvusta avattiin kaikki vihjeet ja
ratkaisut, laskettiin uudelleen kaikki esimerkit ja vähintään 12 tehtävää (useimmissa luvuissa kaikki) ja
katsottiin kuvat puhelimen leveydellä. Jokainen suora lainaus on tarkistettu sivun tekstistä ja jokainen
laskuvirheväite laskettu toiseen kertaan.

## 1. Yhteenveto

Noin 3 000 uudelleen lasketusta esimerkistä ja tehtävästä kahdessa on väärä näytetty vastaus (/fy3-14 tehtävä
9-22 ja /fy7-11 tehtävä 11-17) ja noin kymmenessä vastaus on pyöristetty tai perusteltu tavalla, joka hylkää
oikein laskeneen opiskelijan; fysiikan sisältö on siis luotettava, mutta sivuilla on 392 varmaa virhettä, joista
valtaosa on perusteluissa, välivaiheissa ja kielessä. Tärkein korjaus on merkitsevien numeroiden käytäntö: lähes
jokaisessa luvussa tarkkuus perustellaan lähtöarvolla, jota laskussa ei käytetä tai jossa on eri määrä numeroita
kuin väitetään, ja sama luku (esimerkiksi 800 W ja 1800 W) tulkitaan eri tehtävissä eri tavoin. Toiseksi tärkein
on korjata ne noin 20 kohtaa, joissa sivu on ristiriidassa itsensä kanssa fysiikassa (esimerkiksi /fy4-12
"Kohtaamisen näkee vain (t,x)-kuvaajasta", /fy8-11 hidastin ja jäähdyte, /fy3-5 nopea ja hidas puristus).
Kolmanneksi ylin tehtävätaso on monessa luvussa ylioppilaskoetta helpompi ja osa luvun omista tavoitteista jää
kokonaan harjoittelematta, vaikka sivu linkittää YO-tehtäviin, jotka niitä vaativat. Rakenne, ratkaisujen
vaiheistus ja simulaatiot toimivat, ja ne kannattaa säilyttää.

## 2. Arvosanat

| Osa-alue | Arvosana | Perustelu |
|---|---|---|
| a) Fysiikan ja matematiikan oikeellisuus | 8 | Lopputulokset ovat oikein kahta lukuun ottamatta, mutta perusteluissa, välivaiheissa ja sisäisessä johdonmukaisuudessa on keskimäärin neljä varmaa virhettä lukua kohti. |
| b) Pedagogiikka | 7 | Eteneminen ja ratkaisumallit ovat hyvät, mutta ylin taso jää usein alle YO-tason, tavoitteita jää harjoittelematta ja ratkaisut paljastavat toisten tehtävien vastauksia. |
| c) Vastaavuus LOPS 2021:een | 7 | Sisällöt osuvat moduuleihin, mutta kokeellisuus on lähes aina valmiin aineiston käsittelyä ja syventävän ja ydinaineksen raja on paikoin ristiriitainen (/fy5-5, /fy7-15). |
| d) Kieli | 8 (suomi), 6 (englanti), 7 (selkeä suomi) | Suomi on selkeää, mutta jokaisessa luvussa on muutama kielivirhe tai katkennut virke; englannin ja selkeän suomen arvio perustuu yhteen lukuun (liite A). |
| e) Kuvat ja taitto | 7 | Kuvat ovat selkeitä, mutta sama kuva toistuu ratkaisuineen, tekstivastineissa on ristiriitoja ja osa kuvista on puhelimella vaikealukuisia. |
| f) Käytettävyys ja saavutettavuus | 8 | Linkit ja navigaatio toimivat, mutta sivut ovat puhelimella 20 000–26 000 kuvapistettä pitkiä ja ratkaisuihin on jäänyt sisäisiä merkintöjä (liite A). |

## 3. Havainnot vakavuusjärjestyksessä

Tässä osassa on koko sivuston vakavimmat havainnot. Kaikki 392 varmaa virhettä ja 1 172 todennäköistä ongelmaa
ovat kurssikohtaisissa osissa luku kerrallaan.

### 3.1 Varmat virheet: väärä tai itsensä kanssa ristiriitainen sisältö

1. **/fy3-14, tehtävä 9-22.** Tehtävä pyytää c-kohdan tuloksen, ja ratkaisun c-kohta on "Korjattu sulamislämpö
   on 335 kJ/kg", mutta vastauskentässä näkyy 331 kJ/kg (a-kohdan mittaus 1). Korjaus: vastaukseksi 335 kJ/kg.
2. **/fy7-11, tehtävä 11-17.** Vastaus on 0,98°, ja sivu toteaa itse "tarkoilla välituloksilla 0,966° ≈ 0,97°".
   Samalla sivulla tehtävä 11-18 ohjeistaa "Älä pyöristä välituloksia". Korjaus: vastaukseksi 0,97° ja ohje
   pyöristää välikulmat pois.
3. **/fy4-12, virhekäsityslaatikko.** "Kohtaamisen näkee vain (t,x)-kuvaajasta." Sama sivu paikantaa ohituksen
   (t,v)-kuvaajasta yhtä suurilla pinta-aloilla. Korjaus: "(t,v)-kuvaajassa kohtaaminen ei ole käyrien
   leikkauspiste, vaan hetki, jolloin pinta-alat ovat yhtä suuret."
4. **/fy8-11, tehtävä 11-6, ratkaisu.** "Hidastin ei poista neutroneja eikä siirrä lämpöä", mutta teoria sanoo
   samasta vedestä, että se toimii myös jäähdytteenä. Korjaus: "Hidastimen tehtävä on hidastaa neutroneja;
   kevytvesireaktorissa sama vesi toimii myös jäähdytteenä."
5. **/fy6-14, tehtävä 14-9.** "Etuvastus ei suojaa estosuunnassa olevaa LEDiä, koska vastuksen yli ei ole
   jännitettä." Jos LED alkaa johtaa estosuuntaan, juuri vastus rajoittaa virran. Korjaus: "Etuvastus ei estä
   estosuuntaisen jännitteen ylittymistä; läpilyönnissä se kuitenkin rajoittaa virtaa."
6. **/fy2-7, tehtävä 7-15.** "Häviöteho pienenee k-kertaiseksi jännitteen kaksinkertaistuessa" (k = 4) ja
   jäljempänä häviö "pienenee 256-kertaiseksi". Suure ei pienene moninkertaiseksi. Korjaus: "pienenee neljäsosaan"
   ja "pienenee 1/256:aan".
7. **/fy3-5, Testaa 5.** Vastaus olettaa "suunnilleen saman työn" nopeassa ja hitaassa puristuksessa, mutta saman
   sivun Koe 2 antaa 19,1 J ja 13,1 J ja tehtävä 6-22 18,7 J ja 14,0 J. Korjaus: testin vastaus kokeen mukaiseksi.
8. **/fy4-14, tehtävä 10-17.** Kiihtyvyys arvioidaan kahdesta pisteestä, "koska käyrä on siinä lähes suora";
   viereisten välien kulmakertoimet ovat 2,05 ja 0,95 m/s². Korjaus: perusteluksi keskeisdifferenssi ja tulokseen
   kaksi merkitsevää numeroa.
9. **/fy8-10, tehtävät 10-25 b ja 10-23 b.** 10-25 b:n hyväksymisraja ±15 % on kapeampi kuin tehtävän oma
   lukematarkkuus ±0,1 MeV sallii (noin ±22 %), joten huolellinen lukija hylätään. 10-23 b kysyy, miksi kaksi
   tulosta eroavat, mutta ratkaisussa molemmat ovat 173,28 MeV. Korjaus: raja ±25 % ja 10-23 b:n luvut tai
   kysymys uusiksi.
10. **/fy8-5, tehtävä 5-13, ja /fy8-3, tehtävä 3-22.** 364,70 nm "pyöristetään alaspäin" arvoksi 364 nm, vaikka
    tehtävä 5-22 antaa samalle rajalle 365 nm; 365,3 THz "pyöristetään ylöspäin" arvoksi 366 THz. Sama koskee
    kohtia /fy8-7 Esimerkki 3 (96,3 W → 97 W) ja 7-19 (1,81 J → 1,9 J). Korjaus: tavallinen pyöristys ja
    rajaehto sanoin ("vähintään 96,3 W").
11. **/fy5-6, tehtävä 6-18.** Tehtävässä etsitään yhtä virheellistä riviä, mutta ratkaisun rivi C (3,96 km/s) ei
    seuraa näytetystä arvosta γM = 3,984 · 10¹⁴ m³/s², joka antaa 3,95 km/s. Korjaus: rivi C arvoon 3,95 km/s.
12. **/fy2-6, tehtävä 6-10.** Lasku antaa 8750 h, vastaus on 8800 h, ja johtopäätös on "lähes koko vuosi",
    vaikka sivu sanoo vuodessa olevan 8760 h. Korjaus: vastaukseksi 8,75 · 10³ h tai lähtöarvot kolmella numerolla.
13. **/fy6-16, tehtävä 16-11.** Vastaus 11 A perustellaan sanoin "raja-arvo pyöristetään alaspäin", mutta teoria
    antaa samalle tilanteelle "noin 12 A" (laskettu 11,96 A). Korjaus: teoriaan "enintään noin 12 A (11,96 A)"
    ja tehtävään sama luku.
14. **/fy4-11, tehtävä 16-23 c.** "≈ 51 km/h"; 14,31 m/s on 51,5 km/h eli 52 km/h. Korjaus: 52 km/h.
15. **/fy3-13, tehtävä 4-23.** Tulokseksi annetaan −272 ± 30 °C, joka on ääriviivojen keskikohta; sivun oman
    säännön mukainen parhaan suoran arvo on −269,5 °C. Korjaus: paras arvo parhaasta suorasta.
16. **/fy8-16, teoria.** "Suhteellisuus tarkoittaa, että kaikki etäisyydet kasvavat samassa suhteessa." Sana
    tarkoittaa fysiikassa muuta. Korjaus: "Suora verrannollisuus tarkoittaa, että…".
17. **/fy7-8.** Muuntosuhde määritellään simulaation tekstissä N₂ : N₁ ja teoriassa N₁ : N₂. Korjaus: yksi
    määritelmä.
18. **/fy3-11, teoria ja tehtävä 13-24.** Kaavalaatikossa on ΔU = Q + W (W systeemiin tehty työ), tehtävän 13-24
    ratkaisussa ΔU = Q − W. Korjaus: yksi merkkisopimus ja kaasun tekemälle työlle oma tunnus.
19. **/fy6-1, Testaa 3.** "5400 C : 3600 s = 1,5 Ah": C : s on ampeeri. Korjaus: "5400 C = 5400 As = 1,5 Ah".
20. **/fy7-14, tehtävä 14-17, ja /fy8-4, tehtävä 4-24 e.** "Pinnoite vähentää heijastusta yli puoleen" (tulos on
    70 %:n vähennys) ja fotoni "kulkee tunnetusti vain toisen raon kautta" (tarkoitus on päinvastainen).
    Korjaus: "yli puolella" ja "tunnistetusti" tai virke uusiksi.

### 3.2 Oppimista haittaavat toistuvat ongelmat

21. **Merkitsevät numerot, lähes jokainen luku.** Esimerkkejä: /fy1-6 tehtävä 6-23 "Kaksi merkitsevää numeroa
    kuten kellon lukemissa" (1,65 s); /fy2-1 600 J on kolme numeroa tehtävässä 1-5 ja 2400 J kaksi tehtävässä
    1-13; /fy4-4 Esimerkki 1 antaa kolme numeroa erotuksesta 5200 N − 4708,8 N; /fy6-7 ja /fy6-15 800 W kolme,
    1500 W ja 1800 W kaksi; /fy7-8 200 MW kolme tehtävässä 8-18 ja kaksi tehtävässä 8-22; /fy8-14 300 MBq kolme
    ja 600 MBq "kahden tai kolmen". Korjaus: yksi sivuston sääntö (nollaan päättyvän luvun tulkinta, erotuksen
    desimaalisääntö, graafisen lukeman tarkkuus), lähtöarvot kymmenpotenssimuotoon ja perustelulauseet sen mukaan.
22. **Suuruusluokkamonivalinnat.** Avain nojaa sääntöön "yli noin 3", joka opetetaan vain luvussa /fy1-1, ja
    vaihtoehtona on myös alempi kymmenpotenssi: /fy2-1 1-11, /fy4-2 2-10, /fy4-6 8-10, /fy4-9 14-19, /fy5-3 3-12,
    /fy6-1 1-10, /fy7-2 2-20, /fy7-3 3-9, /fy7-12 12-19 (ja liitteen A luvut). Luvussa /fy1-1 Esimerkki 5 rikkoo
    itse sääntöä (4,0 · 10⁴ km "suuruusluokkaa 10⁴ km"). Edellisessä raportissa sanoin, ettei sääntöä opeteta;
    se opetetaan, mutta vain FY1:ssä. Korjaus: linkki sääntöön tehtävänannossa tai viereinen kymmenpotenssi
    pois vaihtoehdoista.
23. **Ylin taso jää alle YO-tason tai tavoite jää harjoittelematta.** Esimerkkejä: /fy2-3 ei pinta-alatehtävää
    tehokuvaajasta; /fy4-5 resultantin suuruutta ja suuntaa ei opeteta, vaikka 6-13…6-17 vaativat sitä; /fy5-2
    ei saranan tukivoimaa; /fy6-7 ei tehollisarvoja, joita linkitetty YO-tehtävä vaatii; /fy6-10 ei tehtävää
    influenssista, maadoituksesta tai kenttäviivoista; /fy7-1 etäisyyslaki testataan neljästi mutta opetetaan
    vasta ratkaisussa; /fy7-4 moottorin momenttia ei lasketa; /fy7-11 prisman poikkeamalle ei esimerkkiä, vaikka
    yhdeksän tehtävää tarvitsee sitä; /fy8-4 de Broglien ja Comptonin kaavoja ei opeteta; /fy8-12
    heikennyskerroin opetetaan mutta sitä ei käytetä. Korjaus: jokaiselle tavoitteelle vähintään yksi tehtävä ja
    tasolle 3 monivaiheinen, perusteltava tehtävä.
24. **Ratkaisu tai kuva paljastaa toisen tehtävän vastauksen.** /fy2-1 (1-3 → 1-19), /fy2-3 (3-4 → 3-10),
    /fy3-15 (14-4 → 14-18), /fy4-9 (14-17 → Testaa 3), /fy5-10 (10-18 → Testaa 3), /fy5-14 (Tutki → 14-10 ja
    14-19), /fy7-14 (14-15 b → Testaa 3), /fy8-3 (teorian esimerkki → Testaa 3). Korjaus: eri luvut tai eri kuva.
25. **"Sovitettu suora" tehdään vastoin sivun omaa ohjetta.** Kulmakerroin otetaan viimeisestä pisteestä tai
    kahdesta pisteestä (/fy5-8 8-21, /fy5-9 9-15 ja 9-16, /fy5-11 11-13), tai pienimmän neliösumman arvot
    esitetään käsin luettuina (/fy4-1 1-14, /fy7-4 4-21, /fy8-2 2-15). Korjaus: ratkaisu sivun oman ohjeen
    mukaan ja hyväksytty vaihteluväli näkyviin.
26. **Näytetty välivaihe ei anna näytettyä tulosta.** Esimerkiksi /fy1-2 Esimerkki 4 (3,236), /fy2-2 "18 · 3,6 GJ
    = 65 GJ", /fy3-8 10-25, /fy3-10 12-23, /fy4-10 "0,60 · 1,96 = 1,175 N", /fy5-12 12-23, /fy5-17 17-15
    ("Summa on 5914"), /fy6-6 6-22, /fy7-16 Koe 1. Opiskelija, joka tarkistaa rivin laskimella, saa eri luvun.
    Korjaus: välitulokset pyöristämättöminä tai "≈" ja tarkka arvo sulkeisiin.
27. **Käsitelistassa on käsitteitä, joita luku ei käytä, tai sama asia kolmella nimellä.** /fy2-6 Maalämpö,
    /fy2-8 Takaisinkytkentä ja Hiilinielu, /fy3-6 Sekoituskoe, /fy5-14 Äänenväri ja Äänes, /fy8-11 Kriittinen
    massa; /fy5-3 jaksonaika, kierrosaika ja kierrostaajuus; /fy8-7 fotonivirta ja fotonivuo; /fy8-5 orbitaali
    kolmella määritelmällä. Korjaus: lista vastaamaan tekstiä ja yksi termi asiaa kohti.

### 3.3 Viimeistely

28. **Sisäisiä merkintöjä näkyvissä.** /fy7-9 tehtävä 9-16 "tehtävän L2-01 pizzauunin"; /fy6-9 tehtävä 9-18 d
    "tarkista sanamuoto aineistosta"; /fy2-2 "Viiden prosentin toleranssi kattaa vajeen"; /fy6-4 viidessä
    ratkaisussa "Ei kuvaajaa; arvot luetaan…"; /fy4-10 otsikko "MALLIVASTAUS VIRHEESTÄ" tehtävässä, jossa ei
    ole virhettä; /fy7-7 simulaation selityksessä näkyvät merkit "\n\n"; /fy5-12 Esimerkki 2:ssa näkyvä
    kenoviiva lainausmerkin edessä. Korjaus: poista.
29. **Tavutusvihjeet väärässä kohdassa** (rivi voi katketa "pätevyysa-lue", "atomiy-din", "tilavuu-syksikköä",
    "latau-sasema"): /fy1-1, /fy1-7, /fy6-16. Korjaus: tavutusvihjeet yhdyssanan rajalle.
30. **Tekstivastineet ja kuvat.** /fy4-4 ja /fy4-16 "nuolet mittakaavassa … eri mittakaavassa"; /fy1-5 tehtävän
    5-21 kuvassa kaksi kävelijää, vaikka toinen lähtee "pyörällä"; /fy4-17 nosteen nuoli piirretty kappaleen alle
    vastoin tekstiä; /fy6-11 teorian kuvassa peite katkaisee kenttäviivan; /fy6-14 kuvan 3 käyrä peittää
    selitteen. Korjaus kohdittain kurssiosissa.
31. **Kielivirheet.** Muutama joka luvussa, esimerkiksi /fy2-7 "luotettaminen", /fy6-5 "Johto on paljas
    metallia", /fy6-6 "jomman kumman", /fy8-8 "Tyttärytimen", /fy8-11 "vetyytimiin", /fy8-13 "sievertteinä".

## 4. Mikä toimii ja kannattaa säilyttää

1. Laskujen lopputulokset: noin 3 000 tarkistetusta vain kaksi näytettyä vastausta on väärin.
2. Ratkaisujen kiinteä rakenne (annettu, kysytty, periaate, kaava, sijoitus, vastaus, järkevyys) ja vihjeet,
   jotka aukeavat vasta yrityksen jälkeen.
3. Ennusta–kokeile–selitä-osiot simulaatioineen; edellisellä kierroksella kokeillut kymmenen simulaatiota
   vastasivat mallejaan.
4. Virhekäsitystehtävät ja "etsi virhe" -tehtävät, joita on jokaisessa luvussa.
5. YO-tehtävälinkit ja aineistojen lähdemerkinnät; kaikki 102 tarkistettua YTL-linkkiä toimivat.

## 5. Luetut sivut ja arvioimatta jäänyt

- Kaikki 114 lukua: /fy1-1…/fy1-8, /fy2-1…/fy2-8, /fy3-1…/fy3-16, /fy4-1…/fy4-17, /fy5-1…/fy5-17,
  /fy6-1…/fy6-16, /fy7-1…/fy7-16, /fy8-1…/fy8-16. Näistä 13 (/fy1-3, /fy2-4, /fy3-7, /fy4-8, /fy4-15, /fy5-4,
  /fy5-13, /fy6-8, /fy6-13, /fy7-5, /fy7-13, /fy8-1, /fy8-9) luin edellisellä kierroksella.
- Edellisellä kierroksella lisäksi: etusivu, kurssisivut, /FY6-koe kokonaan, /en/fy6-8 ja /fi-easy/fy6-8,
  kymmenen simulaatiota käyttäen, kaikkien 1 094 sivukartan osoitteen vastauskoodit ja 4 047 sisäistä linkkiä.
- Tällä kierroksella en käyttänyt simulaatioita: luin vain niiden tekstit ja oletusnäkymän. Luvuissa /fy3-4,
  /fy4-2, /fy6-1, /fy6-4, /fy7-4, /fy7-8, /fy7-14, /fy7-16, /fy8-3 ja /fy8-14 simulaatio ei käynnistynyt
  lukiessani, joten en arvioi sitä; syytä en selvittänyt.
- Muiden kurssien esimerkkikokeita (/FY1-koe…/FY5-koe, /FY7-koe, /FY8-koe), rutiini- ja Sovella-sivuja sekä
  muiden lukujen englannin- ja selkokielisiä versioita en lukenut.
- En voinut tarkistaa: MAFY-taulukkoarvoja (taulukkosivu ei latautunut), kuutta info.ylioppilastutkinto.fi-
  linkkiä (osoite ei ollut käytettävissäni), /fy5-16:n meluasetuksen sanamuotoa enkä vertailuoppimateriaaleja.
- Kurssiosissa merkintä "(lainausta ei vahvistettu)" tarkoittaa, että kohta on kuvattu ilman suoraa lainausta
  (kaava, kuva tai tavutusvihjeen katkaisema sana).
- Tehtävien tarkistimen hyväksymisrajoja en nähnyt, joten kohdissa, joissa sanon oikean vastauksen voivan
  hylkääntyä, kyse on näytetyn vastauksen ja säännön ristiriidasta, ei kokeillusta hylkäyksestä.

---
