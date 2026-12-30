# Työjono 117.5: ehdotukset oikeiksi kokeiksi FY3–FY8 (2026-12-30)

Lähteet: `../2026-12-25-korjauslista/` (LOPS-03, -06, -07, -08, SIM-04, SIM-07; kurssien tiedostot ja `selain.md`).
**Sivuille ei ole muutettu mitään.** Hyväksy tai hylkää kukin numero erikseen.
Luvut on laskettu skriptillä `laskut.py`. Kaikkien taulukoiden mittausarvot ovat **esimerkkiaineistoa**, joka on keksitty
realistiseksi. Niitä ei ole mitattu. Kokeita ei ole myöskään kokeiltu oikeilla välineillä.

| nro | kurssi | luku | koe yhdellä rivillä | kohta | suositus |
|---|---|---|---|---|---|
| 1 | FY3 | fy3-14 | jään ominaissulamislämpö styroksimukissa | LOPS-03 | **kyllä** |
| 2 | FY4 | fy4-6 | mistä liukukitka riippuu (opiskelija valitsee) | SIM-04, SIM-07 | **kyllä** |
| 3 | FY5 | fy5-13 | kitaran kielen pituus ja perustaajuus | SIM-04, SIM-07 | **kyllä** |
| 4 | FY6 | fy6-4 | sarja- ja rinnankytkentä paristolla | LOPS-06 | **kyllä** |
| 5 | FY7 | fy7-3 | Maan kentän vaakakomponentti johtimella ja kompassilla | LOPS-07, SIM-04 | **kyllä** |
| 6 | FY8 | fy8-12 | kaliumkloridin säteily Geiger-mittarilla | LOPS-08 | **kyllä**, jos koululla on mittari |

FY1:tä ja FY2:ta mikään näistä kohdista ei nimeä.

## Yhteiset periaatteet

- **Paikka sivulla:** kukin koe on luvun Tutki-vaiheen uusi valinnainen tehtävä (`inquiry.json`, `optional: true`) nykyisten
  jälkeen. Se näkyy suljetussa laatikossa *Lisää tutkittavaa*, joten sivulle ei tule uutta otsikkoa eikä ohjetekstiä.
- **Vastaaminen:** opiskelija kirjaa mittaukset vihkoon ja kirjoittaa johtopäätöksen tehtävän vastauskenttään. Vastausta
  verrataan itse mallivastaukseen. Sivu ei kerää mittauksia.
- **Esimerkkiaineisto** näkyy opiskelijalle vain mallivastauksessa, merkinnällä *Esimerkkiaineisto*. Näin koetta voi
  verrata myös silloin, kun omat tulokset poikkeavat.
- **Turvallisuustekstit vaativat opettajan hyväksynnän** ennen toteutusta.
- **Toteutus:** hyväksytyt kokeet tehdään myös englanniksi ja selkosuomeksi ja katselmoidaan tavalliseen tapaan.

---

## 1. FY3, fy3-14: jään ominaissulamislämpö

**Aukko (LOPS-03):** FY3:ssa opiskelija saa aineiston valmiina. Yksikään tehtävä ei pyydä mittaamaan itse.
**Ei vielä kurssilla:** fy3-14:ssä on laskutehtävä, jossa ominaissulamislämpö määritetään annetuista arvoista, ja
simulaatio. FY10:n kalorimetrikoe tutkii uppokuumenninta eikä jäätä.

### Teksti sivulle

**Otsikko:** Mittaa jään ominaissulamislämpö

**Turvallisuus** (vaatii opettajan hyväksynnän): Käytä enintään $50\,{}^\circ\text{C}$:n vettä. Tarkista lämpötila ennen kuin
kaadat vettä. Pyyhi roiskeet heti, ettei kukaan liukastu. Älä koske jäätä pitkään paljain käsin.

**Välineet:** styroksimuki ja kansi, jossa on reikä lämpömittarille, vaaka (näyttö grammoina, $0{,}1\,\text{g}$ tarkkuus), lämpömittari ($0{,}1\,{}^\circ\text{C}$),
noin $45$-asteista vettä, jääpaloja astiassa, jossa on myös vettä, sekä talouspaperia.

**Tehtävä:** Kuinka paljon energiaa yhden jääkilogramman sulattaminen vaatii?

1. Anna jääpalojen olla jäävedessä vähintään viisi minuuttia. Silloin jään lämpötila on $0\,{}^\circ\text{C}$.
2. Aseta tyhjä muki vaa'alle ja nollaa vaaka. Kaada mukiin noin $200\,\text{g}$ lämmintä vettä ja kirjaa veden massa $m_\text{v}$.
3. Sekoita ja kirjaa veden alkulämpötila $T_1$.
4. Ota noin $40\,\text{g}$ jääpaloja, kuivaa ne paperilla ja laita heti mukiin. Sulje kansi ja työnnä lämpömittari reiästä veteen.
5. Sekoita heiluttamalla mukia varovasti. Kun kaikki jää on sulanut, kirjaa loppulämpötila $T_2$.
6. Ota kansi ja lämpömittari pois ja punnitse muki uudestaan. Massan lisäys on jään massa $m_\text{j}$.
7. Laske ominaissulamislämpö $s$. Vertaa sitä taulukkoarvoon $333\,\text{kJ/kg}$ ja selitä, mistä ero voi johtua.

**Kirjaa:** $m_\text{v}$, $T_1$, $m_\text{j}$, $T_2$.

### Mallivastaus

Lämmin vesi luovuttaa energiaa. Sillä jää sulaa, ja syntynyt $0$-asteinen vesi lämpenee loppulämpötilaan:
$c m_\text{v}(T_1 - T_2) = s m_\text{j} + c m_\text{j}(T_2 - 0\,{}^\circ\text{C})$, missä $c = 4190\,\text{J/(kg·K)}$. Tästä
$s = \dfrac{c m_\text{v}(T_1 - T_2) - c m_\text{j}(T_2 - 0\,{}^\circ\text{C})}{m_\text{j}}$.

Esimerkkiaineisto:

| $m_\text{v}$ (g) | $T_1$ (°C) | $m_\text{j}$ (g) | $T_2$ (°C) |
|---|---|---|---|
| $200{,}0$ | $45{,}0$ | $40{,}0$ | $23{,}9$ |

Vesi luovuttaa $17{,}7\,\text{kJ}$, ja sulaneen jään lämmittämiseen kuluu $4{,}0\,\text{kJ}$. Sulamiseen jää $13{,}7\,\text{kJ}$,
joten $s \approx 342\,\text{kJ/kg}$. Tulos on noin $3\,\%$ taulukkoarvoa suurempi.

### Jos tulos on väärä

- **Liian suuri:** vesi luovutti energiaa myös ilmaan, joten $T_2$ jäi liian pieneksi.
- **Liian pieni:** jäässä oli mukana vettä, joka ei enää tarvinnut sulamisenergiaa. Jo $2\,\text{g}$ vettä jään mukana voi
  pienentää tulosta noin $5\,\%$. Myös lämmin muki luovuttaa energiaa.

## 2. FY4, fy4-6: mistä liukukitka riippuu

**Aukko (SIM-04, SIM-07):** kitkaa tutkitaan vain simulaatiolla ja valmiilla aineistolla. Opiskelija ei valitse itse
tutkittavaa asiaa oikeilla välineillä.
**Ei vielä kurssilla:** *Mittaus jousivaa'alla* antaa massan ja voiman valmiina taulukkona. FY10:n liukukitkakoe käyttää
vaunua, jarrua ja liikeanturia. Pintojen ja kosketuspinnan koon vertaamista ei ole kummassakaan.

### Teksti sivulle

**Otsikko:** Tutki liukukitkaa jousivaa'alla

**Turvallisuus** (vaatii opettajan hyväksynnän): Vedä palikkaa rauhallisesti. Älä anna punnusten pudota pöydältä, ja älä pidä
jalkoja punnusten alla.

**Välineet:** puupalikka, jossa on koukku ja erikokoiset sivut, jousivaaka eli newtonmittari (asteikko $0$–$5\,\text{N}$),
punnuksia, vaaka, eri pintoja (pöytä, paperi, kangas).

**Tehtävä:** Mistä liukukitkakerroin riippuu? Valitse yksi asia, jota muutat: kosketuspinnan koko, pinnan materiaali tai
palikan massa. Kirjoita ensin ennusteesi.

1. Nollaa jousivaaka vaakasuorassa asennossa.
2. Punnitse palikka (ja punnukset).
3. Vedä palikkaa vaakasuoraan tasaisella nopeudella ja lue voima $F$.
4. Toista mittaus kolme kertaa ja laske keskiarvo.
5. Muuta valitsemaasi asiaa, pidä muut samoina ja mittaa uudestaan.
6. Laske jokaisesta tilanteesta $\mu = \dfrac{F}{mg}$. Vertaa tuloksia ennusteeseesi.

**Kirjaa:** mitä muutit, mitä pidit samana, $m$, kolme lukemaa $F$ ja $\mu$.

### Mallivastaus

Palikka liikkuu tasaisesti, joten vetovoima on yhtä suuri kuin liukukitka. Vaakasuoralla pöydällä tukivoima on $mg$, joten
$\mu = \dfrac{F}{mg}$.

Esimerkkiaineisto, palikka $0{,}400\,\text{kg}$, pöytä:

| tilanne | $m$ (kg) | lukemat $F$ (N) | keskiarvo (N) | $\mu$ |
|---|---|---|---|---|
| leveä sivu alaspäin | $0{,}400$ | $1{,}1$; $1{,}2$; $1{,}2$ | $1{,}17$ | $0{,}30$ |
| kapea sivu alaspäin | $0{,}400$ | $1{,}2$; $1{,}1$; $1{,}2$ | $1{,}17$ | $0{,}30$ |
| massa kaksinkertainen | $0{,}800$ | $2{,}3$; $2{,}4$; $2{,}3$ | $2{,}33$ | $0{,}30$ |

Kitkakerroin ei riippunut kosketuspinnan koosta eikä massasta. Massan kaksinkertaistuessa kitkavoima kaksinkertaistui.
Pinnan materiaali muuttaa kitkakerrointa.

### Jos tulos on väärä

- Nopeus ei ollut tasainen, tai lukema otettiin liikkeelle lähtiessä (silloin mitataan lepokitkaa, joka on suurempi).
- Veto ei ollut vaakasuora, tai jousivaakaa ei nollattu vaakatasossa.
- Pinta oli eri kohdassa erilainen (pölyä, naarmuja).

## 3. FY5, fy5-13: kitaran kielen perustaajuus

**Aukko (SIM-04, SIM-07):** seisovaa aaltoa tutkitaan vain simulaatiolla. Oikeaa mittausta ei ole.
**Ei vielä kurssilla:** fy5-13:ssa kitara on kuvana ja tehtävissä annettuina arvoina. FY10:n resonanssikoe tutkii
ilmapatsasta putkessa eikä kieltä.

### Teksti sivulle

**Otsikko:** Mittaa kielen pituus ja taajuus

**Turvallisuus** (vaatii opettajan hyväksynnän): Älä kiristä kieliä. Kireä kieli voi katketa ja osua silmään. Näppäile rauhallisesti.

**Välineet:** akustinen kitara, mittanauha (mm-asteikko), puhelin ja viritinsovellus, joka näyttää taajuuden hertseinä
(opettajan hyväksymä).

**Tehtävä:** Miten kielen värähtelevän osan pituus vaikuttaa perustaajuuteen, ja kuinka nopeasti aalto etenee kielessä?

1. Valitse yksi kieli. Käytä koko mittauksen ajan samaa kieltä.
2. Mittaa vapaan kielen pituus $L$ satulasta tallaan.
3. Näppäile kieltä keskeltä ja kirjaa sovelluksen näyttämä taajuus $f$.
4. Paina kieli nauhaa vasten, mittaa uusi pituus nauhan kohdalta tallaan ja mittaa taajuus.
5. Mittaa ainakin viidellä eri nauhalla.
6. Piirrä $f$ pituuden käänteisarvon $\tfrac{1}{L}$ funktiona. Sovita pisteisiin origon kautta kulkeva suora ja laske aallon nopeus.

**Kirjaa:** nauha, $L$ (m), $f$ (Hz).

### Mallivastaus

Perustaajuus on $f_1 = \dfrac{v}{2L}$, joten $(\tfrac{1}{L}, f_1)$-kuvaajan suoran kulmakerroin on $\tfrac{v}{2}$.

Esimerkkiaineisto, G-kieli:

| $L$ (m) | $0{,}650$ | $0{,}547$ | $0{,}487$ | $0{,}434$ | $0{,}325$ |
|---|---|---|---|---|---|
| $f$ (Hz) | $196$ | $234$ | $262$ | $295$ | $394$ |

Kulmakerroin on noin $128\,\text{m/s}$, joten $v = 2 \cdot 128\,\text{m/s} \approx 256\,\text{m/s}$. Kun pituus puolittuu,
taajuus kaksinkertaistuu (tässä aineistossa $196 \to 394\,\text{Hz}$).

### Jos tulos on väärä

- Sovellus näyttää ylä-ääntä. Silloin taajuus on noin kaksin- tai kolminkertainen. Näppäile kieltä keskeltä ja mittaa uudestaan.
- Pituus mitattiin väärästä kohdasta (sormen kohdalta eikä nauhan kohdalta).
- Sormi venyttää kieltä, jolloin taajuus on hieman liian suuri.
- Melu tai muut soivat kielet sotkevat mittauksen. Vaimenna muut kielet.

## 4. FY6, fy6-4: rakenna sarja- ja rinnankytkentä

**Aukko (LOPS-06):** yksikään FY6-tehtävä ei pyydä rakentamaan oikeaa piiriä ja mittaamaan sitä.
**Ei vielä kurssilla:** kytkentöjä tutkitaan simulaatiolla. FY10:n paristokoe tutkii pariston napajännitettä eikä
sarja- ja rinnankytkentää.

### Teksti sivulle

**Otsikko:** Rakenna piiri ja mittaa

**Turvallisuus** (vaatii opettajan hyväksynnän): Käytä vain $4{,}5\,\text{V}$:n paristoa, älä koskaan pistorasiaa. Älä yhdistä
pariston napoja suoraan johtimella. Kytke virtamittari aina sarjaan. Jos jokin kuumenee, irrota paristo heti.

**Välineet:** $4{,}5\,\text{V}$:n paristo, vastukset $150\,\Omega$ ja $330\,\Omega$ (vähintään $0{,}25\,\text{W}$), kytkentäalusta,
johtimet ja yleismittari (tasajännite $20\,\text{V}$:n alue, tasavirta $200\,\text{mA}$:n alue).

**Tehtävä:** Pitävätkö sarja- ja rinnankytkennän lait paikkansa oikeassa piirissä?

1. Laske ensin vastusten nimellisarvoista virrat ja jännitteet kummassakin kytkennässä, kun paristo on $4{,}5\,\text{V}$.
2. Kytke vastukset sarjaan. Näytä kytkentä opettajalle ennen pariston liittämistä.
3. Mittaa pariston napajännite, kummankin vastuksen jännite ja piirin virta.
4. Irrota paristo ja kytke vastukset rinnan.
5. Mittaa jännite kummankin vastuksen yli, kummankin haaran virta ja pariston virta.
6. Vertaa mittauksia laskuihin. Mikä suure on sama kummassakin vastuksessa ja mikä jakautuu?

**Kirjaa:** kytkentä, $U_1$, $U_2$, $I_1$, $I_2$, $I$ ja pariston napajännite $U$.

### Mallivastaus

Esimerkkiaineisto:

| kytkentä | $U$ (V) | $U_1$ (V) | $U_2$ (V) | $I_1$ (mA) | $I_2$ (mA) | $I$ (mA) |
|---|---|---|---|---|---|---|
| sarja | $4{,}47$ | $1{,}40$ | $3{,}07$ | $9{,}3$ | $9{,}3$ | $9{,}3$ |
| rinnan | $4{,}40$ | $4{,}40$ | $4{,}40$ | $29{,}1$ | $13{,}2$ | $42{,}4$ |

Sarjassa virta on sama ja jännitteet lasketaan yhteen: $1{,}40\,\text{V} + 3{,}07\,\text{V} = 4{,}47\,\text{V}$. Rinnan jännite on sama
ja virrat lasketaan yhteen: $29{,}1\,\text{mA} + 13{,}2\,\text{mA} = 42{,}3\,\text{mA}$, mikä vastaa mitattua virtaa $42{,}4\,\text{mA}$.
Nimellisarvoista laskettuna sarjavirta on $9{,}4\,\text{mA}$ ja rinnankytkennän virta $43{,}6\,\text{mA}$.

### Jos tulos on väärä

- Virtamittari on kytketty vastuksen rinnalle. Silloin se oikosulkee vastuksen, ja sulake voi palaa.
- Mittarin alue tai liitin on väärä (virta mitataan mA-liittimestä).
- Paristo on heikko: sen jännite pienenee, kun virta kasvaa. Siksi napajännite on rinnankytkennässä pienempi.
- Vastuksen todellinen arvo poikkeaa nimellisarvosta muutaman prosentin.

## 5. FY7, fy7-3: Maan kentän vaakakomponentti johtimen avulla

**Aukko (LOPS-07, SIM-04):** magnetismia ja induktiota ei tutkita oikeilla välineillä, eikä kokeen suunnittelua harjoitella.
**Ei vielä kurssilla:** fy7-1:ssä kompassilla mitataan magneetin kenttää laskutehtävänä, ja fy7-3:n koe on käämisimulaatio.
FY10:n induktiokoe tutkii käämiin syntyvää jännitettä.

### Teksti sivulle

**Otsikko:** Mittaa Maan kenttä kompassilla ja johtimella

**Turvallisuus** (vaatii opettajan hyväksynnän): Käytä vain pienjännitelähdettä, jossa virtaa voi rajoittaa, enintään $6\,\text{V}$ ja
$2\,\text{A}$. Älä koskaan käytä pistorasiaa. Opettaja asettaa virtarajan ennen kuin johdin kytketään. Kytke virta vain mittauksen ajaksi, koska johdin
lämpenee.

**Välineet:** pienjännitelähde, virtamittari (tai lähteen näyttö), eristetty kuparijohdin, kompassi (astejako), viivain,
teippiä ja puinen pöytä.

**Tehtävä:** Kuinka suuri on Maan magneettikentän vaakakomponentti $B_\text{h}$? Valitse, muutatko virtaa $I$ vai johtimen
ja kompassin etäisyyttä $r$, ja pidä toinen vakiona.

1. Siirrä puhelin, avaimet ja muut rautaesineet pois.
2. Teippaa johtimesta vähintään $40\,\text{cm}$:n suora pätkä neulan suuntaiseksi (pohjois–etelä). Vie paluujohto vähintään
   $50\,\text{cm}$:n päähän.
3. Aseta kompassi suoran johtimen alle. Mittaa johtimen keskikohdan etäisyys neulaan, $r$.
4. Kytke johtimen päät virtalähteeseen (virtamittari sarjaan, jos lähteessä ei ole näyttöä). Johdin on lähes
   oikosulku, joten lähde toimii virranrajoittimena: se pitää virran opettajan asettaman rajan alla.
5. Kun virta on pois päältä, käännä kompassi niin, että neula näyttää nollaa.
6. Kytke virta ja kirjaa neulan kääntymiskulma $\theta$. Sammuta virta.
7. Toista vähintään neljällä arvolla.
8. Laske jokaisesta mittauksesta $B_\text{h}$.

**Kirjaa:** $I$ (A), $r$ (m), $\theta$ (°).

### Mallivastaus

Johtimen kenttä $B = \dfrac{\mu_0 I}{2\pi r}$ on neulan kohdalla kohtisuorassa Maan kentän vaakakomponenttia vastaan, joten
$\tan\theta = \dfrac{B}{B_\text{h}}$ ja $B_\text{h} = \dfrac{\mu_0 I}{2\pi r \tan\theta}$.

Esimerkkiaineisto, $r = 2{,}0\,\text{cm}$:

| $I$ (A) | $0{,}50$ | $1{,}00$ | $1{,}50$ | $2{,}00$ |
|---|---|---|---|---|
| $\theta$ (°) | $20$ | $34$ | $46$ | $54$ |

Kun $\tan\theta$ piirretään virran funktiona, origon kautta kulkevan suoran kulmakerroin on $k = 0{,}688\,\text{1/A}$. Siitä
$B_\text{h} = \dfrac{\mu_0}{2\pi r k} \approx 15\,\mu\text{T}$. Tulos on lähellä kurssin arvoa $14\,\mu\text{T}$.

### Jos tulos on väärä

- Etäisyys mitattiin johtimen pinnasta tai pöydästä eikä johtimen keskikohdasta neulaan. Pienellä etäisyydellä millimetrin virhe on $5\,\%$.
- Lähellä on rautaa tai magneetteja (pöydän jalat, puhelin, kaiutin).
- Johdin ei ole pohjois–etelä-suuntainen.
- Paluujohto on liian lähellä: $50\,\text{cm}$:n päässä se muuttaa kenttää noin $4\,\%$.
- Kulma on hyvin pieni tai hyvin suuri, jolloin yhden asteen lukuvirhe näkyy tuloksessa paljon. Parhaat kulmat ovat noin $30^\circ$–$60^\circ$.

## 6. FY8, fy8-12: kaliumkloridin säteily

**Aukko (LOPS-08):** säteilyn havaitsemista ja suojaamista ei mitata itse.
**Ei vielä kurssilla:** fy8-9:n ja fy8-12:n tehtävissä Geiger-mittaukset annetaan valmiina, ja fy8-13:ssa suojausta tutkitaan
simulaatiolla. Kaliumkloridia ei ole missään.

### Teksti sivulle

**Otsikko:** Mittaa suolan säteilyä

**Turvallisuus** (vaatii opettajan hyväksynnän): Älä käytä radioaktiivisia lähteitä. Kaliumkloridi säteilee heikosti luonnostaan.
Älä maista sitä, ja pese kädet lopuksi. Älä koske mittarin mittausikkunaan, koska se on hyvin ohut ja rikkoutuu helposti.

**Välineet:** Geiger-mittari, jossa on ohut mittausikkuna ja pulssilaskuri, $10\,\text{g}$ kaliumkloridia (KCl) ja $10\,\text{g}$
ruokasuolaa (NaCl) matalissa astioissa, paperiarkki, noin $3\,\text{mm}$:n alumiinilevy, statiivi ja sekuntikello.

**Tehtävä:** Säteileekö kaliumkloridi, ja minkälainen säteily pysähtyy alumiiniin?

1. Kiinnitä mittari statiiviin niin, että ikkuna on noin $1\,\text{cm}$ astian yläpuolella. Pidä etäisyys samana.
2. Mittaa taustasäteily ilman näytettä $5$ minuuttia. Kirjaa pulssien määrä.
3. Mittaa samalla tavalla ruokasuola ja kaliumkloridi.
4. Aseta KCl:n ja ikkunan väliin paperi ja mittaa. Vaihda paperin tilalle alumiinilevy ja mittaa.
5. Vähennä jokaisesta tuloksesta tausta ja laske pulssit minuutissa.
6. Päättele, mitä säteilyä KCl lähettää.

**Kirjaa:** näyte, suoja, pulssit $5$ minuutissa.

### Mallivastaus

Kaliumissa on luonnostaan vähän radioaktiivista isotooppia ${}^{40}\text{K}$, joka lähettää enimmäkseen beetasäteilyä.

Esimerkkiaineisto:

| näyte ja suoja | pulssit $5$ min | pulssit/min | ilman taustaa (1/min) |
|---|---|---|---|
| tausta | $98$ | $19{,}6$ | – |
| NaCl | $101$ | $20{,}2$ | $0{,}6$ |
| KCl | $312$ | $62{,}4$ | $42{,}8$ |
| KCl ja paperi | $297$ | $59{,}4$ | $39{,}8$ |
| KCl ja alumiini | $108$ | $21{,}6$ | $2{,}0$ |

Ruokasuola ei erotu taustasta. KCl säteilee, paperi ei pysäytä säteilyä mutta $3\,\text{mm}$ alumiinia pysäyttää melkein
kaiken. Säteily on siis enimmäkseen beetasäteilyä. Pieni jäännös sopii satunnaisvaihteluun ja ${}^{40}\text{K}$:n
gammasäteilyyn.

### Jos tulos on väärä

- Radioaktiivinen hajoaminen on satunnaista, joten lyhyen mittauksen tulos vaihtelee. Mittaa pidempään.
- Etäisyys tai suolan määrä muuttui mittausten välillä.
- Mittarin ikkunassa on suojus, joka pysäyttää beetasäteilyn. Kysy opettajalta, saako sen poistaa.
- Lähellä on muu säteilylähde tai mittari, joka ei sovellu beetasäteilylle (esimerkiksi annosnopeusmittari).

---

## Huomioita opettajalle

- **SIM-07:** `selain.md`:n kysymys 3 (linkit FY10:n tutkimuksiin lukuihin fy4-6, fy4-10, fy5-9, fy5-13 ja fy7-10) on
  erillinen päätös. Ehdotus: linkit lisätään samalla. Ne eivät korvaa näitä kokeita, koska FY10:n kokeet vaativat antureita
  ja pitkän tunnin.
- **Välineet, jotka kannattaa tarkistaa koululta:** Geiger-mittarin ikkuna ja kaliumkloridi (6), viritinsovellus (3) ja
  virtarajallinen lähde (5).
- **Ennen toteutusta** jokainen koe kannattaa kerran tehdä oikeilla välineillä. Silloin esimerkkiaineisto voidaan korvata
  omilla mittauksilla.
