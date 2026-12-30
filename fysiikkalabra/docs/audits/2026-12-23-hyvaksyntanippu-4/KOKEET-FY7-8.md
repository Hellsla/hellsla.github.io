# FY7–FY8: esimerkkikokeet ja Sovella itsenäisesti

Lähteet: FY7 `refs/remotes/kk/1897` (38ca0e034), FY8 `refs/remotes/kk/1889` (125ba089e). Polut ovat `fysiikkalabra/content/fi/` alla. Luvut laskettu Pythonilla.

**Yhteenveto:** 3 virhettä, 10 epäselvää kohtaa, 8 pientä. Yhtään väärin laskettua lopputulosta ei löytynyt. Pistesummat täsmäävät: kokeet 20 + 2 · 15 + 20 = 70 p, ja jokaisessa kohdassa rastien summa on kohdan pistemäärä. Kaikki 20 monivalinnan avainta ovat oikein.

## 1. Virheet

### V1. FY7/sovella, fy7-s2 e (tasks.json): valon teho ajovauhdilla puuttuu
- **NYT:** "Kun valo on päällä, dynamon hyötysuhde on 60 %. Kuinka suuren lisävoiman pyöräilijän on voitettava b-kohdan vauhdilla?" Vastaus 0,95 N.
- **UUSI:** "Kun valo on päällä, se ottaa b-kohdan vauhdilla 3,0 W:n tehon ja dynamon hyötysuhde on 60 %. Kuinka suuren …"
- **Miksi:** b-kohdan vauhdilla jännite on 9,9 V, ja c-kohdassa oletetaan, että valo saa tyhjäkäynnin jännitteen. 3,0 W on teho 6,0 V:lla. Oppilas, joka jatkaa c-kohdan oletuksella ja pitää valon resistanssin vakiona, saa P = 3,0 W · (9,9/6,0)² = 8,2 W ja F = 2,6 N. Päättely on johdonmukainen, mutta vastaus hylätään. Malliratkaisu olettaa 3,0 W sanomatta sitä.

### V2. FY7/koe, fy7-k7 c (tasks.json, answer.tolerance): hyväksymisväli on liian kapea b-kohtaan nähden
- **NYT:** b hyväksyy 2,76 · 10⁻³ ± 4 % (2,65–2,87); c hyväksyy 4,8 % ± 15 % (4,1–5,5 %).
- **UUSI:** c:n tolerance 0.4 (2,9–6,7 %) ja kohtaan "Hyväksytään myös": "Poikkeama omasta b:n arvosta laskettuna. Jos poikkeama on satunnaisen epävarmuuden (3–3,5 %) suuruinen, hyväksytään myös päätelmä, ettei systemaattista virhettä voi osoittaa."
- **Miksi:** c:n väli vastaa b:n arvoja 2,74–2,78. Vapaa pienimmän neliösumman suora antaa kulmakertoimen 2,81 · 10⁻³, jonka b hyväksyy, mutta poikkeama on silloin 3,1 % ja c hylkää sen. Myös malliratkaisun päätelmä kääntyy, koska 3,1 % < 3,5 %.

### V3. FY7/koe, fy7-k5 b (tasks.json, conclusion-rastin detail; solutions.md, Järkevyys): sisäinen ristiriita
- **NYT:** detail: "tulokset sopivat yhteen noin 0,8 %:n tarkkuudella". Järkevyys: "… joten ne sopivat yhteen", ja samassa kappaleessa kertalukujen 2 ja 3 ero 0,026 µm on suurempi kuin epävarmuuksien summa 0,018 µm.
- **UUSI:** "tulokset ovat 0,8 %:n sisällä toisistaan, mutta kertalukujen 2 ja 3 ero (26 nm) on suurempi kuin lukemaepävarmuuksien summa (18 nm), joten mukana on muitakin virheitä". Järkevyydestä pois "joten ne sopivat yhteen".
- **Miksi:** Hilavakiot ovat 3,327 ± 0,027, 3,347 ± 0,012 ja 3,321 ± 0,006 µm. Oppilas, joka huomaa ristiriidan, on oikeassa, mutta rastin mukaan ei. Vaihtoehto: muutetaan mittausarvo x₂ arvosta 0,503 arvoon 0,505 m; silloin d₂ = 3,335 µm ja tulokset sopivat yhteen (vaatii muutkin luvut uusiksi).

## 2. Epäselvät kohdat

### E1. FY7/koe, fy7-k7 a: origon kautta kulkevaa suoraa ei pyydetä
- **NYT:** "Tutki sopivan kuvaajan avulla, miten spektrin huipun aallonpituus riippuu lämpötilasta." Yksi piste tulee suorasta "origon kautta, koska mallissa ei ole vakiotermiä".
- **UUSI:** lisäys "Sovita pisteisiin Wienin siirtymälain mukainen suora." tai rastiin "… tai totesin, että vapaasti sovitettu suora kulkee läheltä origoa".
- **Miksi:** Mallia ei mainita ennen b-kohtaa. Vapaa sovitus (vakiotermi −19 nm) on hyvä ratkaisu, joka menettää pisteen. Liittyy V2:een.

### E2. FY7/koe, fy7-k5 b: prosentteja ei pyydetä
- **NYT:** tehtävä: "arvioi lukemaepävarmuuden vaikutus kuhunkin tulokseen"; rasti: "Laskin epävarmuudet myös prosentteina ja vertasin niitä".
- **UUSI:** "arvioi lukemaepävarmuuden vaikutus kuhunkin tulokseen nanometreinä ja prosentteina".
- **Miksi:** ±27, ±12 ja ±6 nm riittävät vastaukseen, mutta piste jää saamatta.

### E3. FY7/koe, fy7-k6 b: muuntajaa ei sanota ideaaliseksi
- **NYT:** "Vaihtoehdossa B muuntaja nostaa jännitteen 20 kV:sta 110 kV:iin."
- **UUSI:** "Vaihtoehdossa B ideaalinen muuntaja nostaa …"
- **Miksi:** Rastit edellyttävät ideaalista muuntajaa. Kohdassa k4 se on sanottu, tässä ei, ja d-kohdassa muuntajan häviöt otetaan esiin.

### E4. FY7/sovella, fy7-s1 e: "vaihtelee jopa 10 %" on kaksitulkintainen
- **NYT:** "ionien liike-energia kiihdytyksen jälkeen vaihtelee jopa 10 %"
- **UUSI:** "ionien liike-energia voi kiihdytyksen jälkeen olla jopa 10 % suunniteltua pienempi tai suurempi"
- **Miksi:** Boori-10 pääsee läpi, kun energia on 9,0 % pienempi. Jos 10 % luetaan koko vaihteluväliksi (±5 %), täysin oikea lasku antaa päinvastaisen päätelmän.

### E5. FY7/sovella, fy7-s5 d: parannuksen kulmaeroa ei pyydetä, ja hyvä keino puuttuu
- **NYT:** tehtävä: "Miten mittausta voisi parantaa …?"; rasti vaatii "ja kirjoitin kulmaeron näkyviin".
- **UUSI:** tehtävään "Perustele parannus laskemalla viivojen kulmaero." Kohtaan "Hyväksytään myös": "Etsitään spektristä heliumin muita viivoja tai verrataan natrium- ja heliumlampun spektriin."
- **Miksi:** Pyytämätön lasku vie pisteen. Muiden viivojen etsiminen on hyvä tapa tunnistaa alkuaine, mutta rasti ei tunne sitä.

### E6. FY8/koe, fy8-k3 d: vertailua ei pyydetä
- **NYT:** "Laske sen suhteellinen epävarmuus prosentteina ja selitä, miksi pisteet eivät ole täsmälleen käyrällä"; rasti: "Vertasin pisteiden poikkeamia käyrästä hajontaan √N."
- **UUSI:** "… Laske sen suhteellinen epävarmuus prosentteina. Vertaa pisteiden poikkeamia käyrästä hajontaan √N ja selitä, miksi …"
- **Miksi:** Täydellinen vastaus esitettyyn kysymykseen saa vain 2/3 p.

### E7. FY8/koe, fy8-k4 d: massaero vaaditaan, vaikka selitys pyydetään sidosenergioilla
- **NYT:** rasti: "Kirjoitin, että siksi lopputilan massa on pienempi ja massaero vapautuu energiana."
- **UUSI:** "Kirjoitin, että siksi lopputilan massa on pienempi tai kokonaissidosenergia suurempi (28,3 MeV > 2,2 MeV + 8,5 MeV) ja erotus vapautuu energiana."
- **Miksi:** Tehtävä käskee selittää sidosenergioiden avulla. Selitys "sidosenergia kasvaa 17,6 MeV, joten se vapautuu" on oikea, mutta ei täytä rastia.

### E8. FY8/sovella, fy8-s2 c: koboltti-60 voidaan hylätä myös puoliintumisajan perusteella
- **NYT:** rasti: "Hylkäsin koboltti-60:n, koska sen gammasäteily vaatisi raskaan suojan …"
- **UUSI:** kohtaan "Hyväksytään myös": "Koboltti-60 hylätään puoliintumisajan 5,27 a perusteella: 20 vuodessa tehosta on jäljellä noin 7 %."
- **Miksi:** Kysymys koskee vuosikymmeniä kestävää lentoa, ja 0,5^(20/5,27) = 0,072. Malliratkaisukin sanoo puoliintumisaikaa lyhyehköksi, mutta piste tulee vain gammasäteilystä.

### E9. FY8/sovella, fy8-s3 c: toista epävarmuuden syytä ja kahta parannusta ei pyydetä
- **NYT:** "Kumpi mittauspiste on epävarmempi ja miksi? Miten mittausta voisi parantaa?" Rastit vaativat toisen syyn satunnaisvaihtelun lisäksi sekä parannuksen erikseen kaukaisille ja lähipisteille.
- **UUSI:** "Nimeä satunnaisvaihtelun lisäksi toinen epävarmuuden syy. Miten kaukaisten ja lähellä olevien pisteiden mittausta voisi parantaa?"
- **Miksi:** Vastaus "20 cm, 14 % vastaan 2 %, mitataan pidempään" vastaa kaikkeen kysyttyyn, mutta saa vain 1/3 p varmasti.

### E10. Järkevyyspiste kohdissa, joissa sitä ei pyydetä
- **Missä:** FY7/koe fy7-k3 c ja fy7-k6 a; FY8/koe fy8-k3 c ja fy8-k7 b; FY8/sovella fy8-s5 c.
- **NYT:** 1 p rastista "Tarkistin tuloksen järkevyyden …", jota tehtävänanto tai kokeen johdanto ei mainitse.
- **UUSI:** kohtaan "Arvioi tuloksen järkevyys." tai kokeen johdantoon yksi virke: "Osassa laskutehtävistä yhden pisteen saa tuloksen järkevyyden arvioinnista."
- **Miksi:** Oikein laskenut oppilas ei voi tietää menettävänsä pisteen. Jos tämä on sivuston tietoinen linja, johdannon virke riittää.

## 3. Pienet

1. **FY7/koe, fy7-k2 c (solutions.md).** NYT: (1,85 − 1,68)/2 ≈ 0,08. UUSI: (1,849 − 1,681)/2 ≈ 0,084 ≈ 0,08. Näytetyistä luvuista tulee 0,085, joka pyöristyy arvoon 0,09.
2. **FY7/koe, fy7-k2 b ja c (solutions.md).** NYT: b antaa 2/(1,16 · 10⁻¹¹) ≈ 1,7 (tarkemmin 1,72), c käyttää "Annettu"-rivillä arvoa 1,74. UUSI: b:n vastaukseen "(pienimmän neliösumman sovitus antaa 1,74 · 10¹¹ C/kg, jota käytetään c-kohdassa)". Luvun alkuperä ei muuten selviä.
3. **FY7/koe, fy7-k6, tehtäväteksti.** NYT: "Puisto tuottaa tehon 12 MW vastaavan energian vuodessa 4000 h ajan". UUSI: "Puisto tuottaa vuodessa energian, joka vastaa 4000 h:n käyttöä teholla 12 MW". Lause on vaikea lukea.
4. **FY8/koe, fy8-k2 c.** NYT: tolerance 0.2 (0,48–0,72 · 10⁻³⁴), mutta "Hyväksytään myös" sallii 0,5–1,0. UUSI: sama väli kummassakin, esimerkiksi 0,5–0,8 ja tolerance 0.33.
5. **FY8/koe, fy8-k3, tehtäväteksti.** NYT: "Hän laski jokaisen minuutin alussa". UUSI: "Hän laski taulukon hetkistä alkaen". Taulukosta puuttuvat minuutit 5, 7 ja 9.
6. **FY8/koe, fy8-k5 a (solutions.md).** NYT: 1,986 · 10⁻²⁵ / 3,026 · 10⁻¹⁹ ≈ 6,565 · 10⁻⁷ m. UUSI: 6,56 · 10⁻⁷ m. Näytetyistä luvuista tulee 6,563; vastaus 656 nm on oikein.
7. **FY8/koe, fy8-k7 a.** NYT: "Kuinka suuri osa fluori-18-ytimistä on jäljellä". UUSI: "Kuinka suuri osa kuljetuksen alussa olleista fluori-18-ytimistä on jäljellä". Valmistuksen ja injektion välissä on myös 1,5 h muuta aikaa.
8. **FY8/sovella, fy8-s4 b.** NYT: "Noin 7,2", rasti "lähtötietojen tarkkuuden mukaan". UUSI: "Noin 7,2 (myös 7,16)". Lähtöarvossa 24,5 % on kolme merkitsevää numeroa, joten 7,16 on yhtä perusteltu.

## 4. en- ja fi-easy-versiot (vain luvut)
Kaikki tasks.json- ja solutions.md-tiedostojen luvut verrattiin fi-versioon. Vastausarvot, toleranssit, pisteet ja lähtöarvot ovat samat. Eroja oli kolme, kaikki pelkkiä sanamuotoeroja: fi-easy fy8-k7 e ("hiili-11"), en fy8-s3 b (kuvateksti "r = −2") ja fi-easy fy8-s4 b ("helium-4"). Yllä olevat virheet ja epäselvyydet koskevat siis todennäköisesti kaikkia kieliversioita; sanamuotoja ei luettu.

## 5. Mitä ei tarkistettu
- **Itsenäisyys on osittainen.** Tehtävät ratkaistiin ennen solutions.md:n lukemista, mutta tasks.json sisältää samassa tiedostossa vastausarvot ja rastit, joten ne näkyivät tehtävänantoa luettaessa.
- Kuvia ei katsottu renderöityinä. Kuvaajien arvot tarkistettiin piirtokoodista (figures.py) ja kuvateksteistä. fy7-s4:n spektrikäyrän huippu tarkistettiin vain koodin kuvauksesta.
- Sivuston toimintaa ei kokeiltu: ei tarkistettu, miten answer.tolerance vaikuttaa oppilaan näkemään palautteeseen.
- Taulukkoarvoja (AME2020, NIST, NNDC, STUK, asetus 1034/2018, Oklon tiedot) ei verrattu alkuperäislähteisiin.
- Kokeen kestoa (120 min) ja sitä, onko jokainen tarvittava asia opetettu kurssin luvuissa, ei arvioitu. Poikkeus: etäisyyden neliölaki (fy8-k6 d) löytyy luvusta fy8-13.
- review-kansioita ja en- ja fi-easy-tekstien kieltä ei luettu.
