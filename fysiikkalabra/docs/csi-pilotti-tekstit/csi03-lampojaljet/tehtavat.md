# Lämpöjäljet ja lämpötilahistoria: tehtävät ja malliratkaisut

Tasot: **Perus** (yksi kaava tai vaihe), **Soveltava** (kaksi vaihetta tai mittausaineisto), **Haastava** (päättely ja tulkinta). Ydintehtävät ovat 1, 3 ja 5. Kaikki aineistot ovat keksittyjä esimerkkejä. Laskut: `tarkista.py`.

## 1. Teemukin aikavakio (Perus, ydintehtävä)

Teemuki jäähtyy huoneessa, jonka lämpötila on $21{,}0\,{}^\circ\text{C}$. Aluksi teen lämpötila on $55{,}0\,{}^\circ\text{C}$ ja $12\,\text{min}$ myöhemmin $41{,}0\,{}^\circ\text{C}$.

Kuinka suuri on mukin aikavakio?

**Vihjeet.** (1) Mitkä kaksi lämpötilaeroa saat annetuista lämpötiloista? (2) $\dfrac{T - T_\text{ymp}}{T_0 - T_\text{ymp}} = e^{-t/\tau}$. (3) $\tau = \dfrac{12\,\text{min}}{\ln\dfrac{34{,}0}{20{,}0}}$.

### Malliratkaisu

**Annettu:** $T_\text{ymp} = 21{,}0\,{}^\circ\text{C}$, $T_0 = 55{,}0\,{}^\circ\text{C}$, $T = 41{,}0\,{}^\circ\text{C}$, $t = 12\,\text{min}$

**Kysytty:** aikavakio $\tau$

**Periaate:** Tee jäähtyy kohti huoneen lämpötilaa, ja lämpötilaero pienenee eksponentiaalisesti (jäähtymismalli). Kaksi lämpötilaa ja niiden välinen aika riittävät aikavakioon.

**Kaava:** $T = T_\text{ymp} + (T_0 - T_\text{ymp})\,e^{-t/\tau}$, josta $\tau = \dfrac{t}{\ln\dfrac{T_0 - T_\text{ymp}}{T - T_\text{ymp}}}$

**Muunnokset:** Ei tarvita. Lämpötilaerot ovat $T_0 - T_\text{ymp} = 34{,}0\,\text{K}$ ja $T - T_\text{ymp} = 20{,}0\,\text{K}$.

**Sijoitus:** $\tau = \dfrac{12\,\text{min}}{\ln\dfrac{34{,}0\,\text{K}}{20{,}0\,\text{K}}} = \dfrac{12\,\text{min}}{0{,}531} = 22{,}6\,\text{min}$

**Vastaus:** Aikavakio on noin $23\,\text{min}$. Aika on annettu kahden numeron tarkkuudella.

**Järkevyys:** Ajassa $12\,\text{min}$ ero pieneni osaan $\tfrac{20{,}0}{34{,}0} = 0{,}59$ alkuperäisestä. Ero pienenee osaan $0{,}37$ vasta ajassa $\tau$, joten aikavakion pitää olla selvästi yli $12\,\text{min}$. Kahden pisteen tulos on herkkä lukuvirheille: suoran sovitus useaan pisteeseen on luotettavampi.

## 2. Lämpötila 25 minuutin kuluttua (Perus)

Vesiastian aikavakio on $18\,\text{min}$. Veden lämpötila on aluksi $60{,}0\,{}^\circ\text{C}$ ja huoneen lämpötila $20{,}0\,{}^\circ\text{C}$.

Mikä on veden lämpötila mallin mukaan, kun on kulunut $25\,\text{min}$?

**Vihjeet.** (1) Mitä kohti lämpötila menee? (2) $T = T_\text{ymp} + (T_0 - T_\text{ymp})\,e^{-t/\tau}$. (3) $e^{-25/18} = 0{,}249$.

### Malliratkaisu

**Annettu:** $\tau = 18\,\text{min}$, $T_0 = 60{,}0\,{}^\circ\text{C}$, $T_\text{ymp} = 20{,}0\,{}^\circ\text{C}$, $t = 25\,\text{min}$

**Kysytty:** lämpötila $T$ hetkellä $t$

**Periaate:** Jäähtymismalli: lämpötilaero ympäristöön pienenee eksponentiaalisesti, kun ympäristö ja aikavakio pysyvät vakioina.

**Kaava:** $T = T_\text{ymp} + (T_0 - T_\text{ymp})\,e^{-t/\tau}$

**Muunnokset:** Ei tarvita: $t$ ja $\tau$ ovat molemmat minuutteina. $T_0 - T_\text{ymp} = 40{,}0\,\text{K}$.

**Sijoitus:** $T = 20{,}0\,{}^\circ\text{C} + 40{,}0\,\text{K} \cdot e^{-25\,\text{min}/18\,\text{min}} = 20{,}0\,{}^\circ\text{C} + 40{,}0\,\text{K} \cdot 0{,}249 = 30{,}0\,{}^\circ\text{C}$

**Vastaus:** Lämpötila on noin $30\,{}^\circ\text{C}$ (aikavakion tarkkuus on kaksi numeroa).

**Järkevyys:** Tulos on alku- ja ympäristön lämpötilan välissä. Aikaa on kulunut vähän yli yhden aikavakion, joten erosta on jäljellä hieman alle $37\,\%$: $0{,}25 \cdot 40\,\text{K} = 10\,\text{K}$.

## 3. Puolittumisaika (Soveltava, ydintehtävä)

Vesiastian aikavakio on $18\,\text{min}$, ja huoneen lämpötila on $20{,}0\,{}^\circ\text{C}$.

a) Kuinka kauan kestää, että vesi jäähtyy $60{,}0\,{}^\circ\text{C}$:sta $40{,}0\,{}^\circ\text{C}$:seen?

b) Kuinka kauan kestää jäähtyminen $40{,}0\,{}^\circ\text{C}$:sta $30{,}0\,{}^\circ\text{C}$:seen? Selitä tulos.

**Vihjeet.** (1) Laske lämpötilaerot huoneeseen alussa ja lopussa. (2) $t = \tau \ln\dfrac{T_0 - T_\text{ymp}}{T - T_\text{ymp}}$. (3) Kummassakin kohdassa ero puolittuu.

### Malliratkaisu

**Annettu:** $\tau = 18\,\text{min}$, $T_\text{ymp} = 20{,}0\,{}^\circ\text{C}$; a) $60{,}0\,{}^\circ\text{C} \to 40{,}0\,{}^\circ\text{C}$; b) $40{,}0\,{}^\circ\text{C} \to 30{,}0\,{}^\circ\text{C}$

**Kysytty:** jäähtymisajat

**Periaate:** Jäähtymismallissa aika riippuu vain siitä, mihin osaan lämpötilaero pienenee, ei eron suuruudesta.

**Kaava:** $T = T_\text{ymp} + (T_0 - T_\text{ymp})\,e^{-t/\tau}$, josta $t = \tau \ln\dfrac{T_0 - T_\text{ymp}}{T - T_\text{ymp}}$

**Muunnokset:** Ei tarvita. Erot: a) $40{,}0\,\text{K} \to 20{,}0\,\text{K}$, b) $20{,}0\,\text{K} \to 10{,}0\,\text{K}$.

**Sijoitus:** a) $t = 18\,\text{min} \cdot \ln\dfrac{40{,}0\,\text{K}}{20{,}0\,\text{K}} = 18\,\text{min} \cdot 0{,}693 = 12{,}5\,\text{min}$. b) $t = 18\,\text{min} \cdot \ln\dfrac{20{,}0\,\text{K}}{10{,}0\,\text{K}} = 12{,}5\,\text{min}$.

**Vastaus:** Kumpikin vaihe kestää noin $12\,\text{min}$. Ero puolittuu aina ajassa $\tau \ln 2$, vaikka b-kohdassa lämpötila laskee vain puolet siitä, mitä a-kohdassa.

**Järkevyys:** Puolittumisaika on lyhyempi kuin aikavakio, koska puolittuminen ($50\,\%$) on pienempi muutos kuin pieneneminen $37\,\%$:iin. Sama puolittumisajan idea esiintyy radioaktiivisessa hajoamisessa.

## 4. Suoran kulmakerroin (Soveltava)

Ryhmä piirtää mittauksistaan suureen $\ln\,(T - T_\text{ymp})$ ajan funktiona. Sovitetun suoran yhtälö on $y = 3{,}58 - 0{,}0385\,x$, kun aika $x$ on minuutteina.

a) Kuinka suuri aikavakio on?

b) Kuinka suuri lämpötilaero oli hetkellä $t = 0$ sovituksen mukaan?

**Vihjeet.** (1) Vertaa suoran yhtälöä kohdan *Suora kuvaaja* yhtälöön. (2) Kulmakerroin on $-\tfrac{1}{\tau}$ ja vakiotermi $\ln\,(T_0 - T_\text{ymp})$. (3) $T_0 - T_\text{ymp} = e^{3{,}58}\,\text{K}$.

### Malliratkaisu

**Annettu:** suoran kulmakerroin $k = -0{,}0385\,\tfrac{1}{\text{min}}$ ja vakiotermi $b = 3{,}58$

**Kysytty:** a) $\tau$, b) $T_0 - T_\text{ymp}$

**Periaate:** Kun jäähtymismallista otetaan logaritmi, saadaan suoran yhtälö. Sen kulmakerroin kertoo aikavakion ja vakiotermi alun lämpötilaeron logaritmin.

**Kaava:** $\ln\,(T - T_\text{ymp}) = \ln\,(T_0 - T_\text{ymp}) - \tfrac{t}{\tau}$, joten $\tau = -\tfrac{1}{k}$ ja $T_0 - T_\text{ymp} = e^{b}\,\text{K}$

**Muunnokset:** Ei tarvita. Logaritmi on otettu lämpötilaeron lukuarvosta kelvineinä, joten $e^{b}$ on ero kelvineinä.

**Sijoitus:** a) $\tau = \dfrac{1}{0{,}0385\,\tfrac{1}{\text{min}}} = 26{,}0\,\text{min}$. b) $T_0 - T_\text{ymp} = e^{3{,}58}\,\text{K} = 35{,}9\,\text{K}$.

**Vastaus:** a) $\tau = 26{,}0\,\text{min}$. b) Lämpötilaero alussa oli noin $36\,\text{K}$.

**Järkevyys:** Jos huoneessa on noin $22\,{}^\circ\text{C}$, alkulämpötila olisi noin $58\,{}^\circ\text{C}$, mikä sopii lämpimään veteen. Sovituksen antama alkuero voi poiketa ensimmäisestä mittauspisteestä: suora tasoittaa yksittäisten pisteiden virheitä.

## 5. Milloin tee kaadettiin (Soveltava, ydintehtävä)

Termoskannussa teen lämpötila pysyy $60{,}0\,{}^\circ\text{C}$:ssa. Tee kaadetaan mukiin, joka jää pöydälle huoneeseen, jonka lämpötila on $21{,}0\,{}^\circ\text{C}$. Kello 14:05 teen lämpötila on $43{,}5\,{}^\circ\text{C}$. Samanlaisen mukin aikavakioksi on aiemmin mitattu $24 \pm 3\,\text{min}$.

Milloin tee kaadettiin mukiin? Ilmoita vastaus aikavälinä.

**Vihjeet.** (1) Mikä suure on epävarma, ja mitkä ovat sen ääriarvot? (2) $t = \tau \ln\dfrac{T_0 - T_\text{ymp}}{T - T_\text{ymp}}$. (3) Laske aika arvoilla $\tau = 21\,\text{min}$ ja $\tau = 27\,\text{min}$.

### Malliratkaisu

**Annettu:** $T_0 = 60{,}0\,{}^\circ\text{C}$, $T_\text{ymp} = 21{,}0\,{}^\circ\text{C}$, $T = 43{,}5\,{}^\circ\text{C}$ kello 14:05, $\tau = 24 \pm 3\,\text{min}$

**Kysytty:** kaatamishetki aikavälinä

**Periaate:** Muki jäähtyy jäähtymismallin mukaan. Jäähtymiseen kulunut aika lasketaan taaksepäin mitatusta lämpötilasta. Koska aikavakio on epävarma, lasku tehdään sen ääriarvoilla.

**Kaava:** $T = T_\text{ymp} + (T_0 - T_\text{ymp})\,e^{-t/\tau}$, josta $t = \tau \ln\dfrac{T_0 - T_\text{ymp}}{T - T_\text{ymp}}$

**Muunnokset:** Ei tarvita. Erot: $T_0 - T_\text{ymp} = 39{,}0\,\text{K}$ ja $T - T_\text{ymp} = 22{,}5\,\text{K}$, joten $\ln\dfrac{39{,}0}{22{,}5} = 0{,}550$.

**Sijoitus:** $t = 24\,\text{min} \cdot 0{,}550 = 13{,}2\,\text{min}$. Ääriarvoilla $t_\text{min} = 21\,\text{min} \cdot 0{,}550 = 11{,}6\,\text{min}$ ja $t_\text{max} = 27\,\text{min} \cdot 0{,}550 = 14{,}9\,\text{min}$.

**Vastaus:** Tee kaadettiin noin $12$–$15\,\text{min}$ ennen mittausta eli kello 13:50–13:54. Väli on pyöristetty ulospäin, jotta se ei lupaa enempää kuin lasku antaa.

**Järkevyys:** Ero on pienentynyt osaan $\tfrac{22{,}5}{39{,}0} = 0{,}58$, eli aikaa on kulunut vähän yli puolet aikavakiosta. Väli olisi vielä leveämpi, jos myös huoneen lämpötilan epävarmuus otettaisiin mukaan. Tulos ei kerro, kuka teen kaatoi.

## 6. Kylmälaukku retkellä (Soveltava)

Kylmälaukun seinien läpi siirtyy lämpöä $0{,}40\,\text{W}$ jokaista sisä- ja ulkolämpötilan eron kelviniä kohti. Laukussa on jäätä, joka pitää sisälämpötilan $0\,{}^\circ\text{C}$:ssa, ja ulkona on $18\,{}^\circ\text{C}$. Jään ominaissulamislämpö on $334\,\text{kJ/kg}$.

Kuinka paljon jäätä sulaa kuuden tunnin retken aikana?

**Vihjeet.** (1) Kuinka suuri lämpövirta laukkuun tulee? (2) $Q = Pt$ ja $Q = sm$. (3) $m = \dfrac{0{,}40\,\tfrac{\text{W}}{\text{K}} \cdot 18\,\text{K} \cdot 21\,600\,\text{s}}{334\,000\,\text{J/kg}}$.

### Malliratkaisu

**Annettu:** lämmönsiirtokyky $G = 0{,}40\,\text{W/K}$, lämpötilaero $\Delta T = 18\,\text{K}$, aika $t = 6{,}0\,\text{h}$, $s = 334\,\text{kJ/kg}$

**Kysytty:** sulavan jään massa $m$

**Periaate:** Energia säilyy: laukkuun siirtyvä lämpö kuluu jään sulamiseen, koska sisälämpötila pysyy sulamisen ajan $0\,{}^\circ\text{C}$:ssa. Lämpövirta on vakio, koska lämpötilaero pysyy samana.

**Kaava:** $P = G\,\Delta T$, $Q = Pt$ ja $Q = sm$, joten $m = \dfrac{G\,\Delta T\,t}{s}$

**Muunnokset:** $6{,}0\,\text{h} = 6{,}0 \cdot 3600\,\text{s} = 21\,600\,\text{s}$ ja $334\,\text{kJ/kg} = 334\,000\,\text{J/kg}$.

**Sijoitus:** $m = \dfrac{0{,}40\,\tfrac{\text{W}}{\text{K}} \cdot 18\,\text{K} \cdot 21\,600\,\text{s}}{334\,000\,\tfrac{\text{J}}{\text{kg}}} = \dfrac{155\,520\,\text{J}}{334\,000\,\tfrac{\text{J}}{\text{kg}}} = 0{,}466\,\text{kg}$

**Vastaus:** Jäätä sulaa noin $0{,}47\,\text{kg}$ (lähtöarvoissa on kaksi merkitsevää numeroa).

**Järkevyys:** Lämpövirta on vain noin $7\,\text{W}$, mutta kuudessa tunnissa siitä kertyy yli $150\,\text{kJ}$. Puoli kiloa jäätä on tavallinen määrä kylmäkallejä, joten tulos on uskottava. Kun jäätä on jäljellä, laukun lämpötila ei kerro, kuinka kauan laukku on ollut lämpimässä: siihen tarvitaan sulaneen jään määrä.

## 7. Kolme väitettä lämpötilakäyrästä (Haastava)

Pakettiauton tavaratilassa on lämpötilamittari, joka tallentaa lukeman minuutin välein oman kellonsa mukaan. Tallenteessa lämpötila on ensin tasaisesti $4\,{}^\circ\text{C}$. Sitten se alkaa nousta loivenevaa käyrää pitkin kohti arvoa $19\,{}^\circ\text{C}$. Kuljetusliike esittää kolme väitettä:

1. ”Lämpötila alkoi nousta mittarin kellon mukaan välillä 9:40–9:46.”
2. ”Kylmäkone sammui kello 9:43.”
3. ”Kuljettaja jätti takaoven auki.”

Arvioi jokainen väite: tukeeko aineisto sitä, ja mitä lisätietoa tarvittaisiin?

**Vihjeet.** (1) Mikä väitteistä on havainto, mikä tulkinta ja mikä johtopäätös? (2) Mitä mittari oikeasti mittaa? (3) Keksi jokaiselle väitteelle toinen selitys, joka tuottaisi saman käyrän.

### Malliratkaisu

**Väite 1** on mittaustulos, ja aineisto voi tukea sitä. Jos nouseva osa sopii lämpenemismalliin, alkuhetki voidaan laskea ja ilmoittaa välinä. Väite on muotoiltu oikein: siinä on väli, ja se kertoo, minkä kellon mukaan aika on.

**Väite 2** sanoo enemmän kuin aineisto. Yksi kellonaika ilman väliä on tarkempi kuin mittaus sallii. Lisäksi väite nimeää syyn: käyrä kertoo, että tavaratilan ilma alkoi lämmetä, mutta ei sitä, miksi. Sama käyrä syntyy, jos kylmäkone sammuu, ovi avataan tai mittari siirretään lämpimämpään paikkaan. Mittarin kelloa pitäisi myös verrata oikeaan aikaan. Väitteen tueksi tarvittaisiin kylmäkoneen oma loki.

**Väite 3** on johtopäätös henkilön toiminnasta, eikä lämpötila-aineisto tue eikä kumoa sitä. Aineistosta ei näe, kuka teki mitään. Tarvittaisiin riippumatonta tietoa, esimerkiksi oven anturin loki.

**Yhteenveto:** aineisto tukee väitettä 1. Väitteet 2 ja 3 ovat mahdollisia selityksiä, mutta aineisto ei erota niitä muista selityksistä. Hyvä lausunto kertoo havainnon, sen epävarmuuden ja sen, mitä siitä ei voi päätellä.
