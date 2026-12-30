## fy9-energia-s1

### a)
**Annettu:** jääkaapin keskiteho $P_1 = 45\,\text{W}$ koko vuorokauden $t_1 = 24\,\text{h}$; kuusi ledilamppua, kukin $7{,}0\,\text{W}$, aika $t_2 = 5{,}0\,\text{h}$; kahvinkeitin $P_3 = 1{,}0\,\text{kW}$, aika $t_3 = 15\,\text{min}$
**Kysytty:** laitteiden sähköenergia vuorokaudessa $E_\text{tarve}$ kilowattitunteina
**Periaate:** Jokainen laite muuntaa energiaa omalla tehollaan, joten sen energia on teho kertaa käyttöaika (luku *Teho*). Jääkaapin teho on keskiteho, joten sekin kerrotaan koko vuorokaudella. Energiat lasketaan yhteen samassa yksikössä.
**Kaava:** $E = P\,t$ jokaiselle laitteelle, joten $E_\text{tarve} = P_1 t_1 + 6\,P_2 t_2 + P_3 t_3$
**Muunnokset:** Kilowattitunteja varten tehot kilowateiksi ja ajat tunneiksi: $45\,\text{W} = 45 \cdot 0{,}001\,\text{kW} = 0{,}045\,\text{kW}$, $7{,}0\,\text{W} = 0{,}0070\,\text{kW}$ ja $15\,\text{min} = 15 \cdot \tfrac{1}{60}\,\text{h} = 0{,}25\,\text{h}$.
**Sijoitus:** $$
\begin{aligned}
E_\text{tarve} &= 0{,}045\,\text{kW} \cdot 24\,\text{h} \\
&+ 6 \cdot 0{,}0070\,\text{kW} \cdot 5{,}0\,\text{h} \\
&+ 1{,}0\,\text{kW} \cdot 0{,}25\,\text{h} \\
&= 1{,}08\,\text{kWh} \\
&+ 0{,}21\,\text{kWh} \\
&+ 0{,}25\,\text{kWh} \\
&= 1{,}54\,\text{kWh}
\end{aligned}
$$
**Vastaus:** $E_\text{tarve} \approx 1{,}5\,\text{kWh}$ eli $1{,}54 \cdot 3{,}6\,\text{MJ} \approx 5{,}5\,\text{MJ}$, kaksi merkitsevää numeroa kuten jääkaapin teho $45\,\text{W}$ ja kahvinkeittimen teho $1{,}0\,\text{kW}$.
**Järkevyys:** Jääkaappi käyttää noin $70\,\%$ energiasta, vaikka sen teho on laitteista toiseksi pienin: se on päällä koko ajan. Kahvinkeittimen suuri teho vaikuttaa vähän, koska se on päällä vain neljännestunnin. Puolitoista kilowattituntia vuorokaudessa on pienen kesämökin tavallinen kulutus.

### b)
**Annettu:** a-kohdasta $E_\text{tarve} = 1{,}54\,\text{kWh}$; akun hyötysuhde $\eta_\text{akku} = 90\,\%$, vaihtosuuntaajan $\eta_\text{v} = 93\,\%$; pilvisen päivän tuotanto $1{,}5\,\text{kWh}$
**Kysytty:** paneelien tarvittava tuotanto $E_\text{paneelit}$ vuorokaudessa ja riittääkö pilvisen päivän tuotanto
**Periaate:** Energia kulkee paneeleista akun ja vaihtosuuntaajan kautta laitteisiin. Vaiheet ovat peräkkäin: akun antama energia on vaihtosuuntaajan ottama energia. Siksi ketjun hyötysuhde on vaiheiden hyötysuhteiden tulo, ja paneelien on tuotettava enemmän kuin laitteet käyttävät (luku *Energiantuotanto ja voimalaitosten hyötysuhde*).
**Kaava:** $\eta = \eta_\text{akku}\,\eta_\text{v} = \dfrac{E_\text{tarve}}{E_\text{paneelit}}$, joten $E_\text{paneelit} = \dfrac{E_\text{tarve}}{\eta_\text{akku}\,\eta_\text{v}}$
**Muunnokset:** $90\,\% = 0{,}90$ ja $93\,\% = 0{,}93$. Energiat pysyvät kilowattitunteina.
**Sijoitus:** $E_\text{paneelit} = \dfrac{1{,}54\,\text{kWh}}{0{,}90 \cdot 0{,}93} = \dfrac{1{,}54\,\text{kWh}}{0{,}837} = 1{,}84\,\text{kWh}$. Pilvisenä päivänä laitteisiin asti tulee $0{,}837 \cdot 1{,}5\,\text{kWh} = 1{,}26\,\text{kWh}$.
**Vastaus:** Paneelien on tuotettava noin $1{,}8\,\text{kWh}$ vuorokaudessa (kaksi merkitsevää numeroa kuten a-kohdan tarve). Pilvisen päivän $1{,}5\,\text{kWh}$ ei riitä: siitä tulee laitteisiin vain noin $1{,}3\,\text{kWh}$, joten puuttuva osa otetaan akusta, jos siellä on aurinkoisen päivän ylijäämää.
**Järkevyys:** Ketjun hyötysuhde $0{,}84$ on pienempi kuin kummankaan vaiheen, kuten kertolaskussa pitää, ja tarve kasvaa noin viidenneksen. Aurinkoisena päivänä laitteisiin tulee $$
0{,}837 \cdot 5{,}4\,\text{kWh} \approx 4{,}5\,\text{kWh}
$$, mikä riittää lähes kolmeksi päiväksi.

### c)
**Kysytty:** onko naapurin päätelmä paneelien vuorokauden energiasta oikea
**Periaate:** Teho kertoo, kuinka nopeasti energiaa muuntuu, ja energia on teho kertaa aika (luku *Teho*). Paneelin nimellisteho on suurin teho, jonka se antaa kirkkaassa auringonpaisteessa.
**Mallivastaus:** Väite on väärä, koska siinä teho ja energia sekoitetaan. Kilowatti on tehon yksikkö ja kilowattitunti energian: $1{,}2\,\text{kW}$ tarkoittaa, että paneelit voivat tuottaa enintään $1{,}2\,\text{kWh}$ *tunnissa*. Vuorokauden energia on keskiteho kertaa aika, ja se riippuu siitä, kuinka kauan ja kuinka voimakkaasti aurinko paistaa.

Aineiston mukaan aurinkoisena päivänä paneelit tuottivat $5{,}4\,\text{kWh}$, mikä vastaa $5{,}4\,\text{kWh} : 1{,}2\,\text{kW} = 4{,}5$ tuntia täydellä teholla. Pilvisenä päivänä tuotanto $1{,}5\,\text{kWh}$ vastasi vain noin tuntia. Naapurin luku osuu sattumalta lähelle pilvistä päivää, mutta päättely on väärä.

### Yleisiä virheitä
- Jääkaapin keskiteho kerrotaan vain muutamalla tunnilla, koska kompressori ei käy koko ajan; keskiteho ottaa tämän jo huomioon.
- $15\,\text{min}$ kirjoitetaan $0{,}15\,\text{h}$:ksi; oikein $15 \cdot \tfrac{1}{60}\,\text{h} = 0{,}25\,\text{h}$.
- b-kohdassa tarve kerrotaan hyötysuhteilla, jolloin paneelien tuotannoksi tulee tarvetta pienempi luku.
- Hyötysuhteiden häviöt lasketaan yhteen ($10\,\% + 7\,\% = 17\,\%$); tulos on tässä lähellä oikeaa, mutta periaate on väärä.

### Hyväksytään myös
- a-kohdan energia jouleina: $$
\begin{aligned}
E_\text{tarve} &= 1{,}54 \cdot 3{,}6\,\text{MJ} \\
&\approx 5{,}5\,\text{MJ}
\end{aligned}
$$.

## fy9-energia-s2

### a)
**Annettu:** tunnissa poltettavan hakkeen massa $m = 42\,\text{t}$, aika $t = 1\,\text{h}$, lämpöarvo $H = 9{,}5\,\text{MJ/kg}$
**Kysytty:** polttoaineteho $P_0$ megawatteina
**Periaate:** Hakkeesta vapautuva energia on lämpöarvo kertaa palanut massa, koska lämpöarvo on energia kilogrammaa kohti (luku *Polttoaineet ja lämpöarvo*). Polttoaineteho on tämä energia jaettuna ajalla, jossa se vapautuu (luku *Teho*).
**Kaava:** $Q = Hm$ ja $P_0 = \dfrac{Q}{t}$, joten $P_0 = \dfrac{Hm}{t}$
**Muunnokset:** $42\,\text{t} = 42 \cdot 1000\,\text{kg} = 42\,000\,\text{kg}$, $9{,}5\,\text{MJ/kg} = 9{,}5 \cdot 10^{6}\,\text{J/kg}$ ja $1\,\text{h} = 3600\,\text{s}$; lopuksi $1\,\text{W} = 10^{-6}\,\text{MW}$.
**Sijoitus:** $P_0 = \dfrac{9{,}5 \cdot 10^{6}\,\text{J}/\text{kg} \cdot 42\,000\,\text{kg}}{3600\,\text{s}} = \dfrac{3{,}99 \cdot 10^{11}\,\text{J}}{3600\,\text{s}} = 1{,}108 \cdot 10^{8}\,\text{W} = 110{,}8\,\text{MW}$
**Vastaus:** $P_0 \approx 1{,}1 \cdot 10^{2}\,\text{MW}$, kaksi merkitsevää numeroa kuten lämpöarvo $9{,}5\,\text{MJ/kg}$ ja massa $42\,\text{t}$. Jatkokohdissa käytetään pyöristämätöntä arvoa $110{,}8\,\text{MW}$.
**Järkevyys:** Polttoaineteho on vähän suurempi kuin sähkö- ja kaukolämpötehojen summa $100\,\text{MW}$, kuten energian säilymisen mukaan pitää: loput noin $11\,\text{MW}$ ovat häviöitä. Pyöreillä luvuilla $10\,\text{MJ/kg} \cdot 40\,000\,\text{kg} : 3600\,\text{s} \approx 110\,\text{MW}$.

### b)
**Annettu:** a-kohdasta $P_0 = 110{,}8\,\text{MW}$; sähköteho $P_\text{s} = 30\,\text{MW}$, kaukolämpöteho $P_\text{k} = 70\,\text{MW}$
**Kysytty:** sähköhyötysuhde $\eta_\text{s}$ ja kokonaishyötysuhde $\eta_\text{kok}$ prosentteina
**Periaate:** Hyötysuhde on hyödyksi saadun tehon osuus otetusta tehosta. Sähköhyötysuhteessa hyötyä on vain sähkö, kokonaishyötysuhteessa sähkö ja kaukolämpö yhdessä (luku *Energiantuotanto ja voimalaitosten hyötysuhde*).
**Kaava:** $\eta_\text{s} = \dfrac{P_\text{s}}{P_0}$ ja $\eta_\text{kok} = \dfrac{P_\text{s} + P_\text{k}}{P_0}$
**Muunnokset:** Kaikki tehot ovat megawatteina, joten yksikkö supistuu. Suhdeluku muutetaan prosenteiksi kertomalla luvulla $100\,\%$.
**Sijoitus:** $\eta_\text{s} = \dfrac{30\,\text{MW}}{110{,}8\,\text{MW}} = 0{,}271 = 27{,}1\,\%$ ja $\eta_\text{kok} = \dfrac{30\,\text{MW} + 70\,\text{MW}}{110{,}8\,\text{MW}} = 0{,}902 = 90{,}2\,\%$
**Vastaus:** $\eta_\text{s} \approx 27\,\%$ ja $\eta_\text{kok} \approx 90\,\%$, kaksi merkitsevää numeroa kuten tehot $30\,\text{MW}$ ja $70\,\text{MW}$.
**Järkevyys:** Molemmat ovat alle $100\,\%$. Sähköhyötysuhde on pienempi kuin tavallisen lauhdevoimalan noin $40\,\%$, koska yhteistuotannossa höyry lauhdutetaan kaukolämpöä varten korkeammassa lämpötilassa. Kokonaishyötysuhde $90\,\%$ on yhteistuotannolle tyypillinen.

### c)
**Annettu:** sähköteho $P_\text{s} = 30\,\text{MW}$ ja kaukolämpöteho $P_\text{k} = 70\,\text{MW}$; lauhdevoimalan hyötysuhde $\eta_\text{l} = 38\,\%$, lämpökattilan $\eta_\text{lk} = 90\,\%$; $H = 9{,}5\,\text{MJ/kg}$; aika $t = 1\,\text{h}$
**Kysytty:** erillistuotannossa tunnissa tarvittavan hakkeen massa $m$ tonneina
**Periaate:** Kumpikin laitos tarvitsee polttoainetehon, joka on sen hyötyteho jaettuna sen hyötysuhteella. Laitosten polttoainetehot lasketaan yhteen, ja tunnin energiasta saadaan massa lämpöarvon avulla kuten a-kohdassa.
**Kaava:** $P_0 = \dfrac{P_\text{s}}{\eta_\text{l}} + \dfrac{P_\text{k}}{\eta_\text{lk}}$ ja $P_0\,t = Hm$, joten $m = \dfrac{P_0\,t}{H}$
**Muunnokset:** $38\,\% = 0{,}38$, $90\,\% = 0{,}90$, $1\,\text{MW} = 10^{6}\,\text{W}$, $1\,\text{h} = 3600\,\text{s}$, $9{,}5\,\text{MJ/kg} = 9{,}5 \cdot 10^{6}\,\text{J/kg}$ ja lopuksi $1\,\text{kg} = 0{,}001\,\text{t}$.
**Sijoitus:** $P_0 = \dfrac{30\,\text{MW}}{0{,}38} + \dfrac{70\,\text{MW}}{0{,}90} = 78{,}9\,\text{MW} + 77{,}8\,\text{MW} = 156{,}7\,\text{MW}$ ja $m = \dfrac{156{,}7 \cdot 10^{6}\,\text{W} \cdot 3600\,\text{s}}{9{,}5 \cdot 10^{6}\,\text{J}/\text{kg}} = 59\,390\,\text{kg} = 59{,}4\,\text{t}$
**Vastaus:** noin $59\,\text{t}$ haketta tunnissa, kaksi merkitsevää numeroa kuten tehot ja lämpöarvo. Se on noin $17\,\text{t}$ enemmän kuin yhteistuotannon $42\,\text{t}$.
**Järkevyys:** Erillistuotanto tarvitsee enemmän polttoainetta, koska lauhdevoimalan lauhduttimen lämpö menee hukkaan. Yhteistuotanto säästää $1 - 42 : 59{,}4 \approx 0{,}29$ eli noin kolmanneksen polttoaineesta, mikä on yhteistuotannolle tyypillinen suuruusluokka.

### d)
**Kysytty:** miksi kokonaishyötysuhde laskee kesällä, kun kaukolämpöä tarvitaan vähän
**Periaate:** Hyötysuhde riippuu siitä, mikä lasketaan hyödyksi (luku *Hyötysuhde*). Lämpövoimakone ei voi muuttaa kaikkea lämpöä sähköksi, vaan osa on luovutettava kylmempään ympäristöön (luku *Energiantuotanto ja voimalaitosten hyötysuhde*).
**Mallivastaus:** Höyrykierrosta on joka tapauksessa poistettava lauhduttimessa lämpöä, kun voimala tuottaa sähköä. Talvella tämä lämpö lämmittää kaukolämpövettä ja lasketaan hyödyksi, joten kokonaishyötysuhde on noin $90\,\%$. Kesällä kaukolämpöä tarvitaan vain käyttöveteen, joten suurin osa lauhduttimen lämmöstä on luovutettava ympäristöön, esimerkiksi jäähdytysveteen, hukkalämpönä.

Jos sähköteho pysyy $30\,\text{MW}$:ssa, polttoainetta kuluu yhä noin saman verran, mutta hyötyä on vähemmän, ja kokonaishyötysuhde laskee kohti sähköhyötysuhdetta. Siksi yhteistuotantovoimalaa ajetaan lämmön tarpeen mukaan: kesällä pienemmällä teholla tai ei ollenkaan, ja sähkö tuotetaan muualla.

### Yleisiä virheitä
- Tonnit tunnissa jaetaan suoraan tunnilla ilman muunnoksia, jolloin teho saadaan yksikössä $\text{MJ/h}$ ja verrataan megawatteihin.
- Kokonaishyötysuhteeseen lasketaan vain sähkö tai hyötysuhde lasketaan sähkötehosta ($70 : 30$).
- c-kohdassa sähkö- ja lämpöteho lasketaan yhteen ja jaetaan yhdellä hyötysuhteella, vaikka laitoksia on kaksi.
- c-kohdassa hyötysuhteet kerrotaan keskenään, vaikka laitokset eivät ole peräkkäin vaan rinnakkain.

### Hyväksytään myös
- a-kohdassa $P_0 \approx 111\,\text{MW}$ ja jatkokohdat sillä laskettuina: $\eta_\text{s} \approx 27\,\%$ ja $\eta_\text{kok} \approx 90\,\%$.

## fy9-energia-s3

### a)
**Kysytty:** vuorokauden sähkönkulutus $E$ ulkolämpötilan $T$ funktiona kuvaajana ja siihen sovitettu malli
**Kuvaaja:** Vaaka-akselilla on ulkolämpötila $T\ ({}^\circ\text{C})$ ja pystyakselilla vuorokauden kulutus $E\ (\text{kWh})$. Vaaka-akselille tarvitaan negatiivisia lämpötiloja, ja asteikko jatkuu c- ja d-kohtia varten $-30\,{}^\circ\text{C}$:sta $+20\,{}^\circ\text{C}$:seen.

<svg data-fig="fy9-energia-s3-graph" viewBox="0 0 600 440" role="img" aria-label="Kuvaaja: talon sähkönkulutus vuorokaudessa E ulkolämpötilan T funktiona. Kahdeksan mustaa pistettä lämpötiloissa −19…2 °C. Pisteisiin on sovitettu laskeva suora, jota on jatkettu katkoviivana molempiin suuntiin. Suora kulkee pisteiden (−20 °C; 191 kWh) ja (0 °C; 93 kWh) kautta; nämä kaksi suoran pistettä on ympyröity, ja niistä luetaan kulmakerroin noin −4,9 kWh asteelta. Lämpötilassa −28 °C suoralta luetaan noin 230 kWh. Suora laskee muun kulutuksen tasolle 12 kWh noin lämpötilassa 17 °C." style="max-width:100%;font-size:24px">
  <line x1="125.5" y1="390" x2="125.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="167" y1="390" x2="167" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="209" y1="390" x2="209" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="250.5" y1="390" x2="250.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="292" y1="390" x2="292" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="333.5" y1="390" x2="333.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="375" y1="390" x2="375" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="417" y1="390" x2="417" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="458.5" y1="390" x2="458.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="500" y1="390" x2="500" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="84" y1="326" x2="500" y2="326" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="84" y1="262" x2="500" y2="262" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="84" y1="198" x2="500" y2="198" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="84" y1="134" x2="500" y2="134" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="84" y1="70" x2="500" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="83" y1="390" x2="514" y2="390" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M526,390 L513,396 L513,384 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="84" y1="391" x2="84" y2="56" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M84,44 L90,57 L78,57 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="125.5" y1="390" x2="125.5" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="167" y1="390" x2="167" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="144.5" y="399.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$-20$</div></foreignObject>
  <line x1="209" y1="390" x2="209" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="250.5" y1="390" x2="250.5" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="228" y="399.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$-10$</div></foreignObject>
  <line x1="292" y1="390" x2="292" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="333.5" y1="390" x2="333.5" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="323.5" y="399.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0$</div></foreignObject>
  <line x1="375" y1="390" x2="375" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="417" y1="390" x2="417" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="400.5" y="399.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10$</div></foreignObject>
  <line x1="458.5" y1="390" x2="458.5" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="500" y1="390" x2="500" y2="397" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="483.5" y="399.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$20$</div></foreignObject>
  <line x1="77" y1="326" x2="84" y2="326" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="311.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$50$</div></foreignObject>
  <line x1="77" y1="262" x2="84" y2="262" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="27" y="247.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="77" y1="198" x2="84" y2="198" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="27" y="183.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="77" y1="134" x2="84" y2="134" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="27" y="119.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="77" y1="70" x2="84" y2="70" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="27" y="55.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$250$</div></foreignObject>
  <foreignObject x="532" y="375.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$T\ ({}^\circ\text{C})$</div></foreignObject>
  <foreignObject x="74" y="13.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$E\ (\text{kWh})$</div></foreignObject>
  <line x1="333.5" y1="390" x2="333.5" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <polyline points="175.5,152 350,284" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="92.5,89.5 175.5,152" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <polyline points="350,284 483.5,384" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <circle cx="300.5" cy="246.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="250.5" cy="212" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="200.5" cy="167.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="175.5" cy="152" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="225.5" cy="191.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="275.5" cy="228.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="325.5" cy="262" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="350" cy="284" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="167" cy="145.5" r="11" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="333.5" cy="271" r="11" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="100.5" y1="96" x2="100.5" y2="390" stroke="#e8590c" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="84" y1="96" x2="100.5" y2="96" stroke="#e8590c" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="471" y1="374.5" x2="471" y2="390" stroke="#1971c2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="84" y1="374.5" x2="471" y2="374.5" stroke="#1971c2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="134" y="68.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$230\,\text{kWh}$</div></foreignObject>
  <foreignObject x="125.5" y="341" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$12\,\text{kWh}$</div></foreignObject>
  <foreignObject x="283.5" y="119.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$k \approx -4{,}9\,\text{kWh}/{}^\circ\text{C}$</div></foreignObject>
</svg>

Kuvaajassa ympyröidyt kohdat ovat ne kaksi suoran pistettä, joista b-kohdan kulmakerroin luetaan. Katkoviiva on suoran jatke mitatun alueen ulkopuolelle (c- ja d-kohta).

**Mallivastaus:** Pisteet ovat lähes suoralla: kulutus kasvaa tasaisesti, kun ulkolämpötila laskee. Pisteisiin sovitetaan yksi laskeva suora, joka kulkee pisteiden lomitse, eikä pisteitä yhdistetä murtoviivaksi päivien järjestyksessä. Pisteiden pieni heilunta suoran molemmin puolin johtuu esimerkiksi tuulesta, auringosta ja saunomisesta, joita lämpötila ei kerro. Suoraa on kuvassa jatkettu katkoviivana mitatun alueen ulkopuolelle c- ja d-kohtia varten.

### b)
**Annettu:** a-kohdan kuvaaja ja suoralta luetut pisteet; vuorokausi $t = 24\,\text{h}$
**Kysytty:** suoran kulmakerroin $k$ ja lämmitystehon kasvu kelviniä kohti $\dfrac{\Delta P}{\Delta T}$ yksikössä $\text{W/K}$
**Periaate:** Suora kertoo, että vuorokauden energia kasvaa yhtä paljon jokaista lämpötila-asteen laskua kohti. Kulmakerroin on energian muutos yhtä astetta kohti. Koska vuorokauden energia on keskiteho kertaa vuorokauden pituus, tehon muutos saadaan jakamalla energian muutos ajalla (luku *Teho*). Lämpötilaeron muutos on sama celsiusasteina ja kelvineinä.
**Kuvaajan lukeminen:** Suoralta luetaan kaksi kaukana toisistaan olevaa pistettä, ei mittauspisteitä: $(-20\,{}^\circ\text{C};\ 191\,\text{kWh})$ ja $(0\,{}^\circ\text{C};\ 93\,\text{kWh})$.
**Kaava:** $k = \dfrac{\Delta E}{\Delta T}$ ja $P = \dfrac{E}{t}$, joten $\dfrac{\Delta P}{\Delta T} = \dfrac{|k|}{t}$
**Muunnokset:** $1\,\text{kWh} : 1\,\text{h} = 1\,\text{kW} = 1000\,\text{W}$, joten $\text{kWh}$ jaettuna tunneilla antaa kilowatteja. $1\,{}^\circ\text{C}$:n muutos on $1\,\text{K}$.
**Sijoitus:** $k = \dfrac{93\,\text{kWh} - 191\,\text{kWh}}{0\,{}^\circ\text{C} - (-20\,{}^\circ\text{C})} = \dfrac{-98\,\text{kWh}}{20\,{}^\circ\text{C}} = -4{,}9\,\text{kWh}/{}^\circ\text{C}$ ja $\dfrac{\Delta P}{\Delta T} = \dfrac{4{,}9\,\text{kWh}}{24\,\text{h} \cdot 1\,\text{K}} = 0{,}204\,\text{kW}/\text{K} = 204\,\text{W}/\text{K}$
**Vastaus:** Kulmakerroin on noin $-4{,}9\,\text{kWh}$ astetta kohti vuorokaudessa, eli lämmitysteho kasvaa noin $200\,\text{W}$ jokaista kelviniä kohti, jonka ulkolämpötila laskee. Kaksi merkitsevää numeroa, koska kuvaajalta luetun kulmakertoimen epävarmuus on noin $\pm 0{,}2\,\text{kWh}$ astetta kohti.
**Järkevyys:** Mallin mukaan lämmitystä tarvitaan alle noin $17\,{}^\circ\text{C}$:n ulkolämpötilassa (d-kohta). Kun ulkona on $-20\,{}^\circ\text{C}$, lämmitysteho on noin $$
\begin{aligned}
&36{,}5\,\text{K} \cdot 0{,}204\,\text{kW}/\text{K} \\
&\approx 7{,}5\,\text{kW}
\end{aligned}
$$, sama kuin $$
\begin{aligned}
&(191 - 12)\,\text{kWh} : 24\,\text{h} \\
&\approx 7{,}5\,\text{kW}
\end{aligned}
$$, mikä sopii omakotitalon sähkölämmitykseen. Pienimmän neliösumman suora antaa saman: $-4{,}89\,\text{kWh}$ astetta kohti eli $204\,\text{W/K}$.

### c)
**Annettu:** a-kohdan suora, b-kohdan kulmakerroin $k = -4{,}9\,\text{kWh}$ astetta kohti ja suoran piste $(T_0;\ E_0) = (0\,{}^\circ\text{C};\ 93\,\text{kWh})$; arvioitava lämpötila $T = -28\,{}^\circ\text{C}$
**Kysytty:** vuorokauden kulutus $E$ kilowattitunteina ja arvion luotettavuus
**Periaate:** Suora on malli kulutuksesta. Mitatun alueen ulkopuolinen arvo saadaan jatkamalla suoraa eli ekstrapoloimalla, mikä on perusteltua vain, jos sama malli pätee myös siellä.
**Kuvaajan lukeminen:** Katkoviivana jatketulta suoralta luetaan lämpötilan $-28\,{}^\circ\text{C}$ kohdalta noin $230\,\text{kWh}$.
**Kaava:** $E = E_0 + k\,(T - T_0)$, missä $(T_0;\ E_0)$ on suoran tunnettu piste ja $k$ sen kulmakerroin
**Muunnokset:** Ei tarvita: lämpötila ja kulmakerroin ovat samoissa yksiköissä kuin kuvaajassa.
**Sijoitus:** $$
\begin{aligned}
E &= 93\,\text{kWh} \\
&+ (-4{,}9\,\text{kWh}/{}^\circ\text{C}) \\
&\cdot (-28\,{}^\circ\text{C} - 0\,{}^\circ\text{C}) \\
&= 93\,\text{kWh} + 137{,}2\,\text{kWh} \\
&= 230{,}2\,\text{kWh}
\end{aligned}
$$
**Vastaus:** noin $230\,\text{kWh}$ vuorokaudessa, kaksi merkitsevää numeroa kuten kulmakerroin. Arvio on ekstrapolointi $9\,\text{K}$ kylmimmän mittauksen $-19\,{}^\circ\text{C}$ ulkopuolelle. Se pätee, jos lämpöhäviöt kasvavat edelleen suoraan lämpötilaeron mukana; kova tuuli suurentaa kulutusta, ja jos lämmittimien yhteenlaskettu teho on alle noin $9\,\text{kW}$, ne eivät riitä ja sisälämpötila laskee.
**Järkevyys:** Kulutus on suunnilleen kaksi ja puoli kertaa niin suuri kuin nollassa asteessa, ja keskiteho $230\,\text{kWh} : 24\,\text{h} \approx 9{,}6\,\text{kW}$ on omakotitalon sähkölämmityksen yläpäässä. Esimerkkihinnalla $0{,}20\,\text{€/kWh}$ päivä maksaisi noin $46\,\text{€}$.

### d)
**Kysytty:** ulkolämpötila, jossa lämmitystä ei mallin mukaan tarvita, ja miksi se ei ole $21\,{}^\circ\text{C}$
**Periaate:** Kun lämmitystä ei tarvita, kulutus on pelkkä muu sähkönkulutus $E_\text{muu} = 12\,\text{kWh}$, joten suoralta $E = E_0 + kT$ ratkaistaan $T = \dfrac{E_\text{muu} - E_0}{k}$. Energia säilyy: kaikki sisällä käytetty sähköenergia muuttuu lopulta talon sisäenergiaksi, ja myös ihmiset ja auringonsäteily tuovat taloon energiaa (luku *Energialajit ja energian säilyminen*).
**Mallivastaus:** Jatketulta suoralta luetaan, että kulutus laskee muun kulutuksen tasolle $12\,\text{kWh}$ noin lämpötilassa $16$–$17\,{}^\circ\text{C}$ (suoran yhtälöstä $T = \dfrac{E_\text{muu} - E_0}{k} = \dfrac{12\,\text{kWh} - 93\,\text{kWh}}{-4{,}9\,\text{kWh}/{}^\circ\text{C}} = 16{,}5\,{}^\circ\text{C}$). Talo tarvitsee lämmitystä siis vasta, kun ulkona on kylmempää. Lämpötila on noin $4\,\text{K}$ sisälämpötilaa $21\,{}^\circ\text{C}$ alempi, koska valaistuksen, ruoanlaiton ja laitteiden sähköenergia muuttuu talossa sisäenergiaksi.

Lisäksi asukkaat lämmittävät taloa, ja ikkunoista tuleva auringonsäteily lisää energiaa. Nämä korvaavat pienen lämpötilaeron lämpöhäviöt, joten lämmittimiä tarvitaan vain lopun kattamiseen. Tulos on suuntaa antava: se perustuu talvipäivien suoraan, jota jatketaan pitkälle mitatun alueen ulkopuolelle, eikä aineisto erottele aurinkoa ja tuulta.

### Yleisiä virheitä
- Pisteet yhdistetään murtoviivaksi päivämäärän järjestyksessä, jolloin kuvaaja ei näytä riippuvuutta lämpötilasta.
- Kulmakerroin lasketaan kahdesta vierekkäisestä mittauspisteestä eikä sovitetusta suorasta.
- b-kohdassa kilowattitunnit tulkitaan suoraan kilowateiksi jakamatta vuorokauden tunneilla, jolloin tulokseksi tulee $4900\,\text{W/K}$.
- c-kohdassa ekstrapolointia ei mainita lainkaan tai tulosta pidetään varmana.
- d-kohdassa vastataan, että lämmitys loppuu $21\,{}^\circ\text{C}$:ssa, koska sisällä on silloin sama lämpötila.

### Hyväksytään myös
- Kulmakerroin $-4{,}7$…$-5{,}1\,\text{kWh}$ astetta kohti, kun suora on sovitettu silmämääräisesti pisteiden lomitse, ja sen mukaiset tulokset: b-kohdassa $192$–$216\,\text{W/K}$, c-kohdassa $220$–$240\,\text{kWh}$ ja d-kohdassa $15$–$18\,{}^\circ\text{C}$.

## fy9-energia-s4

### a)
**Kysytty:** riittävätkö kaksi tuulivoimalaa ja akku korvaamaan dieselvoimalan
**Periaate:** Vuoden energia on keskiteho kertaa vuoden tunnit (luku *Energiantuotantotavat ja niiden vertailu*). Sähköverkossa tuotannon on kuitenkin vastattava kulutusta joka hetki, joten energian lisäksi on tarkasteltava tehoa ja varastoa.
**Mallivastaus:** Tuulivoimaloiden keskiteho on $P_\text{ka} = k\,N\,P_\text{nim}$ ja vuoden energia $E = P_\text{ka}\,t$, missä keskiteho on osuus $k = 0{,}30$ nimellistehosta, voimaloita on $N = 2$ ja nimellisteho on $P_\text{nim} = 1{,}0\,\text{MW}$. Keskiteho on $0{,}30 \cdot 2 \cdot 1{,}0\,\text{MW} = 0{,}60\,\text{MW}$, joten vuodessa ne tuottavat $0{,}60\,\text{MW} \cdot 8760\,\text{h} \approx 5{,}3\,\text{GWh}$. Se on enemmän kuin saaren kulutus $3{,}0\,\text{GWh}$, joten väitteen ensimmäinen osa pitää vuoden energian osalta.

Vuoden keskiarvo ei kuitenkaan riitä, koska sähköä on tuotettava joka hetki yhtä paljon kuin sitä kulutetaan: tyynellä tuulivoimalat eivät tuota mitään. Täysi akku kattaa talven huippukulutuksen vain $2{,}0\,\text{MWh} : 1{,}2\,\text{MW} \approx 1{,}7$ tuntia, ja tyyni pakkasjakso voi kestää päiviä. Dieseliä ei siksi voi purkaa, ellei saarelle saada muuta säätövoimaa tai yhteyttä mantereen verkkoon.

### b)
**Kysytty:** vaihtoehtojen vertailu ainakin kolmella perusteella ja perusteltu suositus
**Periaate:** Tuotantotapoja verrataan samoilla perusteilla: säädettävyys ja toimitusvarmuus, päästöt, polttoaineen kuljetus ja varastointi sekä hinta (luvut *Energiantuotantotavat ja niiden vertailu* ja *Energiantuotanto, ympäristö ja ilmastonmuutos*).
**Mallivastaus:**

- *Säädettävyys ja toimitusvarmuus.* Dieselvoimala on säädettävä ja riittää huippuun ($1{,}5\,\text{MW} > 1{,}2\,\text{MW}$). Tuulivoima on sääriippuvaista, eikä akku kata pitkää tyyntä. Kaapeli tuo saarelle koko mantereen verkon säätövoiman, ja sen $5\,\text{MW}$ riittää huippuun.
- *Päästöt.* Diesel tuottaa noin $2100\,\text{t}$ hiilidioksidia vuodessa (c-kohta). Tuulivoiman elinkaaren päästöt ovat siitä vain pieni osa, ja kaapelin sähkön päästöt riippuvat mantereen tuotantotavoista.
- *Kuljetus ja häviöt.* Diesel on tuotava laivalla, mikä on kallista, ja jäätalvi voi keskeyttää kuljetukset. Kaapelin siirtohäviö on vain noin $3\,\%$: saaren $3{,}0\,\text{GWh}$:a varten mantereelta lähetetään noin $3{,}1\,\text{GWh}$.
- *Hinta.* Kaapeli ja tuulivoimalat ovat suuria investointeja, mutta niissä ei ole polttoainekuluja.

Suositus: merikaapeli ja tuulivoimalat yhdessä. Kaapeli takaa sähkön tyynellä ja vie ylijäämän mantereelle, tuulivoima vähentää päästöjä, ja nykyinen dieselvoimala jää varavoimaksi kaapelivian varalle.

### c)
**Kysytty:** dieselvoimalan vuotuinen hiilidioksidipäästö ja arvio väitteestä ”tuulivoima on täysin päästötöntä”
**Periaate:** Päästö on energia kertaa päästökerroin, $m = e \cdot E$. Tuotantotapoja verrataan elinkaaren päästöillä, joihin kuuluvat myös rakentaminen, kuljetukset ja purku (luku *Energiantuotanto, ympäristö ja ilmastonmuutos*).
**Mallivastaus:** Kulutus kilowattitunteina on $3{,}0\,\text{GWh} = 3{,}0 \cdot 10^{6}\,\text{kWh}$, joten dieselvoimalan päästö on $$
\begin{aligned}
m &= e \cdot E \\
&= 700\,\text{g}/\text{kWh} \cdot 3{,}0 \\
&\cdot 10^{6}\,\text{kWh} \\
&= 2{,}1 \cdot 10^{9}\,\text{g}
\end{aligned}
$$. Sijoitetaan $1\,\text{g} = 10^{-6}\,\text{t}$: päästö on noin $2100\,\text{t}$ hiilidioksidia vuodessa, eli noin $5\,\text{t}$ asukasta kohti ($400$ asukasta), mikä on järkevä suuruusluokka. Tuulivoimala ei käytössä polta mitään, mutta sen teräksen ja betonin valmistus, kuljetus, rakentaminen ja purku aiheuttavat päästöjä.

Elinkaaren päästökerroin on siksi muutamia kymmeniä grammoja kilowattituntia kohti tai vähemmän, ei nolla. Väite on siis epätarkka: tuulivoima on vähäpäästöistä, ja sen päästöt ovat vain murto-osa dieselin päästöistä, mutta täysin päästötöntä se ei ole.

### Yleisiä virheitä
- a-kohdassa tuulivoimaloiden vuoden energia lasketaan nimellisteholla ($2{,}0\,\text{MW} \cdot 8760\,\text{h} = 17{,}5\,\text{GWh}$), jolloin keskitehoa ei oteta huomioon.
- Akun kapasiteettia ($\text{MWh}$) verrataan suoraan kulutushuippuun ($\text{MW}$), vaikka toinen on energia ja toinen teho.
- b-kohdassa luetellaan vaihtoehtojen ominaisuuksia vertaamatta niitä toisiinsa tai tekemättä suositusta.
- c-kohdassa gigawattitunnit kerrotaan suoraan päästökertoimella ilman muunnosta kilowattitunneiksi.

## fy9-energia-s5

### a)
**Annettu:** raportista vesi $m = 1{,}0\,\text{kg}$, alkulämpötila $T_1 = 15\,{}^\circ\text{C}$, loppulämpötila $T_2 = 96\,{}^\circ\text{C}$, aika $t = 3\,\text{min}\ 5\,\text{s}$, arvokilven teho $P = 2200\,\text{W}$; $c = 4190\,\text{J/(kg}\cdot\text{K)}$
**Kysytty:** keittimen hyötysuhde $\eta$ raportin tiedoista
**Periaate:** Hyötysuhde on veteen siirtyneen energian osuus keittimen ottamasta sähköenergiasta (luku *Hyötysuhde*). Veteen siirtynyt energia on vedelle siirtynyt lämpömäärä $Q = cm\Delta T$, koska vesi lämpenee eikä raportin mukaan kiehu pois (luku *Aineen lämpeneminen ja jäähtyminen*). Sähköenergia on teho kertaa aika.
**Kaava:** $\eta = \dfrac{Q}{E}$, missä $Q = cm\,(T_2 - T_1)$ ja $E = P\,t$, joten $\eta = \dfrac{cm\,(T_2 - T_1)}{P\,t}$
**Muunnokset:** $3\,\text{min}\ 5\,\text{s} = 3 \cdot 60\,\text{s} + 5\,\text{s} = 185\,\text{s}$. Lämpötilaero on sama celsiusasteina ja kelvineinä: $96\,{}^\circ\text{C} - 15\,{}^\circ\text{C} = 81\,\text{K}$.
**Sijoitus:** $\eta = \dfrac{4190\,\text{J}/(\text{kg} \cdot \text{K}) \cdot 1{,}0\,\text{kg} \cdot 81\,\text{K}}{2200\,\text{W} \cdot 185\,\text{s}} = \dfrac{339\,390\,\text{J}}{407\,000\,\text{J}} = 0{,}834 = 83{,}4\,\%$
**Vastaus:** $\eta \approx 83\,\%$, kaksi merkitsevää numeroa kuten vesimäärä $1{,}0\,\text{kg}$ ja lämpötilaero $81\,\text{K}$. Ryhmän luku on laskettu oikein.
**Järkevyys:** Hyötysuhde on alle $100\,\%$ ja vedenkeittimelle tavallista suuruusluokkaa: lämmityselementti on veden sisällä, joten suurin osa energiasta päätyy veteen. Häviöiksi jää $407\,\text{kJ} - 339\,\text{kJ} \approx 68\,\text{kJ}$, joka lämmittää kannua ja ilmaa.

### b)
**Kysytty:** onko johtopäätös perusteltu, mittauksen tärkeimmät virhelähteet ja niiden vaikutuksen suunta
**Periaate:** Johtopäätös on perusteltu vain, jos ero väitettyyn arvoon on suurempi kuin tuloksen epävarmuus (luku *Mittaaminen ja mittauksen luotettavuus*). Virhelähteen vaikutus arvioidaan laskemalla tulos uudelleen muutetulla arvolla.
**Mallivastaus:** Ryhmän johtopäätös ei ole perusteltu, koska tuloksen epävarmuus on useita prosenttiyksiköitä ja mittaus tehtiin vain kerran.

- *Teho arvokilvestä.* Arvokilven teho on nimellisarvo, ei mitattu, ja todellinen teho riippuu verkkojännitteestä. Jos se olisi $2100\,\text{W}$, hyötysuhteeksi tulisi $87\,\%$; jos yli $2200\,\text{W}$, tulos olisi alle $83\,\%$. Sähköenergia pitäisi mitata energiamittarilla.
- *Loppulämpötila.* Vesi kiehui eli oli noin $100\,{}^\circ\text{C}$, kun keitin sammui, mutta lämpötila mitattiin vasta kannen avaamisen jälkeen. Mittaus antaa liian pienen lämpötilaeron ja siksi liian pienen hyötysuhteen; $100\,{}^\circ\text{C}$:lla tulos olisi $88\,\%$.
- *Vesimäärä.* Kannun asteikko on epätarkka. Jos vettä oli $1{,}05\,\text{kg}$, tulos olisi $88\,\%$; jos $0{,}95\,\text{kg}$, se olisi $79\,\%$. Vesi pitäisi punnita.
- *Kannun lämpeneminen ja höyrystyminen.* Osa energiasta lämmittää kannua ja osa höyrystää vettä kiehumisen aikana. Ne ovat todellisia häviöitä, mutta se, otetaanko ne huomioon, riippuu siitä, mitä valmistaja laskee hyödyksi.

Myöhään luettu loppulämpötila pienentää tulosta varmasti. Arvokilven teho ja kannun asteikko voivat muuttaa sitä kumpaan suuntaan tahansa: todellinen teho riippuu verkkojännitteestä ja voi olla yli tai alle $2200\,\text{W}$. Todellinen hyötysuhde voi siis hyvin olla lähellä $90\,\%$. Väitteen kumoamiseen tarvitaan mitattu sähköenergia, punnittu vesi ja useita toistoja.

### c)
**Kysytty:** koesuunnitelma, jolla selvitetään, riippuuko hyötysuhde vesimäärästä
**Periaate:** Kokeessa muutetaan vain yhtä muuttujaa, vesimäärää, ja pidetään muut vakioina. Suureet mitataan mahdollisimman suoraan, ja mittaukset toistetaan, jotta satunnaisen vaihtelun suuruus nähdään (luku *Mittaaminen ja mittauksen luotettavuus*).
**Mallivastaus:**

- *Muuttujat.* Muutettava suure on veden massa, esimerkiksi $0{,}50\,\text{kg}$, $0{,}75\,\text{kg}$, $1{,}0\,\text{kg}$, $1{,}25\,\text{kg}$ ja $1{,}5\,\text{kg}$. Vakiona pidetään sama keitin, sama alkulämpötila (vesi samasta astiasta), kansi kiinni ja keittimen alkulämpötila: kannun annetaan jäähtyä huoneenlämpöiseksi tai se huuhdellaan kylmällä vedellä mittausten välissä.
- *Mittaukset.* Vesi punnitaan vaa'alla. Keitin kytketään energiamittarin kautta, joka näyttää sähköenergian suoraan. Lämmitys lopetetaan ennen kiehumista, esimerkiksi kun sekoitetun veden lämpötila on $80\,{}^\circ\text{C}$, jotta höyrystyminen ei vääristä tulosta; lämpötila mitataan heti katkaisun jälkeen sekoittaen.
- *Toistot ja tulokset.* Jokainen vesimäärä mitataan kolme kertaa. Hyötysuhde lasketaan kaavalla $\eta = \tfrac{cm\Delta T}{E}$, ja tulokset esitetään kuvaajana hyötysuhde vesimäärän funktiona toistojen hajonnan kanssa.

Jos hyötysuhde kasvaa vesimäärän kasvaessa, syy on todennäköisesti kannun lämpeneminen: se vie lähes saman energian joka kerta, joten se on suurempi osa pienen vesimäärän energiasta.

### Yleisiä virheitä
- a-kohdassa lämpötilaeroon lisätään $273$, vaikka ero on kelvineinä ja celsiusasteina yhtä suuri, tai käytetään loppulämpötilaa $96\,{}^\circ\text{C}$ lämpötilaerona.
- Aika kirjoitetaan $3{,}5\,\text{min}$:ksi; $3\,\text{min}\ 5\,\text{s}$ on $185\,\text{s}$.
- b-kohdassa todetaan vain ”mittausvirheitä oli”, nimeämättä virhelähdettä tai sen vaikutuksen suuntaa.
- c-kohdassa muutetaan samaan aikaan vesimäärää ja keitintä tai lämmitetään eri lämpötiloihin, jolloin vaikutuksia ei voi erottaa.

### Hyväksytään myös
- c-kohdassa lämmityksen voi lopettaa myös keittimen sammumiseen, jos loppulämpötila mitataan heti ja kannen ollessa kiinni, ja suunnitelma toteaa höyrystymisen vaikutuksen.

## fy9-energia-s6

### a)
**Annettu:** yläaltaan tilavuus $V = 7{,}50 \cdot 10^{4}\,\text{m}^3$, veden tiheys $\rho = 1000\,\text{kg/m}^3$, korkeusero $h = 1{,}20\,\text{km}$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** veden potentiaalienergia $E_\text{p}$ ala-altaaseen verrattuna megawattitunteina
**Periaate:** Kun ala-allas valitaan nollatasoksi, korkeudella $h$ olevan veden potentiaalienergia on yhtä suuri kuin työ, joka tarvitaan sen nostamiseen tasaisesti ylös, $mgh$ (luvut *Työ ja energia* ja *Liike-energia, potentiaalienergia ja mekaaninen energia*). Altaan korkeus on pieni korkeuseroon verrattuna, joten kaikki vesi on noin korkeudella $h$.
**Kaava:** $m = \rho V$ ja $E_\text{p} = mgh$, joten $E_\text{p} = \rho V g h$
**Muunnokset:** $1{,}20\,\text{km} = 1{,}20 \cdot 1000\,\text{m} = 1200\,\text{m}$. Megawattitunti sijoittamalla: $1\,\text{MWh} = 10^{6}\,\text{W} \cdot 3600\,\text{s} = 3{,}6 \cdot 10^{9}\,\text{J}$.
**Sijoitus:** $$
\begin{aligned}
E_\text{p} &= 1000\,\text{kg}/\text{m}^3 \cdot 7{,}50 \\
&\cdot 10^{4}\,\text{m}^3 \cdot 9{,}81\,\text{m}/\text{s}^2 \\
&\cdot 1200\,\text{m} \\
&= 8{,}829 \cdot 10^{11}\,\text{J} \\
&= \dfrac{8{,}829 \cdot 10^{11}}{3{,}6 \cdot 10^{9}}\,\text{MWh} \\
&= 245{,}3\,\text{MWh}
\end{aligned}
$$
**Vastaus:** $E_\text{p} \approx 245\,\text{MWh}$, kolme merkitsevää numeroa kuten tilavuus $7{,}50 \cdot 10^{4}\,\text{m}^3$ ja korkeusero $1{,}20\,\text{km}$.
**Järkevyys:** Kilogramma vettä saa $1200\,\text{m}$:n pudotuksesta noin $12\,\text{kJ}$, eli yksi kuutio noin $12\,\text{MJ} \approx 3{,}3\,\text{kWh}$. $75\,000$ kuutiota antaa siis noin $250\,\text{MWh}$, sama suuruusluokka.

### b)
**Annettu:** a-kohdasta $E_\text{p} = 245{,}3\,\text{MWh}$; turbiinin ja generaattorin hyötysuhde $\eta_\text{t} = 88\,\%$; tyhjennysaika $t = 6{,}0\,\text{h}$
**Kysytty:** voimalan sähköteho $P$ megawatteina
**Periaate:** Turbiini ja generaattori muuttavat virtaavan veden energian sähköksi, ja hyötysuhde kertoo sähköksi tulevan osuuden. Allas tyhjennetään tasaisesti, joten teho on sähköenergia jaettuna ajalla (luku *Teho*).
**Kaava:** $E_\text{s} = \eta_\text{t}\,E_\text{p}$ ja $P = \dfrac{E_\text{s}}{t}$, joten $P = \dfrac{\eta_\text{t}\,E_\text{p}}{t}$
**Muunnokset:** $88\,\% = 0{,}88$. Megawattitunnit jaettuna tunneilla antaa suoraan megawatteja: $\text{MWh} : \text{h} = \text{MW}$.
**Sijoitus:** $P = \dfrac{0{,}88 \cdot 245{,}3\,\text{MWh}}{6{,}0\,\text{h}} = \dfrac{215{,}8\,\text{MWh}}{6{,}0\,\text{h}} = 35{,}97\,\text{MW}$
**Vastaus:** $P \approx 36\,\text{MW}$, kaksi merkitsevää numeroa kuten tyhjennysaika $6{,}0\,\text{h}$ ja hyötysuhde $88\,\%$.
**Järkevyys:** Teho vastaa noin kymmentä suurta tuulivoimalaa tai noin $16\,000$ vedenkeitintä. Sähköenergia $216\,\text{MWh}$ on pienempi kuin potentiaalienergia $245\,\text{MWh}$, kuten energian säilymisen ja häviöiden mukaan pitää.

### c)
**Annettu:** $E_\text{p} = 245{,}3\,\text{MWh}$; pumpun ja moottorin hyötysuhde $\eta_\text{p} = 85\,\%$; b-kohdasta $\eta_\text{t} = 88\,\%$ ja sähköenergia $E_\text{s} = 215{,}8\,\text{MWh}$
**Kysytty:** pumppaukseen verkosta otettava sähköenergia $E_\text{verkko}$ ja varaston kokonaishyötysuhde $\eta$
**Periaate:** Pumppauksessa sähköenergia muuttuu veden potentiaalienergiaksi, ja vain osa $\eta_\text{p}$ siitä tulee hyödyksi, joten verkosta on otettava enemmän kuin vedelle tulee potentiaalienergiaa. Täyttö ja tyhjennys ovat peräkkäiset vaiheet, joten kokonaishyötysuhde on niiden tulo (luku *Energiantuotanto ja voimalaitosten hyötysuhde*).
**Kaava:** $\eta_\text{p} = \dfrac{E_\text{p}}{E_\text{verkko}}$, joten $E_\text{verkko} = \dfrac{E_\text{p}}{\eta_\text{p}}$, ja $\eta = \eta_\text{p}\,\eta_\text{t}$
**Muunnokset:** $85\,\% = 0{,}85$ ja $88\,\% = 0{,}88$; energiat pysyvät megawattitunteina.
**Sijoitus:** $E_\text{verkko} = \dfrac{245{,}3\,\text{MWh}}{0{,}85} = 288{,}5\,\text{MWh}$ ja $\eta = 0{,}85 \cdot 0{,}88 = 0{,}748 = 74{,}8\,\%$
**Vastaus:** Verkosta otetaan noin $290\,\text{MWh}$ (kaksi merkitsevää numeroa kuten hyötysuhde $85\,\%$; tarkemmin $289\,\text{MWh}$), ja kokonaishyötysuhde on noin $75\,\%$.
**Järkevyys:** Tarkistus energioista: $$
\begin{aligned}
&E_\text{s} : E_\text{verkko} \\
&= 215{,}8\,\text{MWh} : 288{,}5\,\text{MWh} \\
&= 0{,}748
\end{aligned}
$$, sama kuin hyötysuhteiden tulo. Noin neljännes energiasta muuttuu putkissa, pumpussa, turbiinissa ja generaattoreissa sisäenergiaksi, mikä on pumppuvoimaloille tyypillistä.

### d)
**Kysytty:** pitääkö väite ”voimala tuottaa joka päivä $216\,\text{MWh}$ sähköä”, ja miksi voimala silti voi olla hyödyllinen
**Periaate:** Energia säilyy: voimala voi antaa sähkönä enintään sen energian, joka siihen on pumppaamalla varastoitu, ja häviöiden takia vähemmän (luku *Energialajit ja energian säilyminen*). Varasto siirtää energiaa ajassa (luku *Energian siirtäminen: sähkö ja lämpö*).
**Mallivastaus:** Väite on harhaanjohtava. Pumppuvoimala ei tuota energiaa vaan varastoi sitä: jokaisella täytöllä ja tyhjennyksellä se ottaa verkosta noin $289\,\text{MWh}$ ja antaa takaisin noin $216\,\text{MWh}$, joten noin $73\,\text{MWh}$ muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön. Voimala on silti hyödyllinen, koska se siirtää energiaa ajassa.

Se täytetään, kun sähköä on tarjolla paljon ja halvalla, esimerkiksi tuulisena yönä, ja se tyhjennetään kulutushuipun aikaan tai tyynellä, kun sähköä on niukasti. Vesivoimana se on myös nopeasti säädettävää tehoa, jota sääriippuvainen tuulivoima tarvitsee rinnalleen. Oikea muotoilu olisi: ”Voimala ottaa verkosta $289\,\text{MWh}$ ja antaa takaisin $216\,\text{MWh}$ myöhemmin, silloin kun sähköä tarvitaan.”

### Yleisiä virheitä
- a-kohdassa massa lasketaan suoraan tilavuudesta ilman tiheyttä tai kilometrit unohdetaan muuntaa metreiksi.
- Joulet muunnetaan megawattitunneiksi jakamalla luvulla $3600$ tai $10^{6}$, mutta ei molemmilla.
- c-kohdassa potentiaalienergia kerrotaan pumpun hyötysuhteella, jolloin verkosta otettu energia olisi pienempi kuin vedelle varastoitunut.
- Kokonaishyötysuhde lasketaan keskiarvona $(85\,\% + 88\,\%) : 2$ tai yhteenlaskuna eikä tulona.

### Hyväksytään myös
- c-kohdan energia kolmella merkitsevällä numerolla $289\,\text{MWh}$ ja kokonaishyötysuhde $74{,}8\,\%$.

## fy9-energia-s7

### a)
**Annettu:** aineiston kaaviosta (tarkistettu 16.11.2026) kolmen auton ilmoitettu toimintamatka $s_\text{ilm}$ ja mitattu toimintamatka $s_\text{mit}$: Hyundai Inster $360\,\text{km}$ ja $256\,\text{km}$, Tesla Model Y $629\,\text{km}$ ja $359\,\text{km}$, Lucid Air $960\,\text{km}$ ja $520\,\text{km}$. Jos valitsit kaaviosta muut autot, lukusi ovat toiset, mutta ratkaisutapa on sama.
**Kysytty:** kuinka monta prosenttia mitattu toimintamatka poikkeaa ilmoitetusta, ja mitä vertailu osoittaa
**Periaate:** Suhteellinen ero kertoo, kuinka suuri osa vertailuarvosta ero on. Vertailuarvo on ilmoitettu toimintamatka, koska kysytään poikkeamaa siitä. Ero on negatiivinen, kun mitattu matka on ilmoitettua lyhyempi.
**Kaava:** Ero on $\Delta s = s_\text{mit} - s_\text{ilm}$, ja suhteellinen ero on $\dfrac{\Delta s}{s_\text{ilm}} = \dfrac{s_\text{mit} - s_\text{ilm}}{s_\text{ilm}}$
**Muunnokset:** Matkat ovat kilometreinä, joten yksiköt supistuvat. Desimaaliluku muutetaan prosenteiksi kertomalla sadalla: $-0{,}289 = -28{,}9\,\%$.
**Sijoitus:** Hyundai Inster: $$
\begin{aligned}
\dfrac{\Delta s}{s_\text{ilm}} &= \dfrac{256\,\text{km} - 360\,\text{km}}{360\,\text{km}} \\
&= \dfrac{-104\,\text{km}}{360\,\text{km}} \\
&= -0{,}289
\end{aligned}
$$
Tesla Model Y: $$
\begin{aligned}
\dfrac{\Delta s}{s_\text{ilm}} &= \dfrac{359\,\text{km} - 629\,\text{km}}{629\,\text{km}} \\
&= \dfrac{-270\,\text{km}}{629\,\text{km}} \\
&= -0{,}429
\end{aligned}
$$
Lucid Air: $$
\begin{aligned}
\dfrac{\Delta s}{s_\text{ilm}} &= \dfrac{520\,\text{km} - 960\,\text{km}}{960\,\text{km}} \\
&= \dfrac{-440\,\text{km}}{960\,\text{km}} \\
&= -0{,}458
\end{aligned}
$$
**Vastaus:** Mitattu toimintamatka oli Hyundai Insterillä $28{,}9\,\%$, Tesla Model Y:llä $42{,}9\,\%$ ja Lucid Airilla $45{,}8\,\%$ ilmoitettua lyhyempi, eli noin $29\,\%$, $43\,\%$ ja $46\,\%$.

Kolme merkitsevää numeroa vastaa kaaviosta luettuja matkoja, ja kokonaiset prosentit riittävät vertailuun. Vertailu osoittaa, että jokainen auto ajoi pakkasessa selvästi ilmoitettua lyhyemmän matkan ja että poikkeama vaihteli autosta toiseen noin $30\,\%$:sta lähes puoleen.
**Järkevyys:** Kolmen auton poikkeamien keskiarvo on $39{,}2\,\%$, lähellä aineiston ilmoittamaa kaikkien autojen keskiarvoa $38\,\%$. Yksi valituista autoista on keskiarvon alapuolella ja kaksi sen yläpuolella, kuten pitääkin, kun mukana on sekä lyhyen että pitkän toimintamatkan autoja.

### b)
**Annettu:** käytettävissä oleva akkuenergia $E = 75\,\text{kWh}$, toimintamatka leudolla säällä $s = 450\,\text{km}$, vertailumatka $s_{100} = 100\,\text{km}$; aineistosta (tarkistettu 16.11.2026) toimintamatkan keskimääräinen lyheneminen $38\,\%$
**Kysytty:** energia, jonka auto kuluttaa sadalla kilometrillä leudolla säällä, $E_{100}$, ja pakkasella, $E_{100,\text{k}}$; arvio oletuksesta, että akusta saadaan sama energia
**Periaate:** Keskimääräinen kulutus tarkoittaa, että energiaa kuluu jokaisella kilometrillä yhtä paljon, joten kulunut energia on suoraan verrannollinen matkaan. Energia säilyy: akusta saatava energia $E$ riittää matkaan $s$ (luku *Energialajit ja energian säilyminen*). Pakkasella energian oletetaan olevan sama, mutta se riittää lyhyempään matkaan $s_\text{k}$.
**Kaava:** $\dfrac{E_{100}}{s_{100}} = \dfrac{E}{s}$, joten $E_{100} = \dfrac{E\,s_{100}}{s}$. Pakkasella matka on $s_\text{k} = (1 - 0{,}38)\,s$ ja $E_{100,\text{k}} = \dfrac{E\,s_{100}}{s_\text{k}}$.
**Muunnokset:** $38\,\% = 0{,}38$. Energia pysyy kilowattitunteina ja matkat kilometreinä, joten kilometrit supistuvat.
**Sijoitus:** $$
\begin{aligned}
E_{100} &= \dfrac{75\,\text{kWh} \cdot 100\,\text{km}}{450\,\text{km}} \\
&= 16{,}67\,\text{kWh} \\
s_\text{k} &= 0{,}62 \cdot 450\,\text{km} = 279\,\text{km} \\
E_{100,\text{k}} &= \dfrac{75\,\text{kWh} \cdot 100\,\text{km}}{279\,\text{km}} \\
&= 26{,}88\,\text{kWh}
\end{aligned}
$$
**Vastaus:** Kulutus on leudolla säällä noin $17\,\text{kWh}$ ja pakkasella noin $27\,\text{kWh}$ sataa kilometriä kohti, kaksi merkitsevää numeroa kuten akkuenergia $75\,\text{kWh}$ ja lyheneminen $38\,\%$. Oletus ei pidä tarkasti paikkaansa: kylmästä akusta saadaan vähemmän energiaa kuin lämpimästä. Osa toimintamatkan lyhenemisestä johtuu siis pienemmästä energiasta eikä kulutuksen kasvusta, joten todellinen kulutus kasvaa vähemmän kuin malli antaa.
**Järkevyys:** Kulutus kasvaa mallissa kertoimella $\tfrac{1}{0{,}62} \approx 1{,}6$ eli enemmän kuin $38\,\%$, koska sama energia jaetaan lyhyemmälle matkalle. Aineiston mitatut kulutukset $21{,}2\,\text{kWh}$ ja $21{,}6\,\text{kWh}$ sataa kilometriä kohti ovat samaa suuruusluokkaa mutta pienempiä kuin mallin $27\,\text{kWh}$.

Mitatut kulutukset ovat kuitenkin muiden autojen kuin mallin auton, joten ne kertovat vain suuruusluokan. Energia matkaa kohti on myös voima, koska $W = Fs$: $$
\begin{aligned}
\dfrac{E}{s} &= \dfrac{75 \cdot 1000\,\text{W} \cdot 3600\,\text{s}}{450 \cdot 1000\,\text{m}} \\
&= 600\,\text{N}
\end{aligned}
$$
Se on henkilöautoa maantienopeudessa vastustavien voimien suuruusluokkaa.

### c)
**Kysytty:** miksi sähköauton energiankulutus kilometriä kohti kasvaa pakkasella, selitettynä lämpöopin, sähköopin ja mekaniikan avulla
**Periaate:** Energia säilyy, ja kaikki auton käyttämä energia otetaan samasta akusta. Lämpö siirtyy sitä nopeammin, mitä suurempi lämpötilaero on (luku *Lämmön siirtyminen, energiatasapaino ja ilmastonmuutos*). Sähkölaitteen teho on $P = UI$, ja resistanssissa muuttuu sisäenergiaksi teho $P = RI^2$ (luvut *Sähköteho ja vastuksen lämpeneminen* ja *Lähdejännite ja sisäinen resistanssi*). Tasaisella nopeudella moottori tekee työn $W = Fs$ vastusvoimia vastaan (luku *Ilmanvastus ja putoaminen ilmassa*).
**Mallivastaus:** Pakkasella sama akku antaa energiaa useampaan kohteeseen, ja auto liikkuu suurempia vastusvoimia vastaan.

- *Lämpöoppi.* Lämpö siirtyy lämpimästä matkustamosta ja akusta kylmään ympäristöön sitä nopeammin, mitä suurempi lämpötilaero on. Jos matkustamossa on $20\,{}^\circ\text{C}$, ero ulkoilmaan on Oslon $-7\,{}^\circ\text{C}$:ssa $27\,\text{K}$ ja Folldalin $-32\,{}^\circ\text{C}$:ssa $52\,\text{K}$ eli lähes kaksinkertainen. Lämpötilan ylläpito vaatii lämmitystehon, ja sähköautossa se otetaan ajoakusta. Polttomoottoriautossa matkustamo lämmitetään moottorin sisäenergialla, joka siirtyisi muuten lämpönä ympäristöön. Sähkömoottorin hyötysuhde on suuri, joten tällaista energiaa on vähän.
- *Sähköoppi.* Lämmitin ottaa akusta tehon $P = UI$ koko ajon ajan, joten siihen kuluu energia $E = Pt$. Jos lämmitysteho on esimerkiksi $3{,}0\,\text{kW}$ ja ajo kestää $5{,}0\,\text{h}$, lämmitys vie $15\,\text{kWh}$ eli viidesosan $75\,\text{kWh}$:n akusta. Lisäksi kylmän akun sisäinen resistanssi $R_\text{s}$ on suurempi. Akun sisällä muuttuu sisäenergiaksi teho $P = R_\text{s}I^2$, ja sisäisen resistanssin jännitehäviö $R_\text{s}I$ pienentää napajännitettä. Akusta saadaan siksi käyttöön vähemmän energiaa.
- *Mekaniikka.* Tasaisella nopeudella moottorin on tehtävä työ $W = Fs$ vastusvoimia vastaan, joten energiaa kuluu kilometrillä sitä enemmän, mitä suuremmat vastusvoimat ovat. Kylmä ilma on tiheämpää: ideaalikaasun tilanyhtälön $pV = nRT$ mukaan samassa paineessa ainemäärä tilavuutta kohti on $\tfrac{n}{V} = \tfrac{p}{RT}$, eli $-20\,{}^\circ\text{C}$:ssa noin $16\,\%$ suurempi kuin $+20\,{}^\circ\text{C}$:ssa. Auto syrjäyttää silloin joka metrillä suuremman massan ilmaa, joten ilmanvastus on suurempi. Lumi, sohjo ja pehmeät talvirenkaat kasvattavat vierimisvastusta.

Lämmitykseen ja akun sisäenergiaksi kulunut energia sekä suurempi työ vastusvoimia vastaan otetaan kaikki samasta akusta. Jokainen kilometri vaatii siksi akusta enemmän energiaa kuin leudolla säällä, ja kylmästä akusta energiaa saadaan vähemmän, joten toimintamatka lyhenee.

### d)
**Kysytty:** miksi pisimmälle ajaneen auton poikkeamasta ($45{,}8\,\%$, yksi testin suurimmista) ei voi päätellä, että auto kestäisi pakkasta muita huonommin
**Periaate:** Kahta mittaustulosta voi verrata vain, jos ne on mitattu samoissa olosuhteissa. Jos olosuhteet muuttuvat samalla kuin tutkittava kohde, erosta ei voi päätellä, kumpi sen aiheutti (luku *Mittaaminen ja mittauksen luotettavuus*).
**Mallivastaus:** Autot eivät ajaneet samoissa olosuhteissa. Aineiston mukaan (tarkistettu 16.11.2026) lämpötila laski reitin varrella Oslon noin $-7\,{}^\circ\text{C}$:sta Folldalin $-32\,{}^\circ\text{C}$:seen. Lyhyen toimintamatkan Hyundai Inster pysähtyi jo kohdassa, jossa oli $-16\,{}^\circ\text{C}$, joten se ajoi koko matkansa reitin leudommassa alkupäässä.

Lucid Air ajoi $520\,\text{km}$ eli pisimmälle, joten se ajoi suuren osan matkastaan reitin kylmimmällä osuudella ja oli pakkasessa pisimpään. Sen lämmitys otti akusta energiaa pisimmän ajan ja suurimmalla lämpötilaerolla. Suuri prosentti kertoo siis ainakin osittain olosuhteista eikä vain autosta. Autoja ei voi asettaa pakkasenkestävyyden mukaiseen järjestykseen vertaamalla prosentteja suoraan.

### e)
**Kysytty:** miksi yksi talvitesti ei riitä ennustamaan tietyn auton toimintamatkaa kaikissa talviolosuhteissa, ja miten testiä voisi parantaa
**Periaate:** Yksi mittaus kertoo tuloksen vain niissä olosuhteissa, joissa se tehtiin. Luotettava koe muuttaa yhtä muuttujaa kerrallaan, pitää muut vakioina ja toistaa mittaukset, jotta satunnaisen vaihtelun suuruus nähdään (luku *Mittaaminen ja mittauksen luotettavuus*).
**Mallivastaus:** Testi on yksi ajo yhdellä reitillä yhtenä päivänä, ja kutakin mallia oli mukana yksi auto.

- *Olosuhteet vaihtelevat.* Kulutukseen vaikuttavat lämpötila, tuuli, tien pinta (lumi, sohjo tai kuiva asfaltti), nopeus, reitin nousut, akun ja matkustamon esilämmitys, lämmityksen asetukset, kuorma ja ajotapa. Toisena talvipäivänä ne ovat toiset. Aineisto näyttää vaikutuksen suuruuden: vuoden 2025 testissä, jossa lämpötila oli $-6\,{}^\circ\text{C}$:n ja $+8\,{}^\circ\text{C}$:n välillä, keskimääräinen poikkeama oli $18\,\%$, ja nyt se oli $38\,\%$.
- *Hajontaa ei tunneta.* Jokainen auto ajettiin vain kerran, joten ei tiedetä, kuinka paljon tulos vaihtelisi, jos sama auto ajaisi saman reitin uudelleen. Myös saman mallin eri yksilöt voivat poiketa toisistaan.
- *Parempi testi.* Kaikki autot ajettaisiin samassa lämpötilassa ja samalla nopeudella, esimerkiksi samaa lenkkiä toistaen tai kylmähuoneessa, ja esilämmitys ja sisälämpötila olisivat kaikilla samat. Mittaus tehtäisiin useassa lämpötilassa ja toistettaisiin. Silloin saataisiin toimintamatka lämpötilan funktiona ja tuloksen hajonta.

Testi antaa silti käyttökelpoisen suuruusluokan: kovalla pakkasella toimintamatka voi olla noin kolmanneksen tai lähes puolet ilmoitettua lyhyempi.

### Yleisiä virheitä
- a-kohdassa ero jaetaan mitatulla toimintamatkalla. Esimerkiksi Insterille saadaan silloin $\tfrac{104\,\text{km}}{256\,\text{km}} \approx 41\,\%$, mikä kertoo, kuinka paljon ilmoitettu matka on mitattua pidempi.
- b-kohdassa pakkaskulutus lasketaan kertomalla $16{,}7\,\text{kWh}$ luvulla $1{,}38$, jolloin saadaan $23\,\text{kWh}$. Matka lyhenee $38\,\%$, joten energia jaetaan matkalla $0{,}62 \cdot 450\,\text{km}$.
- c-kohdassa sanotaan, että energiaa ”häviää” tai että se ”muuttuu lämmöksi”. Energia säilyy: se muuttuu akun, ilman ja renkaiden sisäenergiaksi ja siirtyy lämpönä ympäristöön.
- d- ja e-kohdassa prosentteja pidetään auton pysyvinä ominaisuuksina, vaikka autot ajoivat eri lämpötiloissa ja vain kerran.

### Hyväksytään myös
- a-kohdassa muut kuin taulukon autot, kun arvot on luettu lähteen kaaviosta ja lasku on oikein; tulokset voi antaa kokonaisina prosentteina ja positiivisina, kun sanotaan, että mitattu matka on lyhyempi.
- b-kohdan tulokset kolmella merkitsevällä numerolla, $16{,}7\,\text{kWh}$ ja $26{,}9\,\text{kWh}$ sataa kilometriä kohti.
- c-kohdassa myös muut perustellut syyt, esimerkiksi kylmän voiteluaineen suurempi kitka voimansiirrossa.

## fy9-energia-s8

### a)
**Annettu:** kuvasta potentiaalienergia ja liike-energia: A $E_\text{p} = 700\,\text{J}$, $E_\text{k} = 0\,\text{J}$; B $E_\text{p} = 300\,\text{J}$, $E_\text{k} = 300\,\text{J}$; C $E_\text{p} = 0\,\text{J}$, $E_\text{k} = 500\,\text{J}$
**Kysytty:** sisäenergian lisäys $\Delta E_\text{sis}$ matkoilla A–B ja A–C
**Periaate:** Kitkallisessa radassa mekaaninen energia ei säily: kitka kasvattaa radan ja pyörien sisäenergiaa. Kokonaisenergia säilyy, joten mekaanisen energian pieneneminen on sisäenergian lisäys (luku *Energialajit ja energian säilyminen*).
**Kuvaajan lukeminen:** Kussakin kohdassa luetaan sekä potentiaalienergian että liike-energian pylväs ruudukon avulla (ruudukon väli on $100\,\text{J}$).
**Kaava:** $E_\text{mek} = E_\text{p} + E_\text{k}$ ja $\Delta E_\text{sis} = E_\text{mek,A} - E_\text{mek}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
E_\text{mek,A} &= 700\,\text{J} + 0\,\text{J} = 700\,\text{J} \\
E_\text{mek,B} &= 300\,\text{J} + 300\,\text{J} = 600\,\text{J} \\
E_\text{mek,C} &= 0\,\text{J} + 500\,\text{J} = 500\,\text{J} \\
\Delta E_\text{sis,AB} &= 700\,\text{J} - 600\,\text{J} = 100\,\text{J} \\
\Delta E_\text{sis,AC} &= 700\,\text{J} - 500\,\text{J} = 200\,\text{J}
\end{aligned}
$$
**Vastaus:** Sisäenergiaa on syntynyt $100\,\text{J}$ matkalla A–B ja $200\,\text{J}$ matkalla A–C.
**Järkevyys:** Mekaaninen energia pienenee kohdasta toiseen ($700\,\text{J}$, $600\,\text{J}$, $500\,\text{J}$), eikä se koskaan kasva, kuten kitkallisessa radassa kuuluukin. Sisäenergiaa syntyy $100\,\text{J}$ sekä osuudella A–B että osuudella B–C. Osuuksien pituuksia ei tiedetä, joten kuvasta ei voi päätellä, onko kitka ollut koko radalla yhtä suuri.

### b)
**Annettu:** $E_\text{k,C} = 500\,\text{J}$ kuvasta, massa $m = 45\,\text{kg}$
**Kysytty:** vauhti $v$ kohdassa C
**Periaate:** Pohjalla potentiaalienergia on nolla, joten kuvan liike-energia kertoo vauhdin (luku *Liike-energia, potentiaalienergia ja mekaaninen energia*).
**Kuvaajan lukeminen:** Kohdassa C vain liike-energian pylväs on näkyvissä, ja se päättyy kohtaan $500\,\text{J}$.
**Kaava:** $E_\text{k} = \tfrac{1}{2}mv^2$, josta $v = \sqrt{\dfrac{2E_\text{k}}{m}}$
**Muunnokset:** Ei tarvita, koska $1\,\text{J} = 1\,\text{kg}\,\text{m}^2/\text{s}^2$.
**Sijoitus:** $$
\begin{aligned}
v &= \sqrt{\dfrac{2 \cdot 500\,\text{J}}{45\,\text{kg}}} \\
&= \sqrt{22{,}2\,\text{m}^2/\text{s}^2} \\
&\approx 4{,}7\,\text{m/s}
\end{aligned}
$$
**Vastaus:** Vauhti kohdassa C on $v \approx 4{,}7\,\text{m/s}$, kaksi merkitsevää numeroa kuten massa.
**Järkevyys:** $4{,}7\,\text{m/s} \approx 17\,\text{km/h}$ on järkevä vauhti half-pipen pohjalla.

### c)
**Annettu:** sisäenergian lisäys $\Delta E_\text{sis,AC} = 200\,\text{J}$ a-kohdasta, matka $s = 3{,}4\,\text{m}$, massa $m = 45\,\text{kg}$
**Kysytty:** kitkavoiman keskiarvo $F$
**Periaate:** Kitkan tekemä työ on yhtä suuri kuin sisäenergian lisäys, ja työ on voima kertaa matka voiman suunnassa (luku *Mekaanisen energian säilyminen ja energiaperiaate*). Keskimääräinen voima saadaan, kun työ jaetaan kuljetulla matkalla.
**Kaava:** $\Delta E_\text{sis} = Fs$, josta $F = \dfrac{\Delta E_\text{sis}}{s}$
**Muunnokset:** Ei tarvita, koska $1\,\text{J} = 1\,\text{N} \cdot \text{m}$.
**Sijoitus:** $$
\begin{aligned}
F &= \dfrac{200\,\text{J}}{3{,}4\,\text{m}} \\
&\approx 59\,\text{N}
\end{aligned}
$$
**Vastaus:** Kitkan keskimääräinen voima on $F \approx 59\,\text{N}$, kaksi merkitsevää numeroa kuten matka.
**Järkevyys:** Paino on $G = mg = 45\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 440\,\text{N}$, joten kitka on noin $13\,\%$ painosta. Pyörillä varustetun laudan vierintävastukselle ja laakerikitkalle se on järkevä suuruusluokka.

### d)
**Annettu:** $E_\text{p,A} = 700\,\text{J}$ kuvasta, $m = 45\,\text{kg}$
**Kysytty:** vauhti $v_0$ kohdassa C ilman kitkaa ja syy, miksi todellinen vauhti on pienempi
**Periaate:** Ilman kitkaa mekaaninen energia säilyy: koko alkuperäinen potentiaalienergia muuttuu liike-energiaksi (luku *Energialajit ja energian säilyminen*).
**Kuvaajan lukeminen:** Kohdassa A koko energia on potentiaalienergiaa, $700\,\text{J}$.
**Kaava:** $E_\text{k,C} = E_\text{p,A}$, joten $\tfrac{1}{2}mv_0^2 = E_\text{p,A}$ ja $v_0 = \sqrt{\dfrac{2E_\text{p,A}}{m}}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $$
\begin{aligned}
v_0 &= \sqrt{\dfrac{2 \cdot 700\,\text{J}}{45\,\text{kg}}} \\
&= \sqrt{31{,}1\,\text{m}^2/\text{s}^2} \\
&\approx 5{,}6\,\text{m/s}
\end{aligned}
$$
**Vastaus:** Ilman kitkaa vauhti olisi $v_0 \approx 5{,}6\,\text{m/s}$. Todellinen vauhti $4{,}7\,\text{m/s}$ on pienempi, koska kitka muuttaa osan energiasta, $200\,\text{J}$ eli $\tfrac{200}{700} \approx 29\,\%$, radan ja pyörien sisäenergiaksi. Se siirtyy lämpönä ympäristöön. Liike-energiaa jää vain $500\,\text{J}$.
**Järkevyys:** Ilman kitkaa vauhti on suurempi kuin kitkallisessa tapauksessa, kuten pitää. Vauhti pienenee vain noin $0{,}9\,\text{m/s}$, vaikka energiasta menee lähes kolmannes, koska vauhti riippuu energian neliöjuuresta.

### Yleisiä virheitä
- a-kohdassa luetaan vain liike-energia ja unohdetaan potentiaalienergia, jolloin B:lle saadaan väärin $700\,\text{J} - 300\,\text{J} = 400\,\text{J}$.
- b-kohdassa käytetään kohdan A energiaa $700\,\text{J}$ tai unohdetaan neliöjuuri ja kerroin $2$.
- c-kohdassa jaetaan sisäenergia korkeuserolla matkan sijaan tai kitkavoimaksi merkitään energia jouleina.
- d-kohdassa sanotaan, että energia ”katoaa” tai ”muuttuu lämmöksi”: energia muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.

### Hyväksytään myös
- c-kohdassa kitkavoima kolmella merkitsevällä numerolla, $58{,}8\,\text{N}$, tai todellinen vauhti d-kohdassa kolmella merkitsevällä numerolla, $4{,}71\,\text{m/s}$ ja $5{,}58\,\text{m/s}$.
- a-kohdassa vastaus, joka on luettu suoraan kuvaajan pylväistä, kun mekaanisten energioiden summat on kirjoitettu näkyviin.

## fy9-energia-s9

### a)
**Annettu:** kuvaajasta A $E_\text{A} = 120\,\text{kJ}$ ja B $E_\text{B} = 40\,\text{kJ}$ hetkellä $t = 80\,\text{s}$; kumpikin suora kulkee origon kautta
**Kysytty:** sähkötehot $P_\text{A}$ ja $P_\text{B}$
**Periaate:** Kun energia muuntuu tasaisesti, teho on vakio ja energia on suoraan verrannollinen aikaan. Teho on kuvaajan kulmakerroin (luku *Teho*).
**Kuvaajan lukeminen:** Luetaan kummankin suoran piste kaukaa origosta, hetkellä $80\,\text{s}$: A $120\,\text{kJ}$ ja B $40\,\text{kJ}$.
**Kaava:** $P = \dfrac{\Delta E}{\Delta t}$
**Muunnokset:** $120\,\text{kJ} = 120\,000\,\text{J}$ ja $40\,\text{kJ} = 40\,000\,\text{J}$; lopuksi $1\,\text{W} = 0{,}001\,\text{kW}$.
**Sijoitus:** $$
\begin{aligned}
P_\text{A} &= \dfrac{120\,000\,\text{J}}{80\,\text{s}} = 1500\,\text{W} = 1{,}5\,\text{kW} \\
P_\text{B} &= \dfrac{40\,000\,\text{J}}{80\,\text{s}} = 500\,\text{W} = 0{,}50\,\text{kW}
\end{aligned}
$$
**Vastaus:** $P_\text{A} = 1{,}5\,\text{kW}$ ja $P_\text{B} = 0{,}50\,\text{kW}$, kaksi merkitsevää numeroa kuten luetut arvot.
**Järkevyys:** Teho $1{,}5\,\text{kW}$ on tyypillinen sähköpatterille. A:n suora on kolme kertaa jyrkempi kuin B:n, ja teho on kolminkertainen.

### b)
**Annettu:** a-kohdan tehot $P_\text{A} = 1{,}5\,\text{kW}$ ja $P_\text{B} = 0{,}50\,\text{kW}$, käyttöaika $t = 30 \cdot 3{,}0\,\text{h} = 90\,\text{h}$, hinta $p = 0{,}16\,\text{€/kWh}$
**Kysytty:** sähkön hinta $C_\text{A}$ ja $C_\text{B}$
**Periaate:** Sähköenergia on teho kertaa aika, ja hinta on energia kertaa yksikköhinta. Kilowattitunti on suoraan sopiva yksikkö, kun teho on kilowatteina ja aika tunteina (luku *Teho*).
**Kaava:** $E = Pt$ ja $C = E\,p$, joten $C = P\,t\,p$
**Muunnokset:** Ei tarvita, koska tehot ovat kilowatteina ja ajat tunteina.
**Sijoitus:** $$
\begin{aligned}
E_\text{A} &= 1{,}5\,\text{kW} \cdot 90\,\text{h} = 135\,\text{kWh} \\
C_\text{A} &= 135\,\text{kWh} \cdot 0{,}16\,\text{€/kWh} \approx 22\,\text{€} \\
E_\text{B} &= 0{,}50\,\text{kW} \cdot 90\,\text{h} = 45\,\text{kWh} \\
C_\text{B} &= 45\,\text{kWh} \cdot 0{,}16\,\text{€/kWh} = 7{,}2\,\text{€}
\end{aligned}
$$
**Vastaus:** A:n sähkö maksaa noin $22\,\text{€}$ ja B:n $7{,}2\,\text{€}$ kahden merkitsevän numeron tarkkuudella.
**Järkevyys:** Hintojen suhde on $22\,\text{€} : 7{,}2\,\text{€} \approx 3$, sama kuin tehojen suhde, koska käyttöaika ja hinta ovat samat. Pattereille kuukauden kustannus kymmenissä euroissa on tuttu suuruusluokka.

### c)
**Annettu:** massa $m = 150\,\text{kg}$, korkeus $h = 20\,\text{m}$, sähköenergia kuvaajasta $E = 40\,\text{kJ}$ ajassa $80\,\text{s}$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** moottorin B hyötysuhde $\eta$
**Periaate:** Hyötysuhde on hyödyksi muuttuneen energian osuus otetusta sähköenergiasta (luku *Hyötysuhde*). Hyötyenergia on kuorman potentiaalienergian muutos nostossa.
**Kuvaajan lukeminen:** B:n suoralta hetkellä $80\,\text{s}$ luetaan $E = 40\,\text{kJ}$.
**Kaava:** $\eta = \dfrac{E_\text{hyöty}}{E}$, missä $E_\text{hyöty} = mgh$, joten $\eta = \dfrac{mgh}{E}$
**Muunnokset:** $40\,\text{kJ} = 40\,000\,\text{J}$.
**Sijoitus:** $$
\begin{aligned}
E_\text{hyöty} &= 150\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \cdot 20\,\text{m} \\
&\approx 29\,400\,\text{J} \\
\eta &= \dfrac{29\,400\,\text{J}}{40\,000\,\text{J}} \\
&= 0{,}74 = 74\,\%
\end{aligned}
$$
**Vastaus:** Moottorin hyötysuhde on $\eta \approx 74\,\%$, kaksi merkitsevää numeroa.
**Järkevyys:** Hyötysuhde on alle $100\,\%$ ja sopii hissin moottorille, jonka vaihteisto ja köysi kuluttavat osan energiasta. Hyötyenergia $29{,}4\,\text{kJ}$ on pienempi kuin otettu $40\,\text{kJ}$.

### d)
**Annettu:** $P_\text{B} = 0{,}50\,\text{kW}$ a-kohdasta, $E_\text{hyöty} = 29\,400\,\text{J}$ ja $t = 80\,\text{s}$ c-kohdasta
**Kysytty:** ympäristöön lämpönä siirtyvä teho $P_\text{häviö}$ ja energiamuoto, johon energia ensin muuttuu
**Periaate:** Otettu teho jakautuu hyötytehoon ja muuhun tehoon. Muu energia ei häviä, vaan muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön (luku *Hyötysuhde*).
**Kaava:** $P_\text{häviö} = P - P_\text{hyöty}$, missä $P_\text{hyöty} = \dfrac{E_\text{hyöty}}{t}$
**Muunnokset:** $P_\text{B} = 0{,}50\,\text{kW} = 500\,\text{W}$.
**Sijoitus:** $$
\begin{aligned}
P_\text{hyöty} &= \dfrac{29\,400\,\text{J}}{80\,\text{s}} \approx 368\,\text{W} \\
P_\text{häviö} &= 500\,\text{W} - 368\,\text{W} \\
&\approx 130\,\text{W} = 0{,}13\,\text{kW}
\end{aligned}
$$
**Vastaus:** Lämpönä ympäristöön siirtyy noin $0{,}13\,\text{kW}$. Energia muuttuu ensin moottorin, vaihteiston ja köyden sisäenergiaksi kitkan ja sähkövastuksen vuoksi, ja se siirtyy lämpönä ympäristöön.
**Järkevyys:** $0{,}13\,\text{kW} = 26\,\%$ otetusta tehosta, joten $\eta + 26\,\% = 100\,\%$; energia säilyy.

### Yleisiä virheitä
- a-kohdassa teho luetaan kuvaajan yhdestä arvosta jakamatta ajalla tai käytetään kilojouleja jouleina.
- b-kohdassa käyttöaika lasketaan väärin ($3{,}0\,\text{h}$ eikä $90\,\text{h}$) tai teho jätetään watteihin ja hinta lasketaan kilowattituntihinnalla.
- c-kohdassa hyötysuhteeksi lasketaan $E / E_\text{hyöty}$ ja saadaan yli $100\,\%$.
- d-kohdassa energian sanotaan ”katoavan” tai ”muuttuvan lämmöksi”, vaikka kyse on sisäenergiasta, joka siirtyy lämpönä.

### Hyväksytään myös
- c-kohdassa vastaus $73{,}6\,\%$ tai $0{,}74$, ja d-kohdassa $132\,\text{W}$.
- d-kohdassa teho voidaan laskea myös hyötysuhteesta: $$
\begin{aligned}
P_\text{häviö} &= (1 - \eta)P \\
&= 0{,}26 \cdot 0{,}50\,\text{kW} \\
&\approx 0{,}13\,\text{kW}
\end{aligned}
$$.
