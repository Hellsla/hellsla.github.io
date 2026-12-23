# FY2: loppuluku opiskelijan silmin (2026-12-23)

Riippumaton luku `main`ista. Vain raportti: sivuja tai sisältöä ei ole muutettu. Polut ovat hakemiston
`fysiikkalabra/content/fi/FY2/` alla, ellei toisin sanota.

## Tulos

- **Fysiikan virheitä tai vääriä vastauksia ei löytynyt.** Kaikki 195 tehtävää, 7 koetehtävää ja 2 Sovella-tehtävää on laskettu
  itse ennen ratkaisun katsomista. Jokainen vastaus ja monivalinnan avain täsmää, eikä yhdestäkään tehtävästä puutu lähtöarvoa.
- **Tärkein löydös on väärä lukuviittaus** (kohta 1): opiskelija ohjataan kertaamaan kilowattituntia luvusta, jossa sitä ei ole.
- Löydöksiä on 6: keskitasoa 2, pieniä 4. Samat kohdat ovat myös en- ja fi-easy-versioissa samoilla riveillä.

| Vakavuus | Merkitys |
|---|---|
| keskitaso | opiskelija voi jäädä jumiin tai kertaa väärää lukua |
| pieni | epätarkkuus tai ristiriita, joka ei muuta vastausta |

## Löydökset

### 1. Keskitaso: kilowattitunnin kertaus viittaa väärään lukuun

- **Missä:** `fy2-5/inquiry.json:11` (Muista-rivi) ja `:383` (vihje)
- **Nyt:** "$1\,\text{kWh} = 3{,}6\,\text{MJ}$ (luku *Energian muuntuminen ja yksikkö joule*)"
- **Ehdotus:** "$1\,\text{kWh} = 3{,}6\,\text{MJ}$ (luku *Teho*)". Rivin 11 alkuosa "Energian yksikkö on joule" kuuluu nykyiseen
  lukuun, joten siinä sopii: "Energian yksikkö on joule (luku *Energian muuntuminen ja yksikkö joule*), ja
  $1\,\text{kWh} = 3{,}6\,\text{MJ}$ (luku *Teho*)". Rivin 33 viittaus on oikein.
- **Tarkistus:** luvussa fy2-2 ei ole kertaakaan "kWh" eikä "kilowattitunti". Muunnos opetetaan luvussa fy2-3
  (`fy2-3/lesson.md:100`, tiivistelmä `:196`): $1000\,\text{W} \cdot 3600\,\text{s} = 3{,}6 \cdot 10^{6}\,\text{J} = 3{,}6\,\text{MJ}$.

### 2. Keskitaso: kokeen epävarmuuskohta ohjaa kertaamaan lukua, joka ei opeta epävarmuutta

- **Missä:** `koe/tasks.json:630` (fy2-k4, `links`)
- **Nyt:** `"experiment": "fy2-3"`. Kohdan e epävarmuuspisteet kuuluvat tähän taitoon (`competencies.json:20`), mutta luvussa
  *Teho* ei puhuta epävarmuudesta. Sitä ei opeta mikään FY2:n `lesson.md`.
- **Ehdotus:** `"experiment": "fy1-7"`. Siellä on juuri tarvittava sääntö (`fy1-7/lesson.md:201`, FY1): erotuksen epävarmuus on
  lukemien epävarmuuksien summa. Toinen vaihtoehto on fy1-3, joka on muiden kokeiden käytäntö. Lisää sama luku myös
  tehtävän `skills`-listaan.
- **Liittyy:** epävarmuusvälien vertaaminen puuttuu myös FY1:stä (FY1-raportin kohta 1, PR #1896). Jos se lisätään lukuun
  fy1-3, viittaus kannattaa tehdä sinne.
- **Lasku:** $880 - 860 = 20 < 20 + 20 = 40$ (kWh), joten eroa ei voi pitää todellisena. $880 - 440 = 440 > 40$, joten tämä ero on
  todellinen. Vastaus on oikein.

### 3. Pieni: joulukuun tuotanto voisi epävarmuuden mukaan olla negatiivinen

- **Missä:** `koe/tasks.json:479` (fy2-k4)
- **Nyt:** "Jokainen taulukon lukema on mitattu epävarmuudella $\pm 20\,\text{kWh}$."
- **Ehdotus:** "Kesä-, heinä- ja syyskuun lukemien epävarmuus on $\pm 20\,\text{kWh}$." Epävarmuutta tarvitaan vain kohdassa e,
  joten mikään vastaus ei muutu. Epävarmuuden pienentäminen esimerkiksi arvoon $\pm 5\,\text{kWh}$ ei käy, koska silloin kohdan e
  vastaus kääntyisi ($20 > 10$).
- **Lasku:** joulukuu $15 \pm 20$ antaa välin $-5 \ldots 35\,\text{kWh}$. Tuotettu energia ei voi olla negatiivinen.
- **Huomio:** sama kohta on kirjattu aiemmassa katselmoinnissa pieneksi ja jätetty silloin korjaamatta.

### 4. Pieni: 30 kW ei ole "kymmeniä kertoja" vedenkeittimen teho

- **Missä:** `fy2-3/exercises/solutions.md:158` (L1-08, Järkevyys)
- **Nyt:** "Teho on kymmeniä kertoja vedenkeittimen teho"
- **Ehdotus:** "Teho on noin 15-kertainen vedenkeittimen tehoon ($2\,\text{kW}$) verrattuna"
- **Lasku:** luvun keitin on $2000\,\text{W}$, ja $30\,\text{kW} : 2{,}0\,\text{kW} = 15$.

### 5. Pieni: palaute kehottaa vertaamaan pylväitä, mutta kohdassa on taulukko

- **Missä:** `fy2-6/inquiry.json:57` ja `:68` (ennuste-1, kaksi palautetta)
- **Nyt:** "Vertaa pylväitä Tutki-vaiheen taulukossa." ja "Vertaa pylväitä Tutki-vaiheessa."
- **Ehdotus:** "Vertaa lukuja Tutki-vaiheen taulukossa." molempiin
- **Tarkistus:** Tutki-vaiheen `data-fi` (`:78`) on taulukko ilman kuvaa. Pylväskuva `fi-bars` on teoriaosassa
  (`fy2-6/lesson.md:110`). Saman kysymyksen kaksi muuta palautetta puhuvat luvuista oikein.
- **Huomio:** kohta on mainittu PR:n #1767 katselmointimuistiinpanoissa, mutta PR ei muuta tekstiä.

### 6. Pieni: palautteen vertaus akkuun on epäselvä

- **Missä:** `fy2-2/exercises/exercises.json:163` (L1-12, ensimmäinen väärä vaihtoehto)
- **Nyt:** "Päivän ruoka ei vastaa edes yhtä pientä akkua."
- **Ehdotus:** "Se on vähemmän kuin puhelimen akun energia ($54\,\text{kJ}$), joten tulos on aivan liian pieni päivän ruoaksi."
- **Miksi:** nykyinen lause kuulostaa väitteeltä oikeasta ruokamäärästä, vaikka se koskee väärää tulosta.
- **Lasku:** $2000\,\text{cal} \cdot 4{,}19\,\text{J/cal} \approx 8{,}4\,\text{kJ}$, ja puhelimen akku on tehtävässä L1-01 $54\,\text{kJ}$.
  Oikea tulos on $8{,}4\,\text{MJ}$.

## Kuvaehdotukset (tärkein ensin)

1. **fy2-6, `lesson.md:163` jälkeen.** Tuulivoimalan teho ajan funktiona: vaihteleva käyrä, katkoviiva nimellisteholla
   $5\,\text{MW}$ ja vaakaviiva keskiteholla noin $1{,}6\,\text{MW}$. Käyrän alle ja keskitehon viivan alle jäävät pinta-alat ovat yhtä
   suuret. *Miksi:* nimellis- ja keskitehon ero on luvun vaikein asia ja toistuu esimerkissä, tehtävissä ja kokeessa (k4 c ja d,
   k6), mutta siitä ei ole kuvaa.
2. **fy2-7, `lesson.md:31` jälkeen.** Kaksi voimalinjaa, jotka siirtävät saman tehon: matala jännite, paksu virtanuoli ja paljon
   lämpöä; korkea jännite, ohut virtanuoli ja vähän lämpöä. *Miksi:* opiskelija ei ole vielä opiskellut sähköoppia, ja koko
   perustelu on nyt pelkkää tekstiä.
3. **fy2-6, `inquiry.json:138` (`data-viikko`).** Viikon pinottu pylväskuva: ydinvoima, tuulivoima ja muulla tuotannolla katettava
   osuus kulutukseen asti. *Miksi:* säätövoiman tarve näkyy pylväiden puuttuvana osana: torstaina
   $13{,}1 - 4{,}3 - 0{,}4 = 8{,}4\,\text{GW}$, maanantaina vain $11{,}3 - 4{,}3 - 6{,}4 = 0{,}6\,\text{GW}$. Taulukosta saman joutuu laskemaan rivi
   kerrallaan. Kuva kuuluu ratkaisuun tai palautteeseen, koska torstain erotus on tehtävän vastaus.
4. **fy2-3, `lesson.md:108` jälkeen.** Kaksi suorakulmiota $(t, P)$-koordinaatistossa: $2\,\text{kW}$ puolen tunnin ajan ja $0{,}1\,\text{kW}$
   kymmenen tunnin ajan. Kummankin pinta-ala on $1\,\text{kWh}$. *Miksi:* tehon ja energian sekoittaminen on luvun yleisin virhe, ja
   kuva näyttää, että pienikin teho kuluttaa paljon pitkässä ajassa.
5. **fy2-8, `lesson.md:33` jälkeen.** Ilmakehän hiilidioksidipitoisuus ajan funktiona noin vuodesta 1960 vuoteen 2020 ja katkoviiva
   esiteollisella tasolla $280\,\text{ppm}$. *Miksi:* luku kertoo pitoisuuden kasvusta vain sanoin, ja tehtävissä luvut ovat taulukkona.
   Jyrkkenevän käyrän näkee kuvasta heti. Kuvassa ei saa näkyä vuoden 2040 ennustetta, joka on tehtävän L3-04 vastaus.

## Mitä tarkistettiin

- **Suomi:** kaikki 8 lukua (`lesson.md`, `inquiry.json`, `exercises.json`, `solutions.md`, `exit-ticket.json`), koe, Sovella ja
  9 rutiinipohjaa (28 muunnelmaa: kaavat, lukualueet, testiarvot ja virhepalautteet).
- **Kuvat:** oppituntien ja tehtävien kuvat piirrettiin kuvakoodista. Mittasuhteita, pylväitä ja nuolia verrattiin tekstiin;
  kuvien nimilaput ja luvut luettiin lähdekoodista ja kuvateksteistä. Ristiriitoja ei löytynyt tunnettujen lisäksi.
- **en ja fi-easy, pistokoe:** vastaukset, toleranssit, avaimet ja kaikki tekstien luvut verrattiin suomeen ohjelmallisesti.
  Erot olivat vain merkintätapoja (päivämäärät, kellonajat, "per 100 g") tai selityslisäyksiä. Kieltä ei luettu
  kokonaan (ks. #1873).
- **Jätetty pois**, koska ne ovat jo tiedossa tai korjattavina: `2026-12-22-fysiikan-tarkistus` sekä PR:t #1767, #1815, #1836,
  #1837, #1849, #1873 ja #1899.

**Ei tarkistettu:** simulaatioita ei ajettu, rutiinien arvottuja lukuja ei käyty läpi yksitellen, linkitettyjä lähdesivuja ei avattu,
eikä sivujen asettelua valmiilla sivustolla arvioitu.

## Lasketut tehtävät

Kaikissa oma tulos on sama kuin sivuston vastaus toleranssin rajoissa. Sanallisissa ja monivalintatehtävissä tarkistettiin avain ja
perustelu.

- **fy2-1 (24):** L1-01…L1-11, L2-01…L2-08, L3-01…L3-05
- **fy2-2 (24):** L1-01…L1-12, L2-01…L2-07, L3-01…L3-05
- **fy2-3 (25):** L1-01…L1-10, L2-01…L2-09, L3-01…L3-06
- **fy2-4 (23):** L1-01…L1-09, L2-01…L2-09, L3-01…L3-05
- **fy2-5 (24):** L1-01…L1-10, L2-01…L2-09, L3-01…L3-05
- **fy2-6 (23):** L1-01…L1-08, L2-01…L2-10, L3-01…L3-05
- **fy2-7 (25):** L1-01…L1-09, L2-01…L2-11, L3-01…L3-05
- **fy2-8 (27):** L1-01…L1-09, L2-01…L2-12, L3-01…L3-06
- **Koe:** k1 (avaimet); k2 38,4 kWh, 42,7 kWh, 3,88 h ja 5,12 €; k3 4480 kg ja 1690 kg sekä 8540 kg ja 5330 kg; k4 5325 kWh, 35,5 %,
  0,61 kW ja 10 %; k5 175,2 GWh ja 8200; k6 41 % ja 8 %, 3500 MW, 70 GWh ja 4600, 24 TWh ja 35 TWh; k7 2,16 MJ, 4,8 ja 2,67 h.
  Pisteet yhteensä 70.
- **Sovella:** s1, kaikki kohdat; s2 on avoin lähdetehtävä, jonka malliesimerkin luvut laskettiin: 33 kg, 2460 kg, 1,3 % ja 21–168 kg.
