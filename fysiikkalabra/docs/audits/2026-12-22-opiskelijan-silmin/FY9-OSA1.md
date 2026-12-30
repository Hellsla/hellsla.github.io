# FY9a: riippumaton fysiikan tarkistus (kokeellisuus, mittaaminen, liike, voimat, energia, säilymislait, ympyräliike, lämpö)

Lähde: (työtiedosto) (vain luku). Laskut: `laskut/`-kansio tämän tiedoston vieressä.
Polut alla ovat lähteen juuresta.

## Yhteenveto

- **A (virhe): 0.** Yhtään väärää lukuarvoa, väärää etumerkkiä, väärää lakia tai väärää palautetta ei löytynyt.
- **B (harhaanjohtava): 1.**
- **C (epätarkkuus): 3**, lisäksi 1 huomio, joka ei ole fysiikkaa.
- Kaikki itse lasketut numerovastaukset täsmäävät lähteen vastauksiin toleranssin sisällä (määrät lopussa).
- Lukuarvot ovat samat kaikissa kolmessa kielessä (skripti `laskut/cmp_lang.py`; erot olivat vain päivämääriä ja sanamuotoja), joten löydökset B1, C1 ja C2 koskevat kaikkia kieliä. C3 on vain fi-versiossa.

---

## B1. Rutiini *Suoran kulmakerroin*: vastauksen tarkkuuden perustelu on ristiriidassa kurssin oman säännön kanssa (opettaja päättää korjaustavan)

**Missä**
- `content/fi/FY9/rutiinit/fy9-r-kulmakerroin.json:18` (variantti nopeus) ja `:52` (variantti lampotila)
- `content/en/FY9/rutiinit/fy9-r-kulmakerroin.json:18` ja `:52`
- `content/fi-easy/FY9/rutiinit/fy9-r-kulmakerroin.json:18` ja `:52`
- generaattori `rutiinit/FY9/fy9-r-kulmakerroin.json`, variantit `nopeus` (r. 13) ja `lampotila` (r. 239): `vastaus.sn` = kaikki neljä muuttujaa (3 numeroa); testit esim. `(3.00; 5.00; 10.0; 14.0) → 1.29`.
- Variantti jousi (r. 35) on kunnossa: sen erotuksissa säilyy kolme numeroa.

**Nyt (fi)**: ”**Vastaus.** $k={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.” (lampotila: sama, yksikkö $\text{K/min}$)
**Nyt (en)**: ”**Answer.** $k={{a}}\,\text{m/s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.”
**Nyt (fi-easy)**: ”**Vastaus.** $k={{a}}\,\text{m/s}$. Annetuissa luvuissa on {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.”

**Perustelu.** Kulmakerroin on kahden erotuksen osamäärä. Arvoalueilla erotuksiin jää vain kaksi merkitsevää numeroa:
- nopeus: $t_2 - t_1$, kun $t_2 = 10{,}0 \ldots 12{,}0$ ja $t_1 = 2{,}00 \ldots 3{,}00$, on $7{,}0 \ldots 10{,}0$ (yhden desimaalin tarkkuus), esim. $10{,}0 - 3{,}00 = 7{,}0$; samoin $s_2 - s_1$ voi olla $9{,}0$. Testirivi $\frac{14{,}0 - 5{,}00}{10{,}0 - 3{,}00} = \frac{9{,}0}{7{,}0}$ antaa säännön mukaan $1{,}3$, ei $1{,}29$.
- lampotila: $T_2 - T_1 = (335 \ldots 345) - (291 \ldots 296) = 39 \ldots 54\,\text{K}$, aina kaksi numeroa.

Sama jakso opettaa tämän itse: `fy9-mittaaminen/inquiry.json` lahto-1 (”Tilavuus on lukemien erotus … jossa on vain kaksi merkitsevää numeroa”) ja `fy9-kokeellisuus` sovella s9 b (”$R$ kahdella merkitsevällä numerolla, koska $\Delta U$ ja $\Delta I$ ovat kaksinumeroisia”). Rutiinin lause opettaa päinvastaista. Lukuarvo itse on oikein laskettu.

**Uusi (suositus: vastaus kahdella numerolla nopeus- ja lampotila-varianteissa; vaatii `vastaus.sn`:n ja testien muutoksen generaattorissa)**
- fi: ”**Vastaus.** $k={{a}}\,\text{m/s}$. Erotuksessa $t_2-t_1$ on vain {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.” (lampotila: ”Erotuksessa $T_2-T_1$ on vain {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.”)
- en: ”**Answer.** $k={{a}}\,\text{m/s}$. The difference $t_2-t_1$ has only {{sn}} significant figures, so the answer has {{sn}}.” (lampotila: ”The difference $T_2-T_1$ …”)
- fi-easy: ”**Vastaus.** $k={{a}}\,\text{m/s}$. Erotuksessa $t_2-t_1$ on vain {{sn}} merkitsevää numeroa (tarkkuutta kertovia numeroita), joten vastauksessa on {{sn}}.”

Vaihtoehto ilman tekstimuutosta: muutetaan arvoalueet niin, että erotuksiin jää kolme numeroa (esim. nopeus: $t_1 = 1{,}00 \ldots 1{,}90$ ja $t_2 = 11{,}9 \ldots 14{,}9$ antaa $\Delta t \ge 10{,}0$; lampotila: lämpötilat yhdellä desimaalilla ei onnistu kolmen numeron muuttujalla, joten siinä tekstimuutos on yksinkertaisempi).

---

## C1. Lämpö, sovella s9 *Huurtuva juomalasi*: pisteytys vaatii kolme merkitsevää numeroa, vaikka lähtötiedoissa on kaksi

**Missä** (samat rivinumerot kaikissa kielissä)
- `content/{fi,en,fi-easy}/units/fy9-lampo/sovella/tasks.json:1159` (a-kohta) ja `:1218` (c-kohta)
- `content/{fi,en,fi-easy}/units/fy9-lampo/sovella/solutions.md:542` (a), `:562` (c), `:577` (d)

**Nyt (fi)**
- tasks 1159: ”Prosentti desimaaliluvuksi ($70\,\% = 0{,}70$); vastaus kilopascaleina kolmella merkitsevällä numerolla.”
- tasks 1218: ”Celsiusasteet kelvineiksi, kilopascalit pascaleiksi; vastaus grammoina kolmella merkitsevällä numerolla.”
- solutions 542: ”**Vastaus:** Vesihöyryn osapaine on $p_\text{v} \approx 1{,}64\,\text{kPa}$, kolme merkitsevää numeroa.”
**Nyt (en)**: ”… the answer in kilopascals with three significant figures.” / ”… the answer in grams with three significant figures.” / ”… $p_\text{v} \approx 1.64\,\text{kPa}$, three significant figures.”
**Nyt (fi-easy)**: ”… Vastaus kilopascaleina kolmella merkitsevällä numerolla.” / ”… Vastaus grammoina kolmella merkitsevällä numerolla.” / sama kuin fi.

**Perustelu.** Tehtävän lähtötiedot ovat $70\,\%$, $40\,\text{m}^3$, $20\,{}^\circ\text{C}$ ja $10\,{}^\circ\text{C}$ eli kaksi merkitsevää numeroa (CLAUDE.md: ”Three significant figures … unless the data has fewer”). Lasku: $0{,}70 \cdot 2{,}339\,\text{kPa} = 1{,}637\,\text{kPa} \to 1{,}6\,\text{kPa}$; $m = 484\,\text{g} \to 0{,}48\,\text{kg}$; $484\,\text{g} - 376\,\text{g} = 108\,\text{g} \to 0{,}11\,\text{kg}$. Vastausarvot ($1{,}637$; $484$; $108$) ovat oikein ja toleranssit hyväksyvät kahden numeron vastauksen, mutta pisteytysrivi antaa pisteen nimenomaan kolmesta numerosta. Opiskelija, joka noudattaa jakson sääntöä, menettäisi pisteen.

**Uusi, vaihtoehto 1 (pienin muutos: lähtötiedot kolmella numerolla tehtävätekstiin, `tasks.json` s9 `text`)**
- fi / fi-easy: ”… lämpötila on $20{,}0\,{}^\circ\text{C}$ ja suhteellinen kosteus $70{,}0\,\%$. Huoneen tilavuus on $40{,}0\,\text{m}^3$. … jonka pinta on $10{,}0\,{}^\circ\text{C}$.”
- en: ”… temperature is $20.0\,{}^\circ\text{C}$ and the relative humidity $70.0\,\%$. The volume of the room is $40.0\,\text{m}^3$. … whose surface is at $10.0\,{}^\circ\text{C}$.”

**Uusi, vaihtoehto 2 (pisteytys ja mallivastaus kahdella numerolla)**
- fi 1159: ”Prosentti desimaaliluvuksi ($70\,\% = 0{,}70$); vastaus kilopascaleina kahdella merkitsevällä numerolla kuten kosteus $70\,\%$ ($1{,}6\,\text{kPa}$; välitulos $1{,}637\,\text{kPa}$ jatkolaskuihin).”
- fi 1218: ”Celsiusasteet kelvineiksi, kilopascalit pascaleiksi; vastaus kahdella merkitsevällä numerolla ($0{,}48\,\text{kg}$).”
- fi solutions 542: ”… $p_\text{v} \approx 1{,}6\,\text{kPa}$, kaksi merkitsevää numeroa kuten kosteus $70\,\%$ (välitulos $1{,}637\,\text{kPa}$).” ja 577: ”… noin $0{,}11\,\text{kg}$ eli noin $0{,}1\,\text{l}$.”
- en: ”… the answer in kilopascals with two significant figures like the humidity $70\,\%$ ($1.6\,\text{kPa}$; keep $1.637\,\text{kPa}$ for the later parts).” / ”… the answer with two significant figures ($0.48\,\text{kg}$).” / ”… about $0.11\,\text{kg}$ …”
- fi-easy: kuten fi, lauseet erotettuina pisteellä.

---

## C2. Energia, teoriatiivistelmän energiavirtakuvio: pyöristetyt välitehot eivät summaudu (opettaja päättää)

**Missä**: `content/{fi,en,fi-easy}/units/fy9-energia/unit.md:234–246` (kuva `data-fig="ketju"`, aria-label rivillä 234, luvut riveillä 241–246) ja teksti rivillä 232.

**Nyt (kuvan luvut ja aria-label, kaikki kielet)**: $500\,\text{MW} \to 450\,\text{MW} \to 203\,\text{MW} \to 198\,\text{MW}$, häviöt $50\,\text{MW}$, $248\,\text{MW}$ ja $4\,\text{MW}$. Aria (fi): ”… alas kääntyy leveä häviökaista 248 MW, ja jäljelle jää 203 MW. … häviö vain 4 MW. Oikealle lähtee vihreä sähkön kaista, 198 MW …”. Teksti r. 232: ”… lähtevät kaistat ovat yhteensä yhtä leveät kuin tuleva.”

**Lasku.** $450 \cdot 0{,}45 = 202{,}5$; häviö $247{,}5$; $202{,}5 \cdot 0{,}98 = 198{,}45$; häviö $4{,}05$. Kuvan pyöristetyillä luvuilla $203 + 248 = 451 \ne 450$ ja $198 + 4 = 202 \ne 203$. Kokonaissumma $198 + 50 + 248 + 4 = 500$ täsmää, mutta vaihekohtainen energian säilyminen, jota kuva havainnollistaa, ei täsmää luvuista laskettaessa.

**Uusi (kaikki kielet, luvut samat; en käyttää desimaalipistettä)**: välivaiheet yhdellä desimaalilla: $202{,}5\,\text{MW}$, häviö $247{,}5\,\text{MW}$, häviö $4{,}0\,\text{MW}$, sähkö $198{,}5\,\text{MW}$ (silloin $450 = 202{,}5 + 247{,}5$ ja $202{,}5 = 198{,}5 + 4{,}0$). Rivin 232 teksti voi jäädä (”$198\,\text{MW}$ … $\approx 0{,}40$”) tai muuttua muotoon ”noin $198\,\text{MW}$”. Aria-label päivitetään samoilla luvuilla.

---

## C3. Pankki, energia p-1: ”painon suuntainen” voima osoittaa ylöspäin (vain fi)

**Missä**: `content/fi/FY9/pankki/fy9-energia.json:16`. En (r. 16: ”The supporting force on the backpack points up and the motion is horizontal.”) ja fi-easy (r. 16: ”Kannatteleva voima osoittaa ylös.”) ovat kunnossa.

**Nyt (fi)**: ”Opiskelija kantaa reppua vaakasuoraan tasaisella nopeudella. Repun painon suuntainen kannatteleva voima on ylöspäin ja liike vaakasuoraan. Tekeekö kannatteleva voima työtä?”

**Perustelu.** Paino osoittaa alas, joten ”painon suuntainen” ja ”ylöspäin” ovat ristiriidassa. Tarkoitettu on ilmeisesti ”painon suuruinen”. Vastaus ja palautteet ovat oikein.

**Uusi (fi)**: ”Opiskelija kantaa reppua vaakasuoraan tasaisella nopeudella. Kannatteleva voima on repun painon suuruinen ja osoittaa ylöspäin, ja liike on vaakasuoraa. Tekeekö kannatteleva voima työtä?”
**en, fi-easy**: ei muutosta.

---

## Huomio (ei fysiikkaa): opettajan ohjeen tehtävämäärä, lämpö

`content/{fi,en,fi-easy}/units/fy9-lampo/teacher.md:9`: ”Tehtävän loppu ja muut seitsemän tehtävää ovat kotitehtäviä” / ”the other seven problems”. Sovella-osassa on kymmenen tehtävää (s1–s10), joten oikea luku on yhdeksän (”muut yhdeksän tehtävää” / ”the other nine problems”).

---

## Hylätyt epäilyt (tarkistettu, ei löydöstä)

- Pankin lämpö käyttää arvoja $c = 4182\,\text{J/(kg·K)}$ ja $s = 333\,\text{kJ/kg}$, teoriatiivistelmä arvoja $4190$ ja $334$: NOTES.md r. 75 sallii molemmat (MAFY 4,182 ja 333; P9).
- Voimat, Tutki *Kaksi hyppääjää*: ”noin 61” ja ”noin 48 m/s” täsmäävät kuvan malliin ($k = 0{,}26\,\text{kg/m}$: $61{,}4$ ja $47{,}6\,\text{m/s}$).
- Pudotuskuva `fy4-2/fall-points` (pankki liike p-15, p-23; kokeellisuus p-23; mittaaminen s8): luvut täsmäävät kuvan dataan; $(t^2, s)$-suora antaa $g = 10{,}35\,\text{m/s}^2$ ja toisen asteen sovitus $9{,}77\,\text{m/s}^2$, kuten tehtävä sanoo.
- Geostationaarinen rata ($42\,200\,\text{km}$, $3{,}07\,\text{km/s}$), junavaunut ($41 \to 20\,\text{kJ}$), lumi ($21$, $334$, $419\,\text{kJ}$), bensiini ($320\,\text{MJ} \approx 90\,\text{kWh}$): kaikki oikein.
- Lämpö s5: väite, että mukin huomiotta jättäminen pienentäisi tulosta, on oikein.
- Voimat s8 c: nopeuden muutos $0{,}857 \cdot 2{,}7 = 2{,}31\,\text{m/s}$ vastaan $2{,}29\,\text{m/s}$; ero $1\,\%$ johtuu kuvaajan lukematarkkuudesta, mallivastaus mainitsee sen.

---

## Mitä tarkistettiin

| Aineisto | Määrä | Miten |
|---|---|---|
| Pankki (`content/fi/FY9/pankki`, 8 tiedostoa) | 224 tehtävää: 136 numeerista, 88 monivalintaa | 82 numeerista laskettu tehtävätekstistä ennen vastauksen katsomista; 54 kuvasta luettavaa laskettu mallivastauksen lukemista ja ristiintarkistettu (pudotuskuva myös kuvan datasta); kaikkien 136:n virhevastaukset (`mistakes`) laskettu; 88 monivalinnan kaikki vaihtoehdot ja palautteet luettu |
| Rutiinit (13 pohjaa, 39 varianttia) | kaikki | tilannetekstit, ratkaisuvaiheet, virhepalautteet ja generaattorin kaavat (vastaus ja virhekaavat), arvoalueiden realistisuus |
| Sovella (`sovella/tasks.json`, 8 jaksoa) | 72 tehtävää, 269 kohtaa, 188 numerovastausta | kaikki numerovastaukset laskettu tehtävätekstistä (sovitukset numpylla), sitten verrattu; kaikki pisteytysrivit luettu; `solutions.md`:n Vastaus-rivit verrattu |
| Tutki/inquiry (8 tiedostoa) | 182 aktiviteettia: 51 numeerista, 90 monivalintaa, loput selitys- ja teoriakohtia | numeeriset ja niiden virhevastaukset laskettu, palautteet, mallivastaukset ja kriteerit luettu |
| Teoriatiivistelmät (`unit.md`, 8) | kaikki tekstit, kaavat, johdot, esimerkit ja kuvien tekstit (aria + merkinnät) | luettu ja laskettu |
| Lähtöliput (`exit-ticket.json`, 8) | 17 kysymystä | laskettu |
| Opettajan ohjeet (`teacher.md`, 8) | lukuarvoja sisältävät rivit | laskettu |
| en ja fi-easy | samat tiedostot (unit, inquiry, exit, tasks, solutions, teacher, pankki, rutiinit) | lukuarvot verrattu fi-versioon skriptillä; löydösten kohdat luettu |

## Mitä ei tarkistettu

- `solutions.md`:n koko teksti (vain Vastaus-rivit; välivaiheet tarkistettu pisteytysrivien kautta).
- Kuvien geometria ja mittakaava (nuolten pituudet, käyrien muoto), simulaatiot, `figures.json`, `review/`-kansiot.
- en- ja fi-easy-versioiden proosa (vain lukuarvot ja löydösten kohdat).
- Rutiinien arvonta: generaattorin kaavat ja testirivit luettu, satunnaisia instansseja ei ajettu.
- Ulkoiset aineistot (NAF:n talvitesti 2026, NASAn ISS-sivu: $370$–$460\,\text{km}$, $735\,000\,\text{kWh}$): lukuja ei verrattu verkkolähteeseen.
- MAFY-taulukkoarvot verrattu vain NOTES.md:n mainitsemiin (333, 4,182) ja muistinvaraisiin MAOL-arvoihin; kylläisen höyryn arvot ($1{,}227$; $2{,}339$; $4{,}246\,\text{kPa}$; $9{,}41\,\text{g/m}^3$) täsmäävät yleisiin taulukoihin.
