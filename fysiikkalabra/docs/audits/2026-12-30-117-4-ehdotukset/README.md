# Työjono 117.4: ehdotukset korjauslistan avoimiin aukkoihin (2026-12-30)

Lähteet: `../2026-12-25-korjauslista/` (KOE-01, PED-08, YO-05, FY5-10). Jokainen kohta on tarkistettu mainin nykyistä
sisältöä vasten. **Sivuille ei ole muutettu mitään.** Hyväksy tai hylkää kukin numero erikseen.
Lukuarvot on laskettu skriptillä (`laskut.md`). Fysiikan vakiot ja aineiden arvot: MAOL-taulukot (veden tiheys $1000\,\text{kg/m}^3$,
alumiinin $2700\,\text{kg/m}^3$, veden taitekerroin $1{,}333$), kalsiumin irrotustyö $2{,}87\,\text{eV}$ (CRC Handbook of
Chemistry and Physics; MAOL-taulukon arvo tarkistetaan toteutuksessa).
Muut luvut ovat tehtävien itse valittuja esimerkkiarvoja. Ylioppilaskokeiden tekstejä ei ole käytetty.

| nro | kurssi | paikka | ehdotus yhdellä rivillä | suositus | miksi |
|---|---|---|---|---|---|
| 1 | FY4 | koe, tehtävä 1 i | noste: punnus langassa veden alla | **kyllä** | noste on FY4:ssä oma lukunsa, mutta ei kokeessa |
| 2 | FY7 | koe, tehtävä 1 h | Snellin laki ilmasta veteen | **kyllä** | taitekulmaa ei lasketa kokeessa (1 i kysyy vain rajakulmaa) |
| 3 | FY7 | koe, tehtävä 1 b | pitkän käämin magneettivuon tiheys | **kyllä** | käämin kenttä puuttuu; kohta b toistaa tehtävää 2 |
| 4 | FY1 | koe, tehtävä 1 j | koejärjestelyn valinta | **kyllä** | kokeen suunnittelu on moduulin tavoite; tiheys on jo tehtävissä 5 ja 7 |
| 5 | FY5 | fy5-7, uusi tason 3 tehtävä + 1 virke teoriaan | ääriasemasta alkava värähtely (kosini) | **kyllä** | laskutehtävissä ajanotto alkaa aina tasapainoasemasta |
| 6 | FY6 | Sovella, tehtävä 3 a | maalipisaran voimakuvio | **kyllä** | kokeessa ja Sovella-sarjassa ei piirretä yhtään voimakuviota |
| 7 | FY4 | fy4-8, pohdintatehtävä | vastusvoimien työ pulkkamäessä | **kyllä** | tavoite 3 näkyy nyt vain sanallisena |
| 8 | FY6 | fy6-4, pohdintatehtävä | sekakytkennän haaravirta | **kyllä** | tavoitetta 3 ei testata |
| 9 | FY7 | fy7-7, pohdintatehtävä | generaattorin huippujännite ja jaksonaika | **kyllä** | tavoitetta 2 ei testata (lasku muistuttaa luvun perustehtävää) |
| 10 | FY8 | fy8-1, pohdintatehtävä | elektronin liike-energia ja raja-aallonpituus | **kyllä** | tavoitetta 3 ei lasketa lopussa |
| 11 | FY5 | fy5-5, pohdintatehtävä | hyppääjän ja Maan voimat ja kiihtyvyydet | **kyllä** | tavoite 1 ei näy lopun kysymyksissä |
| 12 | FY3 | fy3-9, pohdintatehtävä | tilavuus vakiopaineessa | **kyllä** | tavoitetta 3 ei testata |
| 13 | FY1 | fy1-4, pohdintatehtävä | milloin suora ei sovi | **kyllä** | tavoitetta 3 ei testata |
| 15 | FY1 | koe, tehtävä 1 e | Proxima Centauri ja Aurinko: suuruusluokkien vertailu | **kyllä** | johdanto lupaa maailmankaikkeuden mittasuhteet, mutta kokeessa niitä ei ole |
| 14 | FY2 | fy2-3, pohdintatehtävä | energian hinta | harkinnan mukaan | aukko on todellinen, mutta lasku on yksivaiheinen ja muistuttaa luvun tehtäviä |

## Jo tehty tai jätetty pois

- FY1:n kokeessa on jo atomin mittasuhde (1 a). Maailmankaikkeuden mittasuhde puuttuu, katso ehdotus 15.
- FY4:n tehotehtävää ei ehdoteta: teho ei ole FY4:n keskeisissä sisällöissä (vain vesi- ja tuulivoiman teemassa).
- FY2, FY5 ja FY8: kokeen kattavuus oli tarkastuksessa kunnossa.
- FY3:n kosteus ja kiertoprosessi: aiempi päätösehdotus "ei tässä erässä", ei ehdoteta uudelleen.
- FY4:n ilmanvastus ja kytketyt kappaleet puuttuvat kokeesta yhä. Niitä ei ehdoteta, koska uusi laskutehtävä muuttaisi kokeen rakennetta.
- PED-08:n muut ehdotukset (`../2026-12-25-korjauslista/`, kurssien tiedostot) ovat edelleen toteuttamatta ja
  päätettävissä; tässä on yksi parhaiten perusteltu kurssia kohti (FY4 ja FY6: yksi laskukohta).

## Miten ehdotukset toteutettaisiin

- **Monivalinnat (1–4, 15):** uusi kohta korvaa vanhan samalla kirjaimella, joten pisteet (2 p, koko koe 70 p) eivät muutu.
  Oikea vastaus on lihavoitu; sivulle sen paikka vaihtelee kuten muissakin kohdissa. Selitys tulee `koe/solutions.md`:ään vanhan selityksen paikalle.
- **Pohdintatehtävät (7–14):** uusi kysymys lisätään luvun `exit-ticket.json`:iin nykyisten jälkeen. Näin jokaisessa
  luvussa pysyy kolme tarkistusta (Testaa ja arvioi). Missään näistä luvuista ei ole nyt yli kahta pohdintakysymystä (fy3-9:ssä on neljä tarkistusta, ja ne pysyvät).
- Jokainen hyväksytty kohta tehdään myös englanniksi ja selkosuomeksi ja katselmoidaan tavalliseen tapaan.

---

## 1. FY4, koe, tehtävä 1 i: noste

**Tavoite:** fy4-17 (noste) ja voimien yhteisvaikutus levossa. **Korvaa:** kohdan 1 i (liike-energian osuus törmäyksessä;
törmäys ja liikemäärä ovat edelleen tehtävässä 5).

**Tehtävä:** Alumiinipunnuksen tilavuus on $2{,}0\,\text{dm}^3$ ja massa $5{,}4\,\text{kg}$. Punnus riippuu levossa
langan varassa kokonaan veden alla eikä kosketa astian pohjaa. Kuinka suurella voimalla lanka vetää punnusta?
Veden tiheys on $1000\,\text{kg/m}^3$.

- **$33\,\text{N}$**
- $20\,\text{N}$
- $53\,\text{N}$
- $73\,\text{N}$

**Ratkaisu:** Punnukseen vaikuttavat paino alaspäin sekä langan voima $T$ ja noste $F_\text{noste}$ ylöspäin. Punnus on levossa,
joten $T + F_\text{noste} = G$ ja $T = mg - \rho V g$. Paino on $5{,}4\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 53\,\text{N}$ ja noste
$1000\,\text{kg/m}^3 \cdot 2{,}0 \cdot 10^{-3}\,\text{m}^3 \cdot 9{,}81\,\text{m/s}^2 \approx 20\,\text{N}$, joten $T \approx 33\,\text{N}$.
Vastaus $53\,\text{N}$ unohtaa nosteen, $20\,\text{N}$ on pelkkä noste, ja $73\,\text{N}$ syntyy, jos noste lasketaan painon kanssa samaan suuntaan.

**Lisäksi:** kokeen johdannon sisältöluetteloon "paino ja kitka, noste"; tehtävän 1 `skills`-luettelossa fy4-10 → fy4-17.
Liikemäärän säilyminen törmäyksessä jää kokeeseen vain valinnaiseen tehtävään 5 (impulssi on edelleen 1 h:ssa ja 1 j:ssä).

## 2. FY7, koe, tehtävä 1 h: Snellin laki

**Tavoite:** fy7-10 (taitekulman laskeminen). **Korvaa:** kohdan 1 h (säteilylajien järjestys aallonpituuden mukaan;
spektri on edelleen tehtävässä 7).

**Tehtävä:** Valonsäde tulee ilmasta tyyneen veteen. Tulokulma on $45{,}0^\circ$, ilman taitekerroin $1{,}000$ ja veden
taitekerroin $1{,}333$. Kuinka suuri on taitekulma?

- **$32{,}0^\circ$**
- $33{,}8^\circ$
- $45{,}0^\circ$
- $70{,}5^\circ$

**Ratkaisu:** Snellin lain mukaan $n_1 \sin\alpha_1 = n_2 \sin\alpha_2$, joten
$\sin\alpha_2 = \dfrac{n_1}{n_2}\sin\alpha_1 = \dfrac{1{,}000}{1{,}333} \cdot \sin 45{,}0^\circ \approx 0{,}5305$ ja
$\alpha_2 \approx 32{,}0^\circ$. Vedessä valo kulkee hitaammin, joten säde taittuu normaaliin päin. Vastaus $33{,}8^\circ$
jakaa kulman eikä sen siniä, $45{,}0^\circ$ olettaa, ettei säde taitu, ja $70{,}5^\circ$ on laskettu taitekertoimet väärin päin.

**Lisäksi:** tehtävän 1 `skills`-luettelossa fy7-9 → fy7-10; "Yleisiä virheitä" -kohdan h-rivi korvataan:
"Kohdassa h jaetaan kulma taitekertoimella eikä kulman siniä." Säteilylajien järjestys poistuu kokeesta.

## 3. FY7, koe, tehtävä 1 b: käämin magneettikenttä

**Tavoite:** fy7-3 (pitkän käämin magneettivuon tiheys). **Korvaa:** kohdan 1 b (protonin ympyrärata; varatun
hiukkasen liike on edelleen tehtävässä 2).

**Tehtävä:** Pitkässä käämissä on $500$ kierrosta, ja sen pituus on $25{,}0\,\text{cm}$. Käämissä kulkee $1{,}20\,\text{A}$:n
virta. Kuinka suuri on magneettivuon tiheys käämin sisällä? Tyhjiön permeabiliteetti on $\mu_0 = 4\pi \cdot 10^{-7}\,\text{Tm/A}$.

- **$3{,}02\,\text{mT}$**
- $0{,}754\,\text{mT}$
- $30{,}2\,\mu\text{T}$
- $6{,}03\,\mu\text{T}$

**Ratkaisu:** Pitkän käämin sisällä $B = \mu_0 \dfrac{N}{l} I = 4\pi \cdot 10^{-7}\,\text{Tm/A} \cdot \dfrac{500}{0{,}250\,\text{m}}
\cdot 1{,}20\,\text{A} \approx 3{,}02\,\text{mT}$. Vastaus $0{,}754\,\text{mT}$ jättää pituuden pois, $30{,}2\,\mu\text{T}$ käyttää
pituutta senttimetreinä, ja $6{,}03\,\mu\text{T}$ jättää kierrosluvun pois.

**Lisäksi:** tehtävän 1 `skills`-luettelossa fy7-2 → fy7-3; "Yleisiä virheitä" -kohdan rivi "(b, c)" päivitetään
(kierrosaika poistuu). Se, ettei kierrosaika riipu nopeudesta, jää pois kokeesta. Samalla tehtävän 5 (hila)
`skills`-luettelosta pois fy7-11 (dispersio).

## 4. FY1, koe, tehtävä 1 j: koejärjestely

**Tavoite:** "osaa suunnitella ja toteuttaa yksinkertaisia luonnontieteellisiä kokeita" (fy1-8). **Korvaa:** kohdan 1 j
(neljän kappaleen tiheydet; tiheys on edelleen tehtävissä 5 ja 7).

**Tehtävä:** Opiskelija haluaa selvittää, miten pallon pomppukorkeus riippuu pudotuskorkeudesta. Mikä koejärjestely
sopii tähän parhaiten?

- Pudotetaan sama pallo viisi kertaa yhden metrin korkeudelta ja mitataan joka kerralla pomppukorkeus.
- **Pudotetaan sama pallo samalle lattialle viideltä eri korkeudelta, useita kertoja kultakin, ja mitataan pomppukorkeudet.**
- Pudotetaan viisi erilaista palloa kukin eri korkeudelta ja mitataan pomppukorkeudet.
- Pudotetaan sama pallo eri korkeuksilta niin, että lattiamateriaali vaihtuu joka kerralla.

**Ratkaisu:** Tutkittava riippuvuus on pomppukorkeus pudotuskorkeuden funktiona, joten pudotuskorkeutta muutetaan ja
muut tekijät (pallo ja lattia) pidetään samoina. Toistot pienentävät satunnaisvirheen vaikutusta. Pelkät toistot yhdeltä
korkeudelta eivät kerro riippuvuudesta mitään. Jos myös pallo tai lattia vaihtuu, ei tiedetä, mistä erot johtuvat.

**Lisäksi:** kohdan tag `math` → `experiment`, tehtävän 1 `skills`-luetteloon fy1-8 (`links` ennallaan); ratkaisujen "Yleisiä virheitä" -kohdan j-rivi korvataan: "Kohdassa j
muutetaan useaa tekijää yhtä aikaa."
Tiheyden laskeminen jää vain valinnaisiin tehtäviin 5 ja 7.

## 5. FY5, fy5-7: ääriasemasta alkava värähtely

**Tavoite:** "laskemaan poikkeaman sinimallilla", nyt myös toisella alkuhetkellä (korjauslistan FY5-10).
**Paikka:** kaavan *Sinimuotoinen värähtely* perään yksi virke ja harjoituksiin uusi tason 3 tehtävä (`fy5-7-L3-06`).
Ei korvaa mitään. Samalla teorian kohdassa *Sinifunktion
sovittaminen* lause "tämän luvun laskutehtävissä ajanotto alkaa aina niin" muutetaan muotoon "tämän luvun
laskutehtävissä ajanotto alkaa niin, ellei toisin sanota".

**Teoriaan:** "Jos ajanotto alkaa hetkestä, jolloin kappale on ääriasemassa $x = A$, sama käyrä alkaa huipustaan, ja
poikkeama on $x = A \cos\left(\tfrac{2\pi t}{T}\right)$."

**Tehtävä:** Jousen varassa riippuva punnus vedetään $4{,}0\,\text{cm}$ tasapainoasemansa alapuolelle ja päästetään irti
hetkellä $t = 0$. Värähtelyn jaksonaika on $1{,}2\,\text{s}$. Valitse positiivinen suunta alaspäin. Kuinka suuri on punnuksen
poikkeama hetkellä $t = 0{,}50\,\text{s}$? Anna vastaus senttimetreinä etumerkin kanssa.

**Vastaus:** $-3{,}5\,\text{cm}$ (`answer` −3.46, `unit` cm, `tolerance` 0.02).

**Ratkaisu:** Annettu: $A = 4{,}0\,\text{cm}$, $T = 1{,}2\,\text{s}$, $t = 0{,}50\,\text{s}$. Kysytty: poikkeama $x$. Hetkellä
$t = 0$ punnus on ääriasemassa $x = +A$, joten sinimalli, jonka mukaan $x(0) = 0$, ei sovi. Malli on
$x = A \cos\left(\tfrac{2\pi t}{T}\right)$. Yksiköitä ei tarvitse muuntaa, ja kulma lasketaan radiaaneina:
$x = 4{,}0\,\text{cm} \cdot \cos\left(\tfrac{2\pi \cdot 0{,}50\,\text{s}}{1{,}2\,\text{s}}\right) = 4{,}0\,\text{cm} \cdot \cos\left(\tfrac{5\pi}{6}\right)
\approx -3{,}5\,\text{cm}$. Miinusmerkki tarkoittaa, että punnus on tasapainoaseman yläpuolella. Tarkistus: neljännesjakson
($0{,}30\,\text{s}$) jälkeen punnus on ohittanut tasapainoaseman, mutta puoli jaksoa ($0{,}60\,\text{s}$) ei ole vielä kulunut,
joten se on yläpuolella, lähellä ylintä kohtaa. Vastauksessa on kaksi merkitsevää
numeroa kuten lähtötiedoissa.

**Virhepalautteet:** $2{,}0$: "Sinimalli alkaa tasapainoasemasta. Tässä punnus on hetkellä $t = 0$ ääriasemassa."
$3{,}5$: "Suuruus on oikein. Mieti, kummalla puolella tasapainoasemaa punnus on." $4{,}0$: "Laskin on astetilassa. Vaihda se
radiaanitilaan."

## 6. FY6, Sovella, tehtävä 3 a: maalipisaran voimakuvio

**Tavoite:** YO-05 (voimakuvio tuotetaan itse) ja fy6-11 (voima homogeenisessa kentässä). **Korvaa:** kohdan 3 a
tehtävänannon; pisteet pysyvät neljänä.

**Tehtävä:** Pisara on matkalla suutinlevyltä alas kohti työkappaletta. Piirrä pisaran voimakuvio ja nimeä voimat.
Laske sähköisen voiman suuruus ja arvioi, mitkä voimista ovat merkittäviä. Kestääkö ilma levyjen välisen kentän?

**Ratkaisu:** Voimakuviossa pisaraan vaikuttavat sähköinen voima $F = qE$ alaspäin, paino $G = mg$ alaspäin ja
ilmanvastus liikkeen suuntaa vastaan eli ylöspäin. $E = U : d = 60\,\text{kV} : 0{,}20\,\text{m} = 3{,}0 \cdot 10^{5}\,\text{V/m}$ ja
$F = qE = 6{,}0 \cdot 10^{-13}\,\text{C} \cdot 3{,}0 \cdot 10^{5}\,\text{V/m} = 1{,}8 \cdot 10^{-7}\,\text{N}$. Paino on noin
$3{,}9 \cdot 10^{-9}\,\text{N}$ eli noin $2\,\%$ sähköisestä voimasta, joten sen voi jättää pois. Ilmanvastus on lähdössä nolla,
mutta kasvaa nopeuden mukana ja on lopulta merkittävä. Kenttä $0{,}30\,\text{MV/m}$ on noin kymmenesosa ilman
läpilyöntilujuudesta $3\,\text{MV/m}$, joten ilma kestää sen.

Ratkaisuun piirretään mallikuva voimakuviosta (tehdään toteutuksessa). Painon nuoli on selvästi lyhyin, koska sitä
ei voi piirtää mittakaavaan, ja ilmanvastuksen nuolen pituus riippuu nopeudesta.

**Pisteytys (4 p):**
1. Voimakuviossa sähköinen voima ja paino osoittavat alaspäin ja ilmanvastus ylöspäin, ja voimat on nimetty.
2. $E = U : d$ ja $F = qE$ on ratkaistu oikein.
3. $F \approx 1{,}8 \cdot 10^{-7}\,\text{N}$ oikealla yksiköllä.
4. Painoa on verrattu sähköiseen voimaan, ilmanvastuksen merkitys on arvioitu (kasvaa nopeuden mukana) ja kenttää
   on verrattu läpilyöntilujuuteen.

## 7. FY4, fy4-8, pohdintatehtävä

**Tavoite:** muiden voimien kuin painon tekemä työ energiaperiaatteella.

**Kysymys:** Laskija lähtee kelkalla levosta mäen päältä. Kelkan ja laskijan yhteismassa on $40\,\text{kg}$. Lähtöpaikka on
$5{,}0\,\text{m}$ korkeammalla kuin mäen alapää, ja alhaalla vauhti on $8{,}0\,\text{m/s}$. Kuinka suuren työn kitka ja
ilmanvastus tekivät yhteensä? Ilmoita työ etumerkkeineen.

**Mallivastaus:** Energiaperiaatteen mukaan $mgh + W = \tfrac{1}{2}mv^2$, joten $W = \tfrac{1}{2}mv^2 - mgh
= 1280\,\text{J} - 1962\,\text{J} \approx -0{,}68\,\text{kJ}$. Työ on negatiivinen, koska vastusvoimat osoittavat liikettä vastaan.
Mekaanista energiaa muuttui tämän verran sisäenergiaksi.

## 8. FY6, fy6-4, pohdintatehtävä

**Tavoite:** sekakytkennän virrat ja jännitteet vaiheittain.

**Kysymys:** $90\,\Omega$:n ja $45\,\Omega$:n vastukset on kytketty rinnan, ja niiden kanssa sarjaan on kytketty
$60\,\Omega$:n vastus. Kytkentä on liitetty $9{,}0\,\text{V}$:n paristoon. Kuinka suuri virta kulkee $45\,\Omega$:n vastuksen läpi? Pariston sisäinen
resistanssi on merkityksetön.

**Mallivastaus:** Rinnankytkennän resistanssi on $30\,\Omega$ ja koko piirin $90\,\Omega$, joten pariston virta on
$9{,}0\,\text{V} : 90\,\Omega = 0{,}10\,\text{A}$. Rinnankytkennän jännite on $0{,}10\,\text{A} \cdot 30\,\Omega = 3{,}0\,\text{V}$, joten
$45\,\Omega$:n vastuksen virta on $3{,}0\,\text{V} : 45\,\Omega \approx 67\,\text{mA}$. Yleinen virhe on jakaa koko pariston
jännite haaran resistanssilla.

## 9. FY7, fy7-7, pohdintatehtävä

**Tavoite:** huippujännite $e_0 = NBA \cdot 2\pi f$ ja jaksonaika.

**Kysymys:** Generaattorin käämissä on $100$ kierrosta, ja käämin pinta-ala on $0{,}020\,\text{m}^2$. Käämi pyörii
$0{,}25\,\text{T}$:n magneettikentässä $12$ kierrosta sekunnissa, ja pyörimisakseli on kohtisuorassa kenttää vastaan. Kuinka
suuri on jännitteen huippuarvo, ja mikä on jaksonaika?

**Mallivastaus:** $e_0 = NBA \cdot 2\pi f = 100 \cdot 0{,}25\,\text{T} \cdot 0{,}020\,\text{m}^2 \cdot 2\pi \cdot 12\,\text{Hz}
\approx 38\,\text{V}$ ja $T = 1 : f \approx 83\,\text{ms}$. Jos saat noin $6\,\text{V}$, tekijä $2\pi$ on unohtunut.

## 10. FY8, fy8-1, pohdintatehtävä

**Tavoite:** irtoavien elektronien suurin liike-energia ja raja-aallonpituus.

**Kysymys:** Kalsiumin irrotustyö on $2{,}87\,\text{eV}$. Kalsiumlevyä valaistaan valolla, jonka aallonpituus on
$350\,\text{nm}$. Kuinka suuri on irtoavien elektronien suurin liike-energia, ja mikä on kalsiumin raja-aallonpituus?

**Mallivastaus:** Fotonin energia on $hc : \lambda \approx 3{,}54\,\text{eV}$, joten
$E_\text{k,max} = 3{,}54\,\text{eV} - 2{,}87\,\text{eV} = 0{,}67\,\text{eV}$. Raja-aallonpituudella fotonin energia on yhtä suuri kuin
irrotustyö: $\lambda_0 = hc : W \approx 432\,\text{nm}$.

## 11. FY5, fy5-5, pohdintatehtävä

**Tavoite:** kahden toisiaan vetävän kappaleen voimat ja kiihtyvyydet.

**Kysymys:** Hyppääjä, jonka massa on $70\,\text{kg}$, on ilmassa trampoliinin yläpuolella. Kuinka suurella voimalla hyppääjä
vetää Maata, ja kuinka suuren kiihtyvyyden tämä voima antaa Maalle? Maan massa on $5{,}97 \cdot 10^{24}\,\text{kg}$.
Ilmanvastus jätetään huomiotta.

**Mallivastaus:** Newtonin kolmannen lain mukaan hyppääjä vetää Maata yhtä suurella voimalla kuin Maa hyppääjää:
$F = mg \approx 0{,}69\,\text{kN}$. Maan kiihtyvyys on $a = F : M \approx 1{,}2 \cdot 10^{-22}\,\text{m/s}^2$. Hyppääjän
kiihtyvyys $9{,}81\,\text{m/s}^2$ on paljon suurempi, koska hänen massansa on paljon pienempi.

## 12. FY3, fy3-9, pohdintatehtävä

**Tavoite:** kaasun tilavuus ja kelvinlämpötila vakiopaineessa.

**Kysymys:** Sylinteriin on suljettu ilmaa kevyen, vapaasti liikkuvan männän alle. Lämpötilassa $7\,{}^\circ\text{C}$ ilman tilavuus
on $2{,}00\,\textsf{l}$. Kuinka suuri tilavuus on, kun ilma on lämmitetty lämpötilaan $35\,{}^\circ\text{C}$?

**Mallivastaus:** Paine pysyy vakiona, joten $V_1 : T_1 = V_2 : T_2$ kelvinlämpötiloilla:
$V_2 = 2{,}00\,\textsf{l} \cdot \dfrac{308{,}15\,\text{K}}{280{,}15\,\text{K}} \approx 2{,}20\,\textsf{l}$. Celsiusasteilla laskettu
$10\,\textsf{l}$ on väärin, koska tilavuus on verrannollinen kelvinlämpötilaan.

## 13. FY1, fy1-4, pohdintatehtävä

**Tavoite:** tunnistaa, milloin lineaarinen malli ei sovi mittauksiin.

**Kysymys:** Mittauspisteisiin on sovitettu suora. Sarjan alussa ja lopussa pisteet ovat suoran yläpuolella ja keskellä
sen alapuolella. Mitä tästä voi päätellä?

**Mallivastaus:** Lineaarinen malli ei sovi. Satunnaisvirhe hajottaisi pisteitä suoran molemmin puolin ilman
säännönmukaisuutta, mutta tässä poikkeamat riippuvat kohdasta: pisteet muodostavat kaarevan käyrän. Riippuvuudelle
on etsittävä toisenlainen malli.

## 14. FY2, fy2-3, pohdintatehtävä

**Tavoite:** sähköenergian hinta.

**Kysymys:** Valmiustilassa olevat laitteet kuluttavat kodissa $44\,\text{kWh}$ vuodessa. Energia ja sen siirto maksavat
yhteensä $0{,}20$ €/kWh. Paljonko tämä kulutus maksaa vuodessa? Perusmaksuja ei lasketa.

**Mallivastaus:** Hinta on energia kertaa yksikköhinta: $44\,\text{kWh} \cdot 0{,}20$ €/kWh $= 8{,}80$ € (sentin tarkkuudella).

## 15. FY1, koe, tehtävä 1 e: maailmankaikkeuden mittasuhteet

**Tavoite:** "tutustuu aineen rakenteen ja maailmankaikkeuden mittasuhteisiin" (fy1-1). **Korvaa:** kohdan 1 e
(nanometrit metreiksi; yksikönmuunnoksia on tehtävissä 6 ja 7).

**Tehtävä:** Aurinko on $1{,}50 \cdot 10^{11}\,\text{m}$:n päässä Maasta. Lähin toinen tähti, Proxima Centauri, on
$4{,}0 \cdot 10^{16}\,\text{m}$:n päässä. Kuinka monta kertaa niin kaukana Proxima Centauri on kuin Aurinko? Valitse
suuruusluokka.

- **$10^{5}$**
- $10^{3}$
- $10^{9}$
- $10^{27}$

**Ratkaisu:** $\dfrac{4{,}0 \cdot 10^{16}\,\text{m}}{1{,}50 \cdot 10^{11}\,\text{m}} \approx 2{,}7 \cdot 10^{5}$, joten suuruusluokka on
$10^{5}$. Vaihtoehdossa $10^{27}$ eksponentit on laskettu yhteen eikä vähennetty. $10^{3}$ ja $10^{9}$ eivät vastaa
suhdetta: tähtien väliset etäisyydet ovat satojatuhansia kertoja Maan ja Auringon etäisyyttä suurempia.

**Lisäksi:** kohdan tag `math` → `concept`; "Yleisiä virheitä" -kohtaan ei muutoksia.
