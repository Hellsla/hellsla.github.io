# FY1 ja FY2: kuvakorjaukset (jono 117.7, 2026-12-26)

Luonnoksia opettajan hyväksyttäviksi: **kuvia ei ole hyväksytty**. Lähde: `docs/audits/2026-12-23-kuvien-fysiikka/FY1-2.md`.
Arkit (NYT / UUSI, 1280 ja 390 px): `arkki-1-virheet.png`. WebP-muokkaukset tekee `webp.py`, arkit `arkit.py`.

## 1. Virheet

### fy2-7 `grid` (Sähköverkko)

Voimalaitos syöttää nyt muuntajaa eikä linjaa sen ohi; voimalinja on yksi virtapiiri, joka roikkuu eristimissä; sähköasemalla on
muuntaja ja kummallakin jännitteellä oma läpivientinsä; ennen kotia on pylväsmuuntaja (tämä on raportin harhaanjohtava löydös).
Sama korjaus on luvun kalvon piirretyssä kuvassa (`kalvo/grid`), jonka vanha paikkaus poistettiin.

| Kieli | Vaihtoteksti NYT | Vaihtoteksti UUSI |
| --- | --- | --- |
| fi | … voimalaitos ja sen muuntaja, kantaverkon voimalinja (jännite 110 kV:sta 400 kV:iin), sähköasema, jakeluverkon pylväät (20 kV) ja koti (0,4 kV, pistorasiassa 230 V). … | … voimalaitos ja muuntaja, joka nostaa jännitteen; kantaverkon voimalinja (110–400 kV); sähköasema, jonka muuntaja laskee jännitteen 20 kV:iin; jakeluverkon pylväät (20 kV); pylväsmuuntaja, joka laskee jännitteen 0,4 kV:iin; ja koti (pistorasiassa 230 V). … |
| en | … power plant and its transformer, national grid power line (voltage from 110 kV to 400 kV), substation, distribution network poles (20 kV) and home (0.4 kV, 230 V at the socket). … | … power plant and a transformer that raises the voltage; national grid power line (110–400 kV); substation, whose transformer lowers the voltage to 20 kV; distribution network poles (20 kV); pole-mounted transformer that lowers the voltage to 0.4 kV; and home (230 V at the socket). … |
| fi-easy | … voimalaitos ja sen muuntaja, kantaverkon voimalinja (jännite 110 kV:sta 400 kV:iin), sähköasema, jakeluverkon pylväät (20 kV) ja koti (0,4 kV, pistorasiassa 230 V). … | … voimalaitos ja muuntaja, joka nostaa jännitettä; kantaverkon voimalinja (110–400 kV); sähköasema, jonka muuntaja laskee jännitteen 20 kV:iin; jakeluverkon pylväät (20 kV); pylväsmuuntaja, joka on pylväässä ja laskee jännitteen 0,4 kV:iin; ja koti (pistorasiassa 230 V). … |

### fy1-4 `kettle` (Esimerkki 1)

Tehtävänannossa on nyt uusi kuva `kettle-data` (vain kuusi mittauspistettä). Entinen kuva `kettle` on ennallaan ja siirtyi
ratkaisun Tulos-vaiheeseen.

| Kieli | NYT | UUSI |
| --- | --- | --- |
| fi, uusi vaihtoteksti | (ei ollut) | Kuvaaja mittakaavassa: vedenkeittimen veden lämpötila T ajan t funktiona. Kuusi mittauspistettä minuutin välein; lämpötila nousee lähes tasaisesti noin 21 °C:sta noin 60 °C:seen. |
| en | (ei ollut) | Graph drawn to scale: the temperature T of the water in a kettle as a function of time t. Six data points, one minute apart; the temperature rises almost steadily from about 21 °C to about 60 °C. |
| fi-easy | (ei ollut) | Kuvaaja mittakaavassa: vedenkeittimen veden lämpötila T ajan t funktiona. Kuusi mittauspistettä minuutin välein. Lämpötila nousee lähes tasaisesti noin 21 asteesta noin 60 asteeseen. |
| fi, Tunnetut ja kysytty | Kuvaajassa on kuusi mittauspistettä, ja sovitettu suora on piirretty silmämääräisesti … | Kuvaajassa on kuusi mittauspistettä, ja niihin sovitetaan suora silmämääräisesti … |
| en | The graph has six data points, and the fitted line has been drawn by eye … | The graph has six data points, and a line is fitted to them by eye … |
| fi-easy | Sovitettu suora on piirretty silmämääräisesti pisteiden joukon keskeltä. | Pisteisiin sovitetaan suora silmämääräisesti pisteiden joukon keskeltä. |

Opettajalle: tekstimuutos tarvitaan, koska suora näkyy nyt vasta Tulos-vaiheessa.

## 2. Harhaanjohtavat

Arkit: isommat uudelleenpiirrot NYT / UUSI `arkki-2c-isot.png`; kaikki tämän kohdan kuvat `arkki-2-harhaanjohtavat.png` ja
`arkki-2b-simulaatio.png` (lyijy-ydin). Yhdeksäs löydös (20 kV:n johto kotiin) on kohdassa 1. Mitään ei ollut korjattu `main`issa.

| Kuva | Mikä johti harhaan | Mitä muutettiin | Kalvot, joilla sama kuva |
| --- | --- | --- | --- |
| fy1-1 simulaatio, lyijy-ydin | protonit ja neutronit näyttivät olevan eri puolilla ydintä | sekaisin | simulaatiokalvosto näyttää simulaation itsensä |
| fy1-3 `paper-stack` | katkoviivan kohta ei ollut pinon korkeus | viiva etureunan yläkulmasta, nolla pöydän pinnassa | ei |
| fy1-4 `scatter` | poikkeama näytti katkoviivalta, ja nimi oli pisteessä, jossa poikkeamaa ei näy | yhtenäiset janat, nimi näkyvän poikkeaman viereen | ei |
| fy1-6 `light-gates` | portit sivulta: valo ei kulkenut putoamisradan poikki, ja kappale näytti osuvan porttiin | portin puoliskot edestä, kumpikin omassa telineessään; putoamisradalla ei ole mitään; nimet porttien vieressä | ei |
| fy1-7 `displacement` | kivi oli tilavuudeksi 30 ml liian pieni | isompi kivi, V₂ 70 → 60 ml, erotus 30 → 20 ml | `kalvo/displacement` (V₂ = 60 ml, V = 20 ml, isompi kivi) |
| fy2-1 `energian-muuttuminen` | lampusta lähtevät nuolet olivat leveämmät kuin tuleva | tuleva nuoli yhtä leveä kuin kaksi lähtevää yhteensä | `kalvo/chain` (sama korjaus nuoliin ja kuvaukseen) |
| fy2-5 avauskuva | liekkien koko antoi vastauksen ennusteeseen | liekit samankokoiset | kalvot näyttävät sivun kuvan |
| fy2-6 `plants` | turbiinin ja generaattorin välissä oli sähkönuoli; ”lämpö” ei kertonut, mihin | akseli paksuna viivana; ”lämpö ympäristöön” viimeisen oranssin nuolen alla | `kalvo/plants` (akseli ja kuvaus; siinä lukee edelleen ”lämpö”) |

Muut näkyvät tekstit ja vaihtotekstit eivät muuttuneet (`paper-stack`, `light-gates`, lyijy-ydin). Muutetut:

| Kuva, kieli | NYT | UUSI |
| --- | --- | --- |
| `scatter`, fi | …pystysuorat katkoviivat näyttävät kunkin pisteen poikkeaman suorasta. | …pystysuorat janat näyttävät kunkin pisteen poikkeaman suorasta. |
| `scatter`, en | …vertical dashed lines show the deviation of each point from the line. | …vertical segments show the deviation of each point from the line. |
| `scatter`, fi-easy | Pystysuorat katkoviivat näyttävät kunkin pisteen poikkeaman suorasta. | Pystysuorat janat näyttävät kunkin pisteen poikkeaman suorasta. |
| `displacement`, kuvan luvut (kaikki kielet) | $V_2 = 70\,\text{ml}$, $= 30\,\text{ml}$ | $V_2 = 60\,\text{ml}$, $= 20\,\text{ml}$ |
| `displacement`, fi ja fi-easy | …vesi nousee oikeassa mittalasissa merkkiin 70 ml. Kiven tilavuus on lukemien erotus, 30 ml eli 30 cm³. | …vesi nousee oikeassa mittalasissa merkkiin 60 ml. Kiven tilavuus on lukemien erotus, 20 ml eli 20 cm³. |
| `displacement`, en | …rises in the right measuring cylinder to the 70 ml mark. The volume of the stone is the difference of the readings, 30 ml, that is, 30 cm³. | …rises in the right measuring cylinder to the 60 ml mark. The volume of the stone is the difference of the readings, 20 ml, that is, 20 cm³. |
| `kalvo/displacement`, fi | …vesi yltää merkkiin 70 ml. · V₂ = 70 ml · V = 30 ml = 30 cm³ | …vesi yltää merkkiin 60 ml. · V₂ = 60 ml · V = 20 ml = 20 cm³ |
| `kalvo/displacement`, en | …the water reaches 70 ml. | …the water reaches 60 ml. |
| `energian-muuttuminen`, fi | Kuva on kaavamainen, nuolten leveys ei ole mittakaavassa. | Kuva on kaavamainen: valon ja lämpöenergian nuolet ovat yhteensä yhtä leveät kuin sähköenergian nuoli, mutta valon osuus ei ole mittakaavassa. |
| `energian-muuttuminen`, en | The picture is schematic, and the widths of the arrows are not to scale. | The picture is schematic: together the arrows for light and thermal energy are as wide as the arrow for electrical energy, but the share of light is not to scale. |
| `energian-muuttuminen`, fi-easy | Kuva on kaavamainen. Nuolten leveys ei ole mittakaavassa. | Kuva on kaavamainen. Valon ja lämpöenergian nuolet ovat yhteensä yhtä leveät kuin sähköenergian nuoli. Valon osuus ei ole mittakaavassa. |
| `kalvo/chain`, fi | Nuolten leveys ei ole mittakaavassa. | Kuva on kaavamainen: valon ja lämpöenergian nuolet ovat yhteensä yhtä leveät kuin sähköenergian nuoli, mutta valon osuus ei ole mittakaavassa. |
| `kalvo/chain`, en | The widths of the arrows are not to scale. | The figure is schematic: the light and thermal energy arrows are together as wide as the electrical energy arrow, but the share of light is not to scale. |
| fy2-5 avauskuva, fi | …kaksi samanlaista vaakaa, joiden lukemat ovat samat. … sama aine: bensiinin liekki on selvästi suurempi kuin puun. | …kaksi samanlaista vaakaa. … sama aine. |
| fy2-5 avauskuva, en | …two identical scales showing the same reading. … the same substance burns in a fire bowl: the petrol's flame is clearly larger than the wood's. | …two identical scales. … the same substance burns in a fire bowl. |
| fy2-5 avauskuva, fi-easy | …Vaa'at näyttävät samaa lukemaa. … Bensiinin liekki on selvästi suurempi kuin puun liekki. | (molemmat virkkeet poistettu) |
| `plants`, näkyvä teksti | lämpö / heat | lämpö ympäristöön / heat to surroundings |
| `plants` ja `kalvo/plants`, fi | …tummat nuolet sähköä, ja… | …paksu viiva laitteen ja generaattorin välissä on pyörivä akseli, tummat nuolet ovat sähköä, ja… |
| `plants`, en (kalvo samoin) | The grey arrows are the energy of the natural resource, the dark arrows are electricity, … | The grey arrows are the energy of the natural resource, the thick line between a device and the generator is a turning shaft, the dark arrows are electricity, … |
| `plants`, fi-easy | Harmaat nuolet ovat luonnonvaran energiaa ja tummat nuolet sähköä. | Harmaat nuolet ovat luonnonvaran energiaa. Paksu viiva laitteen ja generaattorin välissä on akseli, joka pyörii. Tummat nuolet ovat sähköä. |

fy1-7:n vanhoja lukuja 70 ml / 30 ml ei lainata missään muussa tekstissä, tehtävässä tai ratkaisussa. Luvun tutkimuksen kivitehtävä (120 → 190 ml) on eri koe eikä muutu.

## 3. Pienet

Arkki: `arkki-3-pienet.png`, simulaatiot `arkki-3b-simulaatiot.png`.

| Kuva | Muutos | Vaihtotekstin tai tekstin muutos (fi; en ja fi-easy vastaavasti) |
| --- | --- | --- |
| fy1-1 `eclipse` | protuberanssi Kuun takana | — |
| fy1-1 `object-types` | — | ”jokainen askel on kymmenkertainen koko” → ”yksi asteikkoväli tarkoittaa satakertaista kokoa” |
| fy1-1 simulaatio, DNA ja valas | DNA oikeakätinen; vedenpinta ylemmäs | — |
| fy1-2 `tap-bucket` | suihku vedenpintaan asti | — |
| fy1-3 `hero` | — | ”viisarit ovat pysähtyneet hieman eri kohtiin” → ”ovat hieman eri kohdissa” |
| fy1-3 simulaatio | pitkät asteikkoviivat lukujen kohdalle | — |
| fy1-4 `spring-masses` | varapunnukset pöydällä | — |
| fy1-6 `free-fall` | mittatangon luvut viivojen kohdalle (ASETTELU.tsv) | — |
| fy1-6 simulaatio | Tauko pysäyttää tasan näytettyyn kymmenesosaan | — |
| fy1-7 `cylinders-read` | kappale 10 ml:n kokoinen | — |
| fy1-7 `sinker` | koho pois, siima suoraan | koho poistuu tekstistä, ”pisaranmuotoinen” → ”soikea” |
| fy1-7 `gold-bar` | — | ”kultaharkko pöydällä, harkon mitat” → ”kultaharkko, jonka mitat” |
| fy1-8 matka–aika-kuvaaja | valmiiksi luettu piste pois, apuviivat 0,1 m:n välein, pienemmät pisteet (janat näkyvät) | ”Suoralta on luettu piste …” → ”Ajan 5,0 s kohdalla on pystysuora katkoviiva suoralle asti.” |
| fy1-8 `ramp-ball` | kello käy (3 s) | — |
| fy1-8 `hero` | — | ”viisarit ovat pysähtyneet eri kohtiin” → ”ovat eri kohdissa” |
| fy1-8 `setup` | — | ”Asteikko on mittakaavassa: 150 yksikköä …” → ”Mittanauha ja matka s ovat mittakaavassa, auto on piirretty suurempana.” |
| fy1-8 `epavarmuus` | — | ”kun aika on 10 s, se on 2,0 %” pois → ”Sen jälkeen käyrä laskee yhä loivemmin.” |
| fy2-2 `ketju` | kolmas lämpönuoli pois | ”Joka vaiheessa …” → ”Puurosta ja pyöräilystä …” |
| fy2-2 `tikapuut`, `tikapuut-kohteet` | ”teeveden kiehautus” pois salaman viivan tieltä | ”10 TJ:iin” → ”100 TJ:iin” |
| fy2-3 `hero` | — | ”jonka yllä kello” → ”jonka vieressä kello” |
| fy2-5 `lampoarvot` | suure vaaka-akselin alle | — |
| fy2-5 `hero` | — | ”joiden lukemat ovat samat” pois |
| fy2-6 `opt-hydro` | putki altaasta asti | — |
| fy2-6 `opt-fossil` | savu kummastakin piipusta | — |
| fy2-6 `fi-bars` | suure vaaka-akselin alle | — |
| fy2-7 `hero` | kaukolämpöputket yhdistyvät | — |
| fy2-7 `district` | — | ”maan alla” pois |
| fy2-7 `storage` | — | ”putki, jossa vesi virtaa alas” → ”niitä yhdistävä putki, jossa on kone (ympyrä)” |
| fy2-8 simulaatio | lämpömittarin kaikki kolme viivaa | — |
| fy2-8 `greenhouse` | — | ”Nuolten paksuus havainnollistaa suuntaa, ei tarkkoja energioita” → ”Nuolten paksuudet eivät ole mittakaavassa.” |
| fy2-8 `emissions` | suure vaaka-akselin alle | tekstissä ”pylväät ovat kapeita” → ”lyhyitä” (en ”narrow” → ”short”) |

### Jo korjattu `main`issa

- fy2-1: pompun kuvaus Pohdinnassa.
- fy2-3: tuulivoimaloiden määrä vaihtotekstissä (”Useita”) ja simulaation oletusten viittaus taulukkoon.
- fy2-6: `opt-wind`, ”vihreällä maalla”.
- (fy2-7:n eristimet ja fy2-6:n lämmön nuolet korjautuivat kohtien 1 ja 2 mukana.)

### Ei tehty

| Löydös | Syy |
| --- | --- |
| fy1-1 simulaation Magellanin pilvi | vaatii uuden piirroksen |
| fy1-2 `hero` Maa ja FY1-etusivun Saturnus | koristekuva; maalatun planeetan siirto |
| fy1-3 `hero` kuulan paikka | haamukuvallisen kuvan uudelleenmaalaus |
| fy1-5 `two-friends` pyöräilijä jalan | vaatii uuden pyöräilijäpiirroksen |
| fy1-5 simulaation auton paikka | lisäisi selittävää tekstiä (vaatii luvan) |
| fy1-6 `hero` höyhen | astronautin käsi piirrettävä uudelleen |
| fy1-8 rinne ylimmän kirjan läpi | geometria piirrettävä uudelleen kahteen kuvaan |
| fy2-2 `hero` vaihtoteksti | raportissa ”epävarma” |
| fy2-4 sähkömoottorin 25 % | raportissa ”epävarma”; muutos on ratkaisutekstiin (tehtäväsarjan omat katselmoinnit) |
| fy2-6 ydinvoimalan jäähdytystorni | sisältövalinta ja uusi piirros |
| fy2-6 `hero` voimajohtojen päät | pieniä maalattuja pätkiä koristekuvassa |
| FY1-koe (1), FY1-sovella (2), FY2-rutiinit (3 tekstiä) | kokeen, Sovellan ja rutiinien omat katselmointiportit; rutiinien akselikuvien PNG:t (`assets/pics/fy2/rutiini-*.png`) ovat ennallaan |

## 4. Tarkistusraportin P1 ja P2 (117.1, U1–U13; B 910 -korjauksia, koordinaattorin hyväksyttäväksi)

Arkki pienistä kuvamuutoksista: `arkki-4-tarkistus-p2.png`.

| Nro | Paikka | NYT | UUSI |
| --- | --- | --- | --- |
| U1 (P1) | FY2-koe 2 b, fi ja fi-easy (en: Formula) | **Kaava:** $P = \dfrac{E}{t} \Rightarrow t = \dfrac{E}{P}$ | **Kaava:** kaksi tasattua riviä $P = \dfrac{E}{t}$ ja $t = \dfrac{E}{P}$ |
| U2 | fy1-1 `scale-axis`, en | ”Earth” Auringon katkoviivan päällä | ”Earth” vasemmalle (fi ennallaan) |
| U3 | fy2-6 `week`, kaikki | ”ydinvoima” leikkautui alareunasta | kuva 8 yksikköä korkeampi |
| U4 | fy2-7 `grid`, en | ”transformer” kiinni piipussa | 10 yksikköä oikealle |
| U5 | fy1-1 `interactions`, kaikki | kiertorata F-tunnuksen läpi; + ja − sivussa ytimessä ja elektronissa (koordinaattori) | F nuolen alapuolelle; + ja − keskelle |
| U6 | fy2-2 `ketju`, kaikki | nuolten kärjet kauran ja etupyörän päällä | nuolet 10 yksikköä lyhyempiä, peittyneet kohdat piirretty |
| U7 | fy2-4 `grid`, kaikki | ”sähkö”-tausta peitti tulonuolen reunaa | teksti 8 yksikköä alemmas |
| U8 | fy2-3 `bars`, kaikki | koristekatkoviiva näytti mittaviivalta | poistettu |
| U9 | fy2-5 tehtävän palaute, fi ja fi-easy | …eli tuhansia megajoulea. | …eli yli tuhat megajoulea. |
| U9 | sama, en | …that is thousands of megajoules. | …that is over a thousand megajoules. |
| U10 | fy2-8, fi ja fi-easy | aamulla pakkasta $-10\,{}^\circ\text{C}$ | aamulla pakkasta $10\,{}^\circ\text{C}$ |
| U10 | sama, en | a frost of $-10\,{}^\circ\text{C}$ | a frost of $10\,{}^\circ\text{C}$ |
| U11 | fy2-7, en (tehtävä, kuvateksti, ratkaisu) | 16.11.2026 at 10.48 | 16 November 2026 at 10:48 |
| U12 | fy2-7 kuvateksti, fi ja fi-easy | klo 10.48 | klo 10:48 (kuten samassa tehtävässä ja ratkaisussa) |
| U13 | fy2-8, en | ”lifecycle…, ”Today”, ”According…; Calculate the calculated emission (2 kohtaa) | “lifecycle…, “Today”, “According…; Calculate the estimated emission |

Poikkeamat raportista: U12:n ehdotus ”klo 10.48” kaatuu lintiin (desimaalipiste), joten yhtenäistetty muotoon 10:48;
fy2-8-L2-11:n ”klo 10:00” ennallaan. U10 en: raportin lause antaisi eri kaavan kuin suomi (check_i18n), joten ”frost of 10 °C”.

Ei tehty (raportin ”epävarmat”): fy2-7 `district` ”paluuvesi”; beiget laatikot valkoisilla vaihtoehtokorteilla; fy2-7:n
ennustekuvien ”heat loss” (en); akselien desimaalit (fy1-3-L1-03, fy1-8).
FY9, ei muutettu: sama ”⇔”-katkeaminen on tiedostoissa `content/fi/FY9/pankki/fy9-voimat.json:36` ja
`content/en/FY9/pankki/fy9-voimat.json:36`.
