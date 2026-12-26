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

Arkit: `arkki-2-harhaanjohtavat.png`, `arkki-2b-simulaatio.png` (lyijy-ydin). Yhdeksäs löydös (20 kV:n johto kotiin) on kohdassa 1.
Mitään yhdeksästä ei ollut korjattu `main`issa.

| Kuva | Muutos kuvaan | Vaihtoteksti (fi; en ja fi-easy vastaavasti) NYT → UUSI |
| --- | --- | --- |
| fy1-1 simulaatio, lyijy-ydin | protonit ja neutronit sekaisin | ei muutosta |
| fy1-3 `paper-stack` | katkoviiva etureunan yläkulmasta, asteikon nolla pöydän pinnassa | ei muutosta |
| fy1-4 `scatter` | poikkeamajanat näkyvät, ”poikkeama” osoittaa suurimpaan | ”pystysuorat katkoviivat” → ”pystysuorat janat” |
| fy1-6 `light-gates` | portit edestä, valo lähettimestä vastaanottimeen | ei muutosta |
| fy1-7 `displacement` | suurempi kivi, V₂ = 60 ml, erotus 20 ml | ”70 ml … 30 ml” → ”60 ml … 20 ml” |
| fy2-1 `energian-muuttuminen` | sähköenergian nuoli yhtä leveä kuin kaksi muuta yhteensä | loppu: ”Kuva on kaavamainen: valon ja lämpöenergian nuolet ovat yhteensä yhtä leveät kuin sähköenergian nuoli, mutta valon osuus ei ole mittakaavassa.” |
| fy2-5 `hero` | yhtä suuret liekit | ”bensiinin liekki on selvästi suurempi kuin puun” → ”Kummankin vieressä palaa tulimaljassa sama aine.” |
| fy2-6 `plants` | akseli nuolen tilalla, ”lämpö ympäristöön” | paksu viiva on pyörivä akseli, tummat nuolet sähköä |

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
