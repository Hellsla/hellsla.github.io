# FY4: loppuluku opiskelijan silmin (2026-12-23)

Riippumaton luku `main`ista (`aa595010`; opettajan lupa B 723). Vain raportti: sivuja tai sisältöä ei ole muutettu.
Polut ovat hakemiston `fysiikkalabra/content/fi/FY4/` alla, ellei toisin sanota.

## Tulos

- **Väärää vastausta tai avainta ei löytynyt.** Kaikki 395 tehtävää, 7 koetehtävää ja 3 Sovella-tehtävää on laskettu itse,
  samoin tutkimusosien laskut ja kysymykset. Jokainen vastaus ja monivalinnan avain täsmää.
- Löydöksiä on 24: keskitasoa 7, pieniä 14 ja epävarmoja 3. Vakavia ei ole.
- Jokainen löydös on tarkistettu toiseen kertaan raakatiedostosta ja laskulla tai kuvasta. Mikään niistä ei ole tiedostossa
  `2026-12-22-fysiikan-tarkistus/KORJAUKSET.md` eikä korjattavana avoimissa PR:issä #1755, #1881 ja #1877.

| Vakavuus | Merkitys |
|---|---|
| keskitaso | opiskelija voi jäädä jumiin, oppia väärin tai saada oikeasta työstä hylkäyksen |
| pieni | epätarkkuus tai ristiriita, joka ei muuta vastausta |
| epävarma | voi olla tietoinen valinta |

## Keskitaso

### 1. fy4-15 L2-09 ja L2-10: toleranssi on tiukempi kuin kuvaajan lukutarkkuus

`fy4-15/exercises/exercises.json` riviltä 273 ja 282; ratkaisut `fy4-15/exercises/solutions.md:261`, `:265`, `:272`, `:276`.

- **Nyt:** toleranssi on 2 %, ja ratkaisu lukee kuvaajasta $511\,\text{kW}$, $1017\,\text{kW}$ ja $1637\,\text{kW}$ ("kolme merkitsevää
  numeroa kuten kuvaajasta luetussa tehossa"). Tehoakselin ruudukko on $200\,\text{kW}$:n välein.
- **Lasku:** lukema $500\,\text{kW}$ antaa $0{,}500 \cdot 120 = 60{,}0\,\text{MWh}$, poikkeama avaimesta $61{,}32$ on $-2{,}2\,\%$.
  Lukemat $1650$ ja $1000\,\text{kW}$ antavat $1{,}65$, poikkeama avaimesta $1{,}6096$ on $+2{,}5\,\%$. Huolellinen lukema jää toleranssin ulkopuolelle.
- **Ehdotus:** toleranssi 0.05 kumpaankin. Ratkaisuihin "noin $510\,\text{kW}$" ja vastaukset kahdella numerolla: noin $61\,\text{MWh}$ ja noin
  $1{,}6$-kertaiseksi. Sama en- ja fi-easy-versioihin.

### 2. Koe k4 b ja c: epävarmuuden siirtymistä tulokseen vaaditaan, mutta sitä ei opeteta

`koe/tasks.json:499` (b, 4 p) ja `:536` (c, 3 p); ratkaisut `koe/solutions.md:235` ja `:245`.

- **Nyt:** b edellyttää, että kerroin lasketaan suurimmalla nopeudella ja lyhimmällä matkalla ja päinvastoin. c edellyttää, että toisessa
  potenssissa olevan suureen suhteellinen epävarmuus vaikuttaa kaksinkertaisena.
- Yksikään FY4:n `lesson.md` ei käsittele kumpaakaan. Lähimpänä ovat fy4-10 L3-04 ja fy4-16 L2-07, joissa tulos lasketaan kertoimen
  vaihteluvälin päissä. FY1:n loppuluku (PR #1896, löydös 2) toteaa saman aukon FY1:ssä.
- **Ehdotus:** korjataan yhdessä FY1:n kanssa: lyhyt opetuskohta FY1:een. Muuten vihje koetehtävään b: "Laske kerroin myös
  mittaustulosten ääriarvoilla." Kohtaan c vihje: "Laske, kuinka paljon kerroin muuttuu, kun muutat vain toista mittaustulosta."
- **Lasku (avain oikein):** ääriarvot $0{,}2343$ ja $0{,}2651$. Vain nopeutta muuttamalla $0{,}239$–$0{,}259$, vain matkaa muuttamalla $0{,}244$–$0{,}255$.

### 3. fy4-10 L2-05: "osittain kimmoisa" ei esiinny teoriassa

`fy4-10/exercises/exercises.json:136`; ratkaisut `fy4-10/exercises/solutions.md:155` ja `:167`.

- **Nyt:** tehtävä käskee luokitella törmäykset "kimmoisiksi, täysin kimmottomiksi tai osittain kimmoisiksi". Luku määrittelee vain termit
  kimmoisa, kimmoton ja täysin kimmoton (`fy4-10/lesson.md:40`). Opitulla termillä "kimmoton" vastaava näyttää vastaavan väärin.
- **Ehdotus:** tehtävään "kimmoisiksi, kimmottomiksi tai täysin kimmottomiksi", riville 155 "ja muuten kimmoton mutta ei täysin kimmoton",
  riville 167 "Koe 3 on kimmoton mutta ei täysin kimmoton, koska vaunut erkanevat …". Sama en ("partially elastic") ja fi-easy.

### 4. fy4-9: avauskuvan hyppääjä on vatsa alaspäin

`fy4-9/lesson.md:3` ja `:5`, kuva `assets/pics/fy4/fy4-9-hero.webp`.

- **Nyt:** kysymys on "Miksi korkeushyppääjä voi pudota riman yli selälleen", ja kuvan kuvaus sanoo "kaartuu selällään riman yli".
  Kuvassa selkä on ylöspäin, kasvot ja kädet osoittavat rimaa kohti ja polvet koukistuvat ylöspäin.
- **Ehdotus:** kuva piirretään uudelleen selkätyyliksi. Kuvatekstin muuttaminen ei riitä, koska kysymys puhuu selälleen putoamisesta.

### 5. fy4-4: kokonaisvoiman peruskuvan nuolet eivät ole mittakaavassa

`fy4-4/lesson.md:16`, kuva `assets/pics/fy4/fy4-4-kokonaisvoima.webp` (sama kaikissa kielissä).

- **Nyt:** kuvaus sanoo: kitka on "kolmasosa jännitysvoiman pituudesta", kokonaisvoima on "jännitysvoiman ja kitkan erotus" ja
  "Nuolet ovat mittakaavassa".
- **Lasku (kuvan pikseleistä, leveys 1488):** $T \approx 208$, $F_\mu \approx 43$, $\Sigma F \approx 98$. Siis $F_\mu : T \approx 1 : 4{,}8$ eikä $1 : 3$, ja
  $T - F_\mu \approx 165$ eikä $98$. Jännitysvoiman nuoli on liian pitkä.
- **Ehdotus:** jännitysvoiman nuoli noin 141 pikseliin ($43 + 98$), jolloin kumpikin väite pitää.

### 6. Vain fi-easy, fy4-12 L3-04: ohituksen ehto on väärin

`fysiikkalabra/content/fi-easy/FY4/fy4-12/exercises/solutions.md:214` ja `:216`.

- **Nyt:** "ohitus on valmis, kun etenemisen ero on yhtä suuri kuin etupään ja takapään väli." / "Se on kuorma-auton pituus ja
  henkilöauton pituus yhteensä."
- **Lasku:** ero on $10 + 12 + 5{,}0 = 27\,\text{m}$. Teksti antaisi $10\,\text{m}$ tai $17\,\text{m}$. Saman ratkaisun kaava ja sijoitus käyttävät oikein $27\,\text{m}$.
- **Ehdotus:** "ohitus on valmis, kun etenemisen ero on kolmen matkan summa: etupään ja takapään väli, kuorma-auton pituus ja
  henkilöauton pituus." Rivi 216 alkaa sanasta "Kolmas". Suomi ja englanti ovat oikein.

### 7. fy4-8 L2-09: kitkan suunta "rinnettä vastaan"

`fy4-8/exercises/exercises.json:371`, sama rivi en ja fi-easy.

- **Nyt:** "kelkkaan vaikuttaa myös vakiovoimainen kitka rinnettä vastaan"; fi-easy: "Kitka osoittaa rinnettä vastaan."; en: "against the slope".
- **Perustelu:** kitka on rinteen suuntainen. Rinnettä vastaan kohtisuorassa on tukivoima. Selvin virhe on fi-easyssä.
- **Ehdotus:** "kelkkaan vaikuttaa myös suuruudeltaan vakio kitka, joka on liikettä vastaan"; fi-easy "Kitka osoittaa liikettä vastaan."

## Pienet

| # | Tiedosto ja rivi | Nykyinen → ehdotus | Lasku tai perustelu |
|---|---|---|---|
| 8 | `fy4-3/exercises/solutions.md:37`, `:48` (L1-03); myös fi-easy | "luistelijasta poispäin, päättyen luistelijan kylkeen" → "laidasta poispäin, …"; "luistelijasta poispäin laidasta" → "laidasta poispäin" | Laita työntää luistelijaa, joten voima osoittaa laidasta poispäin. Englanti on oikein. |
| 9 | `fy4-3/inquiry.json:35`; myös en ja fi-easy | "ylöspäin kaartuvana käyränä (luku *Paikka, nopeus ja tasainen liike kuvaajina*)" → "(luku *Kiihtyvyys ja tasaisesti kiihtyvä liike*)" | Kaartuva $(t,x)$-kuvaaja opetetaan vasta luvussa fy4-2. |
| 10 | `fy4-3/exercises/exercises.json:210` (L2-06) | "Laske nopeuden keskiarvo mittauksen ajalta ja sen avulla … ajassa $6{,}0\,\text{s}$" → "… mittauksen ajalta. Oleta, että kärry jatkaa samalla nopeudella, ja laske …" | Taulukko päättyy hetkeen $5{,}0\,\text{s}$. Mittauksen ajalta matka olisi $2{,}5\,\text{m}$, avain on $3{,}0\,\text{m}$. |
| 11 | `fy4-3/exercises/solutions.md:299` (L3-05); myös en ja fi-easy | "neljännestä sekunnista" → "hetkestä $t = 4{,}0\,\text{s}$ alkaen" | Neljäs sekunti on väli $3{,}0$–$4{,}0\,\text{s}$ (vrt. `fy4-2/inquiry.json:158`), ja silloin nopeus vielä kasvaa $0{,}69 \to 0{,}70\,\text{m/s}$. |
| 12 | `fy4-3/exercises/solutions.md:320` (L1-09); myös en ja fi-easy | "vaikka kärryjen massat ovat erilaiset: kolmas laki ei riipu massoista" → "kuten kolmas laki vaatii. Tulos ei riipu kärryjen massoista" | Tehtävässä ei kerrota massoista mitään. |
| 13 | `fy4-6/exercises/solutions.md:283` (L2-06); myös en ja fi-easy | "$= 0{,}295$" → "$\approx 0{,}294$" (osoittaja $2{,}167\,\text{N}$) | $(6{,}5 : 3) : 7{,}3575 = 0{,}2945$, vastaus $0{,}29$. Näkyvä $0{,}295$ pyöristyisi $0{,}30$:een. |
| 14 | `fy4-7/exercises/solutions.md:8` (L1-01); myös en ja fi-easy | "kaksi merkitsevää numeroa kuten massassa" → "kolme merkitsevää numeroa kuten nopeudessa $20{,}0\,\text{m/s}$" | $240\,\text{kJ}$ on oikein. Luvun fy4-8 ratkaisu (rivi 297) laskee massan $1500\,\text{kg}$ nelinumeroiseksi. |
| 15 | `fy4-7/exercises/solutions.md:99` (L3-01); myös en ja fi-easy | "moottoritienopeutta reilusti ylittävä" → "hieman ylittävä" | $126{,}5 : 120 = 1{,}05$. |
| 16 | `fy4-7/exercises/solutions.md:242`, `:245` (L3-04 d); myös en ja fi-easy | $0{,}285\,\text{J}$ ja $-0{,}615\,\text{J}$ → $0{,}284\,\text{J}$ ja $-0{,}614\,\text{J}$ (sijoitukseen $0{,}5690\,\text{N}$) | $0{,}058 \cdot 9{,}81 \cdot 0{,}50 = 0{,}28449$. Kohta c antaa $0{,}614\,\text{J}$, ja ratkaisu sanoo muutosten olevan samat. |
| 17 | `fy4-8/lesson.md`, kuva `tyo`, keskimmäinen paneeli (`lessons/FY4/fy4-8/figures.py`, `tyo()`) | Kitkan nuoli kulkee laatikon pohjaa pitkin → nuoli alkaa alakulmasta ulospäin | Luku fy4-5 (`fy4-5/lesson.md:41`) kieltää juuri tämän: nuolta "ei piirretä kappaleen sivua pitkin". |
| 18 | `fy4-10/inquiry.json:225`; myös en ja fi-easy | "Katso liike-energian sarakkeita: … $E_\text{k}$ on $0{,}072\,\text{J}$" → "Vertaa liike-energian saraketta alkuarvoon: ennen törmäystä $E_\text{k}$ oli $0{,}072\,\text{J}$" | Taulukossa on vain sarake $E_\text{k}'$; alkuarvo on kysymyksen tekstissä. |
| 19 | `fy4-14/exercises/solutions.md:225`, `:228` (L1-08) ja `:285`, `:288` (L3-04); myös en ja fi-easy | "alhaalta ylös alapintaan asti", `ylös työntö @ala` → "yläpinnasta ylös, koska se vaikuttaa pääosin varjoon", `ylös @ylä` | Varjo on auki tai aukeamassa. Luvun oma sääntö on `fy4-14/lesson.md:184`: voima "lähtee yläpinnasta ylös". |
| 20 | `fy4-15/inquiry.json:176`; myös en ja fi-easy | "lähes kahdeksankertaiseksi" → "noin kahdeksankertaiseksi (taulukossa noin $8{,}9$-kertaiseksi)" | $1285 : 144 = 8{,}92$. Rivi 58 sanoo "lähes yhdeksänkertaiseksi". |
| 21 | `fy4-16/exercises/solutions.md:319` (L3-04); en `:386`, fi-easy `:316` | "pulkka pysähtyy aidan viereen juuri suurimmalla sallitulla pituudella" → "suurimmalla sallitulla pituudella pulkka pysähtyy juuri $5{,}0\,\text{m}$ ennen aitaa" | Tehtävä vaatii $5{,}0\,\text{m}$:n varan, ja vastaus $16{,}3\,\text{m}$ on laskettu matkalla $25{,}0 - 5{,}0 = 20{,}0\,\text{m}$. |

## Epävarmat

22. **fy4-12 L3-04**, `fy4-12/exercises/solutions.md:224`: "$267\,\text{m}$ (kolme merkitsevää numeroa, koska tulos on kahden kolminumeroisen
    summa)". Lähtöarvoissa on kaksi numeroa, joten perustelu ei noudata muiden lukujen sääntöä. Ehdotus: "noin $270\,\text{m}$; kaksi merkitsevää
    numeroa kuten lähtöarvoissa, ja alaraja pyöristetään ylöspäin". $270$ on toleranssin sisällä ($1{,}1\,\%$).
23. **fy4-17 L1-06**, `fy4-17/exercises/exercises.json` riviltä 72: "metallikappaleen" tiheys on $21{,}5 : 14{,}7 \cdot 1000 \approx 1{,}46 \cdot 10^3\,\text{kg/m}^3$,
    pienempi kuin magnesiumilla ($1{,}74 \cdot 10^3$). Ehdotus: "metallikappale" → "kappale". Vastaus $1{,}50\,\text{dm}^3$ on oikein.
24. **fy4-17 L1-04**, `fy4-17/exercises/exercises.json:56`: huoneilmalle annetaan $0\,{}^\circ\text{C}$:n tiheys $1{,}29\,\text{kg/m}^3$; huoneenlämmössä se on noin
    $1{,}20$. Ehdotus: "Pallo on ulkona $0\,{}^\circ\text{C}$:n ilmassa". Vastaus ei muutu.

## Uudet kuvat, jotka auttaisivat eniten

Luvuista ei löytynyt vastaavaa kuvaa. Tärkein ensin.

| # | Sijainti | Mitä kuva näyttäisi | Miksi |
|---|---|---|---|
| 1 | `fy4-17/lesson.md:57`, "Neste työntää kappaletta ylöspäin" | Upotettu kuutio ja painevoimien nuolet: alapinnassa pidemmät kuin yläpinnassa, sivuilla yhtä pitkät parit | Nosteen synty on koko luvun perusta, mutta se on nyt vain tekstinä. |
| 2 | `fy4-12/exercises/exercises.json:331` (L3-04, ohitus) | Alku- ja lopputilanne samalla paikka-akselilla: $10\,\text{m}$, $12\,\text{m}$, $5{,}0\,\text{m}$ ja $d$ | Etenemisen eron summa on tehtävän vaikein kohta, ja löydös 6 syntyi juuri siinä. |
| 3 | `fy4-2/lesson.md:214`, "Yleinen virhekäsitys" | Ylös heitetty pallo nousussa, lakipisteessä ja laskussa: nopeusnuoli muuttuu, kiihtyvyysnuoli pysyy; vieressä $(t,v)$- ja $(t,a)$-kuvaaja | "Lakipisteessä kiihtyvyys on nolla" on kokeen k1 b:n väärä vaihtoehto. $(t,a)$-kuvaajaa pyydetään tehtävässä L3-05 c, mutta sitä ei näytetä luvussa. |
| 4 | `fy4-6/lesson.md` noin rivi 97, kalteva taso | Sama kappale liukumassa ylös ja alas: kitka kääntyy, painon komponentti ei | Teoriakuvat näyttävät vain levon ja liu'un alas. L3-02 ja koe k1 e vaativat liu'un ylös. |
| 5 | `fy4-13/lesson.md`, "Menetelmä kytketyille kappaleille" | Kaksi kelkkaa peräkkäin, kummallakin oma voimakuvio; vetävä voima vain etummaisessa | Teoriassa on vain väkipyörätapauksia. Tarvitaan tehtävissä L1-05, L2-03 ja L3-04. |

## Kieliversiot (pistokoe)

- Tehtävien (395) vastaukset, yksiköt, toleranssit, oikeat vaihtoehdot ja tehtävätekstien luvut verrattiin koneellisesti suomeen (en ja fi-easy),
  samoin kokeen ja Sovellan vastaukset, pisteet ja avaimet: ei fysiikkaan vaikuttavia eroja.
- Luettu otos tehtäviä ja ratkaisuja joka luvusta. Kielikohtaisia fysiikan virheitä on kaksi: löydös 6 ja löydöksen 7 fi-easy-muoto.
- PR #1877:n rivit 91–93 (fy4-17) koskevat samoilla riveillä myös en- ja fi-easy-versioita, joten korjaus kannattaa ulottaa niihin.

## Lasketut tehtävät

Oma tulos ennen avaimen avaamista; kaikki täsmäävät. "käs." on käsitetehtävä, jonka avain on oikein.
Yksiköt ovat tehtävän omat.

| Luku | Tehtäviä | Omat tulokset |
|---|---|---|
| fy4-1 | 23 | L1: 01=8,0; 02=−17; 03=42; 04=2,0; 05=45; 06 käs.; 07 käs.; 08 käs.; 09 käs. · L2: 01=300; 02=5,0; 03=−3,0; 04=16; 05=0,605; 06=5,78; 07=−1,5; 08=2,0; 09=8 · L3: 01=4,0; 02=50; 03=0,25; 04=0,803; 05=738 |
| fy4-2 | 23 | L1: 01=3,125; 02=1,5; 03=11,04; 04=1,0; 05=180; 06 käs.; 07=22,5; 08 käs.; 09=1,27; 10=875 → 10³ · L2: 01=40; 02=4,0; 03=11,47; 04=1,610; 05=0,837; 06=1,154; 07 käs.; 08 käs. · L3: 01=2,190; 02=1162,5; 03=−1,76; 04=128,3; 05=3,61 |
| fy4-3 | 23 | L1: 01=18; 02=850; 03=90; 04=240; 05=6,38; 06 käs.; 07 käs.; 08=38; 09=4,0 · L2: 01=13; 02=65; 03=834; 04=8,94 kN; 05=4,8; 06=3,0; 07 käs.; 08 käs.; 09=0,10 · L3: 01=0,27 kN; 02=0,60; 03=1,9; 04=450/480; 05=3,4 |
| fy4-4 | 25 | L1: 01=2,4; 02=120; 03=15; 04=1,5; 05=78,5; 06 käs.; 07=68; 08=400; 09=31,8 kN; 10=0,50 · L2: 01=3000; 02=7479; 03=1297; 04=0,50; 05=0,498; 06=1,21; 07=9028; 08 käs.; 09=4,8; 10=1,48·10⁵ → 10⁵ · L3: 01=0,981; 02=20; 03=6,67; 04=1,19 (avain 1,18); 05=634 |
| fy4-5 | 22 | L1: 01=14,7; 02=15; 03=4,905; 04=638; 05=191,5; 06 käs.; 07=55; 08 käs.; 09 käs. · L2: 01=52,0; 02=660,6; 03=0,598; 04=1,0; 05=40,1°; 06=2,5; 07=12,17; 08=4,0 · L3: 01=581,7; 02=1,9; 03=0,0608; 04=83,9; 05=14,38 |
| fy4-6 | 24 | L1: 01=259,2; 02=35,3; 03=0,306; 04=7,37; 05=58,9; 06=20; 07=220,7 (avain 230, "vähintään"-arvo ylöspäin; lähtöarvot tarkentuvat PR:ssä #1755); 08 käs.; 09=6,18; 10=490 → 10³ · L2: 01=0,134; 02=0,807; 03=0,2145; 04=8,05; 05=0,416; 06=0,2945 ja 0,449; 07=0,475; 08 käs.; 09=2,10 · L3: 01=0,357; 02=0,795; 03=0,330; 04=33,6/55,9/73,4; 05=1,93 ja 8,69 |
| fy4-7 | 24 | L1: 01=240; 02=196,2; 03=295,4; 04=8,48 kJ; 05=−255; 06 käs.; 07=11,98; 08 käs.; 09 käs. · L2: 01=421,9 kJ; 02=53,6; 03=13,54; 04=14,86; 05=1,009; 06=−470; 07=0,519; 08=8,0; 09=2,0; 10=13,29 · L3: 01=126,5; 02=1,377; 03=214,4; 04=0,614; 05=1,597 kJ |
| fy4-8 | 25 | L1: 01=15,34; 02=1,835; 03=−140; 04=2,08 kJ; 05=−2,6; 06 käs.; 07=−1,044 kJ; 08=−40; 09 käs.; 10=9,9 → 10¹ · L2: 01=18,93; 02=40; 03=44,1 kJ; 04=21,2; 05=9,77; 06=−19,93 kJ; 07=1,144; 08=1,02; 09=2,5; 10=0,262 · L3: 01=21,98; 02=31,53; 03=23,16; 04=54,9; 05=63,9 % |
| fy4-9 | 24 | L1: 01=5,1; 02=6,0; 03=4,86; 04=6,0; 05=150; 06 käs.; 07=1,8; 08=18 000; 09=400 · L2: 01=6,0 kN; 02=6,44 kN; 03=1,5; 04=25,65; 05=927; 06=5,0; 07=2,88; 08=450; 09 käs.; 10=6,2·10³ → 10⁴ · L3: 01=3,0; 02=57,6; 03=60; 04=50,45; 05=447 |
| fy4-10 | 24 | L1: 01=0,050; 02=0,50; 03=0,90; 04=3,552; 05=0,20; 06 käs.; 07=0,343; 08=1,8 · L2: 01=0,0281; 02=717; 03=70,8 %; 04=15 000; 05=73,4 %; 06=46,7 %; 07=0,50; 08 käs.; 09=0,30; 10 käs. · L3: 01=20,2 cm; 02=−2,0; 03=120; 04=79,4; 05=1,175; 06=0,036 |
| fy4-11 | 25 | L1: 01=24,0; 02=39,06; 03=4,00; 04=8750; 05=1,20; 06 käs.; 07 käs.; 08=7,36; 09=31,46 · L2: 01=79,2; 02=131,1; 03=10 417; 04=81,5; 05=7,85; 06=60,0; 07=38,88; 08 käs.; 09=45; 10=69,4 · L3: 01=36,7; 02=11 253; 03=35,94; 04=66,0; 05=18 kN; 06=10,5 kN |
| fy4-12 | 21 | L1: 01=4,0; 02=20; 03=24; 04=5,0; 05=35; 06 käs.; 07=7,0; 08 käs. · L2: 01=30; 02=5,0; 03=9,0; 04=3,75; 05=7,0; 06=6,0; 07=36; 08 käs. · L3: 01=2,0; 02=4,0; 03=10; 04=267; 05=52,4 |
| fy4-13 | 23 | L1: 01=2,0; 02=4,69; 03=2,80; 04=29,4; 05=4,0; 06 käs.; 07=3,92; 08 käs. · L2: 01=881; 02=6,54; 03=8,0; 04=0,907; 05=9,77; 06=3,41; 07=1,96; 08 käs.; 09=1,55 · L3: 01=18 835; 02=0,441; 03=0,857; 04=15,0; 05=0,909; 06=1,21 |
| fy4-14 | 22 | L1: 01=736; 02=14,6; 03=3,52; 04=5,61; 05=24; 06 käs.; 07 käs.; 08=911; 09 käs. · L2: 01=0,0500; 02=267; 03=14,2; 04=0,525; 05=0,106; 06=0,0471; 07 käs.; 08=623 · L3: 01=4,905; 02=6,00; 03=0,497; 04=2239; 05=171,6 |
| fy4-15 | 25 | L1: 01=15,9; 02=235; 03=92,0; 04=480; 05=18,0; 06 käs.; 07=2,92; 08=180; 09=1117 · L2: 01=96,5; 02=44,9; 03=40,7; 04=5,73; 05=5,48; 06=18,8; 07=242; 08=1,96 MW; 09=61,3; 10=1,61; 11=1,7·10³ · L3: 01=3,375; 02=3,90; 03=5,10; 04=39,9 %; 05=1,04·10⁶ |
| fy4-16 | 22 | L1: 01=743; 02=1,22; 03=7,92; 04=22,9; 05=8,53; 06 käs.; 07 käs.; 08=34,0 · L2: 01=1,06; 02=0,137; 03=220,5; 04=6,67; 05=633; 06=0,0805; 07=0,321; 08 käs.; 09=0,643 · L3: 01=37,5; 02=2,29; 03=2,12; 04=16,3; 05=2,205 |
| fy4-17 | 20 | L1: 01=19,6; 02=4,41; 03 käs.; 04=0,0633; 05=3,40; 06=1,50; 07 käs.; 08=9,81 · L2: 01=1,80; 02=8,3; 03=4902; 04=4000; 05=1,00; 06 käs.; 07=9,11 · L3: 01=10 098; 02=1,20; 03=576; 04=78,5; 05=6,54 |

**Koe:** k1 a B, b D, c A, d C, e A, f 120 N, g $2v$, h 13,95 m/s, i 66,7 %, j D · k2 b 0,955 m/s², c 76,2 m, d 30,4 kN · k3 b 3,92 m/s², c 5,0 m/s²
(liukuu eteenpäin), d 2,94 m/s² · k4 a 0,249, b 0,234–0,265 · k5 a 0,60 m/s, b 16,2 kJ, c 27 kN, d −0,90 ja +0,60 m/s · k6 a 70,0 kg, c 2,46 m/s, d 0,309 m,
e 0,294 m (0,26–0,34) · k7 a 5,42 m/s, b 603 m/s², c 3,06 kN, d 2,28·10³ m/s² (läpäisee). Pisteet: 20 + 2 · 15 + 20 = 70.

**Sovella:** s1 c 0,030 ja 0,045, e $a_0 = 0{,}449$ m/s² ja 0,024 · s2 a 17,2 m/s, b 29,1 N, c 13,6 m/s · s3 a 7,86 m/s, b 13,6 m/s, c 4,45 kN, e kitkan impulssi
enintään 2,6 kN·s (11 %).

## Mitä ei tarkistettu

- Simulaatioita ei ajettu; tekstien ilmoittamat mallin arvot laskettiin.
- MAFY-taulukkoa ja ulkoisia lähteitä (Fintraffic, Liikenneturva, voimalat, NASA) ei avattu.
- Kuvat katsottiin paikallisesti rakennetusta esikatselusta koottuina arkkeina. Arkeilla näkyi myös ratkaisujen voimakuvioita, joten kuvien osalta
  ratkaiseminen ei ollut täysin sokeaa.
- Luvut 1–17 luettiin neljässä osassa rinnakkain apuagenteilla; koe, Sovella ja jokaisen löydöksen toinen tarkistus tehtiin erikseen.
- Asettelua, tyyliä ja kieltä ei arvioitu.
