# FY6: simulaatioiden lukijan raportti (työjono 111.3)

Luettu tila: koodi ja tekstit haarasta `claude/korjauslista-fy6` (79babea90), `assets/sims` ja `tests/sims` haarasta
`claude/korjauslista-selain` (68a6aacda). 13 simulaatiota: fy6-1…6 ja fy6-8…14. Luvuissa fy6-7, fy6-15 ja fy6-16 ei
ole simulaatiota. Rivinumerot ovat tästä tilasta. Mitään koodia, tekstiä tai kuvaa ei ole muutettu.

## Tulos

- **Laskentamallit ovat oikein kaikissa 13:ssa.** Yhtälöt, yksiköt, etumerkit, Kirchhoffin lait sekä energian ja
  varauksen säilyminen pitävät. Omat laskut ja `simState` täsmäsivät kaikissa ajetuissa tiloissa (alla).
- **P0: 2**, kumpikin piirroksessa, ei laskennassa: fy6-13 (eriste polarisoitunut ilman kenttää) ja fy6-12 (hiukkanen
  väärässä kohdassa tasapotentiaaliviivoihin nähden).
- **P1: 7** (fy6-3, fy6-5, fy6-6, fy6-10 kaksi, fy6-11 kaksi). **P2: 11** (rivit alla; 2 koskee useaa simulaatiota).
- Ennusteiden palautteet, taulukot ja mallivastaukset vastaavat simulaation lukemia, paitsi fy6-3:n 8,3 Ω (taulukosta
  saa 8,2 Ω) ja fy6-6:n sanamuoto.
- Simuloitua aineistoa ei esitetä mitattuna: jokainen mallilaatikko kertoo, että luvut ovat mallin arvoja. Mallin tulosta
  käytetään kuitenkin todisteen sanoin ("kumoavat", "vahvistavat"), ks. P2 "Yhteiset".

### Miten tarkistettiin

1. Kaikki 13 `sim.js`-tiedostoa luettu kokonaan. FY6:n tutkimustehtävistä luettu simulaation kuvaus, ennusteet, kokeet, johtopäätökset
   ja palautteet.
2. Oma laskuskripti, joka ei käytä simulaation koodia, 11 simulaatiolle (113 tilaa). fy6-1 ja fy6-12 ajettiin loppuun
   asti käynnissä olevina ja verrattiin käsin laskettuun.
3. 11 simulaation kaikki kokeet (36) ajettiin sivun omilla painikkeilla (*Alkutila* ja kirjaus), ja taulukon näkyvät luvut
   verrattiin teksteihin. fy6-1:n luvut verrattiin loppuun ajettuihin mittauksiin; fy6-12:n
   kokeista osa tiloista ajettiin ja loput (protoni 2,5 ja 10 cm, elektroni 500 V) laskettiin kaavasta.
4. Kuvat 1280 ja 360 px:n leveydellä: virran suunta, nuolten kiinnitys, kuvaaja ja lukema samassa tilassa.
5. `scripts/test_sims.py` näille 13 sivulle: **13/13 PASS** (549 väitettä).

Ei tarkistettu: helpotettu suomi ja englanti, ruudunlukija, muut selaimet kuin Chromium, fy6-15/16.

## P0: fysiikka

| Simulaatio | Havaittu ongelma (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|---|
| fy6-13 | Eristeen molekyylit piirretään aina polarisoituneina (−/+-puolikkaat), myös kun kenttää ei ole. `fy6-13/sim.js:135–147`: ehto on vain `if (S.fill)`. Toisto: lasi, kytketty, U₀ = 0 → Q = 0, E = 0, mutta molekyylit ovat polarisoituneet. Sama purkautumisen jälkeen: lasi, U₀ = 4 kV, d = 1 mm, irrotettu → ilma (E = 4·5,6 = 22,4 MV/m > 3, purkautuu) → lasi: Q = 0, E = 0, molekyylit polarisoituneet. | P0, lievä | Kun `S.E` = 0, molekyylit yksivärisinä (neutraaleina) ilman puolikkaita. Pienin muutos: ehto samaan silmukkaan. | Polarisaatio on kentän aiheuttama. Luku opettaa juuri tämän, ja kuva väittää eristeen olevan polarisoitunut itsestään. | Uusi väite: U₀ = 0 ja lasi → `simState.polar` 0; U₀ = 1 → 1 (vaatii uuden kentän) | Ulkoasu: kuva opettajalle |
| fy6-12 | Hiukkasen keskipiste ei ole oikean potentiaalin kohdalla. `fy6-12/sim.js:139` (`ypx`) puristaa radan niin, että pallon pinta koskettaa levyjä, mutta tasapotentiaaliviivat piirretään todellisille paikoille. Lasku, protoni 500 V, 5 cm (väli 150 px, säde 10 px, levy 6 px): keskipisteen kohta on (16 + 118·V/500)/150·500 V. Lähdössä Eₚ = 500 eV mutta kuvassa **447 V**, perillä Eₚ = 0 mutta kuvassa **53 V**; 400 V:n viivalla Eₚ-pylväs näyttää **441 eV**. Ajossa: Eₚ = 331 eV, kuvassa n. 313 V. Elektroni 1000 V, 2,5 cm: ero 173 V. Suurin: alfa, d = 2 cm, ero 30 % jännitteestä. | P0, kuva ja lukema ristiriidassa | Pieni hiukkanen (säde 3–4 px, merkki viereen) todellisella paikalla `bot − x/d·gap`; levyn pintaan voi piirtää lähtökohdan. Viivoja ei saa siirtää. | Eₚ = qV on luvun ydin. Opiskelija, joka lukee kuvasta potentiaalin, saa eri energian kuin pylväästä. | Väite: `simState`:en `Vkuva` (keskipisteen potentiaali viivastosta) = V ± 1 % kolmessa kohdassa | Ulkoasu: kuva opettajalle |

## P1: käytettävyys

| Simulaatio | Havaittu ongelma (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|---|
| fy6-3 | Konstantaanilangan merkityt pisteet jäävät kuvaajaan, kun langan pituus tai pinta-ala muuttuu, vaikka ominaiskäyrä vaihtuu. `fy6-3/sim.js:58, 222`: pisteet suodatetaan vain komponentin mukaan. Toisto: lanka 1,5 V, (1,00 m; 0,20 mm²) → 0,600 A, merkitse; 2,00 m → 0,300 A, merkitse; 0,10 mm² → 0,150 A, merkitse: 3 pistettä, vain viimeinen käyrällä. | P1 | Pisteen avaimeksi komponentti + l + A, kuten fy6-8 (paristo + kytkentä) ja fy6-10 (q₁ + q₂) jo tekevät. | Pisteet näyttävät virheellisiltä mittauksilta tai siltä, ettei lanka noudata Ohmin lakia. | Merkitse, vaihda L → `shown` = 0; palaa → `shown` = 1 | – |
| fy6-5 | Kuvan virroissa on kaksi desimaalia, joten virtalaki näyttää rikkoutuvan. `fy6-5/sim.js:152–154` (`tx(…, 2)`), lukemissa kolme (`:65`). Toisto: U = 1 V, R₁ = 100, R₂ = R₃ = 120 Ω → kuvassa 0,01 A = 0,00 A + 0,00 A; oikeat 6,25 mA = 3,125 + 3,125 mA. Laskettuna kaikista 243 340 säädinten tilasta 26 %:ssa kuvan luvut eivät summaudu; kokeessa 1 kuudella R₃:n arvolla 23:sta (10, 35, 50, 75, 80, 95 Ω), esim. 35 Ω: 0,34 ≠ 0,19 + 0,16. Taulukko ja lukemat ovat oikein. | P1 | Kuvaan kolme desimaalia kuten lukemiin. Yksikkö voi olla mA. | Simulaation tarkoitus on näyttää virtalaki; kokeessa 1 opiskelija laskee juuri I₂ + I₃. | Väite: kuvan tekstit kokeen 1 tilassa R₃ = 35 Ω | Nimiön leveys 1280 px:llä (puhelimessa vain I₁, I₂, I₃) |
| fy6-6 | Kello ja lämpötilat jatkuvat, kun vastus, jännite tai kytkentä vaihtuu, myös kokeen *Alkutila*-painikkeesta. `fy6-6/sim.js:51` (`clear`) kutsutaan vain *Alusta*-napista ja `reset`:stä. Toisto: sarja 98 s → T₁ 20,9 ja T₂ 21,9 °C; vaihto rinnan → samat lämpötilat, tehot 36 ja 18 W; ajo loppuun: t = 786 s, T₁ = 80 °C, vaikka P₁t/(cm) antaa 36·786/419 = 67,5 K eikä 60 K. Käynnissä ollut ajo jatkuu myös uuden *Alkutila*-painalluksen yli (T₁ 23,2 → 23,3 °C). | P1 | Säätimen ja kytkennän vaihto tyhjentää ajon (`clear()`), kuten fy6-1 ja fy6-12 tekevät. | Koe 2 vertaa, kumpi lasi lämpenee nopeammin, mutta lasit alkavat eri lämpötiloista. Mallilaatikon ΔT = PΔt/(cm) ja E₁ = P₁t eivät silloin päde näytettyyn aikaan. | Käynnistä, vaihda R₂ → t = 0, T₁ = T₂ = 20 | – |
| fy6-10 | Alle 0,1 mN:n voimalla nuolta ei piirretä, mutta nimiöt F₂₁ ja F₁₂ jäävät kuvaan. `fy6-10/sim.js:140`: `if (len < 3) return;`. Toisto: q₁ = +5, q₂ = −10 nC, r = 12 cm → F = 0,0312 mN, kuvassa vain nimiöt. Laskettuna 6,7 % tiloista, joissa voima ei ole nolla. | P1 | Lyhin nuoli 8–10 px, tai nimiöön "liian pieni piirrettäväksi". | Näyttää siltä, ettei palloon vaikuta voimaa. | Väite tästä tilasta | – |
| fy6-10 | Puhelimessa (360 px) vaaka-akselin nuolenkärki peittää nimiön r:n: näkyy "▶ (cm)". `fy6-10/sim.js:211` (väli kärjestä 2·sk). | P1 | Nimiö akselin alle tai kauemmas. | Akselin suure ei näy. | `labels`-tarkistus ei huomaa tätä, koska akselin kärki ei ole nimiö | Tarkista muut simulaatiot, joissa sama ratkaisu |
| fy6-11 | Puhelimessa pallo peittää alalevyn, kun h = 0,5 cm. Säde on 9·sk eli n. 18 px (`fy6-11/sim.js:203`), mutta 0,5 cm on kuvassa vain n. 14 px. Koe 1 alkaa tästä tilasta. 1280 px:llä pallo juuri koskettaa levyä. | P1 | Säde puhelimessakin enintään 9 px, merkki säilyy. | Pallo näyttää koskettavan levyä; silloin varaus siirtyisi. | Säde < h·(px/cm) − levyn puolikas | Ulkoasu: kuva opettajalle |
| fy6-11 | Suurilla voimilla nuoli ulottuu levyn läpi ja kärki osuu jännitelähteen −-napaan. Toisto: U = 3 kV, d = 2 cm, q = 3 nC, h = 0,5 cm → F = 450 µN, nuoli 135 px. Nuolen kiinnitys on oikein, ja katkaisuraja 140 px ei täyty missään lasketuista 875 tilasta (suurin F 450 µN). | P1 | Mittakaava 0,3 → 0,2 px/µN tai napojen siirto sivuun. | Nuoli luetaan johdon osaksi. | – | Ulkoasu: kuva opettajalle |

## P2: pedagogiikka

| Simulaatio | Havaittu ongelma (tiedosto:rivi, toisto) | Luokka | Korjaus (tekstit ovat ehdotuksia) | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|---|
| Yhteiset (12 sim.) | Mallin lukema "kumoaa", "vahvistaa" tai "tukee" ennusteen. "Kumoavat" 11 simulaatiossa (28 kertaa), "vahvistavat" fy6-5:ssä. fy6-1:ssä näitä ei ole. | P2 | NYT: "Mallin arvot kumoavat tämän: …" UUSI: "Mallissa käy toisin: …"; NYT: "Mallin lukemat vahvistavat tämän" UUSI: "Mallissa käy juuri näin". Osassa palautteista uusi muoto on jo käytössä. | Malli on rakennettu lain mukaan, joten se ei todista lakia. | – | Opettajan päätös, kysymys 1 |
| Yhteiset (10 sim.) | Johtopäätöksen kriteerit eivät pyydä mainitsemaan, että luvut ovat mallin arvoja: fy6-1, 5, 6, 8–14. Mallivastaus mainitsee sen niissäkin. fy6-2, 3 ja 4 pyytävät. | P2 | Uusi kriteeri: "Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia." | Itsearviointi ja mallivastaus ovat eri paria. | `test_inquiry.py` | Opettajan päätös, kysymys 1 |
| fy6-1 | Johtopäätös pyytää: "Selitä **mittaustesi** avulla, kuluuko sähkövirta lampussa." Mallilaatikko sanoo itse, että Q_A = Q_B on mallin ominaisuus eikä erillinen mittaus. | P2 | UUSI: "Selitä simulaation arvojen avulla, kuluuko sähkövirta lampussa. Käytä sanoja varaus, sähkövirta ja energia, ja kerro, mikä virran suuruuteen vaikutti. Miten tuloksen voisi tarkistaa oikeassa piirissä?" Mallivastauksen loppuun: "Oikeassa piirissä tuloksen voi tarkistaa kahdella virtamittarilla, joista toinen on ennen lamppua ja toinen sen jälkeen: lukemat ovat mittausepävarmuuden rajoissa samat." | Ainoa paikka, jossa oletettu säilyminen esitetään omana todisteena. | – | – |
| fy6-3 | Lampun suhde 1,5 V:lla on tekstissä 8,3 Ω (`inquiry.json:63, 69, 323`), mutta taulukon luvuista tulee 1,50 V : 0,182 A = 8,24 Ω ≈ **8,2 Ω**. Malli laskee 8,257 Ω pyöristämättömästä virrasta. | P2 | 8,3 → 8,2 kaikissa kolmessa. | Opiskelija saa omasta taulukostaan eri luvun kuin mallivastaus. | `lesson-answers.py`: laske taulukon luvuista | Sama en- ja helpotettuun versioon |
| fy6-3 | Haalea ominaiskäyrä näkyy ennen ensimmäistä mittausta, joten kokeen 2 kaareva käyrä paljastuu ennen kuin pisteitä on. | P2 | Käyrä näkyviin vasta, kun komponentilla on 3 pistettä, tai valinnaksi. | Tehtävä kysyy, millainen käyrä syntyy. | – | Opettajan päätös, kysymys 3 |
| fy6-4 | "Violettien pisteiden nopeus kuvaa virran suuruutta" ei päde tilojen välillä, kun I > 0,6 A: kaikki nopeudet skaalataan (`fy6-4/sim.js:93`). Rinnan 12 V, 10 Ω + 10 Ω (2,4 A) näyttää päävirran yhtä nopeana kuin 0,6 A. Laskettuna 8 % rinnankytkennän tiloista. Kokeiden suositelluissa tiloissa (enintään 0,18 A) skaalausta ei tapahdu. | P2 | *Käyttö*-tekstiin: "Hyvin suurilla virroilla kaikkien pisteiden liikettä hidastetaan samassa suhteessa." | Saman kytkennän haarojen suhde on yhä oikein. | – | – |
| fy6-6 | Mallivastaus: "P₂ ei kasvanut koko ajan". Ehdotetuilla arvoilla 4, 8 ja 16 Ω P₂ on 9,00, 8,00 ja 5,76 W, eli se vain pienenee. | P2 | UUSI: "…yhteinen virta pieneni, joten P₂ pieneni näillä riveillä 9,0 W:sta 5,8 W:iin, vaikka se oli aina vähintään yhtä suuri kuin P₁." | Vastaa taulukkoa. | – | – |
| fy6-10 | Kenttäviivoja on yhtä monta (4) varauksilla 5 ja 10 nC, vaikka muuten määrä kasvaa varauksen mukana: 20 nC 8, 40 nC 16. `fy6-10/sim.js:163`. | P2 | 5 nC → 2 viivaa olisi harhaanjohtava, joten 3 viivaa jokaista 5 nC:a kohti (5 → 3, 10 → 6, 40 → 24) tai lause: "Pienillä varauksilla viivoja piirretään vähintään neljä." | Viivojen määrä luetaan varauksen mitaksi. | `simState`:en viivojen määrä | – |
| fy6-10 | Mallin raja puuttuu: piirretyn pallon säde on mittakaavassa n. 0,57 cm, ja pinnan kenttä 40 nC:lla on kq/r² = 11 MV/m. Ilman läpilyöntilujuus on 3 MV/m, eli pallo säilyttäisi vain n. 11 nC. | P2 | Mallilaatikkoon: "Todellisesta näin pienestä pallosta varaus purkautuisi ilmaan jo noin 10 nC:n varauksella." Lisäksi avoin tehtävä alla. | Kokeiden 20 nC on mahdollinen vain, kun pallon säde on vähintään n. 8 mm. | – | Opettajan päätös, kysymys 4 |
| fy6-11 | Mallivastaus: "malli pätee levyjen välissä kaukana levyjen päistä" (`inquiry.json:387`). Simulaation malli laskee myös päät (koe 4: 98,2 µN kohdassa x = 8 cm, 75,8 µN kohdassa 10 cm). Rajoitus koskee yhtälöä. | P2 | UUSI: "Arvot ovat mallin laskemia. Yhtälö E = U : d pätee vain levyjen välissä kaukana levyjen päistä." | Malli ja laki menevät sekaisin. | – | – |
| fy6-13 | Kenttäviivojen tiheys kasvaa kentän neliöjuuren mukaan (`fy6-13/sim.js:150`, `sp = 30/√(E/0,5)`), kun fy6-11:ssä määrä on verrannollinen kenttään. Ilma → lasi irrotettuna: E pienenee 5,6-kertaisesti, viivat 4 → 2. Lisäksi palautteen "5,6-kertaisesti pienemmäksi" on kömpelö. | P2 | *Käyttö*-tekstiin: "Tiheämmät viivat tarkoittavat voimakkaampaa kenttää, mutta tiheys ei ole suoraan verrannollinen siihen." Palaute: "…eli 5,6:nteen osaan alkuperäisestä". | Kaksi peräkkäistä lukua käyttää viivoja eri tavalla. | – | – |

### Epävarmat ja havainnot (ei vikoja)

- fy6-13: malli jättää reunat pois ja sanoo sen. Kirchhoffin korjaus pyöreälle levylle (arvio, piirretty levy on
  neliö) antaa C:lle +5 % oletustilassa, +17 % kokeen 2 kohdassa 8 mm ja +26 % kun d = 10 mm, A = 100 cm². "Etäisyys on
  pieni levyjen kokoon verrattuna" on siis säädinten yläpäässä heikko.
- fy6-11: teksti sanoo pallon olevan "kiinni voima-anturissa", mutta kuvassa ei ole anturia. Hyväksytty kuva; ei ehdoteta
  muutosta ilman opettajaa.
- fy6-9: laturin jännite 5,0 V ylilataisi oikean kennon; malli katkaisee virran täydellä ja sanoo sen.
- fy6-14: estosuunta 9 V rikkoisi oikean LEDin; mallilaatikko sanoo sen (n. 5 V).

## Omat laskut ja simState

Kaikki alla olevat täsmäsivät (ero alle 0,2 %). fy6-11:n reunatiloille (x = 8–12 cm) ei ole omaa vertailulaskua:
yhtälö E = U/d ei päde siellä, ja vain lukeman väheneminen reunaa kohti tarkistettiin. Kolme ensimmäistä tilaa kustakin ovat oletus ja kaksi ääritapausta.

| Simulaatio | Yhtälö | Tilat: oma lasku = simState |
|---|---|---|
| fy6-1 | I = U/(n·15 Ω), Q = It | 2 paristoa, 1 lamppu: 0,200 A, Q_A = Q_B = 2,00 C · 3 ja 1: 3,00 C · 1 ja 2: 0,50 C · kytkin auki: 0 |
| fy6-2 | sarja- ja rinnankytkentä, mittari omana vastuksena | sarja, 200 mA, 4,5 V: 4,5/46 = 97,8 mA · 1,5 V: 32,6 mA · V-mittari sarjassa: 4,50 V, 0,45 µA · mA-mittari lampun rinnalla: 136 mA, lampussa 9,1 mA → sammuu · vastuksen rinnalla 273 mA > 200 mA → sulake · pariston rinnalla → sulake |
| fy6-3 | I = U/R; lamppu R = 1 + 11(U/3)^0,6; lanka ρl/A | vastus 1,5 V: 0,150 A · 0 V: 0 A · lanka 3 V, 0,5 m, 0,4 mm²: 4,8 A · lamppu 3 V: 0,250 A, 12 Ω |
| fy6-4 | R₁ + R₂; 1/R₁ + 1/R₂ | sarja 6 V, 100 + 50: 40 mA, 4 V + 2 V · sarja 1 V, 200 + 200: 2,5 mA · rinnan 12 V, 10 ∥ 10: 2,4 A |
| fy6-5 | I₁ = U/(R₁ + R₂₃) | 9 V, 10, 30, 60: 0,3 = 0,2 + 0,1 A, 3 V + 6 V · 12 V, 10, 10, 10: 0,8 A · 1 V, 100, 120, 120: 6,25 mA |
| fy6-6 | P = UI, ΔT = Pt/(cm) | sarja 12 V, 4 + 8: 1 A, 4 W + 8 W · rinnan 2 ∥ 2: 72 W + 72 W · sarja 2 V, 20 + 20: 0,05 W · 98,2 s: ΔT = 0,94 ja 1,87 K |
| fy6-8 | I = E/(R + Rₛ), U = E − RₛI | uusi, 2 Ω: 0,727 A, 1,455 V · uusi 1 Ω sarjassa: 2,286 A · käytetty, auki: 1,45 V, 0 A · sovitus kolmesta pisteestä: 1,60 V ja 0,20 Ω |
| fy6-9 | numeerinen integrointi 0,1 s:n askelin | t = 0: 2,20 A · 1 h: 0,989 A, 4,006 V, 75,7 % · 3,6 V, 80 %, 4 h: −0,036 A, 27,2 % · 4,4 V täyteen: 8,80 Wh (η 86,4 %) |
| fy6-10 | F = kq₁q₂/r² | 20/20 nC, 6 cm: 0,999 mN · 40/40, 3 cm: 15,98 mN · 5/5, 12 cm: 0,0156 mN |
| fy6-11 | F = qU/d keskellä; reunassa mallin levykaistat | 2 kV, 4 cm, 2 nC: 100 µN (h = 0,5; 2; 3,5) · 3 kV, 2 cm, 3 nC: 450 µN · 6 cm: 66,7 µN |
| fy6-12 | v = √(2qU/m), t = d√(2m/(qU)) | protoni 500 V, 5 cm: 309 km/s, 323 ns, 500 eV · elektroni 1000 V, 2,5 cm: 18 755 km/s, 2,67 ns, 1000 eV · alfa 500 V, 10 cm: 220 km/s, 1000 eV · Eₖ + Eₚ vakio matkalla |
| fy6-13 | C = ε₀εᵣA/d, W = ½QU | oletus: 88,5 pF, 88,5 nC, 44,3 µJ · 10 mm, 100 cm²: 8,85 pF · 3,0 kV/1 mm ei läpilyöntiä, 3,1 kV kyllä · irrotettu, lasi: Q sama, 0,179 kV, 7,91 µJ |
| fy6-14 | puolitushaku: U_D + RI = U; paneeli I_L − I₀(e^{U/m} − 1) | 5 V, 330 Ω, punainen: 1,897 V, 9,40 mA · esto: 0 mA, −5 V · 9 V, 100 Ω: 70,0 mA · paneeli 27 Ω: 0,918 W (suurin), 0 Ω: 0 W, 300 Ω: 0,118 W |

Aika-askel: fy6-12:n perilletuloaika ja -nopeus ovat samat kuin suljetusta kaavasta (vakiokiihtyvyys lasketaan
tarkasti). fy6-1:n mittaus pysähtyy tasan 10,0 s:iin, ja fy6-6 tasan 80 °C:seen.

**Virheettömät (ei omaa vikariviä):** fy6-2, fy6-8, fy6-9 ja fy6-14. Niissä tarkistettiin yllä olevat tilat, kaikkien
kokeiden taulukot, virran suunta kuvassa, napaisuus, kuvaajan ja lukeman yhtäpitävyys sekä mallivastausten luvut. Niitä
koskevat vain yhteiset sanamuotorivit.

**Kytkentäkaaviomerkit ja värit:** pariston pitkä ohut viiva on + kaikissa, virta kulkee plusnavasta miinusnapaan,
vastus on suorakulmio, mittarit A ja V ympyröitä, virta violetti, voima punainen, kenttä vihreä, nopeus sininen. fy6-1, 3, 4 ja 8
näyttävät virran liikkuvina pisteinä, muut virtapiirit paikallaan olevina nuolina; ei muutosta.

## Inventaario

Kaikissa: taulukon vienti "Kopioi taulukko" jokaisessa kokeessa, CSV ei kytketty, mallilaatikko on (*model* ja *calc*).

| Simulaatio | Ohjaimet | Lukemat | Kuvaaja | Kokeita (vapaaehtoisia) | Testiväitteitä |
|---|---|---|---|---|---|
| fy6-1 varaus ja virta | paristot 1–3, lamput 1–2, kytkin, nopeus; Mittaa, Nollaa | Q_A, Q_B, t | ei | 2 (0) | 22 |
| fy6-2 yleismittari | kytkentä 6, valitsin 4, paristot 1–3; mittapäiden raahaus | näyttö, lamppu | ei | 3 (1) | 41 |
| fy6-3 Ohmin laki | komponentti 3, U 0–3 V, l 0,5–2 m, A 0,1–0,4 mm², nopeus; Merkitse, Tyhjennä | U, I | (I, U) | 4 (1) | 30 |
| fy6-4 sarja ja rinnan | kytkentä 3, U 1–12 V, R₁ ja R₂ 10–200 Ω, nopeus | R, I, I₁, I₂, U₁, U₂ | ei | 2 (0) | 44 |
| fy6-5 Kirchhoff | U 1–12 V, R₁ 5–100 Ω, R₂ ja R₃ 10–120 Ω, mittauskohta 6, nollakohta 2 | I₁–I₃, U₁, U₂, V | potentiaali | 3 (1) | 49 |
| fy6-6 teho | U 1–12 V, R₁ ja R₂ 2–20 Ω, kytkentä 2, nopeus; Käynnistä, Alusta | I, U, P, t, T₁, T₂ | ei (palkit) | 2 (0) | 56 |
| fy6-8 pariston malli | paristo 2, kytkentä 3, kytkin, R 0,5–10 Ω, nopeus; Merkitse, Tyhjennä | U, I | (I, U) + sovitus | 3 (1) | 34 |
| fy6-9 akun lataus | t 0–4 h, U_lat 3–5 V, R 0,1–1 Ω, alku 0–100 % | I, E, U, varaustaso, W, η | (t, I) | 3 (1) | 53 |
| fy6-10 Coulomb | q₁ ja q₂ ±40 nC, r 3–12 cm, akseli, kenttäviivat; Merkitse, Tyhjennä | F₂₁, F₁₂ | (r, F) tai (1/r², F) | 2 (0) | 22 |
| fy6-11 levyjen kenttä | U 0–3 kV, d 2–6 cm, q ±3 nC, x ±12 cm, h, kenttä 3 | F ja suunta | ei | 4 (1) | 34 |
| fy6-12 kiihdytys | U 100–1000 V, d 2–10 cm, hiukkanen 3, nopeus; Päästä irti, Alusta | E, F, t, v, Eₖ, Eₚ | ei (pylväät) | 2 (0) | 32 |
| fy6-13 kondensaattori | d 1–10 mm, A 100–400 cm², U₀ 0–4 kV, eriste 4, lähde 2 | C, Q, U, E, E_max, W | (Q, U) | 5 (1) | 53 |
| fy6-14 LED ja paneeli | piiri 2, U 0–9 V, R 100–1000 Ω, komponentti 3, suunta 2, G, R_k 0–300 Ω | I, U_D, U_R, P | ominaiskäyrä | 5 (1) | 79 |

## Ehdotukset avoimiksi tehtäviksi (vaihe 8)

Vain kahteen simulaatioon, joissa tehtävä nousee simulaatiosta itsestään. fy6-3:n avoin tehtävä on jo ehdotettu
`selain.md`:ssä. Muihin ei ehdoteta: niiden kokeet kattavat asian, eikä geneerinen tehtävä lisäisi mitään.

### fy6-9: Selittääkö malli puhelimen latauksen? (UUSI, mallin rajat; syventävä)

Perustelu: luvun aloitus väittää, että 10 % → noin puolet kestää puoli tuntia ja viimeiset 10 % lähes yhtä kauan.
Oletusasetuksilla malli toistaa ensimmäisen (0,5 h → 52 %) mutta ei toista (0,3 h).

> **Tehtävä.** Luvun alun puhelimessa varaustaso nousi 10 %:sta noin 50 %:iin puolessa tunnissa, mutta viimeiset
> kymmenen prosenttia kestivät lähes yhtä kauan.
>
> a) Aseta laturin jännitteeksi 4,5 V ja resistanssiksi 0,4 Ω. Etsi simulaatiolla, kuinka kauan lataus 10 %:sta noin
> 50 %:iin kestää ja kuinka kauan 90 %:sta täyteen. Kumpi alun väitteistä toteutuu mallissa?
>
> b) Muuta vain laturin jännitettä niin, että viimeiset kymmenen prosenttia kestävät vähintään yhtä kauan kuin lataus
> 10 %:sta 50 %:iin. Selitä jännitelain avulla, miksi muutos vaikuttaa enemmän latauksen loppuun kuin alkuun.
>
> c) Nimeä yksi asia, jossa malli eroaa oikeasta puhelimen laturista. Mitä mittaisit oikeasta puhelimesta, jotta voisit
> tarkistaa mallin?

> **Mallivastaus.**
> a) Kun varaustaso alussa on 10 %, se on 0,5 tunnin kuluttua 52 %. Kun alku on 90 %, varaustaso on 0,2 tunnin kuluttua
> 97 %, ja 0,3 tunnin kohdalla kenno on täynnä. Ensimmäinen väite toteutuu, toinen ei: viimeiset kymmenen prosenttia
> kestävät noin 0,3 h eli selvästi vähemmän kuin 0,5 h.
>
> b) Esimerkiksi jännitteellä 4,3 V lataus 10 %:sta 50 %:iin kestää hieman yli 0,6 h (0,6 h:n kohdalla 49 %), ja viimeiset
> kymmenen prosenttia kestävät 0,7–0,8 h. Virta on I = (U_lat − E) : (R + Rₛ). Lopussa lähdejännite on lähellä 4,2 V:a,
> joten erotus U_lat − E on pieni: 4,5 V:n laturilla se on täydessä kennossa 0,3 V ja 4,3 V:n laturilla vain 0,1 V. Virta
> pienenee siis lopussa kolmasosaan. Alussa erotus on suuri, 1,02 V tai 0,82 V, joten sama 0,2 V:n muutos vaikuttaa vähän.
>
> c) Esimerkiksi: malli pitää laturin jännitteen vakiona koko ajan, mutta oikea laturi lataa ensin vakiovirralla ja vasta
> lopussa vakiojännitteellä. Mallin kennon lähdejännite kasvaa myös tasaisesti, oikean ei. Tarkistusta varten kirjaisin
> puhelimen varaustason esimerkiksi viiden minuutin välein ja piirtäisin sen ajan funktiona. Simulaation luvut ovat mallin
> arvoja, joten vasta mittaus kertoo, kuinka hyvin malli kuvaa puhelinta.

> **Kriteerit.** Luin molemmat latausajat simulaatiosta ja vertasin niitä alun väitteisiin. · Löysin jännitteen, jolla loppu
> kestää vähintään yhtä kauan. · Perustelin muutoksen erotuksella U_lat − E. · Nimesin mallin rajan ja mittauksen, jolla sen
> voi tarkistaa.

Luvut ajettu: 4,5 V: 52,0 % (0,5 h), 97,0 % (0,2 h), täynnä 0,3 h; 4,3 V: 49,1 % (0,6 h), 99,6 % (0,7 h), täynnä 0,8 h.
Oma lasku: 0,471 ja 0,295 h; 0,618 ja 0,735 h.

### fy6-10: Mahtuuko varaus palloon? (UUSI, mallin rajat; syventävä, paikka fy6-13:n jälkeen)

Perustelu: simulaatio sallii 40 nC pallolle, joka ei voisi pitää sitä ilmassa. Läpilyöntilujuus opetetaan vasta
fy6-13:ssa ja E = F : q fy6-11:ssä, joten tehtävä ei sovi fy6-10:een sellaisenaan.

> **Tehtävä.** Coulombin lain simulaatiossa pienen metallipallon varaus voi olla jopa 40 nC. Ilma kestää kentän, jonka
> voimakkuus on enintään 3,0 MV/m. Pallon ulkopuolella kenttä on sama kuin pallon keskipisteessä olevan pistevarauksen.
>
> a) Johda Coulombin laista ja yhtälöstä E = F : q kentän voimakkuus etäisyydellä r varauksesta Q. Laske suurin varaus,
> jonka pallo voi pitää ilmassa, kun pallon säde on 5,0 mm.
>
> b) Kuinka suuri säteen pitää vähintään olla, jotta pallolla voi olla 40 nC:n varaus?
>
> c) Simulaation pallojen keskipisteiden pienin etäisyys on 3,0 cm. Arvioi b-kohdan tuloksen avulla, voiko näitä palloja
> silloin käsitellä pistevarauksina.

> **Mallivastaus.**
> a) Testivaraukseen q vaikuttaa voima F = kQq : r², joten E = F : q = kQ : r². Suurin kenttä on pallon pinnalla, missä r
> on pallon säde. Siis Q = Er² : k = 3,0·10⁶ V/m · (5,0·10⁻³ m)² : (8,988·10⁹ N·m²/C²) = 8,34·10⁻⁹ C ≈ **8,3 nC**.
>
> b) r = √(kQ : E) = √(8,988·10⁹ N·m²/C² · 40·10⁻⁹ C : (3,0·10⁶ V/m)) = 0,01095 m ≈ **1,1 cm**.
>
> c) Kun keskipisteiden etäisyys on 3,0 cm ja säteet 1,1 cm, pintojen väliin jää vain 0,8 cm. Pallot eivät ole pieniä
> etäisyyteensä verrattuna, ja varaukset siirtyvät pallojen pinnalla: samanmerkkiset kauemmas toisistaan, erimerkkiset
> lähemmäs. Pistevarausmalli antaa siis samanmerkkisille liian suuren ja erimerkkisille liian pienen voiman. Lisäksi
> kenttä on vastakkaismerkkisten pallojen välissä yhden pallon kenttää voimakkaampi, joten läpilyönti tapahtuisi vielä
> pienemmällä varauksella.

> **Kriteerit.** Johdin yhtälön E = kQ : r². · Sain a-kohdassa 8,3 nC ja b-kohdassa 1,1 cm. · Vertasin pallojen kokoa niiden
> etäisyyteen ja kerroin, mihin suuntaan mallin tulos poikkeaa.

## Kysymykset opettajalle

1. Muutetaanko FY6:n palautteissa "mallin arvot kumoavat / vahvistavat" muotoon "mallissa käy toisin / juuri näin", ja
   lisätäänkö johtopäätösten kriteereihin "luvut ovat mallin arvoja"? Suositus: kyllä. Sama kysymys koskee
   todennäköisesti muitakin kursseja.
2. Saako fy6-12:n hiukkasen pienentää, jotta se on oikealla potentiaalilla, ja fy6-13:n eristeen piirtää ilman kenttää
   polarisoitumattomana? Suositus: kyllä; kuvat ennen käyttöönottoa.
3. Piilotetaanko fy6-3:n haalea ominaiskäyrä, kunnes pisteitä on kolme? Suositus: kyllä.
4. Otetaanko avoimet tehtävät fy6-9 ja fy6-10 käyttöön, ja lisätäänkö fy6-10:n mallilaatikkoon lause varauksen
   purkautumisesta? Suositus: fy6-9 kyllä, fy6-10 syventäväksi fy6-13:n jälkeen.

## Korjaukset (2026-12-25, haara claude/sim-fy6)

Testit: `tests/sims/fy6-<n>.json`. "Vanha koodi" = sama testi ajettuna korjausta edeltävää `sim.js`-tiedostoa vastaan (vertailuun tarvitut uudet `simState`-kentät lisätty vanhaan koodiin pelkkää lukemista varten). Kuvaparit ovat kansiossa `fy6-kuvat/` (`-nyt` ja `-uusi`, deviceScaleFactor 2).

### Simulaatiot (`assets/sims/fy6/<id>/sim.js`)

| Kohta | Mitä muuttui | Testi | Vanha koodi | Kuvapari | Tila |
|---|---|---|---|---|---|
| P0 fy6-12: hiukkanen ja tasapotentiaaliviivat | `fy6-12/sim.js`: $U$:n ja $0\,\text{V}$:n tasot, katkoviivat ja $d$-mitta levyjen sisäpinnoilla (levyt piirretään niiden ulkopuolelle); hiukkasen keskipiste lähtee sisäpinnalta ja piirretään levyn päälle; säde 9–10 ja merkki sisällä; `simState.Vkuva, py, r, yU, y0` | piirretty potentiaali = $E_\text{p}/q$ alussa, lennossa ja perillä, protoni ja elektroni, leveä ja puhelin (360 px); tasot sisäpinnoilla; säde 9–10 | hylätty (alkuperäinen koodi 10,7 % ja 8,3 % virhe; ensimmäinen korjaus 1bf650abe9: 9/11 uutta väitettä hylätty, lennon puolivälin kaksi läpäisi) | fy6-12-potentiaali-alussa, -lennossa, -puhelin, -elektroni | korjattu |
| P0 fy6-13: eriste ilman kenttää | `fy6-13/sim.js:134-148`: kun $E = 0$, molekyylit piirretään polarisoitumattomina; `simState.polar` | polar = 0, kun $U_0 = 0$ ja purkamisen jälkeen | hylätty | fy6-13-eriste-ilman-kenttaa | korjattu |
| P1 fy6-3: merkityt pisteet eri langoilta | `fy6-3/sim.js:24-25, 33`: piste kuuluu vain sille langalle ($l$, $A$), jolla se merkittiin | 1,00 m:n langan piste ei näy 2,00 m:n eikä toisen poikkipinnan kuvaajassa | hylätty | fy6-3-merkityt-pisteet | korjattu |
| B 1035–1041 fy6-3: ominaiskäyrä piilossa kolmeen pisteeseen asti | `fy6-3/sim.js:219-226, 61`: haalea käyrä piirretään vasta, kun komponentilla on kolme merkittyä pistettä; `simState.curve` | 2 pistettä: piilossa; 3: näkyy; toinen komponentti ja *Tyhjennä*: piilossa | hylätty (4 väitettä; 5. on tilan tarkistus) | fy6-3-kayra-piilossa | korjattu |
| P1 fy6-5: virtojen desimaalit | `fy6-5/sim.js:152-154`: kankaan $I_1$–$I_3$ kolmella desimaalilla kuten lukemissa | kankaan arvo = lukema | hylätty | fy6-5-virtojen-desimaalit | korjattu |
| P1 fy6-6: kello asetusta vaihdettaessa | `fy6-6/sim.js:37-38`: $U$, $R_1$, $R_2$ tai kytkennän muutos nollaa ajan ja energian | aika ja energia 0 muutoksen jälkeen | hylätty (3 väitettä) | fy6-6-kello-vaihdossa | korjattu |
| P1 fy6-10: lyhyt nuoli | `fy6-10/sim.js:117-118`: nollasta poikkeavan voiman nuoli on vähintään 9 yksikköä; ei uutta tekstiä. Pituus ei ole silloin verrannollinen (käyttöohje sanoo nyt, että hyvin pieni voima piirretään lyhimmän nuolen pituisena) | nuoli näkyy, kun $F > 0$ | hylätty | fy6-10-lyhyt-nuoli | korjattu |
| P1 fy6-10: $r$-akselin nimi puhelimessa | `fy6-10/sim.js:212-214`: kapealla näytöllä akselin nimi nuolenkärjen yläpuolella | nimi ei ole nuolenkärjen päällä (294 px) | hylätty | fy6-10-r-akseli-puhelin | korjattu |
| P1 fy6-11: pallo ja levyt puhelimessa | `fy6-11/sim.js:203-205`: pallon säde 7,5 ja ohuempi reunaviiva kapealla | pallo reunoineen mahtuu levyjen väliin | hylätty | fy6-11-pallo-puhelin | korjattu (pallo on pieni) |
| P1 fy6-11: suuri voima | `fy6-11/sim.js:210-220`: nuolen mittakaava 0,3 → 0,2 yksikköä/µN, pituus enintään 140, kärki pienenee lyhyellä nuolella; `simState.tip` | nuolen kärki pysyy kankaalla | hylätty | fy6-11-suuri-voima | korjattu; pitkä nuoli kulkee yhä levyn ja johdon yli |

### Tekstit (B 1035–1041)

Kuvaparit: fy6-3-palaute, fy6-1-selitys-ja-kriteerit, fy6-10-mallin-oletukset (`-nyt`, `-uusi`), fy6-9-avoin-tehtava ja -puhelin (vain `-uusi`, uusi tehtävä).

Avoimen tehtävän luvut on ajettu simulaatiossa ($R = 0{,}4\,\Omega$): $4{,}5\,\text{V}$: alusta $10\,\%$ $52\,\%$ ($0{,}5\,\text{h}$), alusta $90\,\%$ $97\,\%$ ($0{,}2\,\text{h}$), täynnä $0{,}3\,\text{h}$; $4{,}3\,\text{V}$: $49\,\%$ ($0{,}6\,\text{h}$), alusta $90\,\%$ $99{,}6\,\%$ ($0{,}7\,\text{h}$), täynnä $0{,}8\,\text{h}$.

#### Suomi: palautteiden aloitukset

Vain aloitus muuttui, muu palaute on ennallaan. Paikka: luku, aktiviteetti, vaihtoehto (v).

| NYT | UUSI | Paikat |
|---|---|---|
| Mallin lukemat kumoavat tämän: | Mallissa käy toisin: | fy6-2 ennuste-1 v1, fy6-2 ennuste-1 v3, fy6-2 ennuste-1 v4, fy6-2 ennuste-2 v1, fy6-2 ennuste-2 v3, fy6-2 ennuste-2 v4, fy6-8 ennuste-1 v1, fy6-8 ennuste-2 v1, fy6-10 ennuste-1 v1, fy6-10 ennuste-2 v1, fy6-11 ennuste-1 v1, fy6-11 ennuste-1 v4 |
| Mallin lukemat tukevat tätä: | Mallissa käy juuri näin: | fy6-2 ennuste-1 v2, fy6-2 ennuste-2 v2, fy6-8 ennuste-1 v2, fy6-8 ennuste-2 v3, fy6-10 ennuste-1 v2, fy6-10 ennuste-2 v3, fy6-11 ennuste-1 v2, fy6-11 ennuste-2 v1 |
| Mallin arvot kumoavat tämän: | Mallissa käy toisin: | fy6-3 ennuste-1 v1, fy6-3 ennuste-2 v1, fy6-3 ennuste-2 v4, fy6-4 ennuste-1 v2, fy6-4 ennuste-1 v4, fy6-4 ennuste-2 v1, fy6-4 ennuste-2 v2, fy6-5 ennuste-1 v1, fy6-5 ennuste-2 v4, fy6-6 ennuste-1 v1, fy6-6 ennuste-2 v1, fy6-9 ennuste-1 v1, fy6-12 ennuste-1 v1, fy6-12 ennuste-2 v1, fy6-13 ennuste-1 v1 |
| Mallin arvot tukevat tätä: | Mallissa käy juuri näin: | fy6-3 ennuste-1 v2, fy6-3 ennuste-2 v2, fy6-4 ennuste-1 v1, fy6-4 ennuste-2 v3, fy6-5 ennuste-1 v3, fy6-6 ennuste-1 v2, fy6-6 ennuste-2 v2, fy6-9 ennuste-1 v3, fy6-9 ennuste-2 v3, fy6-12 ennuste-1 v3, fy6-12 ennuste-2 v3, fy6-13 ennuste-1 v2, fy6-13 ennuste-2 v1, fy6-14 ennuste-1 v1, fy6-14 ennuste-2 v1 |
| Mallin lukemat eivät tue tätä: | Mallissa käy toisin: | fy6-5 ennuste-2 v1 |
| Mallin lukemat vahvistavat tämän: | Mallissa käy juuri näin: | fy6-5 ennuste-2 v2 |

#### Suomi: muut tekstit

| Paikka | NYT | UUSI |
|---|---|---|
| fy6-1 exp-2 question.prompt | Mitä kahden lampun mittaus osoittaa virrasta? | Mitä kahden lampun simulaation lukemat osoittavat virrasta? |
| fy6-1 johtopaatos prompt | Selitä mittaustesi avulla, kuluuko sähkövirta lampussa. Käytä sanoja varaus, sähkövirta ja energia, ja kerro, mikä virran suuruuteen vaikutti. | Selitä simulaation lukemien avulla, kuluuko sähkövirta lampussa. Käytä sanoja varaus, sähkövirta ja energia, ja kerro, mikä virran suuruuteen vaikutti. |
| fy6-1 johtopaatos criteria.0 | Vastaus kertoo, että kohtien $A$ ja $B$ läpi kulki joka mittauksessa yhtä suuri varaus, joten virta on sama lampun molemmin puolin. | Vastaus kertoo, että kohtien $A$ ja $B$ läpi kulki simulaation lukemissa joka kerta yhtä suuri varaus, joten virta on sama lampun molemmin puolin. |
| fy6-1 johtopaatos criteria.2 | Vastaus laskee tai mainitsee virran $I = \tfrac{Q}{t}$ jostakin mittauksesta. | Vastaus laskee tai mainitsee virran $I = \tfrac{Q}{t}$ jostakin simulaation lukemasta. |
| fy6-1 reflect prompt | Vertaa ennusteitasi mittauksiin. Muuttuiko käsityksesi siitä, mitä lampussa kuluu? Palaa myös alun taskulamppuun: mikä paristosta kuluu, kun lamppu palaa monta iltaa? | Vertaa ennusteitasi simulaation lukemiin. Muuttuiko käsityksesi siitä, mitä lampussa kuluu? Palaa myös alun taskulamppuun: mikä paristosta kuluu, kun lamppu palaa monta iltaa? |
| fy6-1 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-5 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-6 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-8 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-9 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-9 avoin-1 title | (ei ollut) | Selittääkö malli puhelimen latauksen? |
| fy6-9 avoin-1 prompt | (ei ollut) | Luvun alun puhelimessa varaustaso nousi $10\,\%$:sta noin $50\,\%$:iin puolessa tunnissa, mutta viimeiset kymmenen prosenttia kestivät lähes yhtä kauan.<br>a) Aseta laturin jännitteeksi $4{,}5\,\text{V}$ ja resistanssiksi $0{,}4\,\Omega$. Etsi simulaatiolla, kuinka kauan lataus $10\,\%$:sta noin $50\,\%$:iin kestää ja kuinka kauan $90\,\%$:sta täyteen. Kumpi alun väitteistä toteutuu mallissa?<br>b) Muuta vain laturin jännitettä niin, että viimeiset kymmenen prosenttia kestävät vähintään yhtä kauan kuin lataus $10\,\%$:sta $50\,\%$:iin. Selitä jännitelain avulla, miksi muutos vaikuttaa enemmän latauksen loppuun kuin alkuun.<br>c) Nimeä yksi asia, jossa malli eroaa oikeasta puhelimen laturista. Mitä mittaisit oikeasta puhelimesta, jotta voisit tarkistaa mallin? |
| fy6-9 avoin-1 model | (ei ollut) | a) Kun varaustaso alussa on $10\,\%$, se on $0{,}5\,\text{h}$:n kuluttua $52\,\%$. Kun alku on $90\,\%$, varaustaso on $0{,}2\,\text{h}$:n kuluttua $97\,\%$, ja $0{,}3\,\text{h}$:n kohdalla kenno on täynnä. Ensimmäinen väite toteutuu, toinen ei: viimeiset kymmenen prosenttia kestävät noin $0{,}3\,\text{h}$ eli selvästi vähemmän kuin $0{,}5\,\text{h}$.<br>b) Esimerkiksi jännitteellä $4{,}3\,\text{V}$ lataus $10\,\%$:sta $50\,\%$:iin kestää hieman yli $0{,}6\,\text{h}$ ($0{,}6\,\text{h}$:n kohdalla $49\,\%$), ja viimeiset kymmenen prosenttia kestävät $0{,}7$–$0{,}8\,\text{h}$. Virta on $I = (U_\text{lat} - E) : (R + R_\text{s})$. Lopussa lähdejännite on lähellä $4{,}2\,\text{V}$:a, joten erotus $U_\text{lat} - E$ on pieni: $4{,}5\,\text{V}$:n laturilla se on täydessä kennossa $0{,}3\,\text{V}$ ja $4{,}3\,\text{V}$:n laturilla vain $0{,}1\,\text{V}$. Virta pienenee siis lopussa kolmasosaan. Alussa erotus on suuri, $1{,}02\,\text{V}$ tai $0{,}82\,\text{V}$, joten sama $0{,}2\,\text{V}$:n muutos vaikuttaa vähän.<br>c) Esimerkiksi: malli pitää laturin jännitteen vakiona koko ajan, mutta oikea laturi lataa ensin vakiovirralla ja vasta lopussa vakiojännitteellä. Mallin kennon lähdejännite kasvaa myös tasaisesti, oikean ei. Tarkistusta varten kirjaisin puhelimen varaustason esimerkiksi viiden minuutin välein ja piirtäisin sen ajan funktiona. Simulaation luvut ovat mallin arvoja, joten vasta mittaus kertoo, kuinka hyvin malli kuvaa puhelinta. |
| fy6-9 avoin-1 kriteeri 1 | (ei ollut) | Luin molemmat latausajat simulaatiosta ja vertasin niitä alun väitteisiin. |
| fy6-9 avoin-1 kriteeri 2 | (ei ollut) | Löysin jännitteen, jolla loppu kestää vähintään yhtä kauan. |
| fy6-9 avoin-1 kriteeri 3 | (ei ollut) | Perustelin muutoksen erotuksella $U_\text{lat} - E$. |
| fy6-9 avoin-1 kriteeri 4 | (ei ollut) | Nimesin mallin rajan ja mittauksen, jolla sen voi tarkistaa. |
| fy6-10 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-10 simulaatio, Mallin oletukset | Pallot ovat pieniä verrattuna niiden etäisyyteen, joten mallissa ne ovat pistevarauksia ilmassa, ja niiden varaukset pysyvät paikallaan. Todellisissa palloissa varaus siirtyy lähellä toisiaan hieman pallojen pinnalla influenssin vuoksi, joten aivan lähekkäin voima poikkeaa mallin arvosta. Mallissa ei myöskään ole influenssia: kun toisen pallon varaus on nolla, voimaa ei ole, vaikka todellinen varaukseton metallipallo vetäytyisi varattua palloa kohti. Luvut ovat mallin laskemia arvoja, eivät mittauksia. | Pallot ovat pieniä verrattuna niiden etäisyyteen, joten mallissa ne ovat pistevarauksia ilmassa, ja niiden varaukset pysyvät paikallaan. Todellisissa palloissa varaus siirtyy lähellä toisiaan hieman pallojen pinnalla influenssin vuoksi, joten aivan lähekkäin voima poikkeaa mallin arvosta. Mallissa ei myöskään ole influenssia: kun toisen pallon varaus on nolla, voimaa ei ole, vaikka todellinen varaukseton metallipallo vetäytyisi varattua palloa kohti. Todellisesta näin pienestä pallosta varaus purkautuisi ilmaan jo noin $10\,\text{nC}$:n varauksella. Luvut ovat mallin laskemia arvoja, eivät mittauksia. |
| fy6-11 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-12 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-13 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-14 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |

#### Englanti: palautteiden aloitukset

Vain aloitus muuttui, muu palaute on ennallaan. Paikka: luku, aktiviteetti, vaihtoehto (v).

| NYT | UUSI | Paikat |
|---|---|---|
| The readings of the model refute this: | In the model something else happens: | fy6-2 ennuste-1 v1, fy6-2 ennuste-1 v3, fy6-2 ennuste-1 v4, fy6-2 ennuste-2 v1, fy6-2 ennuste-2 v3, fy6-2 ennuste-2 v4, fy6-8 ennuste-1 v1, fy6-8 ennuste-2 v1, fy6-11 ennuste-1 v1, fy6-11 ennuste-1 v4 |
| The readings of the model support this: | In the model this is just what happens: | fy6-2 ennuste-1 v2, fy6-2 ennuste-2 v2, fy6-8 ennuste-1 v2, fy6-8 ennuste-2 v3, fy6-11 ennuste-1 v2, fy6-11 ennuste-2 v1 |
| The model's values refute this: | In the model something else happens: | fy6-3 ennuste-1 v1, fy6-3 ennuste-2 v1, fy6-3 ennuste-2 v4, fy6-4 ennuste-1 v2, fy6-4 ennuste-1 v4, fy6-4 ennuste-2 v1, fy6-4 ennuste-2 v2 |
| The model's values support this: | In the model this is just what happens: | fy6-3 ennuste-1 v2, fy6-3 ennuste-2 v2, fy6-4 ennuste-1 v1, fy6-4 ennuste-2 v3 |
| The values of the model refute this: | In the model something else happens: | fy6-5 ennuste-1 v1, fy6-5 ennuste-2 v4, fy6-6 ennuste-1 v1, fy6-6 ennuste-2 v1, fy6-9 ennuste-1 v1, fy6-12 ennuste-1 v1, fy6-12 ennuste-2 v1 |
| The values of the model support this: | In the model this is just what happens: | fy6-5 ennuste-1 v3, fy6-6 ennuste-1 v2, fy6-6 ennuste-2 v2, fy6-9 ennuste-1 v3, fy6-9 ennuste-2 v3, fy6-12 ennuste-1 v3, fy6-12 ennuste-2 v3, fy6-13 ennuste-1 v2, fy6-13 ennuste-2 v1, fy6-14 ennuste-1 v1, fy6-14 ennuste-2 v1 |
| The readings of the model do not support this: | In the model something else happens: | fy6-5 ennuste-2 v1 |
| The readings of the model confirm this: | In the model this is just what happens: | fy6-5 ennuste-2 v2 |
| The model's readings disprove this: | In the model something else happens: | fy6-10 ennuste-1 v1, fy6-10 ennuste-2 v1 |
| The model's readings support this: | In the model this is just what happens: | fy6-10 ennuste-1 v2, fy6-10 ennuste-2 v3 |
| The values of the model contradict this: | In the model something else happens: | fy6-13 ennuste-1 v1 |

#### Englanti: muut tekstit

| Paikka | NYT | UUSI |
|---|---|---|
| fy6-1 exp-2 question.prompt | What does the two-lamp measurement show about the current? | What do the simulation readings with two lamps show about the current? |
| fy6-1 johtopaatos prompt | Use your measurements to explain whether electric current is used up in a lamp. Use the words charge, electric current and energy, and tell what affected the size of the current. | Use the simulation readings to explain whether electric current is used up in a lamp. Use the words charge, electric current and energy, and tell what affected the size of the current. |
| fy6-1 johtopaatos criteria.0 | The answer says that an equal charge passed through points $A$ and $B$ in every measurement, so the current is the same on both sides of the lamp. | The answer says that an equal charge passed through points $A$ and $B$ every time in the simulation readings, so the current is the same on both sides of the lamp. |
| fy6-1 johtopaatos criteria.2 | The answer calculates or mentions the current $I = \tfrac{Q}{t}$ from some measurement. | The answer calculates or mentions the current $I = \tfrac{Q}{t}$ from one of the simulation readings. |
| fy6-1 reflect prompt | Compare your predictions with the measurements. Did your idea of what is used up in the lamp change? Also return to the torch at the start: what is used up from the battery when the lamp is lit for many evenings? | Compare your predictions with the simulation readings. Did your idea of what is used up in the lamp change? Also return to the torch at the start: what is used up from the battery when the lamp is lit for many evenings? |
| fy6-1 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |
| fy6-5 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |
| fy6-6 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |
| fy6-8 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |
| fy6-9 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |
| fy6-9 avoin-1 title | (ei ollut) | Does the model explain the charging of a phone? |
| fy6-9 avoin-1 prompt | (ei ollut) | In the phone at the start of the chapter the charge level rose from $10\,\%$ to about $50\,\%$ in half an hour, but the last ten percent took almost as long.<br>a) Set the charger voltage to $4.5\,\text{V}$ and the resistance to $0.4\,\Omega$. Use the simulation to find how long charging takes from $10\,\%$ to about $50\,\%$ and how long from $90\,\%$ to full. Which of the two claims at the start holds in the model?<br>b) Change only the charger voltage so that the last ten percent take at least as long as charging from $10\,\%$ to $50\,\%$. Use the voltage law to explain why the change affects the end of charging more than the start.<br>c) Name one way in which the model differs from a real phone charger. What would you measure on a real phone to check the model? |
| fy6-9 avoin-1 model | (ei ollut) | a) When the charge level at the start is $10\,\%$, it is $52\,\%$ after $0.5\,\text{h}$. When the start is $90\,\%$, the charge level is $97\,\%$ after $0.2\,\text{h}$, and at $0.3\,\text{h}$ the cell is full. The first claim holds and the second does not: the last ten percent take about $0.3\,\text{h}$, which is clearly less than $0.5\,\text{h}$.<br>b) For example, at $4.3\,\text{V}$ charging from $10\,\%$ to $50\,\%$ takes slightly over $0.6\,\text{h}$ ($49\,\%$ at $0.6\,\text{h}$), and the last ten percent take $0.7$–$0.8\,\text{h}$. The current is $I = (U_\text{ch} - E) : (R + R_\text{s})$. At the end the source voltage is close to $4.2\,\text{V}$, so the difference $U_\text{ch} - E$ is small: with a $4.5\,\text{V}$ charger it is $0.3\,\text{V}$ in a full cell, and with a $4.3\,\text{V}$ charger only $0.1\,\text{V}$. So the current at the end falls to a third. At the start the difference is large, $1.02\,\text{V}$ or $0.82\,\text{V}$, so the same change of $0.2\,\text{V}$ has little effect.<br>c) For example: the model keeps the charger voltage constant all the time, but a real charger first charges with a constant current and only at the end with a constant voltage. The source voltage of the cell in the model also grows steadily, which a real one does not. To check the model I would record the charge level of a phone, for example every five minutes, and plot it as a function of time. The numbers of the simulation are values of a model, so only a measurement tells how well the model describes the phone. |
| fy6-9 avoin-1 kriteeri 1 | (ei ollut) | I read both charging times from the simulation and compared them with the claims at the start. |
| fy6-9 avoin-1 kriteeri 2 | (ei ollut) | I found a voltage at which the end takes at least as long. |
| fy6-9 avoin-1 kriteeri 3 | (ei ollut) | I justified the change with the difference $U_\text{ch} - E$. |
| fy6-9 avoin-1 kriteeri 4 | (ei ollut) | I named a limit of the model and a measurement that can check it. |
| fy6-10 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |
| fy6-10 simulaatio, Mallin oletukset | The spheres are small compared with their distance, so in the model they are point charges in air, and their charges stay in place. In real spheres the charge shifts slightly on the surface when they are close together because of induction, so at very short distances the force differs from the model's value. The model also has no induction: when the charge of one sphere is zero, there is no force, although a real uncharged metal sphere would move towards a charged one. The numbers are values calculated by the model, not measurements. | The spheres are small compared with their distance, so in the model they are point charges in air, and their charges stay in place. In real spheres the charge shifts slightly on the surface when they are close together because of induction, so at very short distances the force differs from the model's value. The model also has no induction: when the charge of one sphere is zero, there is no force, although a real uncharged metal sphere would move towards a charged one. A real sphere this small would already discharge into the air at a charge of about $10\,\text{nC}$. The numbers are values calculated by the model, not measurements. |
| fy6-11 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |
| fy6-12 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |
| fy6-13 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |
| fy6-14 johtopaatos, uusi kriteeri | (ei ollut) | The answer says that the numbers are values of a model and not measurements. |

#### Selkosuomi: palautteiden aloitukset

Vain aloitus muuttui, muu palaute on ennallaan. Paikka: luku, aktiviteetti, vaihtoehto (v).

| NYT | UUSI | Paikat |
|---|---|---|
| Mallin lukemat kumoavat tämän: | Mallissa käy toisin: | fy6-2 ennuste-1 v1, fy6-2 ennuste-1 v3, fy6-2 ennuste-1 v4, fy6-2 ennuste-2 v1, fy6-2 ennuste-2 v3, fy6-2 ennuste-2 v4 |
| Mallin lukemat tukevat tätä: | Mallissa käy juuri näin: | fy6-2 ennuste-1 v2, fy6-2 ennuste-2 v2 |
| Mallin arvot kumoavat tämän. | Mallissa käy toisin. | fy6-3 ennuste-1 v1, fy6-3 ennuste-2 v1, fy6-3 ennuste-2 v4, fy6-6 ennuste-1 v1, fy6-6 ennuste-2 v1, fy6-13 ennuste-1 v1 |
| Mallin arvot tukevat tätä. | Mallissa käy juuri näin. | fy6-3 ennuste-1 v2, fy6-3 ennuste-2 v2, fy6-4 ennuste-1 v1, fy6-5 ennuste-1 v3, fy6-6 ennuste-1 v2, fy6-6 ennuste-2 v2, fy6-13 ennuste-1 v2, fy6-13 ennuste-2 v1, fy6-14 ennuste-1 v1, fy6-14 ennuste-2 v1 |
| Mallin arvot kumoavat tämän: | Mallissa käy toisin: | fy6-4 ennuste-1 v2, fy6-4 ennuste-1 v4, fy6-4 ennuste-2 v1, fy6-4 ennuste-2 v2 |
| Mallin arvot tukevat tätä: | Mallissa käy juuri näin: | fy6-4 ennuste-2 v3, fy6-9 ennuste-1 v3, fy6-9 ennuste-2 v3, fy6-12 ennuste-1 v3, fy6-12 ennuste-2 v3 |
| Mallin arvot osoittavat tämän vääräksi. | Mallissa käy toisin. | fy6-5 ennuste-1 v1, fy6-5 ennuste-2 v4 |
| Mallin lukemat eivät tue tätä. | Mallissa käy toisin. | fy6-5 ennuste-2 v1 |
| Mallin lukemat vahvistavat tämän. | Mallissa käy juuri näin. | fy6-5 ennuste-2 v2 |
| Mallin lukemat osoittavat tämän vääräksi. | Mallissa käy toisin. | fy6-8 ennuste-1 v1, fy6-8 ennuste-2 v1 |
| Mallin lukemat tukevat tätä. | Mallissa käy juuri näin. | fy6-8 ennuste-1 v2, fy6-8 ennuste-2 v3, fy6-10 ennuste-1 v2, fy6-10 ennuste-2 v3, fy6-11 ennuste-1 v2, fy6-11 ennuste-2 v1 |
| Mallin lukemat kumoavat tämän. | Mallissa käy toisin. | fy6-10 ennuste-1 v1, fy6-10 ennuste-2 v1, fy6-11 ennuste-1 v1, fy6-11 ennuste-1 v4 |
| Mallin arvot osoittavat tämän vääräksi: | Mallissa käy toisin: | fy6-12 ennuste-1 v1, fy6-12 ennuste-2 v1 |
| Mallin arvot näyttävät, että näin ei käy: | Mallissa käy toisin: | fy6-9 ennuste-1 v1 |

#### Selkosuomi: muut tekstit

| Paikka | NYT | UUSI |
|---|---|---|
| fy6-1 exp-2 question.prompt | Mitä kahden lampun mittaus osoittaa virrasta? | Mitä kahden lampun simulaation lukemat osoittavat virrasta? |
| fy6-1 johtopaatos prompt | Selitä mittaustesi avulla, kuluuko sähkövirta lampussa. Käytä sanoja varaus, sähkövirta ja energia. Kerro myös, mikä vaikutti virran suuruuteen. | Selitä simulaation lukemien avulla, kuluuko sähkövirta lampussa. Käytä sanoja varaus, sähkövirta ja energia. Kerro myös, mikä vaikutti virran suuruuteen. |
| fy6-1 johtopaatos criteria.0 | Vastaus kertoo, että kohtien $A$ ja $B$ läpi kulki joka mittauksessa yhtä suuri varaus. Siksi virta on sama lampun molemmin puolin. | Vastaus kertoo, että kohtien $A$ ja $B$ läpi kulki simulaation lukemissa joka kerta yhtä suuri varaus. Siksi virta on sama lampun molemmin puolin. |
| fy6-1 johtopaatos criteria.2 | Vastaus laskee tai mainitsee virran $I = \tfrac{Q}{t}$ jostakin mittauksesta. | Vastaus laskee tai mainitsee virran $I = \tfrac{Q}{t}$ jostakin simulaation lukemasta. |
| fy6-1 reflect prompt | Vertaa ennusteitasi mittauksiin. Muuttuiko käsityksesi siitä, mitä lampussa kuluu? Palaa myös alun taskulamppuun: mikä paristosta kuluu, kun lamppu palaa monta iltaa? | Vertaa ennusteitasi simulaation lukemiin. Muuttuiko käsityksesi siitä, mitä lampussa kuluu? Palaa myös alun taskulamppuun: mikä paristosta kuluu, kun lamppu palaa monta iltaa? |
| fy6-1 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-5 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-6 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-8 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-9 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-9 avoin-1 title | (ei ollut) | Selittääkö malli puhelimen latauksen? |
| fy6-9 avoin-1 prompt | (ei ollut) | Luvun alussa puhelimen varaustaso nousi puolessa tunnissa $10\,\%$:sta noin $50\,\%$:iin. Viimeiset kymmenen prosenttia kestivät kuitenkin lähes yhtä kauan.<br>a) Aseta laturin jännitteeksi $4{,}5\,\text{V}$ ja resistanssiksi $0{,}4\,\Omega$. Etsi simulaatiolla, kuinka kauan lataus kestää $10\,\%$:sta noin $50\,\%$:iin. Etsi myös, kuinka kauan se kestää $90\,\%$:sta täyteen. Kumpi alun väitteistä toteutuu mallissa?<br>b) Muuta vain laturin jännitettä. Säädä se niin, että viimeiset kymmenen prosenttia kestävät vähintään yhtä kauan kuin lataus $10\,\%$:sta $50\,\%$:iin. Selitä jännitelain avulla, miksi muutos vaikuttaa enemmän latauksen loppuun kuin alkuun.<br>c) Nimeä yksi asia, jossa malli eroaa oikeasta puhelimen laturista. Mitä mittaisit oikeasta puhelimesta, jotta voisit tarkistaa mallin? |
| fy6-9 avoin-1 model | (ei ollut) | a) Kun varaustaso on alussa $10\,\%$, se on $0{,}5\,\text{h}$:n kuluttua $52\,\%$. Kun alku on $90\,\%$, varaustaso on $0{,}2\,\text{h}$:n kuluttua $97\,\%$. Kohdassa $0{,}3\,\text{h}$ kenno on täynnä. Ensimmäinen väite toteutuu, toinen ei. Viimeiset kymmenen prosenttia kestävät noin $0{,}3\,\text{h}$. Se on selvästi vähemmän kuin $0{,}5\,\text{h}$.<br>b) Esimerkiksi jännitteellä $4{,}3\,\text{V}$ lataus $10\,\%$:sta $50\,\%$:iin kestää vähän yli $0{,}6\,\text{h}$ (kohdassa $0{,}6\,\text{h}$ on $49\,\%$). Viimeiset kymmenen prosenttia kestävät $0{,}7$–$0{,}8\,\text{h}$. Virta on $I = (U_\text{lat} - E) : (R + R_\text{s})$. Lopussa lähdejännite on lähellä $4{,}2\,\text{V}$:a, joten erotus $U_\text{lat} - E$ on pieni. Täydessä kennossa se on $4{,}5\,\text{V}$:n laturilla $0{,}3\,\text{V}$ ja $4{,}3\,\text{V}$:n laturilla vain $0{,}1\,\text{V}$. Virta pienenee siis lopussa kolmasosaan. Alussa erotus on suuri, $1{,}02\,\text{V}$ tai $0{,}82\,\text{V}$. Siksi sama $0{,}2\,\text{V}$:n muutos vaikuttaa alussa vähän.<br>c) Esimerkiksi: malli pitää laturin jännitteen koko ajan vakiona. Oikea laturi lataa ensin vakiovirralla ja vasta lopussa vakiojännitteellä. Lisäksi mallin kennon lähdejännite kasvaa tasaisesti, mutta oikean kennon ei. Tarkistaisin mallin näin: kirjaisin puhelimen varaustason esimerkiksi viiden minuutin välein ja piirtäisin sen ajan funktiona. Simulaation luvut ovat mallin arvoja. Vasta mittaus kertoo, kuinka hyvin malli kuvaa puhelinta. |
| fy6-9 avoin-1 kriteeri 1 | (ei ollut) | Luin molemmat latausajat simulaatiosta ja vertasin niitä alun väitteisiin. |
| fy6-9 avoin-1 kriteeri 2 | (ei ollut) | Löysin jännitteen, jolla loppu kestää vähintään yhtä kauan. |
| fy6-9 avoin-1 kriteeri 3 | (ei ollut) | Perustelin muutoksen erotuksella $U_\text{lat} - E$. |
| fy6-9 avoin-1 kriteeri 4 | (ei ollut) | Nimesin mallin rajan ja mittauksen, jolla sen voi tarkistaa. |
| fy6-10 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-10 simulaatio, Mallin oletukset | Pallot ovat pieniä verrattuna niiden etäisyyteen. Siksi ne ovat mallissa pistevarauksia ilmassa, ja niiden varaukset pysyvät paikallaan. Todellisissa palloissa varaus siirtyy lähellä toisiaan hieman pallojen pinnalla influenssin vuoksi. Siksi aivan lähekkäin voima poikkeaa mallin arvosta. Mallissa ei ole influenssia. Kun toisen pallon varaus on nolla, voimaa ei ole. Todellinen varaukseton metallipallo vetäytyisi kuitenkin varattua palloa kohti. Luvut ovat mallin laskemia arvoja, eivät mittauksia. | Pallot ovat pieniä verrattuna niiden etäisyyteen. Siksi ne ovat mallissa pistevarauksia ilmassa, ja niiden varaukset pysyvät paikallaan. Todellisissa palloissa varaus siirtyy lähellä toisiaan hieman pallojen pinnalla influenssin vuoksi. Siksi aivan lähekkäin voima poikkeaa mallin arvosta. Mallissa ei ole influenssia. Kun toisen pallon varaus on nolla, voimaa ei ole. Todellinen varaukseton metallipallo vetäytyisi kuitenkin varattua palloa kohti. Näin pienestä oikeasta pallosta varaus purkautuisi ilmaan jo noin $10\,\text{nC}$:n varauksella. Luvut ovat mallin laskemia arvoja, eivät mittauksia. |
| fy6-11 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-12 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-13 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |
| fy6-14 johtopaatos, uusi kriteeri | (ei ollut) | Vastaus kertoo, että luvut ovat mallin arvoja eivätkä mittauksia. |

### Ennalleen jätetyt ja huomiot

- ”Teoria tukee”, ”Taulukon laskut tukevat”, ”Laskut tukevat” (fy6-7, -15, -16) eivät ole simulaation lukemia, joten niitä ei muutettu. Myös ”näyttävät päinvastaista” ja ”poikkeavat tästä” jäivät.
- ”tukevat tätä” vaihdettiin samoin kuin ”vahvistavat”: päätös nimeää ”kumoavat/vahvistavat”, ja raportin P2-rivi mainitsee myös ”tukee”. Tämä on tulkinta.
- ”mittaus” jäi, kun se tarkoittaa toimintoa tai painiketta (*Mittaa*, *Kirjaa mittaus*, mittauksen kesto).
- fy6-3: käyrä lasketaan komponenttikohtaisesti (langalla mitkä tahansa kolme pistettä). Käyttöliittymän selite ”Vaalea käyrä on komponentin ominaiskäyrä” (`lang/`) ja laskennan selitys eivät kerro kolmen pisteen ehtoa (käyttöohje kertoo), eikä käyttöohje sano, että pisteet ovat lankakohtaisia. Niihin ei koskettu.
- Simulaatioiden esikatselukuvat (`assets/shared/sim-esikatselu/fy6-3, 5, 6, 9–13.webp` ja `manifest.json`) otettiin uudelleen, koska `sim_esikatselu.py check` vaatii sen. Pohjahaarassa on lisäksi 12 muun kurssin vanhentunutta kuvaa; niihin ei koskettu.
- Sisällön muutokset vanhentavat lukujen arvioinnit (inquiry.json muuttui).

#### Käyttöohjeiden lisäykset (koordinaattorin tarkistus)

Vain mainittu virke lisättiin; muu käyttöohje on ennallaan. NYT ja UUSI alkavat lisäystä edeltävästä virkkeestä.

| Paikka | NYT | UUSI |
|---|---|---|
| fy6-3 simulaatio, Käyttöohje (Suomi) | *Tyhjennä kuvaaja* poistaa ne. | *Tyhjennä kuvaaja* poistaa ne. Käyrä tulee näkyviin, kun olet merkinnyt kolme pistettä. |
| fy6-3 simulaatio, Käyttöohje (Selkosuomi) | *Tyhjennä kuvaaja* poistaa ne. | *Tyhjennä kuvaaja* poistaa ne. Käyrä tulee näkyviin, kun olet merkinnyt kolme pistettä. |
| fy6-3 simulaatio, Käyttöohje (Englanti) | *Clear graph* removes them. | *Clear graph* removes them. The curve appears when you have marked three points. |
| fy6-10 simulaatio, Käyttöohje (Suomi) | hyvin pitkä nuoli on katkaistu. | hyvin pitkä nuoli on katkaistu. Hyvin pieni voima piirretään lyhimmän nuolen pituisena. |
| fy6-10 simulaatio, Käyttöohje (Selkosuomi) | Hyvin pitkä nuoli on katkaistu. | Hyvin pitkä nuoli on katkaistu. Hyvin pieni voima piirretään lyhimmän nuolen pituisena. |
| fy6-10 simulaatio, Käyttöohje (Englanti) | a very long arrow is cut short. | a very long arrow is cut short. A very small force is drawn at the length of the shortest arrow. |

## Englanninkielisten palautteiden aloitukset (koordinaattorin yhtenäistys)

NYT "In the model something else happens:" → UUSI "In the model, something different happens:"; NYT "In the model this is just what happens:" → UUSI "This is exactly what happens in the model:". Lauseiden jatko ennallaan; suomi ja selkosuomi ennallaan.

## Jäljellä olevat kehitystarpeet (fy6-12, ei muutosta nyt; koordinaattori 2026-12-25)
- Energiapylväät skaalataan jännitteen U mukaan: pylvään korkeus ei muutu jännitettä vaihdettaessa, vaikka luku muuttuu.
- Kenttäviivojen määrä ei riipu kentänvoimakkuudesta E.
