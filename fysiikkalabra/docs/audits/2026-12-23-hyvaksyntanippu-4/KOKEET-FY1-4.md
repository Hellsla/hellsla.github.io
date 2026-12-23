# FY1–FY4: esimerkkikokeet ja Sovella itsenäisesti, tarkistus

Versiot: FY1 kk/1944 (c1bb1f05a), FY2 origin/main (c430d1adb), FY3 kk/1769 (88d7f91b1), FY4 kk/1881 (74fb528ca).
Polut: `fysiikkalabra/content/fi/FYn/{koe,sovella}/{tasks.json,solutions.md}`. Sama korjaus tarvitaan myös kansioihin `en` ja `fi-easy`, sillä kohdat ovat niissä samansisältöiset.

Yhteenveto: 1 virhe (ei vaikuta pisteisiin), 9 epäselvää, 5 pientä. Malliratkaisujen lopputuloksissa ja monivalintojen oikeissa vaihtoehdoissa ei ollut virheitä. Kriteerien pisteet täsmäävät kohtiin, ja jokainen koe on 20 + 2 · 15 + 20 = 70 p.

## Virheet

**V1. FY1/sovella/solutions.md, fy1-s1 c**
- NYT: "Pienimmän neliösumman sovitus antaa 0,799 m/s"
- UUSI: "Pienimmän neliösumman sovitus pisteisiin t ≥ 0,4 s antaa 0,800 m/s ja pisteisiin t ≥ 0,6 s 0,799 m/s"
- Miksi: a- ja b-kohdassa suora sovitetaan pisteisiin 0,4–2,0 s, ja niistä tulee 0,7998 eli 0,800. Luku 0,799 tulee vain, jos piste 0,4 s jätetään pois. Vastaus 0,80 m/s on oikein.

## Epäselvät: hyvä vastaus menettää pisteen, koska vaadittua asiaa ei pyydetä

**E1. FY1/koe/tasks.json, fy1-k3 a** (1 p / 4)
- NYT: "Piirrä Elinan ja Aaron (t, s)-kuvaajat samaan koordinaatistoon ensimmäisten 12 minuutin ajalta."
- UUSI: lisää "Merkitse kuvaajien leikkauspiste ja kerro, mitä se tarkoittaa."
- Miksi: kriteeri vaatii leikkauspisteen merkitsemistä ja tulkintaa.

**E2. FY1/koe/tasks.json, fy1-k4 b**
- NYT: "Ilmoita yhden heilahduksen kesto T epävarmuuksineen."
- UUSI: "Opiskelija 6 kertoo laskeneensa heilahdukset väärin, joten hänen tuloksensa jätetään pois. Ilmoita yhden heilahduksen kesto T epävarmuuksineen."
- Miksi: a-kohdan kriteerin mukaan tuloksen saa poistaa vasta, kun syy on varmistettu, mutta b-kohdan malli poistaa sen, eikä tehtävä kerro varmistuksesta. Lisäys paljastaa a-kohdan syyn, joten vaihtoehto on "Oleta, että tuloksen 16,8 s virhe on varmistettu ja tulos jätetään pois."

**E3. FY1/koe/tasks.json, fy1-k4 d** (1 p / 3)
- NYT: "Millainen virhe tämä on? Paljastuuko se, kun mittausta toistetaan?"
- UUSI: lisää "Miten virheen voisi huomata?"
- Miksi: kolmas kriteeri vaatii vertailua toiseen menetelmään tai vertailuarvoon.

**E4. FY1/koe/tasks.json, fy1-k5 b** (1 p / 3)
- NYT: kriteeri "Toteaa, että alumiini on selvästi poissuljettu, koska sen tiheys on noin kolmasosa."
- UUSI: tehtävään "Mistä metallista ruuvit todennäköisimmin on tehty? Minkä taulukon metallin voit sulkea pois varmasti? Perustele."
- Miksi: oikea ja perusteltu vastaus "terästä" ei mainitse alumiinia ja saa 2/3.

**E5. FY1/koe/tasks.json, fy1-k5 d** (3 p)
- NYT: "Miten mittausta voisi parantaa?"
- UUSI: "Kerro kolme tapaa parantaa mittausta ja perustele ne." Kriteereihin: "Myös muu perusteltu tapa hyväksytään."
- Miksi: pisteet tulevat kolmesta nimetystä keinosta, mutta määrää ei kerrota. Esimerkiksi mittauksen toistaminen ei nyt tuo pistettä.

**E6. FY1/koe/tasks.json, fy1-k7 a** (1 p / 4)
- NYT: "Suunnittele, miten yhden arkin paksuus voidaan määrittää viivoittimella. Kerro, mitä mitataan ja miksi."
- UUSI: lisää "Suunnittele mittaus niin, että poikkeava tulos huomataan."
- Miksi: neljäs kriteeri vaatii useaa arkkimäärää ja kuvaajaa. Koko 500 arkin pinon mittaus on toimiva suunnitelma, mutta se saa enintään 3/4.

**E7. FY2/koe/tasks.json, fy2-k5 b** (1 p / 4)
- NYT: "Mihin palvelinten käyttämä sähköenergia lopulta päätyy? Perustele energian säilymisellä."
- UUSI: lisää "Miksi kaikkea ei saada talteen?"
- Miksi: kriteeri "Osa lämmöstä karkaa ympäristöön, joten kaikkea ei saada talteen" ei kuulu kysyttyyn.

**E8. FY3/sovella/tasks.json, fy3-s2 d** (1 p / 5)
- NYT: "Selitä, mitä kattilassa tapahtuu. Kuinka suuri osa vedestä höyrystyy?"
- UUSI: lisää "Mainitse myös yksi vaara tai yksi laskusi oletus."
- Miksi: viides kriteeri vaatii vaaran tai oletuksen, mutta tehtävä ei pyydä kumpaakaan.

**E9. FY4/sovella/tasks.json, fy4-s1 e** (1 p / 5)
- NYT: "– – arvioi sen avulla, kuinka paljon ilmanvastus muutti c-kohdan kitkakerrointa μ_A."
- UUSI: lisää "Poistaisiko laskujen toistaminen tämän virheen?"
- Miksi: viimeinen kriteeri vaatii sekä kertoimen 0,022–0,026 että toteamuksen, ettei toistaminen poista virhettä. Oikein laskenut menettää pisteen, koska toistamisesta ei kysytä.

## Pienet

**P1. Kriteeri "Tarkistin tuloksen järkevyyden" (1 p), kaikki kurssit**
- Kohdat: fy1-k3 b, k5 a; fy2-k3 a, k5 c, k6 b, k7 b, k7 c; fy3-k4 b, k5 a, k5 c, s3 c; fy4-s3 a. Kohdissa fy1-k6 b, fy1-k7 d ja fy4-s3 c tehtävä pyytää vertailun, joten ne ovat kunnossa.
- NYT: kokeen ohje ei kerro, että järkevyyden tarkistuksesta saa pisteen.
- UUSI: kokeiden ja Sovella-sivujen ohjeeseen "Arvioi laskutehtävissä lyhyesti myös, onko tulos järkevä."
- Miksi: täysin oikea lasku ilman tätä lausetta jää pisteen vajaaksi.

**P2. FY1/koe, fy1-k5 c**
- NYT: sijoitus "≈ 8,35 g/cm³", vastaus "7,1–8,3 g/cm³"
- UUSI: sijoitus "≈ 8,348 g/cm³" tai vastaus "7,1–8,35 g/cm³"
- Miksi: tarkka arvo 8,348 pyöristyy lukuun 8,3, mutta näkyvästä luvusta 8,35 opiskelija saa 8,4. Kriteeriin kannattaa lisätä, että 8,4 hyväksytään.

**P3. FY1/koe/solutions.md, fy1-k6 b**
- NYT: "Pienimmän neliösumman sovitus antaa 9,70 m/s²"
- UUSI: "Origon kautta kulkeva pienimmän neliösumman suora antaa 9,71 m/s²"
- Miksi: malli on v = gt. Luku 9,70 tulee suorasta, jolla on vapaa vakiotermi.

**P4. FY3/koe, ohje ja fy3-k1 d**
- NYT: ohje "Tehtävissä annetaan niiden tarvitsemat vakiot ja ainearvot", mutta k1 d ei anna veden tiheyttä eikä g:tä.
- UUSI: lisää kohtaan d "(ρ = 1000 kg/m³, g = 9,81 m/s²)".
- Miksi: ohje ja tehtävä ovat ristiriidassa.

**P5. Vastauksen toleranssi on kapeampi kuin ratkaisussa hyväksytty väli** (en tarkistanut, käyttääkö sivu toleranssia näissä tehtävissä)
- fy3-k6 d: hyväksytään 290–330 kJ/kg, toleranssi 316 ± 6 % eli 297–335. UUSI: 0,09.
- fy3-s1 b: hyväksytään 220–250 W, toleranssi 240 ± 8 % eli 220,8–259. UUSI: 0,09.
- fy4-k6 c: hyväksytään 2,3–2,6 m/s, toleranssi 2,46 ± 6 % eli 2,31–2,61. UUSI: 0,07.
- fy4-k6 d: hyväksytään 0,27–0,34 m, toleranssi 0,309 ± 10 % eli 0,278–0,340. UUSI: 0,13.
- fy4-k7 d: hyväksytään 2200–2400 m/s², toleranssi 2280 ± 5 % eli 2166–2394. UUSI: 0,06.

## Mitä en tarkistanut, ja miten tarkistin
- Järjestys: ratkaisin tehtävät `tasks.json`-tiedostosta ennen `solutions.md`:n lukemista. Samassa tiedostossa ovat lyhyet vastaukset ja kriteerit, joten ratkaisu ei ollut niiden osalta täysin sokko.
- Laskin Pythonilla kaikki 83 kohtaa, joissa on lukuvastaus (`verify.py`), sekä suorien ja käyrien sovitukset ja pistesummat. Kaikki vastaukset täsmäävät; suurin poikkeama 3 % johtuu pyöristyksestä (13,6 → 14 m/s). Monivalinnat ja ratkaisujen järkevyysarviot tarkistin käsin.
- `en` ja `fi-easy`: vertasin ohjelmallisesti lukuja, pisteitä, oikeita vaihtoehtoja ja vastauksia. Eroja ei ollut (ratkaisuista vertasin vain vähintään kaksimerkkiset luvut). Kieltä ja sanamuotoja en tarkistanut.
- Kuvat: luin monivalintojen ja fy4-k7:n kuvaajien arvot piirtokoodista ja katsoin fy4-k1 e:n voimakuviot kuvana. Ratkaisujen mallikuvia ja valmiiden sivujen ulkoasua en katsonut.
- Taulukkoarvoja ja päästökertoimia (IPCC, ominaislämmöt, lämpöarvot) vertasin vain muistiin, en lähteisiin.
- fy1-s3 (oman raportin arviointi) ja fy2-s2 (omat lähteet): tarkistin vain pisteet ja esimerkkilaskut.
