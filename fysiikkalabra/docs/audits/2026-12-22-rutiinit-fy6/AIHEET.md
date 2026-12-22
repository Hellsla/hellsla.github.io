# FY6:n rutiiniharjoitukset: ehdotetut tehtävätyypit (työjono 103.6, vaihe 1)

Kaksitoista tyyppiä, joista **kuusi on kuvallisia** (50 %). Pohjia ei ole kirjoitettu. Esimerkkitehtävät ovat luonnoksia: lopulliset tekstit ja kuvat tulevat erikseen hyväksyttäviksi. Tehtävät ja luvut ovat itse laadittuja, eivät YTL:n tehtäviä.

## Luettelo

| # | Tyyppi | Luku | Kuva |
|---|---|---|---|
| 1 | Sähkövirta, varaus ja aika | fy6-1 | ei |
| 2 | Johtimen resistanssi | fy6-3 | ei |
| 3 | Ominaiskäyrän lukeminen | fy6-3 | **kyllä** (uusi) |
| 4 | Sekakytkennän resistanssi ja virta | fy6-4 | **kyllä** |
| 5 | Haarautuva virtapiiri | fy6-5 | **kyllä** |
| 6 | Vastuksen teho | fy6-6 | ei |
| 7 | Sähkölasku | fy6-7 | **kyllä** |
| 8 | Sulake ja ryhmäjohdon virta | fy6-15 | **kyllä** |
| 9 | Sisäinen resistanssi kahdesta mittauksesta | fy6-8 | ei |
| 10 | Hiukkasen saama energia jännitteestä | fy6-12 | **kyllä** |
| 11 | Kondensaattorin varaus ja suurin jännite | fy6-13 | ei |
| 12 | LEDin etuvastus | fy6-14 | ei (ks. kysymys 3) |

Tyyppi 12 voidaan haluttaessa tehdä kuvalliseksi (`fy6-14-suunnat`, vasen puoli), jolloin kuvallisia on seitsemän (58 %).

## Tyypit

Rajat ovat arvottavien lähtöarvojen ehdotettuja rajoja. Vastauksen merkitsevät numerot (sn) tulevat lähtöarvoista. Virhearvot ovat ne, jotka saadaan esimerkin luvuilla.

### 1. Sähkövirta, varaus ja aika (fy6-1)

- **Harjoitellaan:** $Q = It$, minuutit sekunneiksi.
- **Esimerkki:** Lampun läpi kulkee $0{,}350\,\text{A}$ virta $24{,}0\,\text{min}$. Kuinka suuri varaus kulkee lampun läpi? **Vastaus: $504\,\text{C}$.**
- **Arvotaan:** $I$ 0,100–2,00 A, $t$ 1,00–50,0 min; vastaus alle 1000 C. Variantit: $Q$; $t = Q : I$.
- **Tyypillinen virhe:** minuutteja ei muunneta sekunneiksi ($8{,}40$).

### 2. Johtimen resistanssi (fy6-3)

- **Harjoitellaan:** $R = \rho l : A$, mm² neliömetreiksi, resistiivisyys taulukosta (annetaan tekstissä).
- **Esimerkki:** Kuparijohtimen pituus on $25{,}0\,\text{m}$ ja poikkipinta-ala $1{,}50\,\text{mm}^2$. Kuparin resistiivisyys on $1{,}7 \cdot 10^{-8}\,\Omega\cdot\text{m}$. Mikä on johtimen resistanssi? **Vastaus: $0{,}28\,\Omega$.**
- **Arvotaan:** $l$ 2,00–50,0 m, $A$ 0,50–6,00 mm²; aine kupari, alumiini tai konstantaani (luvun fy6-3 taulukko). Variantit: $R$; pituus $l = RA : \rho$.
- **Tyypillinen virhe:** $\text{mm}^2$ muunnetaan kertoimella $10^{-3}$ tai ei lainkaan.

### 3. Ominaiskäyrän lukeminen (fy6-3), kuva

- **Harjoitellaan:** resistanssin lukeminen $(I, U)$-kuvaajasta ja sen käyttäminen. Akselit kuten luvussa: $I$ vaaka-akselilla.
- **Kuva:** uusi pieni kuvaaja, kaksi origon kautta kulkevaa suoraa A ($20\,\Omega$) ja B ($50\,\Omega$), ruudukko; resistansseja ei kirjoiteta näkyviin.
- **Esimerkki:** Kuinka suuri virta kulkee vastuksen A läpi, kun sen jännite on $7{,}40\,\text{V}$? **Vastaus: $0{,}370\,\text{A}$.**
- **Arvotaan:** $U$ 1,00–10,0 V tai $I$ 0,020–0,200 A. Variantit: virta A; virta B; jännite A tai B.
- **Tyypillinen virhe:** luetaan väärä suora ($0{,}148\,\text{A}$).

### 4. Sekakytkennän resistanssi ja virta (fy6-4), kuva

- **Harjoitellaan:** rinnankytkentä ensin, sitten sarja; päävirta.
- **Kuva:** `fy6-4-task-mixed` (tunnukset $R_1$, $R_2$, $R_3$ lisätään, ei lukuja).
- **Esimerkki:** $R_1 = 15{,}0\,\Omega$ on sarjassa rinnankytkennän kanssa, jossa $R_2 = 33{,}0\,\Omega$ ja $R_3 = 47{,}0\,\Omega$. Mikä on kokonaisresistanssi? **Vastaus: $34{,}4\,\Omega$.** Sama piiri jännitteellä $12{,}0\,\text{V}$: päävirta **$0{,}349\,\text{A}$**.
- **Arvotaan:** resistanssit 10,0–99,0 Ω, $U$ 1,50–24,0 V. Variantit: kokonaisresistanssi; päävirta; pelkkä rinnankytkennän osa.
- **Tyypillinen virhe:** kaikki lasketaan sarjaan ($95{,}0\,\Omega$) tai käänteisluku unohtuu.

### 5. Haarautuva virtapiiri (fy6-5), kuva

- **Harjoitellaan:** rinnakkaisissa haaroissa sama jännite, haarautumiskohdassa virrat lasketaan yhteen.
- **Kuva:** `fy6-5-junction-q` (tunnukset $I_1$, $I_2$, $I_3$, $R_2$, $R_3$ lisätään).
- **Esimerkki:** $R_2 = 22{,}0\,\Omega$ ja $I_2 = 0{,}300\,\text{A}$, $R_3 = 33{,}0\,\Omega$. Mikä on haarautumiskohtaan tuleva virta $I_1$? **Vastaus: $0{,}500\,\text{A}$** ($U = 6{,}60\,\text{V}$, $I_3 = 0{,}200\,\text{A}$).
- **Arvotaan:** resistanssit 10,0–99,0 Ω, $I_2$ 0,050–1,00 A. Variantit: $I_1$; $I_3$; $I_2 = I_1 - I_3$.
- **Tyypillinen virhe:** oletetaan haaroihin sama virta ($0{,}600\,\text{A}$) tai käännetään resistanssien suhde ($0{,}750\,\text{A}$).

### 6. Vastuksen teho (fy6-6)

- **Harjoitellaan:** $P = RI^2$ ja $P = U^2 : R$, oikean muodon valinta.
- **Esimerkki:** $47{,}0\,\Omega$:n vastuksen läpi kulkee $0{,}250\,\text{A}$ virta. Mikä on vastuksen teho? **Vastaus: $2{,}94\,\text{W}$.** Toinen variantti: $12{,}0\,\text{V}$ ja $33{,}0\,\Omega$, **$4{,}36\,\text{W}$**.
- **Arvotaan:** $R$ 10,0–99,0 Ω, $I$ 0,050–1,00 A, $U$ 1,50–24,0 V. Variantit: $RI^2$; $U^2 : R$; $R = U^2 : P$.
- **Tyypillinen virhe:** neliö unohtuu ($11{,}8$; toisessa variantissa $0{,}364$).

### 7. Sähkölasku (fy6-7), kuva

- **Harjoitellaan:** energia kilowattitunteina usealta vuorokaudelta ja sen hinta.
- **Kuva:** `fy6-7-kwh`.
- **Esimerkki:** $2{,}20\,\text{kW}$:n lämmitin on päällä $1{,}25\,\text{h}$ vuorokaudessa $30$ vuorokauden ajan, ja sähkö maksaa siirtoineen $15{,}5\,\text{snt/kWh}$. Paljonko käyttö maksaa? **Vastaus: $12{,}8\,\text{€}$** (energia $82{,}5\,\text{kWh}$).
- **Arvotaan:** $P$ 0,100–3,00 kW, aika 0,500–8,00 h/vrk, hinta 8,00–30,0 snt/kWh, 30 vrk vakio. Variantit: energia; hinta.
- **Tyypillinen virhe:** vuorokaudet unohtuvat ($0{,}426\,\text{€}$) tai sentit luetaan euroina ($1280\,\text{€}$).
- **Vaatii:** yksiköt € ja snt (ks. alla). Ilman niitä vain energiavariantti.

### 8. Sulake ja ryhmäjohdon virta (fy6-15), kuva

- **Harjoitellaan:** samassa ryhmässä olevien laitteiden virta $I = (P_1 + P_2 + P_3) : U$ ja vertailu sulakkeeseen.
- **Kuva:** `fy6-15-ryhma` (sulake ja kolme rinnakkaista laitetta).
- **Esimerkki:** Saman sulakkeen takana ovat laitteet $2000\,\text{W}$, $1200\,\text{W}$ ja $75{,}0\,\text{W}$, jännite $230\,\text{V}$. Mikä on ryhmäjohdon virta? **Vastaus: $14{,}2\,\text{A}$** ($16\,\text{A}$:n sulake kestää).
- **Arvotaan:** kaksi laitetta 300–2400 W, kolmas 40,0–100 W. Variantit: virta; valinta "laukeaako $10\,\text{A}$:n / $16\,\text{A}$:n sulake"; suurin lisäteho. Valinnasta jätetään pois virrat lähellä sulakkeen rajaa, koska todellinen sulake ei laukea heti.
- **Tyypillinen virhe:** vain suurin laite lasketaan ($8{,}70\,\text{A}$).

### 9. Sisäinen resistanssi kahdesta mittauksesta (fy6-8)

- **Harjoitellaan:** $R_\text{s} = -\Delta U : \Delta I$ ja $E = U + R_\text{s} I$.
- **Esimerkki:** Pariston napajännite on $4{,}32\,\text{V}$, kun virta on $0{,}200\,\text{A}$, ja $3{,}96\,\text{V}$, kun virta on $0{,}650\,\text{A}$. Mikä on sisäinen resistanssi? **Vastaus: $0{,}80\,\Omega$** (jännite-erossa on kaksi merkitsevää numeroa). Lähdejännite: **$4{,}48\,\text{V}$**.
- **Arvotaan:** $I_1$ 0,100–0,500 A, $I_2$ 0,600–2,00 A, $U_1$ 1,40–12,0 V, $U_2 < U_1$; rajoite $U_1 - U_2 \ge 0{,}10\,\text{V}$ ja $R_\text{s}$ 0,20–2,00 Ω. Generaattorin on varmistettava, että rajoitteiden jälkeen rivejä jää tarpeeksi.
- **Tyypillinen virhe:** $R_\text{s} = U_1 : I_1$ ($21{,}6\,\Omega$) tai suhde väärin päin ($1{,}25$). Lähdejännitteessä virhe "$E = U_1$" on liian lähellä vastausta omaa palautetta varten; etumerkkivirhe ($4{,}16\,\text{V}$) saa sen.

### 10. Hiukkasen saama energia jännitteestä (fy6-12), kuva

- **Harjoitellaan:** $\Delta E = qU$ elektronivoltteina ja jouleina.
- **Kuva:** `fy6-12-kentta`, oikea puoli (levyt ja positiivinen hiukkanen).
- **Esimerkki:** Protoni kiihdytetään levosta $2{,}50\,\text{kV}$:n jännitteellä. Kuinka suuren liike-energian se saa jouleina? **Vastaus: $4{,}01 \cdot 10^{-16}\,\text{J}$** ($2{,}50\,\text{keV}$). Alfahiukkanen ($q = 2e$) samalla jännitteellä: **$5{,}00\,\text{keV}$**.
- **Arvotaan:** $U$ 0,100–9,99 kV; hiukkanen protoni, elektroni tai alfahiukkanen (elektronilla levyjen suunta mainitaan tekstissä tai kuva vain protonille ja alfalle). Variantit: keV; J; jännite energiasta.
- **Tyypillinen virhe:** kV:tä ei muunneta ($4{,}01 \cdot 10^{-19}$) tai alfahiukkasen varaukseksi otetaan $e$.

### 11. Kondensaattorin varaus ja suurin jännite (fy6-13)

- **Harjoitellaan:** $Q = CU$ etuliitteineen ja $U_\text{max} = E_\text{max} d$.
- **Esimerkki:** $470\,\mu\text{F}$:n kondensaattorin jännite on $16{,}0\,\text{V}$. Kuinka suuri on sen varaus? **Vastaus: $7{,}52\,\text{mC}$.** Toinen variantti: paperieristeen paksuus on $0{,}050\,\text{mm}$ ja läpilyöntilujuus $16\,\text{MV/m}$, suurin jännite **$0{,}80\,\text{kV}$**.
- **Arvotaan:** $C$ 10,0–999 µF, $U$ 1,50–50,0 V, $d$ 0,010–0,100 mm (paperi, lasi, teflon; luvun fy6-13 taulukko). Variantit: $Q$; $C = Q : U$; $U_\text{max}$.
- **Tyypillinen virhe:** etuliite µ unohtuu; $E_\text{max}$ jaetaan paksuudella.

### 12. LEDin etuvastus (fy6-14)

- **Harjoitellaan:** vastuksen jännite on $U - U_\text{D}$; $R = (U - U_\text{D}) : I$.
- **Esimerkki:** LED kytketään $9{,}00\,\text{V}$:n lähteeseen. LEDin jännite on $2{,}00\,\text{V}$ ja virran pitää olla $15{,}0\,\text{mA}$. Kuinka suuri etuvastus tarvitaan? **Vastaus: $467\,\Omega$.**
- **Arvotaan:** $U$ 5,00–24,0 V, $U_\text{D}$ 1,80–3,30 V, $I$ 5,00–25,0 mA. Variantit: $R$; virta annetulla vastuksella.
- **Tyypillinen virhe:** LEDin jännitettä ei vähennetä ($600\,\Omega$).

## Päällekkäisyys FY9:n pohjien kanssa

FY9:n avoimissa erissä (#1705, #1724, #1730, #1747) ja mainissa on samoja aiheita. FY6-luettelosta on jätetty pois ne, joissa FY6 harjoittelisi saman laskun: Ohmin laki sellaisenaan, $P = UI$, Coulombin laki, $F = qE$, $E = U : d$, kondensaattorin energia ja akun kesto. Jäljelle jäävät lähellä olevat ja perustelut:

| FY6 | FY9 | Miksi silti mukana |
|---|---|---|
| 1 $Q = It$ | akun kesto ($q : i$, Ah) | FY6:ssa varaus coulombeina ja aika SI-yksikössä |
| 3 ominaiskäyrä | Ohmin laki | kuvaajan lukeminen on eri taito |
| 6 teho | sähköteho ($UI$) | $RI^2$ ja $U^2 : R$, joita FY9:ssä ei ole |
| 7 sähkölasku | sähköenergia ($Pt$) | monen vuorokauden käyttö ja hinta |
| 9 sisäinen resistanssi | napajännite | käänteinen suunta: mittauksista $R_\text{s}$ ja $E$ |
| 11 $Q = CU$, $U_\text{max}$ | kondensaattorin energia | varaus ja läpilyönti, ei energiaa |

Varalle jäivät: yleismittarin virheraja (fy6-2), latausaika (fy6-9, fy6-16), pistevarausten etäisyyden vaikutus (fy6-10).

## Mitä generaattorista puuttuu

| Tarve | Tyypit | Tila |
|---|---|---|
| Ω, F, eV | 2–6, 9–12 | #1772 |
| kWh | 7 | #1706 (myös #1772:n haarassa) |
| **€ ja snt (snt/kWh)** | 7 | **ei kummassakaan**; pieni jaettu lisäys `scripts/rutiini.py`:hyn (dimensiottomina kuten %) ja vastauskentän testi |
| "Harjoittele lisää" -linkit FY6:n lukuihin | kaikki | jaettu muutos `scripts/rutiini_sivu.py` `LINK_LUVUT` |
| Kuvat | 3, 4, 5, 7, 8, 10 | uudet PNG-tiedostot `assets/pics/fy6/`, kieliriippumattomat (vain tunnuksia); tehdään pohjien PR:ssä |

Tarkistettava pohjia tehtäessä: tyypin 10 hyvin pienet joulevastaukset (kymmenpotenssimuoto selaimen vastauskentässä) ja tyypin 9 rivimäärä rajoitteiden jälkeen.

## Tarkistus

Esimerkkien vastaukset ja virhearvot laskettiin Pythonilla tarkalla rationaaliaritmetiikalla ja pyöristettiin puoliksi ylöspäin. Jokaiselle mainitulle virhearvolle tarkistettiin generaattorin erottuvuussääntö (vähintään 2,5 × hyväksymisleveys); ainoa poikkeus on tyypissä 9 mainittu "$E = U_1$". Generaattoria ei ole vielä ajettu, koska pohjia ei ole.

## Päätettävät

1. Hyväksytkö kaksitoista tyyppiä, vai poistetaanko tai vaihdetaanko jokin? Suositus: kaikki kaksitoista.
2. Lisätäänkö generaattoriin € ja snt, jotta sähkölaskun hinta saadaan mukaan? Suositus: kyllä.
3. Lisätäänkö LED-tyyppiin kuva? Suositus: kyllä, jos kuva mahtuu puhelimella hyvin; 50 % täyttää tavoitteen jo ilman sitä.
4. Lisätäänkö linkit luvuista FY6:n rutiinisivulle? Suositus: kyllä.
