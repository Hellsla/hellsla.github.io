# FY6: loppuluku opiskelijan silmin (2026-12-23)

Riippumaton luku `main`ista (aa595010). Vain raportti: sivuja tai sisältöä ei ole muutettu. Polut ovat hakemiston
`fysiikkalabra/content/fi/FY6/` alla, ellei toisin sanota.

## Tulos

- **Selitysten fysiikassa ei löytynyt virheitä.** Kaikki 367 tehtävää, 7 koetehtävää ja 4 Sovella-tehtävää on laskettu.
  Laskettu arvo ja monivalinnan avain täsmäävät joka tehtävässä, eikä lähtöarvoja puutu.
- **Tärkein löydös on raja-arvojen pyöristys** (kohta 1): kolmessa tehtävässä arvo on laskettu oikein, mutta pyöristetty
  vastaus ylittää juuri sen rajan, jota tehtävä kysyy.
- Löydöksiä on 7: keskitasoa 1, pieniä 5, epävarmoja 1.

| Vakavuus | Merkitys |
|---|---|
| keskitaso | annettu vastaus ei täytä tehtävän omaa ehtoa, tai opiskelija voi menettää pisteitä |
| pieni | epätarkkuus tai ristiriita, joka ei muuta vastausta |
| epävarma | teksti on oikein, mutta opiskelija voi jäädä jumiin |

## Löydökset

### 1. Keskitaso: kolme raja-arvoa on pyöristetty rajan väärälle puolelle

Sääntö on tiedostossa `docs/physics-guardrails.md:127`: "enintään"-arvo pyöristetään alaspäin ja "vähintään"-arvo ylöspäin.
Luvun 16 tehtävät L2-03, L2-05, L3-03 ja L3-05 noudattavat sitä ja perustelevat sen, nämä kolme eivät.

| Tehtävä | Rivi | Nyt | Ehdotus | Lasku |
|---|---|---|---|---|
| fy6-15-L3-05, suurin $R_\text{e}$, jolla vikavirtasuoja vielä laukeaa | `fy6-15/exercises/solutions.md:279` | $6{,}2\,\text{k}\Omega$ | $6{,}1\,\text{k}\Omega$ | $230\,\text{V} : 7{,}7\,\text{k}\Omega = 29{,}9\,\text{mA}$: suoja **ei** laukea. $230\,\text{V} : 7{,}6\,\text{k}\Omega = 30{,}3\,\text{mA}$: laukeaa |
| fy6-6-L2-03, suurin sallittu jännite | `fy6-6/exercises/solutions.md:79` | $16\,\text{V}$ | $15\,\text{V}$ | $(16\,\text{V})^2 : 1000\,\Omega = 0{,}256\,\text{W}$, yli sallitun $0{,}25\,\text{W}$. $(15\,\text{V})^2 : 1000\,\Omega = 0{,}225\,\text{W}$ |
| fy6-15-L3-04 b, virta, jolla $50\,\text{K}$:n raja tulee vastaan | `fy6-15/exercises/solutions.md:269` | $21\,\text{A}$ | $20\,\text{A}$ | $0{,}2974 \cdot 0{,}40 \cdot 21^2\,\text{K} = 52\,\text{K}$, yli rajan. Virralla $20\,\text{A}$ nousu on $48\,\text{K}$ |

- Perusteluun sopii sama virke kuin luvussa 16: "Raja-arvo pyöristetään alaspäin, jotta raja ei ylity."
- L3-04 on näistä lievin: siinä kysytään virtaa rajalla eikä suurinta sallittua virtaa. Vaihtoehto on antaa vastaus $20{,}5\,\text{A}$.
- **Vastauslaatikko:** fy6-15:n tehtävissä nykyinen avain hyväksyy ehdotetun arvon (6,1 poikkeaa avaimesta 6,167 noin 1 %, toleranssi 2 %;
  20 poikkeaa avaimesta 20,5 noin 2 %, toleranssi 5 %). fy6-6-L2-03:ssa avain 15,8 ja toleranssi 2 % hylkäisivät arvon 15.
  Avain 15,4 ja toleranssi 3 % hyväksyvät arvot 15 ja 15,8, ja arvo 16 jää niiden ulkopuolelle (ero 3,9 %) (`fy6-6/exercises/exercises.json:121–123`).
- Samat vastaukset ovat kieliversioissa: en `fy6-6 …:79`, `fy6-15 …:309` ja `:323`; fi-easy `fy6-6 …:79`, `fy6-15 …:243` ja `:253`.

### 2. Pieni: 7,6 Wh:n laskutapa puuttuu tekstistä

`fy6-9/lesson.md:239` ja kuva `energia`.

- **Nyt:** "Laturi antaa $9{,}0\,\text{Wh}$, ja akkuun varastoituu $7{,}6\,\text{Wh}$, joten hyötysuhde on noin $84\,\%$."
- **Ongelma:** edellisessä kuvassa saman piirin lähdejännite on $3{,}40\,\text{V}$. Sillä opiskelija saa $3{,}40\,\text{V} \cdot 2{,}0\,\text{Ah} =
  6{,}8\,\text{Wh}$ ja hyötysuhteeksi $76\,\%$. Luku $7{,}6\,\text{Wh}$ vastaa keskimääräistä lähdejännitettä $3{,}8\,\text{V}$, jota luku ei mainitse.
- **Ehdotus:** lisätään ennen virkettä: "Latauksen aikana akun lähdejännite kasvaa arvosta $3{,}40\,\text{V}$ arvoon $4{,}20\,\text{V}$ eli on
  keskimäärin $3{,}8\,\text{V}$."
- **Lasku:** $3{,}8\,\text{V} \cdot 2{,}0\,\text{Ah} = 7{,}6\,\text{Wh}$; $7{,}6 : 9{,}0 = 0{,}84$. Kuvan häviöt $1{,}1 + 0{,}3 = 1{,}4\,\text{Wh}$ sopivat tähän.

### 3. Pieni: kuvaajan aika-akselin alusta puuttuu luku 18

Kuva `fy6-16/talo-ex`, tehtävä fy6-16-L2-09 (`fy6-16/exercises/exercises.json:264`), kaikki kieliversiot.

- **Nyt:** akselilla lukee 19, 20, 21 ja 22, mutta alkukohdassa ei ole lukua. Ensimmäisen jakson alku on pääteltävä tehtävätekstistä.
- **Syy:** `scripts/figlib.py:337` ohittaa akselin alkukohdan, ja rivi 344 kirjoittaa siihen luvun vain, kun molemmat akselit alkavat nollasta.
  Kuvan koodissa (`lessons/FY6/fy6-16/figures.py:262` alkaen) 18 on mukana `xticks`-luettelossa, mutta se ei piirry.
- **Ehdotus:** lisätään 18 tämän kuvan koodiin erillisenä tekstinä. `figlib.py` on jaettu tiedosto, joten sitä ei tarvitse muuttaa tämän takia.
- **Lasku:** vastaus on oikein: $(2 + 5 + 7 + 3)\,\text{kWh} \cdot 0{,}16\,\text{€/kWh} = 2{,}72\,\text{€}$.

### 4. Pieni: lamppu palaa kuvissa, joissa virtamittari oikosulkee sen

Kuvat `fy6-2/pick-parallel-lamp` ja `fy6-2/pick-parallel-battery`, tehtävä fy6-2-L1-06 (`fy6-2/exercises/exercises.json:58` ja `:63`).

- **Nyt:** lamppu hehkuu kaikissa neljässä vaihtoehdossa.
- **Ristiriita:** `fy6-2/lesson.md:64` ja `:87` sanovat, että lamppu sammuu, kun virtamittari on sen rinnalla. Myös tehtävän oma palaute puhuu
  oikosulusta, ja kokeen k1 b (2 p) kysyy juuri tätä: oikea vastaus on "Lamppu sammuu".
- **Ehdotus:** piirretään lamppu ilman hehkua kaikkiin neljään kuvaan (`lessons/FY6/fy6-2/figures.py:275`, kolmas argumentti `True` → `False`).
  Jos hehku poistetaan vain kahdesta, kuva paljastaa vastausta.
- **Perustelu:** ideaalisen mittarin resistanssi on lähes nolla, joten lampun jännite $U = RI$ on lähes nolla ja teho samoin.

### 5. Pieni: sähkölaskun pyöristys ei vastaa perustelua

`fy6-7/inquiry.json:259` (en 259, fi-easy 259).

- **Nyt:** "$49{,}86\,\text{€} \approx 50\,\text{€}$; tiedot ovat kolmen merkitsevän numeron tarkkuudella"
- **Ehdotus:** "$49{,}86\,\text{€} \approx 49{,}9\,\text{€}$; tiedot ovat kolmen merkitsevän numeron tarkkuudella"
- **Lasku:** $0{,}180 \cdot 227 + 9{,}00 = 49{,}86$; kolmella merkitsevällä numerolla $49{,}9$. Arvossa 50 on kaksi numeroa.

### 6. Pieni: välitulos ja vastaus näyttävät pyöristyvän eri suuntiin

Opiskelija, joka pyöristää näkyvän välituloksen, saa eri vastauksen kuin ratkaisu.

| Tehtävä | Rivi | Nyt | Ehdotus | Lasku |
|---|---|---|---|---|
| fy6-1-L3-05 b | `fy6-1/exercises/solutions.md:203–204` | $14{,}5\,\text{h}$, vastaus noin $14\,\text{h}$ | välitulos $14{,}46\,\text{h}$ | $v = 1{,}9207 \cdot 10^{-5}\,\text{m/s}$, $t = 52\,065\,\text{s} = 14{,}46\,\text{h}$ |
| fy6-12-L1-01 | `fy6-12/exercises/solutions.md:7–8` | $3{,}845 \cdot 10^{-17}\,\text{J}$, vastaus $3{,}84 \cdot 10^{-17}\,\text{J}$ | välitulos $3{,}8448 \cdot 10^{-17}\,\text{J}$ | $1{,}602 \cdot 240 = 384{,}48$ |

Vastaukset ovat oikein.

### 7. Epävarma: kokeen k2 d vaatii menetelmää, jota luvut eivät näytä

`koe/tasks.json:294` (fy6-k2 d, 4 p): lampun ja vastuksen yhteinen virta etsitään kahdesta ominaiskäyrästä.

- **Missä harjoitellaan:** vain fy6-14-L3-05 b, tason 3 tehtävä. Sen ratkaisu mainitsee kuormasuoran (`fy6-14/exercises/solutions.md:202`), mutta
  sanoja "työpiste" ja "kuormasuora" tai vastaavaa menetelmää ei ole luvuissa 3, 5 ja 14. Koetehtävän `skills`-luettelossa ei ole lukua 14.
- **Miksi epävarma:** jännitelaki ja ominaiskäyrä on opetettu, joten menetelmän voi päätellä. Tyypillinen virhe on käyttää lampulle arvoa
  $20\,\Omega$, ja ratkaisu nimeää sen.
- **Ehdotus:** kuvaehdotus 1 lukuun 3, tai tehtävään vihje "Etsi virta, jolla jännitteiden summa on $6{,}0\,\text{V}$."
- **Lasku:** $18{,}0\,\Omega \cdot I + U_\text{L}(I) = 6{,}0\,\text{V}$ toteutuu taulukosta interpoloiden, kun $I = 189\,\text{mA}$ ja $U_\text{L} = 2{,}6\,\text{V}$ (vastaus oikein).

## Kuvaehdotukset (tärkein ensin)

1. **fy6-3, kohdan "Ominaiskäyrä" loppuun (`fy6-3/lesson.md:86` alkaen).** Vastuksen ja lampun ominaiskäyrät samassa $(I, U)$-koordinaatistossa ja
   pystyviiva yhteisen virran kohdalla; jännitteet $U_R$ ja $U_\text{L}$ on merkitty janoina, joiden summa on lähteen jännite. Luvut eri kuin kokeessa.
   *Miksi:* kohta 7. Kuvasta näkee, miksi lampulle ei voi käyttää yhtä resistanssin arvoa.
2. **fy6-10, "Usean varauksen voimat" (`fy6-10/lesson.md:167`).** Kolme varausta suoralla, keskimmäiseen vaikuttavat kaksi eripituista voimanuolta ja
   niiden summa. *Miksi:* kohdassa ei ole kuvaa, mutta tehtävät L3-01, L3-03 ja L3-04 vaativat suuntien päättelyä juuri näin.
3. **fy6-9, "Miksi lataus hidastuu lopussa" (`fy6-9/lesson.md:91`).** Lähdejännite kasvaa arvosta $3{,}40\,\text{V}$ arvoon $4{,}20\,\text{V}$ ajan
   funktiona, ja samalla aika-akselilla latausvirta pienenee; laturin jännite $4{,}5\,\text{V}$ on vaakaviiva. *Miksi:* virtaa ajava erotus näkyy
   viivojen välinä, ja keskiarvo $3{,}8\,\text{V}$ selittää kohdan 2.
4. **fy6-16, "Johdon ja liitoksen lämpeneminen" (`fy6-16/lesson.md:100`).** Kelalla oleva jatkojohto ($57\,\text{W}$ koko johdon matkalla) ja löystynyt
   liitos ($10\,\text{W}$ herneen kokoisessa kohdassa) rinnakkain. *Miksi:* pienempi teho on vaarallisempi, ja se on vastoin arkikäsitystä.
   Kohdassa ei ole kuvaa, ja tutkimuspolun tehtävä "Selitä jatkojohdon vaara" pyytää selittämään tämän.

## Mitä tarkistettiin

- **Suomi:** kaikki 16 lukua (`lesson.md`, `inquiry.json`, `exercises.json`, `solutions.md`, `exit-ticket.json`), koe ja Sovella.
- **Laskujärjestys:** luvuissa 1–5 ja 7–16 tehtävät luettiin ja laskettiin ennen ratkaisun avaamista. Luvussa 6 vastaukset näkyivät samassa
  tulosteessa kuin tehtävät, ja kokeessa ja Sovellassa pisteytyskriteerit (joissa on tuloksia) näkyivät ennen laskemista. Nämä on laskettu
  itsenäisesti, mutta ei "sokkona".
- **Raja-arvot:** kaikki tehtävät, joissa kysytään suurinta tai pienintä sallittua arvoa, käytiin läpi pyöristyksen suunnan kannalta.
- **Kuvat:** kaikki 180 kuvakoodin kuvaa piirrettiin ja verrattiin tekstiin. Kuvaajista luettavat arvot, napaisuudet ja nuolten suunnat
  täsmäävät kohtia 3 ja 4 lukuun ottamatta.
- **en ja fi-easy, pistokoe:** tehtävien vastaukset, toleranssit ja avaimet sekä kaikkien tekstien vähintään kolminumeroiset luvut verrattiin
  suomeen ohjelmalla. Ristiriitoja ei löytynyt. Kieltä ei luettu (ks. #1876).
- **Jätetty pois**, koska ne on jo kirjattu tai korjattavana: `2026-12-22-fysiikan-tarkistus` (A6, A7, B13, B14, C29, C30, D3) sekä #1766, #1781,
  #1816, #1843, #1847, #1855, #1876 ja #1894.

**Ei tarkistettu:** simulaatioita ei ajettu, rutiineja ei käyty läpi, valokuvia ei verrattu teksteihin eikä julkaistua sivustoa avattu. Kuvat
piirrettiin suoraan kuvakoodista ilman sivun tyylejä, joten asettelua, limityksiä ja leikkautumista ei arvioitu.

## Lasketut tehtävät

Kaikissa laskettu tulos on sama kuin sivuston laskettu arvo tai avain (kohdan 1 kolmessa tehtävässä vain pyöristys on väärä).

- **fy6-1 (23):** L1-01…L1-10, L2-01…L2-08, L3-01…L3-05
- **fy6-2 (23):** L1-01…L1-08, L2-01…L2-10, L3-01…L3-05
- **fy6-3 (24):** L1-01…L1-10, L2-01…L2-09, L3-01…L3-05
- **fy6-4 (22):** L1-01…L1-08, L2-01…L2-09, L3-01…L3-05
- **fy6-5 (21):** L1-01…L1-08, L2-01…L2-08, L3-01…L3-05
- **fy6-6 (22):** L1-01…L1-08, L2-01…L2-09, L3-01…L3-05
- **fy6-7 (25):** L1-01…L1-10, L2-01…L2-10, L3-01…L3-05
- **fy6-8 (22):** L1-01…L1-08, L2-01…L2-09, L3-01…L3-05
- **fy6-9 (23):** L1-01…L1-09, L2-01…L2-09, L3-01…L3-05
- **fy6-10 (25):** L1-01…L1-09, L2-01…L2-11, L3-01…L3-05
- **fy6-11 (23):** L1-01…L1-10, L2-01…L2-08, L3-01…L3-05
- **fy6-12 (22):** L1-01…L1-08, L2-01…L2-09, L3-01…L3-05
- **fy6-13 (25):** L1-01…L1-11, L2-01…L2-09, L3-01…L3-05
- **fy6-14 (22):** L1-01…L1-08, L2-01…L2-09, L3-01…L3-05
- **fy6-15 (23):** L1-01…L1-09, L2-01…L2-09, L3-01…L3-05
- **fy6-16 (22):** L1-01…L1-08, L2-01…L2-09, L3-01…L3-05
- **Koe:** k1 a–j (avaimet); k2 $18\,\Omega$, 8,9 ja $20\,\Omega$, 0,189 A ja 2,6 V; k3 $200\,\Omega$, 13,6 mA, $(13{,}5 \pm 0{,}8)$ mA, 136 ja 74 mW;
  k4 $1{,}38 \cdot 10^{6}$ V/m, $2{,}2 \cdot 10^{-13}$ N, $4{,}0 \cdot 10^{4}$ m/s, $1{,}1 \cdot 10^{19}$ 1/s, 0,21 kg, 1,9 kW; k5 2,1 C, 4,8 J, 255 s, 3,3 ja 7,5 mA, 411 ja 542 s;
  k6 2,24 mN, $5{,}6 \cdot 10^{-6}$ N·m², 25 nC, ero 12 %; k7 51,2 V, 10,2 kWh, 7,6 kWh, 98 A, 114 W, 6,4 kA, 391 A, 610 ja 76 W. Osien pisteet: $20 + 2 \cdot 15 + 20 = 70$.
- **Sovella:** s1 4,60 V ja $1{,}2\,\Omega$ (sovitus 4,598 ja 1,194), 2,0 W, 13 %; s2 2,5 A, 16,7 W, 1,8 A ja 18,7 W, 4,3 A ja 8,6 V; s3 $1{,}8 \cdot 10^{-7}$ N, 13 m/s, 14 %,
  $3{,}2 \cdot 10^{-9}$ N; s4 14,9 J, 6,86 J ja 46,2 %, 26 A, 0,30 A.
