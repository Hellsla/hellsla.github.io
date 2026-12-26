# FY1 ja FY2: uudet piirrokset (jono 117.9, 2026-12-26)

**Luonnoksia: opettaja ei ole hyväksynyt näitä.** Hyväksyntöjä ei ole kirjattu eikä katselmointeja käynnistetty.
Pohjana on haara `claude/kuvakorjaukset-fy1-2` (#2159, commit 808f85b82). Löydökset:
`../2026-12-23-kuvien-fysiikka/FY1-2.md`; rajaus: `../2026-12-26-kuvakorjaukset-fy1-2/TEKSTIT.md`, ”Ei tehty”.

Arkit (NYT / UUSI, 1280 ja 390 px): `arkki-1.png` (kohdat 1–4) ja `arkki-2.png` (kohdat 5–8).
Maalattujen kuvien muutokset tekee `webp.py`, arkit `arkit.py`.

| Nro | Kuva | NYT | UUSI |
| --- | --- | --- | --- |
| 1 | fy1-1 simulaatio, Suuri Magellanin pilvi | säännöllinen kierteisgalaksi | epäsäännöllinen kääpiögalaksi: keskeltä sivussa oleva sauva, epätasaiset tähtipilvet, tähtiensyntyalueet, ei kierrehaaroja |
| 2 | fy1-2 avauskuva (sama kuva FY1-etusivulla) | Maa Auringon kiekon päällä, Saturnus uloimman radan ulkopuolella | Maa radallaan Auringon vieressä, Saturnus uloimmalla radalla |
| 3 | fy1-3 avauskuva | kellot pysäytetty, kuula kourun puolivälissä, haamukuvat tasavälein | kuula pysäytyspalaa vasten; neljä haamukuvaa tasaisin aikavälein levosta yläpäästä (välit 1 : 3 : 5 : 7) |
| 4 | fy1-5 `two-friends` | molemmat kävelevät | takimmainen juoksee (tehtävän teksti: ”juosten”); valittu yksityiskohtainen henkilötyyli (B 1106) |
| 5 | fy1-6 avauskuva | höyhen putoaa kohdasta, jossa ei ole kättä | molemmat kädet ojennettuina ja sormikkaissa sormet; vasara ja höyhen kummankin käden alta samalta korkeudelta, samat välikuvat kuin ennen |
| 6 | fy1-8 `ramp-ball` ja `two-balls-ramp` | rinne kulkee ylimmän kirjan läpi ja alapää pöydän läpi | kaksi kirjaa (ylin pois); rinne lepää pinon kulmalla ja alakulma pöydällä |
| 7 | fy2-6 `opt-nuclear` | jäähdytystorni | meren rannalla pyöreä suojarakennus, turbiinirakennus ja kapea piippu |
| 8 | fy2-6 avauskuva | ydinvoimalan johto alkaa keskeltä seinää, alempi johdin alkaa ja päättyy tyhjään, pylvään jalka meressä | kaikki johdot alkavat ja päättyvät rakennukseen; ensimmäinen pylväs maalla |

## Muuttuvat tekstit

Vain nämä; muut tekstit ja vaihtotekstit eivät muutu.

| Kuva, kieli | NYT | UUSI |
| --- | --- | --- |
| fy1-3 avauskuva, fi | …alumiinikouru, jota pitkin teräskuula vierii. | …alumiinikouru, jonka alapäähän teräskuula on juuri vierinyt. |
| fy1-3 avauskuva, en | …with a steel ball rolling down it. | …with a steel ball that has just rolled down to its lower end. |
| fy1-3 avauskuva, fi-easy | Teräskuula vierii kourua pitkin. | Teräskuula on juuri vierinyt kourun alapäähän. |
| fy2-6 `opt-nuclear`, fi | Vaihtoehto: ydinvoimala. Vasemmalla jäähdytystorni, josta nousee vesihöyryä, ja oikealla reaktorirakennus kupolikattoineen. | Vaihtoehto: ydinvoimala meren rannalla. Pyöreä suojarakennus kupolikattoineen, sen vieressä turbiinirakennus ja kapea piippu. |
| fy2-6 `opt-nuclear`, en | Option: nuclear power plant. On the left a cooling tower with water vapour rising from it, and on the right a reactor building with a domed roof. | Option: a nuclear power plant on the sea shore. A round containment building with a domed roof, and beside it a turbine hall and a slim chimney. |
| fy2-6 `opt-nuclear`, fi-easy | Vaihtoehto: ydinvoimala. Vasemmalla on jäähdytystorni, josta nousee vesihöyryä, ja oikealla reaktorirakennus, jonka katto on kupu. | Vaihtoehto: ydinvoimala meren rannalla. Pyöreä suojarakennus, jonka katto on kupu. Sen vieressä on turbiinirakennus ja kapea piippu. |

## Sama jäähdytystornin tunnus muualla (vain lueteltu, ei muutettu)

- FY3 fy3-11:n avauskuva: lauhdevoimalaitos järven rannalla, jäähdytystorni (`lessons/FY3/fy3-11/figures.py:109–116`).
- FY14:n fuusio ja yhteiskunta -yksikkö: ydinvoimala, jonka vieressä on suuri jäähdytystorni
  (`lessons/units/fy14-fusion-society/figures.py:32, 57`).

## Opettajalle

- Kohta 6: kirjoja on nyt kaksi (ennen kolme). Toinen tapa olisi kolme kirjaa ja jyrkempi rinne.
- Kohta 1 muuttaa simulaation piirtoa (`sim.js`); ennen yhdistämistä se tarvitsee simulaatiomuutoksen hyväksynnän.
- Kohta 1 on siirretty haaraan `claude/simulaatiot-fy1-piirto` (koordinaattorin päätös 2026-12-26).
