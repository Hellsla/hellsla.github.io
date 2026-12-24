# FY8: loppuluku opiskelijan silmin (2026-12-23)

Riippumaton luku `main`ista (`b0cc9156`; opettajan lupa B 723). Vain raportti: sivuja tai sisältöä ei ole muutettu. Polut ovat
hakemiston `fysiikkalabra/content/fi/FY8/` alla, ellei toisin sanota.

## Tulos

- **Väärää vastausavainta ei löytynyt.** Kaikki 382 tehtävää, esimerkkikoe ja viisi Sovella-tehtävää on laskettu itse. Jokainen vastaus ja
  monivalinnan avain täsmää. Tehtävät ovat ratkaistavissa annetuilla arvoilla. Kokeen pisteet täsmäävät (20 + 2 · 15 + 20 = 70).
- Löydöksiä on 17: keskitasoa 3, pieniä 12 ja epävarmoja 2. Vakavia ei ole.
- Jokainen löydös on tarkistettu toiseen kertaan alkuperäisestä tiedostosta ja laskulla tai kuvasta. Mikään ei ole tiedostossa
  `2026-12-22-fysiikan-tarkistus/KORJAUKSET.md`, `2026-12-22-opiskelijan-silmin/`-listoissa eikä avoimissa PR:issä #1928, #1889, #1841,
  #1819 ja #1811.
- Sama kohta on myös en- ja fi-easy-versioissa jokaisessa löydöksessä. Rivi on sama, ellei toisin sanota.

| Vakavuus | Merkitys |
|---|---|
| keskitaso | opiskelijan väärä työ hyväksytään, tai oikea perustelu voi jäädä ilman pisteitä |
| pieni | epätarkkuus tai ristiriita, joka ei muuta vastausta |
| epävarma | ero on pieni, voi olla tietoinen valinta tai vaatii lähdetarkistuksen |

Tarkistuskoodi (`templates/virhe.js`, `judgeNumber`) hyväksyy vastauksen, jos poikkeama on enintään 2 % tai tehtävän toleranssi (suurempi
näistä), ja sanoo "Lähellä", jos se on enintään 5 %. Virhepalaute näkyy vasta tämän jälkeen (`templates/inquiry.js:484–492`).

## Keskitaso

### 1. fy8-15, siirtotehtävä: molemmat tunnetut virheet hyväksytään oikeiksi

`fy8-15/inquiry.json:249–268`

- **Nyt:** vastaus `105.147`; virhearvot `106.2` ("Laskit massat yhteen…") ja `105.7` ("Tämä on myonin koko lepoenergia…").
- **Lasku:** poikkeamat ovat $1{,}00\,\%$ ja $0{,}53\,\%$, eli alle $2\,\%$. Kumpikin väärä tapa saa palautteen "oikein", eikä virhepalaute näy
  koskaan. Tehtävä ei siis mittaa ainoaa ideaansa, lopputilan massan vähentämistä. Toleranssin pienentäminen ei auta, koska $2\,\%$ on alaraja.
- **Ehdotus:** vaihdetaan hajoaminen pionin hajoamiseen $\pi^- \to \mu^- + \bar{\nu}_\mu$, $m_\pi = 139{,}570\,\tfrac{\text{MeV}}{c^2}$ ja
  $m_\mu = 105{,}658\,\tfrac{\text{MeV}}{c^2}$: vastaus $33{,}912\,\text{MeV}$, virhearvot `245.2` (massat yhteen) ja `139.6` (pionin koko
  lepoenergia). Vihjeet, palautteet ja malliratkaisu muuttuvat samalla (varaus $-1 = -1 + 0$, leptoniluku $0 = 1 + (-1)$).

### 2. fy8-16, siirtotehtävä: väärällä aallonpituudella jakaminen hyväksytään

`fy8-16/inquiry.json:274–297`

- **Nyt:** vastaus `86.0`; virhearvo `84.3` ("Jaoit siirtymän galaksin valosta mitatulla aallonpituudella $401{,}3\,\text{nm}$…").
- **Lasku:** $2{,}998 \cdot 10^5 \cdot \tfrac{7{,}9}{401{,}3} : 70 = 84{,}3$, poikkeama $1{,}98\,\%$. Vastaus hyväksytään, vaikka
  $z = \tfrac{\Delta\lambda}{\lambda_0}$ on luvun keskeinen asia.
- **Ehdotus:** $401{,}3\,\text{nm}$ → $417{,}0\,\text{nm}$. Silloin $\Delta\lambda = 23{,}6\,\text{nm}$, $z = 0{,}05999$, $v = 17\,985\,\text{km/s}$ ja
  $d = 256{,}9\,\text{Mpc}$. Virhearvot ovat `242.4` ($5{,}7\,\%$), `256900` ja `17985`. Vihje 3, malliratkaisun luvut ja järkevyyskohta
  (nyt "$2\,\%$" ja Coma-vertaus) muuttuvat samalla.

### 3. Koe k2 d: origosta poikkeaminen ei ole mittauksen tarkkuudella merkitsevä

`koe/tasks.json:294` ja `koe/solutions.md:171–176, 186` (fi-easy: ratkaisu 181–186)

- **Nyt:** "Kuvaajan suora ei kulje origon kautta, vaikka malli … ennustaa suoran origon kautta. Nimeä yksi virhelähde…" Ratkaisu selittää
  poikkeaman vain systemaattisella virheellä, ja väärän suunnan lähteestä saa enintään $1$ p.
- **Lasku:** suora $U_\text{k} = kf$ osuu kaikkiin viiteen virhepalkkiin, kun $k = 4{,}03\ldots4{,}09 \cdot 10^{-15}\,\text{V}\,\text{s}$
  ($h = 6{,}45\ldots6{,}55 \cdot 10^{-34}\,\text{J}\,\text{s}$). Tehtävän oman c-kohdan ääriviivat leikkaavat pystyakselin kohdissa
  $+0{,}11\,\text{V}$ ja $-0{,}32\,\text{V}$, joten origo on niiden välissä. Opiskelija, joka huomaa tämän, on oikeassa, mutta pisteohje ei
  tunne vastausta.
- **Ehdotus:** kohtaan "Hyväksytään myös" lisätään: "Kohdassa d perusteltu huomio, että poikkeama mahtuu mittausepävarmuuteen: c-kohdan
  jyrkin ja loivin suora leikkaavat pystyakselin origon eri puolilla, joten myös origon kautta kulkeva suora sopii virhepalkkeihin."

## Pieni

### 4. fy8-9, sovitustehtävä: kaksi virhepalautetta ei näy koskaan

`fy8-9/inquiry.json:364, 368` (vastaus `68.4`)

- **Lasku:** oma sovitus antaa $68{,}45\,\text{s}$ ja ilman vakiotermiä $B$ $71{,}77\,\text{s}$. Virhearvo `71.8` poikkeaa $4{,}97\,\%$, joten
  opiskelija näkee vain viestin "Lähellä", joka ohjaa tarkistamaan pyöristyksen eikä taustaa. Kirjallisuusarvo `69.5` ($1{,}6\,\%$)
  hyväksytään.
- **Ehdotus:** poistetaan molemmat virhearvot ja lisätään toisen vihjeen loppuun: "Tarkista, että sovitteessa on vakiotermi $+B$: ilman sitä
  taustasäteilyn pulssit tulkitaan hitaaksi hajoamiseksi ja puoliintumisajasta tulee liian pitkä."

### 5. fy8-14, röntgenkuva: "luiden varjo" osoittaa kohtaan, jossa varjoa ei ole

`fy8-14/lesson.md:15–22`, piirto `lessons/FY8/fy8-14/figures.py:73`

- **Nyt:** nimiön viiva on kohdassa $x = 400$, ilmaisimen tummalla alueella kahden vaalean varjon välissä. Vaihtotekstin mukaan luun kohta on
  vaaleampi, joten nimiö ohjaa lukemaan kuvan väärin päin. Katsottu renderöidystä kuvasta.
- **Ehdotus:** kaksi viivaa varjoihin, esimerkiksi $(344; 340) \to (328; 330)$ ja $(456; 340) \to (474; 330)$. Kuva katsotaan muutoksen jälkeen.

### 6. fy8-6, kuva `sovitus`: leikkauskohta, johon teksti viittaa, ei näy

`fy8-6/lesson.md:208, 261, 276` (fi-easy 220, 288)

- **Nyt:** "kuvan aineistossa se leikkaa pystyakselin noin $0{,}05\,\text{V}$ nollan alapuolella", mutta katkoviiva päättyy kohtaan
  $(0{,}40 \cdot 10^{14}\,\text{Hz};\ 0{,}115\,\text{V})$ eikä kosketa akselia.
- **Lasku:** oma sovitus kuuteen pisteeseen antaa $b = -0{,}050\,\text{V}$, joten teksti on oikein.
- **Ehdotus:** katkoviiva jatketaan akselille: `points="90,325.7 267.5,197"` (kuvageneraattorissa).

### 7. fy8-15, kuva `skaalat`: atomissa 3 elektronia, sen ytimessä 5 protonia

`fy8-15/lesson.md:14`, piirto `lessons/FY8/fy8-15/figures.py:112–123`

- **Peruste:** kuva suurentaa saman atomin ytimen, joten kuvan "atomi" olisi varaukseltaan $+2e$. "Ei mittakaavassa" koskee kokoja, ei lukumääriä.
- **Ehdotus:** viisi elektronia (kulmat 0.6, 1.86, 3.11, 4.37, 5.63) ja vaihtotekstiin "viisi sinistä elektronia".

### 8. fy8-4 L3-05: liikemäärien erotus on kymmenkertainen

`fy8-4/exercises/solutions.md:363` (en 391)

- **Nyt:** "$0{,}456 \cdot 10^{-23} < 1{,}575 \cdot 10^{-23} < 1{,}818 \cdot 10^{-23}$"
- **Lasku:** $p - p' = (9{,}319 - 8{,}863) \cdot 10^{-24} = 0{,}456 \cdot 10^{-24} = 0{,}046 \cdot 10^{-23}\,\text{kg}\cdot\text{m/s}$.
- **Ehdotus:** "$0{,}046 \cdot 10^{-23} < …$". Vastaus $1{,}57$ on oikein.

### 9. fy8-3 L3-01: aallonpituuden pyöristys

`fy8-3/exercises/solutions.md:142` (en 144)

- **Nyt:** "$3 \to 1$ ($102\,\text{nm}$)" → **Ehdotus:** "$103\,\text{nm}$".
- **Lasku:** $hc : 12{,}089\,\text{eV} = 102{,}57\,\text{nm}$. L1-07 ja L3-05 käyttävät arvoa $102{,}6\,\text{nm}$.

### 10. fy8-1: yhden atomin alalla kaksi eri arvoa

`fy8-1/exercises/exercises.json:408` (L3-02) ja `fy8-1/lesson.md:57`

- **Nyt:** tehtävässä $1{,}0 \cdot 10^{-20}\,\text{m}^2$ ja teoriassa $1{,}0 \cdot 10^{-19}\,\text{m}^2$, molemmat "suunnilleen yhden atomin" ala.
- **Lasku:** natriumin atomisäteellä $0{,}186\,\text{nm}$ ala on $\pi r^2 = 1{,}1 \cdot 10^{-19}\,\text{m}^2$, joten teorian arvo on oikea.
- **Ehdotus:** tehtävän sulkeisiin "(noin kymmenesosa yhden atomin poikkipinta-alasta)". Luvut ja vastaus eivät muutu.

### 11. fy8-4 L2-04: "silmälle näkymättömän heikkoa" ei pidä

`fy8-4/exercises/solutions.md:128`

- **Lasku:** himmein paljain silmin näkyvä tähti ($6$ mag, noin $10^{-8}\,\text{lx}$, pupilli $7\,\text{mm}$) tuo silmään noin
  $6 \cdot 10^{-16}\,\text{W}$. Tehtävän $8{,}7 \cdot 10^{-15}\,\text{W}$ on noin $15$ kertaa enemmän.
- **Ehdotus:** "Teho on vain noin $10^{-14}\,\text{W}$, joten valo on hyvin heikkoa."

### 12. fy8-10: uraanin massat poikkeavat teoriasta ja luvusta 11

`fy8-10/exercises/exercises.json:234, 417` ja `fy8-10/exercises/solutions.md:579, 595, 603, 607` (en 603, 619, 627, 631)

- **Nyt:** U-238 $238{,}050788\,\text{u}$ ja U-235 $235{,}043930\,\text{u}$; teoriassa $238{,}050787\,\text{u}$ (`fy8-10/lesson.md:23`) ja luvussa 11
  $235{,}0439282\,\text{u}$.
- **Ehdotus:** $238{,}050787$, $235{,}043928$ ja massan väheneminen $0{,}186024$ → $0{,}186022$.
- **Lasku:** $0{,}186022 \cdot 931{,}5 = 173{,}28\,\text{MeV}$. Vastaukset eivät muutu.

### 13. fy8-7 L3-02: yksikkö "kpl", vaikka kysytään määrää sekunnissa

`fy8-7/exercises/exercises.json:347`

- **Ehdotus:** `"unit": "1/s"`, kuten tehtävissä L1-07 ja L1-10 (rivit 80 ja 161) ja tämän tehtävän omassa ratkaisussa.

### 14. fy8-6 L3-04: 590 nm on "oranssi", muualla luvussa "keltainen"

`fy8-6/exercises/exercises.json:434, 439`

- **Ehdotus:** $590\,\text{nm}$ "keltainen" ja $570\,\text{nm}$ "keltavihreä". Luvussa oranssi on $605\,\text{nm}$ (`inquiry.json:142–143`). Laskut eivät muutu.

### 15. fy8-2 L2-05: elohopean 436 nm:n viiva on "violetti", muualla "sininen"

`fy8-2/exercises/exercises.json:157`

- **Ehdotus:** "$435{,}7\,\text{nm}$ (sininen)". Tutkimuksessa (`fy8-2/inquiry.json:233`) violetti on $405\,\text{nm}$:n viiva, joten väri voi johtaa
  tunnistustehtävässä harhaan.

## Epävarma

### 16. fy8-12 L3-06: valosähköisen absorption osuus vedessä energialla 50 keV

`fy8-12/exercises/exercises.json:487–489` ja `fy8-12/exercises/solutions.md:505` (en 527, fi-easy 503)

- **Nyt:** valosähköinen $16\,\%$, Compton $84\,\%$. **Ehdotus:** $13\,\%$ ja $87\,\%$, kun lähde on tarkistettu.
- **Lasku:** massavaimennuskertoimilla $0{,}0273$ ja $0{,}180\,\text{cm}^2/\text{g}$ osuus on $13\,\%$ (koherentti sironta pois). Kertoimet ovat
  muistinvaraisia ja toinen vertailu tehtiin xraylib-kirjastolla. Itse XCOM-taulukkoa ei avattu. Johtopäätös ei muutu.

### 17. fy8-16: näkyvän aineen nopeus on keskustan lähellä suurempi kuin mitattu

Kuva `kierto`, `fy8-16/lesson.md:229` (`lessons/FY8/fy8-16/figures.py:189`), ja L3-04:n taulukko ($2\,\text{kpc}$: $95$ ja $98$;
$5\,\text{kpc}$: $168$ ja $172\,\text{km/s}$)

- **Peruste:** näkyvä aine on osa kaikesta aineesta, joten se ei yksin voi antaa suurempaa nopeutta kuin mitattu. Kuvassa ylitys on enintään
  $2{,}1\,\%$ ja taulukossa $2$–$3\,\%$. Taulukon ero mahtuu mittausepävarmuuteen, ja ratkaisu sanoo suhteen olevan "noin $1$".
- **Ehdotus:** kuvan kerroin $1{,}55$ → $1{,}50$. Taulukon ratkaisuun voi lisätä: "Pieni ero mahtuu mittaus- ja mallivirheeseen."

## Kuvaehdotukset

Viisi kohtaa hyödyllisimmästä alkaen. Vastaavaa kuvaa ei ole nyt missään näistä.

1. **Pysäytysjännite, `fy8-1/lesson.md:185–190`.** Valokenno ja säädettävä vastajännite, vieressä $(U, I)$-kuvaaja kahdella valoteholla: käyrät
   päättyvät samaan kohtaan $-U_\text{s}$. Käsite on tekstissä vain sanoina ja
   kaavana, mutta tehtävät L2-05, L2-10, L3-04 ja L3-05 käyttävät sitä. Avoin PR #1825 lisää jarrutusjännitteen simulaatioon mutta ei kuvaa teoriaan.
2. **Fotonin kolme vuorovaikutusta, `fy8-12/lesson.md:242–251`.** Valosähköinen absorptio, Comptonin sironta ja parinmuodostus rinnakkain:
   mitä tulee sisään ja mitä lähtee ulos. Kolmen ilmiön ero on nyt vain taulukossa, ja L3-06 rakentuu sen varaan.
3. **Jyrkin ja loivin suora, `koe/solutions.md:164`.** Kokeen k2 c:n pisteet virhepalkkeineen, molemmat ääriviivat ja niiden leikkauskohdat
   pystyakselilla. Nyt kuvassa on vain sovitettu suora ja ääriviivat kuvataan koordinaatein. Sama kuva selittäisi löydöksen 3.
4. **Liikemäärien vektorikolmio, `fy8-4/exercises/solutions.md:340` (L3-05 b).** Kulma $120^\circ$ mittakaavassa: $p = 9{,}32$, $p' = 8{,}86$ ja
   $p_\text{e} = 15{,}75$ ($10^{-24}\,\text{kg}\cdot\text{m/s}$). Tehtävä pyytää piirtämään kolmion, mutta ratkaisu näyttää sen vain sanoin.
5. **GM-putken havaintokohta, `sovella/tasks.json`, fy8-s3 b.** Lähde, putken ikkuna ja tehollinen havaintokohta sekä matkat $r$ ja $d$.
   "Tehollisen havaintokohdan välimatka" on uusi käsite, ja koko b-kohta riippuu siitä, että opiskelija näkee etäisyyden olevan $r + d$.

## Lasketut tehtävät (omat tulokset)

Kaikki täsmäävät avaimeen tarkistuskoodin rajoissa.

**Koe.** k1 oikeat vaihtoehdot järjestyksessä a–j: 2, 2, 2, 3, 1, 1, 3, 3, 4, 4 (d 5,4; e 2,74 V; g 20 h; h 5·10⁷) · k2 kulmakerroin
4,25·10⁻¹⁵ V s, h = 6,81·10⁻³⁴, rajat 6,18 ja 7,37·10⁻³⁴ J s · k3 T½ = 3,18 min, λ = 0,218 1/min, N(15 min) = 31, 3,5 % · k4 28,30 ja
7,07 MeV; 17,59 MeV; 3,37·10¹⁴ J/kg, 1,1·10⁷-kertainen · k5 656,5 nm; 121,6 nm; 6,20 eV ja 2,80 eV · k6 7,9 1/s; μ = 0,1137 1/mm,
d½ = 6,10 mm; 31,4 mm; 3,9 % · k7 0,321; 1540 MBq; 511 keV ja 2,43 pm; 5,32 mSv, 90 %; 0,0022 ja 2,70 TBq.

**Sovella.** s1 2,22 ja 1,97 eV; 296 nm; 1193; 1107 nm; 0,83 eV · s2 5,594 MeV; 3,52 kg, 83 %; 1791 W ja 98,5 W; 0,566 mSv · s3 d = 1,31 cm
(sovitus) ja 1,27 cm (päätepisteet), K = 3,16·10⁴, r = 36,3 cm, 0,23 µSv/h · s4 0,782 MeV; 7,16; 135 s; 271 s · s5 3,67 %; 3,49 a; 83 000 puoliintumisaikaa.

### Luvut 1–4

**fy8-1.** L1-01 3,734·10⁻¹⁹ J; 02 1,623·10⁻²⁴ J; 03 2,00 eV; 04 4,88 eV; 05 0,66 eV; 06 määrä kasvaa, E_k ennallaan; 07 5,537·10¹⁴ Hz (541,5 nm); 08 käsite ok; 09 E,O,E,O,E; 10 387,5 nm (W = 3,20 eV). L2-01 579,4 nm; 02 1,636·10¹⁶ 1/s; 03 1,926 eV; 04 2,363 eV; 05 sovitus h = 6,72·10⁻³⁴ Js, W = 2,34 eV; 06 0,9025 eV; 07 k = 4,133·10⁻¹⁵ eVs, W = 2,137 eV; 08 2,66 eV; 09 428 nm; 10 2,3 eV; 11 1,94·10²¹ → 10²¹. L3-01 6,450·10⁵ m/s; 02 437,6 vrk; 03 5,548·10¹⁴ Hz; 04 W = 2,30 eV, 0,0930 %; 05 2,638/2,000/3,397 eV, 1,810 µA, 1,107 V.
Teoria, inquiry ja lähtölippu: 1,91; 2,36; 3,06; 0,70 eV; λ₀ Na 525,4 nm, Zn 285,7 nm; viive 6,89·10³ s = 1,9 h; siirto 652,6 nm; LED 2,756 eV; 4,14; 2,10; 2,64 eV: ok.

**fy8-2.** L1-01 2,809 eV; 02 433,6 nm; 03 4,570·10¹⁴ Hz; 04 1,89 eV; 05 655,6 nm; 06 viileämmän kaasun läpi; 07 käsite ok; 08 absorboi. L2-01 486,3 nm; 02 670,3 nm; 03 121,6 nm; 04 2,105 eV; 05 Hg, 2,270 eV; 06 −0,849 eV; 07 496,6 nm; 08 C (496, 413, 282 nm); 09 2,844 eV. L3-01 364,7 nm; 02 0,0827 eV; 03 564,3 nm; 04 1127 nm; 05 B (22,1 %), D 476,9 nm; 06 0,791 eV.
Teoria ja inquiry: Ne 1,9375 eV; Balmer 656,5/486,3/434,2/410,3/397 nm; Lyman 121,6/102,6/97,3/95,0/93,8 nm, raja 91,2 nm; siirto 0,7221 eV; tarkistus-2 2,271 eV: ok.

**fy8-3.** L1-01 −0,850 eV; 02 12,75 eV; 03 2,551 eV; 04 1,511 eV; 05 457,0 THz; 06 4→1 (97,3 nm); 07 121,6 nm; 08 2,55 eV. L2-01 434,2 nm; 02 n = 6 (410,3 nm); 03 620,0 nm; 04 1,900 eV; 05 k = −3,289·10¹⁵ Hz, 13,60 eV; 06 3 fotonia (3,00; 5,00; 5,99 eV); 07 13,06 eV; 08 0,583; 09 1,889 eV (4→2: 2,550 eV); 10 2,19·10⁶ m/s. L3-01 3 (2→1, 3→1, 3→2); 02 468,9 nm; 03 6,80 eV; 04 taso 3, 365,3 THz (820,6 nm); 05 taso 4, 97,25 nm.
Teoria ja inquiry: sarjojen rajat 91,2/364,7/820,6 nm, pisimmät 121,6/656,5/1876 nm; virhetehtävä 1459 nm: ok.

**fy8-4.** L1-01 1,245·10⁻²⁷; 02 9,319·10⁻²⁴; 03 184,1 nm; 04 5,996·10⁻¹⁹ J; 05 3,185·10¹⁵ 1/s; 06 todennäköisyys; 07 3,062 eV; 08 p = E/c ilman massaa; 09 1,214·10⁻²⁷; 10 3,413 %; 11 1,20·10⁻²⁷. L2-01 569,5 eV; 02 3,537·10⁻²²; 03 8,550·10⁻²⁸; 04 8,668·10⁻¹⁵ W; 05 44/49,6/47,5 %, 11,43, N = 500; 06 k = 2,426 pm (origon kautta) → 4,852 pm, vapaa sovitus 4,856 pm; 07 6,373·10¹⁵ 1/s; 08 pidempi (0,0713 → 0,0736 nm); 09 2,672·10⁻²⁷. L3-01 1,019·10⁴; 02 0,05210 nm; 03 0,6044 m/s; 04 4017 1/s, 321,4 1/s, 15,56 s, 74,6 km; 05 p_e = 1,575·10⁻²³, 849,7 ja 853,8 eV. (Liikemäärät kg·m/s.)
Teoria ja inquiry: 1,325·10⁻²⁷ ja 9,319·10⁻²⁴ kg·m/s, suhde 7032; 3,34·10⁻⁹ N; esimerkki 3,187·10⁵ 1/s ja 940,8 m; Compton-taulukko 71,1/71,8/73,5/75,2/76,0 pm; laskentavälin osuus 3,9 % (yksi rako) ja 0,25 % (kaksi rakoa), mallin arvonnat 4,3 % ja 0,3 % sopivat; purje 290,5 µN; tarkistus-2 794,9 eV: ok.

Myös `mistakes`-arvot (nykyiset ja fy8-3:n ja fy8-4:n avoimissa PR:issä ehdotetut) vastaavat kuvattuja virheitä.

### Luvut 5–8

**fy8-5**
- Teoria, tutkimus, exit: 1s 90 %:n säde 0,141 nm, 2s 0,483 nm, 2p:n kärki 0,483 nm; todennäköisin etäisyys 1s 0,053, 2s 0,277, 2p 0,21 nm; 3→2 1,8889 eV ja 656,47 nm; n = 3; P = 0,20; 6 elektronia; siirto 2700; tarkistus-3 10,2 eV; exit N 1s²2s²2p³.
- L1-01 50; L1-02 5,26 %; L1-03 300; L1-04 1,51 eV; L1-05 −0,544 eV; L1-06 3. vaihtoehto; L1-07 4. vaihtoehto; L1-08 14; L1-09 B D A C E
- L2-01 102,57 nm; L2-02 8; L2-03 960; L2-04 364,7 nm; L2-05 72,25 %; L2-06 1,60/0,80/0,533 m ja 40/80/120 Hz; L2-07 2. vaihtoehto; L2-08 10; L2-09 2,55 eV, 486,3 nm, 16 orbitaalia
- L3-01 n = 4, 16; L3-02 15; L3-03 4235; L3-04 kulmakerroin 13,62, b −0,003, n = 7: 397,1 nm; L3-05 590,5 nm, d) 241,2 nm

**fy8-6**
- Teoria, tutkimus, exit: U_k(630 nm) 1,968 V; 500 nm 2,48 V; esimerkki h = 6,515e-34 (−1,7 %); kuuden LEDin sovitus k = 4,054e-15, b = −0,050 V, h = 6,494e-34; siirto 953,8 nm; tarkistus-2 6,675e-34; exit 3,06 V.
- L1-01 3,124e-19 J; L1-02 2,362 eV; L1-03 4,612e14 Hz; L1-04 873,2 nm; L1-05 6,568e-34; L1-06 3. vaihtoehto; L1-07 539,1 nm; L1-08 6,242
- L2-01 2,638 V; L2-02 6,304e-34; L2-03 39,4 mW; L2-04 0,5413 eV; L2-05 1,857 V (vertailu 1,908 V); L2-06 5,858/6,329/6,868e-34; L2-07 0,0625 eV; L2-08 3. vaihtoehto (h = 6,376e-34 ± 0,336e-34); L2-09 516,9 nm; L2-10 0,095 V
- L3-01 6,748e-34; L3-02 2,403e-35; L3-03 22,08 %; L3-04 6,742e-34 (punaisesta 6,497e-34 → 6,329e-34); L3-05 486,0 nm, b) 504,1 nm, c) ±9,5 nm

**fy8-7**
- Teoria, tutkimus: 650 nm 1,91 eV; 1240/1,74 = 713 nm; kvanttipisteet 2,58/2,34/2,18/2,07/2,00 eV; 450 nm 2,76 eV, ylitys 1,02 eV; 1 mW: 2,04/2,68/3,27e15 1/s; esimerkki 3,185e15 1/s ja 632,7 nm; mallin kynnys 1,222 W; siirto 96,3 W; tarkistus-2 532,2 nm.
- L1-01 1,959 eV; L1-02 0,800; L1-03 692,7 nm; L1-04 1,607e16; L1-05 1,493 mW; L1-06 3. vaihtoehto; L1-07 1,339e16; L1-08 2. vaihtoehto; L1-09 V O V V O (O = oikein, V = väärin); L1-10 6,746e15
- L2-01 75,94 %; L2-02 1,605; L2-03 527,7 nm; L2-04 5,04 MW; L2-05 0,542 eV; L2-06 1,298 (A 2,039, B 1,571, C 1,636, D 1,973 · 10¹⁶); L2-07 4. vaihtoehto; L2-08 1,49–1,50 mW
- L3-01 1,806 J; L3-02 2,034e18; L3-03 9,22e4; L3-04 82,2 % (9,826e19 ja 8,080e19; 5,0 W; 1,44 W); L3-05 kulmakerroin 0,398, kynnys 24,8 mW, 0,524; L3-06 3,00–3,02

**fy8-8**
- Teoria, tutkimus: Cs-137 1,8740 pm, 500 nm:n suhde 2,67e5; Co-60 1173,2 + 1332,5 = 2505,7 keV; rekyylit yhteensä 0,028 keV; tarkistus-2 8,826 pm; siirto 7.
- L1-01 143; L1-02 218; L1-03 7; L1-04 6; L1-05 10; L1-06 1. vaihtoehto; L1-07 136; L1-08 28
- L2-01 1,057 pm; L2-02 82; L2-03 2,935e5; L2-04 138; L2-05 3; L2-06 144; L2-07 916,4 keV (sovitus 0,5978 keV/kanava, b 1,20 keV); L2-08 rivi 3; L2-09 2158,6 keV
- L3-01 4; L3-02 1,240 pm; L3-03 87; L3-04 4 (α 4 kpl); L3-05 1150,2 keV, 1,078 pm; L3-06 2505,7 keV, 0,4949 pm (A 1332,5, B 2158,6 keV)

fy8-8:n L3-05: tasot ovat yksikäsitteiset, kun mittausepävarmuus on alle 0,5 keV, kuten ratkaisu sanoo.

### Luvut 9–12

- **fy8-9:** L1-01 92,82; L1-02 16,29 %; L1-03 0,02303; L1-04 13,34; L1-05 24; L1-06 neljäsosa (C); L1-07 3,125; L1-08 17,51; L1-09 kuvaaja C. L2-01 1,0003; L2-02 7,294; L2-03 777,2; L2-04 0,6953; L2-05 149,2; L2-06 60; L2-07 33,2; L2-08 39,69 %; L2-09 70,85; L2-10 0,1386; L2-11 4433 Bq → 10⁴. L3-01 7957; L3-02 5,046; L3-03 6,972; L3-04 2,683 d; L3-05 3,065 (T_bio 4,96; 50,1 %; 16,4 %).
  Teoria ja tutkimus: λ(Tc) 3,204·10⁻⁵ 1/s; 19,72 d; 97,65 MBq; Ba-sovitus 151,9 s; virhe 4,33·10¹⁰ / 6,24·10¹⁰; siirto 15,54 h; Pa-sovitus 68,45 s; kuvaajalukema 5,0 h. Simulaation luvut (1600/792/399/208 ym.) toistettu.
- **fy8-10:** L1-01 0,09894; L1-02 127,62; L1-03 7,570; L1-04 8,988; L1-05 2,388; L1-06 B; L1-07 0,5110; L1-08 C; L1-09 2,224. L2-01 8,790; L2-02 4,871; L2-03 2,045; L2-04 3,682; L2-05 Ni-62 (8,795); L2-06 31,99; L2-07 D; L2-08 1559; L2-09 1020; L2-10 2,1·10⁻⁸ → 10⁻⁸. L3-01 20,58; L3-02 23,85; L3-03 2,797; L3-04 173,28 MeV ja 7,113; L3-05 3,511·10¹⁸, 0,7119 %, 4,932 ja 3,5 %; L3-06 211,5.
  Teoria ja tutkimus: He-4 28,296 MeV ja 7,074; U-238:n α-hajoaminen 4,269 MeV; Po-210 5,408 MeV; 1 g → 8,99·10¹³ J; virhe 92,16 MeV.
- **fy8-11:** L1-01 4,783; L1-02 178,4; L1-03 348,7; L1-04 3,269; L1-05 939,57; L1-06 C; L1-07 D; L1-08 3,204. L2-01 1,509; L2-02 3,374; L2-03 x = 2, 184,68; L2-04 4,106 %; L2-05 1859,6; L2-06 4394 MW ja 34,64; L2-07 A; L2-08 vaatii energiaa (−7,27 MeV); L2-09 160 MeV. L3-01 4,526; L3-02 8,944; L3-03 2,402; L3-04 30,3 a ja 249,7 a; L3-05 1536 MW, 1029 MW, 543 kg ja 1,54·10⁶ t; L3-06 5,0 h → 49,8 h.
  Teoria ja tutkimus: 173,28 MeV; 0,0788 %; 8,21·10¹⁰ J/g; D–T 17,59 MeV; 1000·1,04³⁰ = 3243; 176 sukupolvea; ITER 1,77·10²⁰; tarkistus-2 212 MeV. Simulaation luvut 39 387, 934, 7, 1437, 1987 ja 3264 toistettu.
- **fy8-12:** L1-01 18,90 %; L1-02 1,615·10⁵; L1-03 6,0; L1-04 7,675 %; L1-05 98,41; L1-06 paperi; L1-07 1530; L1-08 iho pysäyttää / energia muutaman solun matkalle; L1-09 A 17,7 – B 11,9 – E 8,7 – C 6,25 – D 3,3 %. L2-01 6,60; L2-02 0,811 %; L2-03 5,338; L2-04 70,9; L2-05 48,4, 6,96 ja 4,545 %; L2-06 5,499 (suora sovitus 5,43); L2-07 3 mm alumiinia; L2-08 14,48 µeV; L2-09 141,4. L3-01 482,0; L3-02 34,99; L3-03 1,243·10⁶; L3-04 11,99 mm, rauta, 79,6 mm; L3-05 16,4 1/s, 0,3649 ja 2,997 kBq; L3-06 3,978 MeV; L3-07 67,73.
  Teoria ja tutkimus: 4762 molekyyliä; esimerkki 23,77 mm; siirto 5,568 %; kuvaajalukema 12 mm; puoliintumispaksuudet xraylibillä Pb 5,54, Fe 11,99, Al 34,4, vesi 80,8 ja Pb (60 keV) 0,122 mm. Simulaation luvut (alfa 5 ja 9, beeta 550 ja 4, gamma 577 ja 535, lyijy 590/332/175/89/57) toistettu.

### Luvut 13–16

Kaikki täsmäävät avaimeen tarkistimen rajoissa.

**fy8-13**
- L1: 01 2,00 mGy · 02 6,0 mSv · 03 15 µSv · 04 7,5 · 05 8,0 · 06 gray = energia/massa, sievert painotettu · 07 0,20 mSv · 08 1,69 % · 09 420 J eli suuruusluokka 10³ J
- L2: 01 1,2 mSv · 02 4,17 h (avain 4,1, tarkoituksella alaspäin) · 03 12,8 → 13 · 04 30 mm · 05 67,8 % · 06 tulot 102,5/98/99/104, 11,2 · 07 7,0 mSv · 08 1,94 mSv · 09 0,876 mSv · 10 15,2
- L3: 01 +5,0 · 02 18,9 · 03 0,74 · 04 270, 9,19 mSv, 58,75 (avain 58) · 05 4,0 cm, 10,6 µSv/h, 2,36 h (avain 2,3) · 06 5 µSv/h, 4,0 h, 25 cm
- Teoria: 4,0 mSv, 33 mSv, kudoskertoimien summa 1,00, 4,0 + 1,1 + 0,8 = 5,9, 1 Gy ≈ 0,00024 K, radon 5 s ≈ 1,05·10⁻⁵. Inquiry: 12,5 µSv; 5,0 cm; 1,2 mSv.

**fy8-14**
- L1: 01 25 % · 02 37,7 · 03 5,7 · 04 0,10 J · 05 31,5 · 06 annihilaatio, kaksi fotonia · 07 ei · 08 1,28·10⁻¹⁴ J · 09 A·2^(t/T½)
- L2: 01 17 030 a · 02 0,303 mm · 03 572,5 d · 04 10 µSv · 05 43,7 % · 06 51,1 % · 07 25,9 mm · 08 1,62 cm · 09 330 min
- L3: 01 15,6 Gy · 02 8,87 · 03 16,9 mm · 04 218,9 MBq, 10,16 mSv · 05 9,15 ja 12,1 mm (sovite 9,18 ja 12,13)
- Teoria: 511 keV = 8,187·10⁻¹⁴ J, esimerkki 3,59, Tc-99m 24 h 6,3 %, Am-241 10 a 1,6 %, 25 kGy ≈ 6 K. Inquiry: 772,0 (virheet 116,6 ja 304,8), 1,2355·10²⁰ Hz. Simulaatio toistettu omalla koodilla: kirkkain kohta N = 10, 20, 50, 200: 4,1, 1,0, 1,0, 0 cm; janojen osuus arvolla N = 200 on 32 %.

**fy8-15**
- L1: 01 +2 · 02 −1 · 03 −1 · 04 511,0 · 05 6 · 06 sähkömagneettinen · 07 sama massa, varaus ja L vastakkaiset · 08 +1 · 09 T, E, E, T, E · 10 7 ja 3
- L2: 01 18 · 02 37,841 · 03 1,2133 pm · 04 1,230 % · 05 5 · 06 3 · 07 koostuu kvarkeista · 08 −1/3 (d, s, b)
- L3: 01 reaktio 3, 63,09 (reaktio 2: −13,87) · 02 1,798·10¹⁴ J · 03 −1, positroni · 04 0,7965 MeV · 05 218,471 (törmäys −535,452)
- Teoria: neutronin hajoaminen 0,782 MeV. Inquiry: 0,667; 105,147; D⁺ +1; reaktioiden säilymislait oikein.

**fy8-16**
- L1: 01 0,01296 · 02 7495 · 03 8400 · 04 75 · 05 1,170 · 06 avaruus laajenee · 07 69,2 · 08 vapautui atomien synnyssä
- L2: 01 95,9 · 02 1,45·10¹⁰ a · 03 1,287 eV · 04 160,9 · 05 68,4; pisteen 28 Mpc poikkeama 18 %, muut ≤ 3 % · 06 170,9 · 07 ei keskustaa · 08 2,99 · 09 z 0,03525, 146,8 Mpc
- L3: 01 25 % · 02 7,274 · 03 129,9 (kolmesta viivasta 130,3/130,4/129,9) · 04 +2,9 %, −38,9 %, 1,885 · 05 z 3,00, 10,9 K · 06 72,0 ja 416,4 Mpc
- Teoria: z 0,03504, v 10 506 km/s, H₀ 70,04, 1/H₀ 1,40·10¹⁰ a, taustasäteily 1,18·10⁻³ eV. Inquiry: 86,0; 72. Simulaation galaksit 1, 3, 5, 7 suoran ylä- ja 2, 4, 6, 8 alapuolella.

**Kuvat:** kaikki paitsi hero katsottu ja verrattu tekstiin ja lukuihin. Muuta huomautettavaa kuin löydökset 5, 7 ja 17 ei ollut.

**en ja fi-easy:** kaikkien viiden tiedoston luvut verrattiin suomenkieliseen ohjelmallisesti (desimaaliluvut ja vähintään kolminumeroiset luvut), samoin inquiryn ja tehtävien vastaukset ja toleranssit: ei eroja fysiikan luvuissa. Lisäksi luettiin noin neljä teoriakappaletta luvusta kummallakin kielellä: ei löydöksiä.

## Kieliversiot

Kaikkien tehtävien, tutkimusten, kokeen, Sovella-tehtävien ja ratkaisujen luvut, vastaukset, toleranssit ja avaimet verrattiin suomenkielisiin
skriptillä: ei eroja fysiikan luvuissa. Teoriaa luettiin pistokokein muutama kohta luvusta. Uusia virheitä ei löytynyt.

## Mitä ei tarkistettu

- Luvut 1–16 luettiin neljässä osassa rinnakkain apuagenteilla. Koe, Sovella ja jokaisen löydöksen toinen tarkistus tehtiin erikseen.
- Laskujärjestys: luvuissa 13–15 tehtävät laskettiin ennen avainta käsin ja koneella vasta sen jälkeen. Luvussa 16 avain oli lukijalla jo näkyvissä.
  Siksi luvun 16 laskutehtävät laskettiin toiseen kertaan erikseen tehtäväteksteistä, ja tulokset ovat samat.
- Simulaatioita ei ajettu selaimessa.
- Ulkoisia lähteitä (AME2020, XCOM, STUK, NIST, PhET) ei avattu.
- en- ja fi-easy-versioiden sanallisia väitteitä ja kuvia ei käyty kokonaan läpi. Pääkuvia (hero) ei arvioitu.
- Asettelua, tyyliä ja kieltä ei arvioitu.
