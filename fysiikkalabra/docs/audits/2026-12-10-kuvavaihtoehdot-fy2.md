# Kuvavaihtoehdot, FY2: tarkka lista (työjono 61.6)

Perusta: `2026-12-06-kuvavaihtoehdot-suunnitelma.md` ja FY1:n ja FY4:n listat (`2026-12-06-kuvavaihtoehdot-fy1.md`,
`2026-12-06-kuvavaihtoehdot-fy4.md`); menetelmä kuten niissä: opettajan päätökset B 288 (luvun monivalinnat ja
tehtäväpankki; perustelulliset ja samaa kuvaa vastaavat vaihtoehdot jäävät tekstiksi) ja sääntö **aina 4 vaihtoehtoa**
(opettaja 2026-12-07).

Luettu: FY2:n kaikki monivalinnat, 78 kpl: 50 luvun `inquiry.json`-tehtävää (fy2-1…fy2-8) ja 28 tehtäväpankin
monivalintaa. Jokaiselta kysyttiin suunnitelman kolme ehtoa: (1) vaihtoehdot eroavat piirrettävällä asialla, (2)
jokainen vaihtoehto saa eri kuvan, (3) kuva ei kerro oikeaa vastausta eikä korvaa ajattelua. Vaihtoehdon teksti,
järjestys, `reveal`, `justify` ja palautteet eivät muutu; kaikissa valituissa oli jo neljä vaihtoehtoa, joten mitään
vaihtoehtoa ei lisätty. Uusia käyttöliittymätekstejä ei ole. FY2 on laskennallista ja sanallista energiaoppia, joten
piirrettäviä tehtäviä on vähän (suunnitelman arvio 0–2); valittu joukko on 8 tehtävää, 29 uutta kuvaa.

## Valitut: 8 tehtävää

| # | Tehtävä | Vaihtoehdot ja kuvat | Miksi sopii |
|---|---|---|---|
| 1 | fy2-1 `pred-1` (skeittari half-pipen pohjalla) | $E_\text{k}=981\,\text{J}$ · molemmat nolla · $E_\text{k}$ yli $981\,\text{J}$ · $E_\text{k}$ alle $981\,\text{J}$ | neljä pylväskaaviota samalla energia-akselilla ja katkoviivalla $981\,\text{J}$; vain liike-energian pylvään korkeus vaihtuu (tehtävän nollataso: $E_\text{p}=0$ pohjalla) |
| 2 | fy2-4 `ennuste-1` (bensiinimoottorin hyötysuhde) | $90\,\%$ · $60\,\%$ · $25\,\%$ · $5\,\%$ | energiavirtakuvio mittakaavassa (kuten luvun Sankey-kuvat): sama laatikko ja sama sisään menevä nuoli, vain hyöty- ja häviönuolen paksuus vaihtuu |
| 3 | fy2-4 `ennuste-2` (hehkulampun hyötysuhde) | $90\,\%$ · $60\,\%$ · $30\,\%$ · $5\,\%$ | sama malli, lamppu laatikossa |
| 4 | fy2-6 `ennuste-1` (eniten sähköä Suomessa 2024) | tuulivoima · ydinvoima · vesivoima · fossiiliset | yksi pieni kuva voimalatyypistä; kuva ei kerro kokoa, osuutta eikä oikeaa vastausta |
| 5 | fy2-6 `tarkistus-1` (säätövoima pakkasillalla) | vesivoima · tuulivoima · aurinkopaneelit · ydinvoima | samat viisi voimalakuvaa (`opt-wind` … `opt-solar`), kaksi tehtävää jakaa ne |
| 6 | fy2-7 `ennuste-1` (verkon häviö) | $0{,}1\,\%$ · $4\,\%$ · $25\,\%$ · puolet | energiavirtakuvio mittakaavassa: sama syötetty energia, vain häviönuolen paksuus vaihtuu |
| 7 | fy2-7 `tarkistus-1` (kaksi kaukolämpöputkea) | ohuen eristeen putki häviää enemmän · paksun · sama · kumpikaan ei häviä | kaksi poikkileikkausta (ohut ja paksu eriste), joiden lämpönuolten pituus vaihtuu; eristeet piirretty joka kuvassa samoin |
| 8 | pankki fy2-8-L1-06 (luonnollinen kasvihuoneilmiö) | ilmakehä heijastaa · ilmakehä imee kaiken · ilmakehä on lämmönlähde · kasvihuonekaasut päästävät läpi mutta hidastavat lämpösäteilyä | sama Aurinko, ilmakehän kerros ja maanpinta; vain nuolet vaihtuvat (oranssi: auringon säteily, punainen: lämpösäteily) |

Kuvien nimet: `opt-ek-all|zero|more|less` (fy2-1), `opt-eta-90|60|25|5` ja `opt-lamp-90|60|30|5` (fy2-4),
`opt-wind|hydro|nuclear|fossil|solar` (fy2-6), `opt-loss-01|4|25|50` ja `opt-pipe-thin|thick|same|none` (fy2-7),
`pick-reflect|absorb|source|pass` (fy2-8, pankki). Kuvat ovat luvun omissa `lessons/FY2/<id>/figures.py`-tiedostoissa;
`REUSE`: kaikki "safe: one option …, no verdict". Käännösten kuvatekstit: `content/en|fi-easy/FY2/<id>/figures.json`.

**Huomioita opettajalle:**
- Tehtävä 1: vaihtoehtojen tekstit sanovat vain "suurempi" ja "pienempi kuin $981\,\text{J}$"; kuvissa pylväät ovat noin
  $1150\,\text{J}$ ja noin $650\,\text{J}$ (kuvitteelliset arvot, akselille ei merkitä niitä). Potentiaalienergian pylväs
  on nolla kaikissa neljässä (tehtävän oma nollataso), ja nollapylväs piirretään paksuna viivana akselille.
- Tehtävä 6: häviö $0{,}1\,\%$ on mittakaavassa käytännössä näkymätön: nuolesta näkyy vain kärki ja hiusohut vana.
- Tehtävä 4 ja 5: voimalakuvat ovat kaavamaisia kuvakkeita (ei valokuvia, ei ihmisiä).

## Hylätyt tai epäselvät (ryhmittäin)

| Ryhmä | Tehtävät | Syy |
|---|---|---|
| Lukuarvot, laskennalliset | fy2-1 `kertaus`, fy2-2 `check-c2`, `ennuste-2` ja pankin kerroin- ja suuruusluokkatehtävät (esim. fy2-1-L1-11, fy2-2-L1-06, -L1-09, -L1-12, fy2-3-L2-09, fy2-5-L1-10, fy2-6-L2-09, fy2-7-L2-11, fy2-8-L2-12), fy2-3 `ennuste-1` | vaihtoehdot lukuja tai suuruusluokkia |
| Syy, väite, virhe, selitys | kaikki `virhe`-tehtävät, `kertaus`-valinnat, fy2-1 `pred-2` ja `check-kitka`, fy2-2 `ennuste-1` (suuruusvertailu sanoin) ja `tarkistus-1`, fy2-3 `check-kilowattitunti`, fy2-5 `tarkistus-1` ja `check-c3`, fy2-7 `check-c2`, fy2-8 `check-c2` ja `check-c3`, pankin väite- ja virhetehtävät | vaihtoehdot eroavat selityksellä |
| Kaksi tai useampi vaihtoehto saisi saman kuvan | fy2-1 `pred-2` (vaihtoehdot 1 ja 3: energiaa ei jää), fy2-3 `check-sama-energia` (kolme vaihtoehtoa antaisi saman $P$–$t$-kuvan: sama aika, B:n teho puolet) | tekstiksi |
| Kuva olisi vastaus tai keksisi arvon | fy2-1 `check-1` ja pankin fy2-1-L1-06 (energialaji: akun kuva olisi vastaus "kemiallinen"), pankin fy2-6-L1-06 (uusiutuva: tuulen kuva olisi vastaus), fy2-5 `ennuste-1` (vaihtoehto "sata kertaa enemmän" ei piirry mittakaavassa), fy2-5 `ennuste-2` (vain kolme vaihtoehtoa ja kuva keksisi luvut), fy2-4 `check-patteri` ("selvästi alle $100\,\%$" ei ole luku, jonka voisi piirtää) | kriteeri 3 tai neljäs vaihtoehto vaatisi uutta tekstiä |
| Vain osa vaihtoehdoista piirrettävissä | fy2-8 `ennuste-1`, `ennuste-2` ja `tarkistus-1` (kaksi neljästä on historiaa tai otsonikerros), fy2-6 pankin L1-07 (säätövoiman määritelmät) | kriteeri 1 |
| Jo kuvina | ei yhtään FY2:ssa | – |

Mitta-arvio: suunnitelman arvio FY2:lle oli 0–2 tehtävää; valittu 8 ylittää sen, koska energiavirtakuvio ja pylväskaavio
sopivat hyötysuhde-, häviö- ja energiatehtäviin, joita avainsanaluokittelu ei etsinyt. Kaikki 8 ovat piirrettävissä ilman
tekstimuutoksia. Tavoite oli parhaat 8–9 tehtävää; muut ehdokkaat putosivat yllä olevista syistä, ei työmäärän vuoksi.
