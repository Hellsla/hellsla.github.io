# Lähdetarkistus D10, C5, C13, C14 ja lisäkohdat (22.12.2026)

Sisältötiedostoja ei muutettu. Rivit ovat `main`in (7e5d5c68) tiedostoissa `fysiikkalabra/content/` (muut polut mainittu erikseen).
Lähteet on luettu 22.12.2026, ellei toisin sanota. **Tulos "ei varmistettu" tarkoittaa, että ensisijaista tai virallista
lähdettä ei päästy lukemaan.** Se ei kerro, että luku olisi väärä. Hakutulosten tiivistelmiä ei ole käytetty näyttönä.

## Yhteenveto

| Kohta | Tulos |
|---|---|
| Kuun säteily 1,4 mSv/vrk (TSC) | **pitää** (alkuperäinen artikkeli luettu) |
| BIPM 25 µg (FY1) | **pitää** |
| Ilmatieteen laitoksen R/1350 (FY7) | **pitää** |
| Puoliintumisajat (FY8) | **pitävät** (BIPM/DDEP), paitsi Am-241 432 a (**korjattava**, C38, PR #1752); vapaa neutroni ja Ba-137m ei varmistettu |
| C13 (920 → 922 kJ) | **korjattava** (laskettu; PR #1769) |
| C14 (7,6 → 7,61) | **korjattava** (laskettu; PR #1769) |
| C5 (puun ja turpeen → polttopuun ja turpeen) | sanamuoto **korjattava** (PR #1767); lämpöarvot ei varmistettu |
| Kotitalouden 4380 kWh (FY2) | lasku pitää; "tavallinen / kerrostaloasunto" **korjattava** (PR #1767); "suuri asunto" ei varmistettu |
| ITER: aikataulu, Q, teho, plasmavirta (FY14) | **ei varmistettu** |
| Helion (FY14) | **ei varmistettu** |
| JPL 143,05 AU (FY1), Tilastokeskus 18 snt/kWh ja muut Tilastokeskuksen luvut (FY2), jääpeite (FY3), MAFY-arvot | **ei varmistettu** |

## Isännät, joita ei päästy lukemaan

`iter.org` (403 kaikille automaattisille hauille), `helionenergy.com`, `businesswire.com`, `stat.fi`, `pxdata.stat.fi`,
`ssd.jpl.nasa.gov`, `nsidc.org`, `noaadata.apps.nsidc.org`, `mafytaulukot.fi`, `usiter.org`, `iaea.org`,
`nds.iaea.org`, `nndc.bnl.gov`, `pdg.lbl.gov`, `lnhb.fr`, `fusionforenergy.europa.eu` (ympäristön verkkorajaus).
Osa `pmc.ncbi.nlm.nih.gov`-artikkeleista antoi reCAPTCHA-sivun, jota ei yritetty ohittaa.
Jos nämä halutaan tarkistaa, isännät pitää sallia ympäristön verkkoasetuksissa tai opettajan pitää avata sivut itse.

## 1. Kuun säteilyarvo 1,4 mSv/vrk: pitää

- Tiedosto: `fysiikkalabra/jaksot/transatlantic/lessons/lesson-02.json:206, 306` (vain en); lähdemaininta `:1045`.
- Nykyinen teksti: "about $1.4\,\text{mSv/day}$" / "the Moon's surface gets about $1.4\,\text{mSv/day}$".
- Lähde: Zhang S., Wimmer-Schweingruber R. F. ym., *First measurements of the radiation dose on the lunar surface*,
  Science Advances 6 (2020), DOI 10.1126/sciadv.aaz1334, julkaistu 25.9.2020. Koko teksti:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7518862/
- Lähde sanoo: "LND measured an average dose equivalent of 1369 μSv/day on the surface of the Moon."
- Rajaus lähteestä: 1369 µSv/vrk on galaktisen kosmisen säteilyn **varattujen hiukkasten** ekvivalenttiannos
  (57,1 ± 10,6 µSv/h) auringon aktiivisuusminimissä 2019; neutraalit hiukkaset (23 ± 8 % piihin absorboituneesta
  annoksesta) eivät sisälly siihen.
- Ehdotus (en): arvo pidetään. Rivin 216 huomautus "The dose rates are indicative only …" koskee koko taulukkoa (myös
  Maan ja Marsin lukua), joten sitä ei tarvitse poistaa Kuun arvon takia. B 338:ssa opettaja päätti pitää merkinnän,
  koska artikkelia ei saatu luettua; nyt se on luettu, joten päätöksen voi halutessaan avata uudelleen.
  Työjonon 71.1 PR 2.5:n muistutuksen ehto (arvo vahvistuu) täyttyy.
- Rivin 202 (Maa 0,016) ja 210 (Mars 0,64) arvoja ei tarkistettu (eivät kuuluneet tähän työhön).

## 2. BIPM 25 µg: pitää

- `fi/FY1/fy1-2/exercises/solutions.md:229, 251, 268`; `fi-easy` samat rivit; `en` 245, 269, 286.
- Teksti: kansallisten ja kansainvälisen vertailukappaleen ero oli 1989–1991 mediaaniltaan noin 25 µg.
- Lähde: BIPM, https://www.bipm.org/en/history-si/kilogram (sivulla ei päiväystä).
- Lähde sanoo: "… the third verification carried out from 1989 to 1991, the median difference being about
  25 micrograms for the set of original prototypes sanctioned by the 1st CGPM (1889)."
- Ehdotus: ei muutosta. (Lähde rajaa luvun vuonna 1889 hyväksyttyihin alkuperäisiin kappaleisiin; lukiotekstiin
  nykyinen muoto riittää.)

## 3. Ilmatieteen laitoksen R/1350: pitää

- `fi`, `fi-easy` `FY7/fy7-2/exercises/solutions.md:257, 267, 269`; `en` 275, 295, 297.
- Lähde: Ilmatieteen laitos, https://www.ilmatieteenlaitos.fi/avaruussaatiedotuksen-tulkintaohje (ei päiväystä).
- Lähde sanoo: "Jos R-luvun haluaa tulkita nanotesloina sekunnissa (nT/s), se on jaettava luvulla 1350." ja
  "Aurinkotuulen tyypillinen nopeus on 300–400 km/s."
- Ehdotus: ei muutosta.

## 4. FY8:n puoliintumisajat

Lähde: BIPM, *Monographie BIPM-5, Table of Radionuclides* (DDEP:n arvioinnit), osat 1–7 (2004–2013), PDF:t
bipm.org-sivustolta, esim. https://www.bipm.org/utils/common/pdf/monographieRI/Monographie_BIPM-5_Tables_Vol7.pdf.
Suluissa epävarmuus viimeisissä numeroissa.

| Nuklidi | Sivustolla | DDEP | Osa | Tulos |
|---|---|---|---|---|
| C-11 | 20,4 min | 20,370(29) min | 1 | pitää |
| C-14 | 5700 a | 5700(30) a | 7 | pitää |
| F-18 | 110 min; 109,8 min (koe) | 1,8288(3) h = 109,73 min | 1 | pitää; 109,8 poikkeaa 0,07 min (toinen arviointi), ei muutosta |
| K-40 | 1,25·10⁹ a | 1,2504(30)·10⁹ a | 5 | pitää |
| Co-60 | 5,27 a | 5,2710(8) a | 3 | pitää |
| Sr-90 | 28,8 a | 28,80(7) a | 3 | pitää |
| Tc-99m | 6,01 h | 6,0067(10) h | 1 | pitää |
| I-131 | 8,02 d (yhdessä kohdassa 8,025) | 8,0233(19) d | 1 | pitää |
| Cs-137 | 30,1 a (tehtävissä myös 30 a) | 30,05(8) a | 3 | pitää |
| Po-210 | 138 d | 138,3763(17) d | 4 | pitää |
| Rn-222 | 3,82 d | 3,8232(8) d | 4 | pitää |
| Ra-226 | 1600 a | 1600(7) a | 2, 4 | pitää |
| U-235 | 7,04·10⁸ a | 704(1)·10⁶ a | 4 | pitää |
| U-238 | 4,47·10⁹ a | 4,468(5)·10⁹ a | 3, 5 | pitää |
| Pu-238 | 87,7 a | 87,74(3) a | 7 | pitää |
| Pu-239 | 24 100 a | 24 100(11) a | 7 | pitää |
| Am-241 | 432 a (`FY8/fy8-14`), 433 a (`fy8-9`) | 432,6(6) a | 5 | **korjattava** 432 → 433 |
| vapaa neutroni | 609 s / 878,4 s | ei luettu (PDG) | – | ei varmistettu |
| Ba-137m | 2,55 min | ei löytynyt haetuista riveistä | – | ei varmistettu |

- Am-241: `fi/FY8/fy8-14/lesson.md:111`, `exercises/exercises.json:39`, `exercises/solutions.md:70, 80`.
  Ehdotus: fi "Amerikium-241:n puoliintumisaika on $433\,\text{a}$"; fi-easy sama; en "The half-life of americium-241
  is $433\,\text{a}$". PR #1752 korjaa jo tehtävän kolmella kielellä; **luvun tekstin virkkeeseen (`lesson.md:111`, 432 a) se ei koske**, ellei sitä
  korjata (CLAUDE.md:n P9 sallii pienen eron 432 a, joten tämä on opettajan valinta).
- `fy8-9/lesson.md` nimeää lähteeksi NNDC NuDat 3:n. Sitä ei voitu lukea; taulukon arvot sopivat DDEP:n arvoihin
  kolmen merkitsevän numeron tarkkuudella (paitsi Ba-137m, ei varmistettu).

## 5. C13: 920 kJ → 922 kJ: korjattava

- `FY3/koe/solutions.md:215` ja `tasks.json:511` (fi, en, fi-easy).
- Nykyinen: "noin $920\,\text{kJ}$ … kolmella merkitsevällä numerolla".
- Lähde: ei ulkoista; laskettu: 2,09·1,20·8,0 + 333·1,20 + 4,19·1,20·100 = 922,46 kJ. 920 on kahden numeron muoto.
- Ehdotus (avoin PR #1769 tekee tämän kolmella kielellä): fi ja fi-easy "Lumi ja vesi saavat energiaa $922\,\text{kJ}$."; en "The snow and the
  water receive $922\,\text{kJ}$ of energy."; kriteeri $Q \approx 922\,\text{kJ}$.

## 6. C14: 7,6 · 60 s ≈ 457 s: korjattava

- `FY3/koe/solutions.md:413` ja `tasks.json:872` (fi, en, fi-easy).
- Laskettu: 7,6 · 60 = 456 s, ei 457 s. 7,61 · 60 = 456,6 ≈ 457 s; Q = 277 W · 456,6 s ≈ 126 000 J (vastaus ei muutu).
- Ehdotus (avoin PR #1769): fi, fi-easy "$\Delta t = 7{,}61 \cdot 60\,\text{s} \approx 457\,\text{s}$"; en
  "$\Delta t = 7.61 \cdot 60\,\text{s} \approx 457\,\text{s}$". Tarkista samalla, että d-kohdan "Annettu: 7,6 min" ja
  muunnosrivin 7,61 min eivät näytä ristiriitaisilta (esim. "$\approx 7{,}6\,\text{min}$").

## 7. C5: puun ja turpeen lämpöarvot

- `fi`, `en`, `fi-easy` `FY2/fy2-5/inquiry.json:114`.
- Nykyinen: "puun ja turpeen vain 10–15 MJ/kg".
- Sisäinen tarkistus: saman luvun taulukossa polttopuu (ilmakuiva) 15 ja jyrsinturve 10 MJ/kg, ja teksti sanoo kuivan
  puun arvon olevan suurempi. "Puun" on siis liian yleinen.
- Lähde arvoille: luvussa mainittu Tilastokeskuksen *Polttoaineluokitus* (2017) ja MAFY: **ei luettu**.
- Ehdotus (avoin PR #1767 tekee tämän kolmella kielellä): fi, fi-easy "polttopuun ja turpeen vain $10$–$15\,\text{MJ/kg}$"; en "and those of
  firewood and peat only $10$–$15\,\text{MJ/kg}$".

## 8. FY2: kotitalouden 4380 kWh

- `FY2/fy2-7/exercises/solutions.md` (fi 381–385, fi-easy 382–386, en 407–411), `exercises.json:374–418`.
- Lasku: 0,5 kW · 8760 h = 4380 kWh: pitää.
- Lähde: Motiva, https://www.motiva.fi/kodin-sahkonkaytto-sahkosopimukset-ja-kulutuksen-ohjaus/ (ei päiväystä).
- Lähde sanoo (esimerkki): "Asunnon koko 50 m², kaukolämmitys, 1 asukas, kokonaiskulutus 3 100 kWh/vuosi", josta
  kylpyhuoneen lattialämmitys 1 100 kWh ja sähkökiuas 350 kWh.
- Tulos: 4380 kWh on selvästi enemmän kuin Motivan yhden asukkaan kerrostaloesimerkki, varsinkin kun tehtävä rajaa
  sähkölämmityksen pois. "Kerrostaloasunto" ja "sopii tavalliseen asuntoon" (en "suits an ordinary flat") ovat
  **korjattavia**. Sivu ei anna lukua suurelle kerrostaloasunnolle, joten "suuri asunto" (päätös D7, PR #1767) on
  **ei varmistettu**.
- Ehdotus: PR #1767:n muotoilu kelpaa (fi, fi-easy "sopii suureen asuntoon", en "suits a large flat"). Jos halutaan
  lähteeseen sidottu muoto: fi "Sähkölaitteiden keskiteho $0{,}5\,\text{kW}$ on kerrostaloasunnolle suuri arvio."
  fi-easy "$0{,}5\,\text{kW}$ on kerrostaloasunnolle suuri arvio." en "A mean power of $0.5\,\text{kW}$ is a high
  estimate for a flat."

## 9. FY14: ITERin luvut (vain en): ei varmistettu

`iter.org` hylkää automaattiset haut (403), eikä muuta virallista lähdettä päästy lukemaan. Mitään näistä ei ole todettu
oikeaksi eikä vääräksi. Polut `en/units/fy14-<jakso>/`.

| Väite | Kohdat (`unit.md`; lisäksi `inquiry.json`) |
|---|---|
| Tutkimuskäyttö alkaa 2034 (2024 baseline) | big-machines:99, fr-cadarache:31, iter-media:15, 65, iter-project:30, 35, 118, iter-video:21, 42, 56; inquiry: fr-lire, iter-media, iter-project, iter-video |
| D–T-käyttö 2039 | big-machines:99, 121, fusion-debate:149, fusion-society:20, fusion-timeline:40, 52, iter-media:16, 65, iter-project:33, 35, 118, iter-video:21, 56 |
| Q = 10, 500 MW fuusiotehoa / 50 MW lämmitystä, pulssi 400–600 s | inside-iter:34, 95, 137, 141, 148, fusion-debate:153, iter-media:29, iter-video:24, 26, 57, plasma:201 |
| Plasmavirta 15 MA (300–500 s) | inside-iter:13, tokamak-stellarator:41, 55 |
| Sähköntarve 110–620 MW; "over 300 MW" | inside-iter:44, 75, fusion-debate:153; inquiry: inside-iter:99, 162, fusion-society:39 |
| Massa 23 000 t, kustannukset 5,9 / 18–22 mrd €, 6/9 moduulia 7/2026 | iter-video:16, 26, fusion-debate:149, iter-project/inquiry.json:370, fr-lire/inquiry.json:204 |

Huomioita tekstistä (ei lähdelöydöksiä): pulssin pituus on yhdessä jaksossa "400–600 s" (inside-iter) ja toisessa
"300–500 s" (tokamak-stellarator, induktiivinen ajo 15 MA:lla). Nämä kannattaa verrata iter.orgiin samalla kertaa.
Korjausehdotusta ei anneta ilman lähdettä.

## 10. FY14: Helion (vain en): ei varmistettu

- `en/units/fy14-confinement-concepts/unit.md:105`: "**Helion** (USA) compresses rings of plasma in short pulses. In 2023
  it agreed to sell electricity to Microsoft from 2028."
- `…/inquiry.json:139, 153` (luokittelu "company claim"; "no fusion device has yet produced net electricity").
- `fysiikkalabra/assets/units/fy14/data/facilities.json:1968`: "… plans a 50 MW plant for Microsoft by 2028. Its 2024
  net-electricity target was not met …".
- Lähteet, joita ei päästy lukemaan: helionenergy.com ja Business Wiren tiedote 13.2.2026 (facilities.jsonin lähde).
  Vuoden 2023 sopimuksesta löytyi haulla vain lehtijuttuja, joita ei luettu eikä käytetä näyttönä.
- PR #1746 (luonnos, ei yhdistetty) muuttaa `facilities.json`in muotoon "the original target year was 2028". Sille
  muutokselle ei tässä tarkistuksessa saatu lähdettä. Jaksoon `confinement-concepts` PR #1746 ei koske.
- Korjausehdotusta ei anneta.

## 11. Muut D10-kohdat: ei varmistettu

| Kohta | Tiedosto:rivi | Nykyinen teksti | Mitä yritettiin |
|---|---|---|---|
| Voyager 2, 143,05 AU | `fi` ja `fi-easy` `FY1/fy1-1/exercises/solutions.md:200, 207`; `en` 214, 221; kaikki kielet `fy1-2/inquiry.json:203, 216`, `fy1-5/lesson.md:172`, `inquiry.json:433, 440` | "JPL:n helmikuun 2026 arvo maasta 143,05 AU" | NASAn sivu "Where are Voyager 1 and 2 now" avautui, mutta luku on siinä dynaaminen eikä historiallista arvoa ole; JPL Horizons suljettu |
| 18 snt/kWh | `fi`, `en`, `fi-easy` `FY2/fy2-3/lesson.md:131` | "Tilastokeskus 2025: noin 18 snt/kWh" | stat.fi suljettu |
| Muut Tilastokeskuksen luvut | `fi/FY2/fy2-6/lesson.md:108, 110`, `inquiry.json:83`, `exercises/solutions.md:160` | sähköntuotanto 2024; 2,86 milj. kotitaloutta | stat.fi suljettu |
| Jääpeite 7,5 ja 3,9 milj. km² | `FY3/fy3-12/exercises/solutions.md:180–185` | tehtävä nimeää aineiston esimerkkiaineistoksi | NSIDC suljettu; NASAn indikaattorisivu (https://science.nasa.gov/earth/explore/earth-indicators/arctic-sea-ice-minimum-extent/) kertoo vain trendin "12.2% per decade", ei näitä vuosiarvoja |
| MAFY-taulukon arvot verkosta | tehtävät, joissa `"lookup": "MAFY"` | useita | mafytaulukot.fi suljettu |

## Sivuhavainto (ei pyydetty)

CEA:n tiedote 11.12.2026 (https://www.cea.fr/english/Pages/News/nuclear-fusion-CEA-WEST-tokamak-sets-new-world-record.aspx):
WEST piti plasmaa 10.12. 2 322 s (4,6 GJ). `en/units/fy14-tokamak-stellarator`, `fy14-fr-lire` ja `fy14-fr-cadarache`
kertovat edelleen 1 337 s:n ennätyksestä (tilanne 1.11.2026). PR #1746 päivittää vain `fusion-society`-jaksoa.
