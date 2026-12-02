# FY4 quality audit (report only) — 2026-11-30

`/quality-audit FY4` ilman `--fix`-valintaa (opettaja 2026-11-30 koordinaattorin chatissa: "Audit + fix all courses"; työjono 43). Tähän PR:ään tulevat vain tämä raportti ja katselmoijien raakaraportit (`2026-11-30-FY4-quality-audit/`); sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Korjaukset (Critical ja Major) tehdään PR 2:ssa; Minor-löydökset ja uudet tai muutetut piirrokset odottavat opettajaa (2.12.).

## Otos
`/quality-audit` ei auditoi kokonaista kurssia, joten otos: kolme lukua kurssin kolmanneksista, yksi kielimuunnos, Sovella ja Esimerkkikoe. Jokainen kohde sai kolme täyttä katselmointia (visual & editorial ensin, sitten pedagogy ja science; voimassa olevien PASS-raporttien varaan ei nojattu).

| kohde | mitä | hash |
|---|---|---|
| `fy4-4` Newtonin toinen laki (alku) | suomi, luku + tehtäväsarja (visual) | `8062d0ea1d1ff046` |
| `fy4-8` Mekaanisen energian säilyminen (keski) | suomi; lisäksi **en** ja **fi-easy** | fi `e7f000af1ffe1be5`, en `83b67c0194da597e`, fi-easy `1a6ffa99e17742b6` |
| `fy4-11` Liikenneturvallisuus (loppu) | suomi, luku + tehtäväsarja (visual) | `cd4d1085c4ece586` |
| FY4 Sovella itsenäisesti | suomi | `22831973392a4008` |
| FY4 Esimerkkikoe | suomi | `dd3ed825f45f6f72` |

Ei otoksessa: muut 13 lukua, fy4-4:n ja fy4-11:n en/fi-easy, Sovellan ja kokeen en/fi-easy.
Rajaukset (katselmoijien omat): pedagogy-katselmoijat arvioivat paketin tekstistä eivätkä avanneet kaappauksia (asettelu ja kuvat visualin varassa); visual-katselmoijat avasivat osan kaappauksista vain kontaktilehtinä; science-katselmoijat tarkistivat jokaisen luvun omalla skriptillään. Tehtäväsarjojen oma visual-audit tehtiin fy4-4:lle ja fy4-11:lle; fy4-8:n tehtäväsarjalle sitä ei pyydetty erikseen.

## Esiehdot
- **Avoimet PR:t** (30.11.): ei FY4:n sisältö-PR:ää (#951 FY9, #950 FY9, #949 FY10/FY14 raportit, #948, #947, #941, #940 FY5, #938 FY8, #937, #936 FY6, #935, #933 tähderivit FY2–FY7/FY14 eivät koske FY4:n tiedostoja).
- **Tekniset tarkistukset**: `round.py fy4-4,fy4-8,fy4-11`: checks ok kaikille, kaikille kielille; "nothing to review" (voimassa olevat PASSit, kolme carry-kategoriaa `teacher-figure`). `practice.py check FY4`: ok (fi, en, fi-easy). Löydöksiä deterministisistä tarkistuksista ei ole.
- **Visual**: kaikkien kolmen luvun ja Sovellan/kokeen visual-PASS on carry (`teacher-figure`) tai baseline; tämä audit on kohteiden ensimmäinen aito täysi visual-katselmointi.

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy4-4 (fi) | PASS | PASS (1 Major) | **FAIL** (1 Major) |
| fy4-8 (fi) | PASS | PASS | PASS |
| fy4-8 en | PASS | **FAIL** (1 Major) | PASS |
| fy4-8 fi-easy | PASS | **FAIL** (2 Major) | PASS |
| fy4-11 (fi) | PASS | PASS | **FAIL** (1 Major) |
| Sovella | PASS | PASS | PASS |
| Esimerkkikoe | PASS | PASS | **FAIL** (1 Major) |

Auditin FAIL ei poista sisältöä sivustolta eikä korvaa porttiraporttia. Löydökset: **Critical 0 · Major 7 · Minor noin 80** (Minor katselmoijakohtaisesti laskettuna; osa löydöksistä on kahden katselmoijan tai kielen yhteinen). Major-löydökset M1–M7 alla; raakaraportit sisältävät kaikki Minor-löydökset sanatarkasti.

### Pisteet (1–5, vain missä katselmoija antoi)
| kohde | visual (kuvitus / typografia / suomi / saavutettavuus) | pedagogy | science |
|---|---|---|---|
| fy4-4 | 4 / 4 / 4 / 4 (tehtäväsarja samat) | dim 2 = 4, 3 = 4, 4 = 4, 5 = 4, 6 = 3 | dim 1 = 4, 6 = 3 |
| fy4-8 | 4 / 5 / 4 / 4 | dim 2 = 5, 3 = 4, 4 = 5, 5 = 4, 6 = 4 | dim 1 = 4, 6 = 5 |
| fy4-8 en | 4 / 5 / 5 / 4 | (ei pisteitä raportissa) | dim 1 = 5, 6 = 4 |
| fy4-8 fi-easy | 4 / 5 / 5 / 4 | (ei pisteitä raportissa) | dim 1 = 5, 6 = 4 |
| fy4-11 | 5 / 5 / 4 / 4 (tehtävät 4 / 5 / 4 / 4) | 4 / 4 / 4 / 5 / 4 | dim 1 = 2, 6 = 5 |
| Sovella | 4 / 4 / 4 / 4 | Minor-löydökset, ks. raaka | fysiikka 5, määrät 5, sisäinen johdonmukaisuus 4, arviointi 5, rajaus 5 |
| Esimerkkikoe | 4 / 5 / 4 / 4 | 4 / 4 / 4 / 5 / 5 | määritelmät 5, mallit 5, syysuhteet 5, luvut 4, yksinkertaistukset 5, johdonmukaisuus 4, arviointi 5 |

## Critical
Ei yhtään.

## Major
Jokaisen kohdalla: kohde, todiste, ehdotettu korjaus ja se, onko korjaus PR 2:n rajauksessa (vain FY4:n omat tiedostot, ei uusia piirroksia).

**M1. fy4-4, "Mittaukset kärryllä" esittää mallin arvot mittauksina** (science, B). Kohde `content/fi/FY4/fy4-4/lesson.md`:37. Todiste: `kuvaaja`-kuvan pisteet ovat simulaation mallin arvoja (`figures.py`, docstring) ja ovat täsmälleen origon kautta kulkevilla suorilla; lause kuitenkin sanoo "Mittaukset kärryllä paljastavat …". Fysiikkaohje vaatii kertomaan, onko luku mitattu, simuloitu vai laskettu. Korjaus: "Simulaation mallin arvot kärrylle paljastavat …" (en, fi-easy vastaavasti jos vastaava lause on). Rajauksessa; tekstimuutos, ei kuvaa.

**M2. fy4-4, luvun keskeinen ajatus (suunta) vain valinnaisella polulla** (pedagogy). Kohde `inquiry.json`: `pred-3`, `exp-3` ja `reflect` ovat `optional`. Todiste: kokonaisvoima osoittaa kiihtyvyyden suuntaan eikä nopeuden (myös hidastuminen) tutkitaan vain valinnaisessa polussa; perusreitillä oppilas kohtaa asian vasta teoriassa, `valitse`-tehtävässä, `check-1`:ssä ja Pohdintatehtävässä. Ehdotus: tee `pred-3` ja `exp-3` ydinpoluksi tai lisää johtopäätöskriteeri suunta-ajatukselle; jos kuormitus huolettaa, `kertaus` tai `reflect` pois ydinpolusta. Rajauksessa (inquiry.json), mutta muuttaa lukua rakenteellisesti: korjataan pienimmällä muutoksella (johtopäätöskriteeri), ei uusia tehtäviä.

**M3. fy4-11, `siirto`-tehtävän järkevyystarkistus on väärin** (science, A). Kohde `inquiry.json`:535. Todiste: "noin 23 m, alle puolet tarvitsemastaan 41 m:n jarrutusmatkasta", mutta 22,78 / 41,15 = 0,55, eli yli puolet; päätelmä loppunopeudesta ($\sqrt{0{,}45}\,v_0 \approx 0{,}67\,v_0 \approx 53\,\text{km/h}$) on oikein ja vastaus 53,46 km/h on oikein. Korjaus: "runsaan puolet" ja nopeus $v \approx \sqrt{0{,}45}\,v_0$. Rajauksessa.

**M4. Esimerkkikoe, fy4-k6 e: ratkaisun luku ei vastaa tulostettua aikaa** (science, A). Kohde `content/fi/FY4/koe/solutions.md`:411. Todiste: ratkaisu sanoo lentoajan 0,52 s antavan 0,34 m; $9{,}81 \cdot 0{,}52^2/8 = 0{,}332\,\text{m} = 0{,}33\,\text{m}$. 0,34 m tulee tarkasta ajasta 0,523 s (answers.py). Korjaus: tulosta ajat 0,523 s ja 0,457 s, jolloin 0,34 m, 0,26 m, noin 0,04 m ja 14 % pätevät. Rajauksessa.

**M5. fy4-8 en, $W$ tarkoittaa kahta eri asiaa peräkkäisissä kaavoissa** (pedagogy). Kohde `content/en/FY4/fy4-8/lesson.md`. Todiste: työperiaatteessa $W$ on kaikkien voimien työ, työ–energia-periaatteessa muiden voimien kuin painon työ; esimerkki käyttää jälkimmäistä. Sama ongelma mainitaan fi-easy-raportissa Minorina; suomenkielinen pedagogy-raportti ei nostanut sitä. Korjaus: eri alaindeksi tai nimi toiselle ($W_\text{muut}$) kaikilla kielillä samalla tavalla; kielten välillä carry vain jos suomi säilyy muuttumattomana, muuten kolme kieltä uudelleen. Rajauksessa; **päätös**: tämä muuttaa notaatiota kolmessa kielessä, joten korjataan vain jos suomenkielinen teksti jo käyttää eroa (tarkistetaan PR 2:ssa), muuten Opettajalle palattuaan.

**M6. fy4-8 fi-easy, avainkäsitteiden selitykset epäselviä** (pedagogy, NOTES.md §12). Kohde `meta.json` `key_concepts`: energiaperiaate ja työ ovat monitulkintaisia tai katkelmallisia. Korjaus: selitys kokonaisena lauseena. Rajauksessa.

**M7. fy4-8 fi-easy, kahdeksan sanaa selittämättä ensimmäisellä käyttökerralla** (pedagogy, §12). Sanat: supistuu pois, verrannollinen, komponentti, itseisarvo, keskinopeus, kohtisuorassa, ketjuhissi, vierimisvastus. Korjaus: lyhyt selitys ensimmäisellä kerralla. Rajauksessa (fi-easy-teksti), ei uusia käyttöliittymätekstejä.

## Minor (tiivistelmä; sanatarkat todisteet raakaraporteissa)
- **fy4-4**: esimerkin vaihe 4 ("Kaava ratkaistuna") rivit eivät ole kohdakkain `=`-merkistä 390 px:llä; `esimerkki`-kuvan nimiöt noin 10 px; Järkevyys-kappaleen jälkeinen lause ja "$9{,}8$" vs "$9{,}81$"; Yleinen virhekäsitys yhtenä tiheänä kappaleena; voimakuvion $\overline{N}$ ja $\overline{G}$ päällekkäin; tehtävä 5-23 `\frac`→`\tfrac`, L2-kuvaajan ratkaisussa 0,4975 (kolme merkitsevää numeroa), 5-23:n Järkevyys-lohko; `exp-1` `min: 2` (kaksi pistettä ei osoita suoraa verrannollisuutta); "Mittaukset kärryllä" ym.; `siirto` kysyy "kokonaisvoimaa" vaikka ratkaisu antaa −7000 N; "kiihtyy kokonaisvoiman suuntaan" (rivi 234) voidaan lukea väärin hidastuvalle; hookin "moottori vetää" vs "tien työntö".
- **fy4-8 (fi, en, fi-easy)**: "Simulation lukemat" → "Simulaation lukemat" (kolme kaappausta; lähde sijaitsee `lang/`-puolella, jaettu → Opettajalle); `laakso`-kuvan nimiö "2" tiukalla kiskoa vasten; simulaation energiapaneelissa tyhjä alue palkkien ja selitteen välissä; `johtopaatos`-kriteerit "Vastus kertoo" → "Vastaus kertoo"; $\Delta x$ vs $s$ -kappale noin 140 sanaa; "Kun yhtälöt kerrotaan keskenään"; **työperiaate** lihavoitu mutta ei sanastossa; 9,19 kJ "täsmälleen" (45,9 m · 200 N antaa 9,18 kJ; tarkka 45,94 m); `pred-1`-palautteesta puuttuu "samalla nopeudella"; `inquiry.json`:122 "Pidempi rinne on myös loivempi" → "keskimäärin loivempi"; `lesson.md`:130 "juna ei pääsisi huipulle" ilman perustetta; en: kaksinkertainen laatikon otsikko, hero-kuvan rata talossa kiinni, "weight, that is gravity"; fi-easy: "Kelkka" vs "pulkka", "Sanoin:" → "Sanallisesti:", pallo-potentiaalienergia "koska se on korkealla".
- **fy4-11**: "Vyössä se jakautuu noin 0,10 s:iin" jäykkä; kaksi kuvaajaa on sanottu pyöristetyiksi esimerkkiarvoiksi mutta sivulla ei vihjettä; tehtävä 15-15:n taulukon otsikko kapea (viisi riviä); `kertaus` paljastaa `pred-3`:n ajatuksen; `lesson.md`:156 noin 170 sanaa; `siirto` pyöristää kahdesti; `lesson.md`:221 $F_\mu=\mu N$ heti ABS-lauseen jälkeen (lähtökitka $\mu_0 N$ vs liukukitka); `prior` 2 sekoittaa lepo- ja liukukitkan; `lesson-answers.py` kommentit 70,7 m ja 41,8 km/h vs koodin 70,64 m ja 40,69 km/h (teksti on oikein).
- **Sovella**: `fy4-s1-fbd` kaltevuus liioiteltu eikä siitä kerrota, α merkitsemättä; `fy4-s3-collision` harmaan nuolen "+" selittämättä; s1 vahvasti ohjattu (a–c); heikkoja pisteitä (s1 a, s3 c); kuormitus 2–2,5 h; kaikki kolme tehtävää kitka+energia; kirjoitusvirhe "vaijeriliu'ussa"; s2 d hyväksyy kitkattoman 17,2 m/s, jota kumpikaan ohjaajista ei antanut; s3 d selitystehtävä ilman lähdeaineistoa; science: s1 lähdeaineisto vakiokiihtyvyydellä vs vastusmallin e-osa ("lähes vakio"); s3 d "Δv sama jäykällä tai joustavalla" vain energiaa vaimentavalle selkänojalle; s3 e "alaraja" vain yhdelle oletukselle; s3 b `units_precision`-kriteerissä 50 km/h vs 49 km/h (nämä kaksi viimeksi mainittua olivat jo edellisessä science-raportissa).
- **Esimerkkikoe**: pisteet kirjoitettu tekstinä ("20 p", "120 p:n") vs "$2$ p" tehtävissä; koko "Kokeen enimmäispistemäärä…" lihavoitu; kuvien 1–2 nimiöt noin 10 px; fig-3 ei esimerkkidata-merkintää; fig-6 $G$ lähellä reunaa; "paino" kahdessa merkityksessä (k1 d / k6 a / luku fy4-6); Osa 1:ssä ei suuruusluokka-, yksikkö- tai epävarmuustyyppisiä kohtia; k6:n työmäärä; "Newtonin lakien avulla" osissa k5 d ja k3 d; Osa 3 k6 ja k7 samanlaiset; k2 d:n kysymys ohjaa vastaussuuntaa; k6 b "noin 0,33 s" → 0,34 s; k5 b ja k1 i "muuttuu muodonmuutokseksi" (muodonmuutos ei ole energiamuoto).

## Mitä piti paikkansa (ei löydöstä)
Science-katselmoijat laskivat jokaisen vastauksen ja virhearvon kullekin otoksen kohteelle omalla skriptillään; kaikki täsmäsivät paitsi M3, M4 ja yllä mainitut Minorit. fy4-8:n simulaatio: pohjanopeus 14,0 m/s kaikilla massoilla ja radoilla, energiaperiaate tulee mallista eikä ole sisäänrakennettu. fy4-8:n suomen-, englannin- ja fi-easy-version luvut ovat identtiset (skripti). Pisteet täsmäävät Sovellassa (19, 14, 16) ja kokeessa (enimmäispistemäärä 70 p, tarjolla 120 p). Värikäytäntö (voima punainen, nopeus sininen, kiihtyvyys oranssi) pitää kaikissa kuvissa. Mitään ei leikkautunut tai ylivuotanut.

## Kolme tärkeintä korjausta
1. M3 + M4: kaksi väärää lukua/päätelmää ratkaisuissa (fy4-11 `siirto`, kokeen k6 e).
2. M1 + M2: fy4-4:n "mittaukset" → mallin arvot ja suunta-ajatus ydinpolulle.
3. M6 + M7: fi-easy:n kielellinen saavutettavuus (avainkäsitteet ja selittämättömät sanat).

## Menetelmä ja kulutus
`round.py` (checks, carry, kaappaukset) ja `screenshot.py --if-stale` kaikille; science- ja pedagogy-paketit `review_packet.py … --audit` (luvut) ja `practice.py packet` (Sovella, koe); visual-paketit luotiin pakottamalla täysi tila omalla kertakäyttöskriptillä (carry `teacher-figure` antoi muuten moodin none) ja kaikkien pakettien raporttipolut vaihdettiin `audit-<rooli>.md`:ksi, joten voimassa olevat PASS-raportit eivät ylikirjoittuneet. Raakaraportit ovat kansiossa `2026-11-30-FY4-quality-audit/` nimillä `<kieli>-<kohde>-audit-<rooli>.md`; alkuperäisissä kansioissa (`content/…/review/`) niitä ei jätetty, jotta PR on vain docs. Kolmen katselmoijan ajot: visual Sonnet medium, pedagogy Sonnet medium, science Opus medium; agenttien kulutus: visual yhteensä noin 0,39 M tokenia, pedagogy ja science raportoitu agenttikohtaisesti (noin 50–135 k kukin), summaa ei kerätty tarkemmin.
