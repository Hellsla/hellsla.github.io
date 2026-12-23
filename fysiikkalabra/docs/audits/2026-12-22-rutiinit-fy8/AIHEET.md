# FY8:n rutiiniharjoitukset: ehdotetut tehtävätyypit (työjono 103.8, vaihe 1)

Kaksitoista tyyppiä, joista **kuusi on kuvallisia** (50 %; tyypit 3, 5, 7, 8, 9 ja 12). Pohjia ei ole vielä kirjoitettu. Esimerkit ovat luonnoksia: lopulliset tekstit ja kuvat tulevat erikseen hyväksyttäviksi. Tilanteet ja luvut ovat omia, eivät YTL:n tai oppikirjan tehtävistä.

| # | Tyyppi | Luku | Kuva |
|---|---|---|---|
| 1 | Valosähköinen ilmiö | fy8-1 | ei |
| 2 | Siirtymän fotonin aallonpituus | fy8-2, fy8-3 | ei |
| 3 | Fotonivirta | fy8-4, fy8-7 | kyllä |
| 4 | Elektronin de Broglien aallonpituus | fy8-4 | ei |
| 5 | LEDin kynnysjännite | fy8-6 | kyllä |
| 6 | Aktiivisuus näytteen massasta | fy8-9 | ei |
| 7 | Hajoamislaki | fy8-9 | kyllä |
| 8 | Gammasäteilyn vaimeneminen | fy8-12 | kyllä |
| 9 | Säteilyannos | fy8-13 | kyllä (yksi variantti) |
| 10 | Massa ja energia | fy8-10, fy8-11 | ei |
| 11 | Hajoamisyhtälöt | fy8-8 | ei |
| 12 | Punasiirtymä ja etäisyys | fy8-16 | kyllä |

**Vakiot** (luvuista): h = 6,626·10⁻³⁴ J s, c = 2,998·10⁸ m/s, e = 1,602·10⁻¹⁹ C, mₑ = 9,109·10⁻³¹ kg, N_A = 6,022·10²³ 1/mol, 1 u = 931,5 MeV/c². Ne tulevat tehtävän tekstiin.

**Kuvat** ovat sivuston nykyisiä FY8-kuvia, jotka eivät näytä vastausta. Ne muunnetaan PNG-tiedostoiksi (`assets/pics/fy8/`), englanninkielinen versio erikseen. Kuva on sama kaikilla arvonnoilla: siitä luetaan kiinteä arvo, ja arvottava luku tulee tekstistä. Generaattori vaatii vähintään 50 eri riviä varianttia kohti; alla olevissa rajoissa niitä riittää.

## 1. Valosähköinen ilmiö (fy8-1)
- **Harjoitellaan:** E_k,max = hc/λ − W; variantit: liike-energia, pysäytysjännite, rajataajuus tai rajan aallonpituus.
- **Esimerkki:** Kalsiumin (W = 3,20 eV) pintaan osuu valoa, jonka aallonpituus on 250 nm. Kuinka suuri on irtoavien elektronien suurin liike-energia? **1,76 eV**
- **Arvotaan:** λ 200–380 nm (3 numeroa); metalli (irrotustyö luvun tai MAFY:n arvoista) rajoitteella E_k > 0,2 eV.
- **Tyypillinen virhe:** irrotustyötä ei vähennetä (4,96 eV).

## 2. Siirtymän fotonin aallonpituus (fy8-2, fy8-3)
- **Harjoitellaan:** ΔE = E_ylä − E_ala, λ = hc/ΔE; variantit: aallonpituus, energiaero aallonpituudesta, ylemmän tason energia.
- **Esimerkki:** Atomi siirtyy tasolta −2,40 eV tasolle −5,80 eV. Mikä on syntyvän fotonin aallonpituus? **365 nm**
- **Arvotaan:** tasot −9,00…−0,50 eV, erotus 1,60–6,00 eV (näkyvä valo ja UV).
- **Tyypillinen virhe:** tasot lasketaan yhteen (itseisarvot), jolloin saadaan 151 nm.

## 3. Fotonivirta (fy8-4, fy8-7) · kuva
- **Harjoitellaan:** N/t = P/E_fotoni; energia luetaan tasokaaviosta tai lasketaan aallonpituudesta.
- **Kuva:** `fy8-3/levels-task` (kuvitteellisen atomin tasot).
- **Esimerkki:** Lamppu säteilee kuvan atomien siirtymän E₄ → E₂ fotoneja 1,50 mW:n teholla. Kuinka monta fotonia se lähettää sekunnissa? **3,1·10¹⁵ 1/s**
- **Arvotaan:** P 1,00–5,00 mW; siirtymä kiinteä varianttia kohti. Ilman kuvaa: laser, λ 400–700 nm.
- **Tyypillinen virhe:** elektronivoltteja ei muunneta jouleiksi (5,0·10⁻⁴ 1/s).

## 4. Elektronin de Broglien aallonpituus (fy8-4)
- **Harjoitellaan:** λ = h/p; variantit: nopeudesta (p = mv) ja kiihdytysjännitteestä (p = √(2mₑeU)).
- **Esimerkki:** Elektroni kiihdytetään levosta 250 V:n jännitteellä. Mikä on sen de Broglien aallonpituus? **77,6 pm**
- **Arvotaan:** U 100–999 V; v 1,00·10⁶–9,00·10⁶ m/s (ei suhteellisuuskorjausta).
- **Tyypillinen virhe:** tekijä 2 puuttuu juuren alta (110 pm).

## 5. LEDin kynnysjännite (fy8-6) · kuva
- **Harjoitellaan:** suoran (f, U_k) lukeminen, f ja λ = c/f; kuvaton variantti: eU_k = hc/λ.
- **Kuva:** `fy8-6/ryhma` (suora kulkee ruudukon pisteiden (4,6; 1,80) ja (7,0; 2,80) kautta).
- **Esimerkki:** LEDin kynnysjännite on 2,35 V. Mikä on kuvan suoran mukaan sen valon aallonpituus? **506 nm**
- **Arvotaan:** U_k 1,70–3,00 V.
- **Tyypillinen virhe:** käytetään yhtälöä λ = hc/(eU_k), vaikka tämän aineiston suora ei kulje origon kautta (528 nm).

## 6. Aktiivisuus näytteen massasta (fy8-9)
- **Harjoitellaan:** N = m N_A/M, λ = ln 2/T½, A = λN.
- **Esimerkki:** Näytteessä on 2,50 ng jodi-131:tä (M = 131 g/mol, T½ = 8,02 d). Mikä on näytteen aktiivisuus? **11,5 MBq**
- **Arvotaan:** m 1,00–9,99 ng; nuklidi varianteittain (I-131, F-18, Tc-99m; vuosissa ilmoitettuja ei oteta, koska generaattorissa ei ole yksikköä vuosi).
- **Tyypillinen virhe:** puoliintumisaikaa ei muunneta sekunneiksi (993 GBq eli 86 400 kertaa liian suuri).

## 7. Hajoamislaki (fy8-9) · kuva · **tarvitsee generaattorimuutoksen**
- **Harjoitellaan:** A = A₀·(1/2)^(t/T½) muullakin kuin kokonaisilla puoliintumisajoilla; t = T½·ln(A₀/A)/ln 2.
- **Kuva:** `fy8-14/fdg` (A₀ = 480 MBq, puoliintumisaika 110 min luetaan).
- **Esimerkki:** Mikä on ruiskun aktiivisuus 250 minuutin kuluttua? **99,3 MBq**
- **Arvotaan:** t 120–360 min; toisessa variantissa A 60,0–240 MBq ja kysytään aika (60 MBq: 330 min).
- **Tyypillinen virhe:** aktiivisuus vähennetään lineaarisesti (tasainen 240 MBq / 110 min antaa negatiivisen arvon), tai puoliintumisaikojen määrä pyöristetään kokonaisluvuksi.

## 8. Gammasäteilyn vaimeneminen (fy8-12) · kuva · **tarvitsee generaattorimuutoksen**
- **Harjoitellaan:** I = I₀·(1/2)^(d/d½); paksuus annetulle osuudelle.
- **Kuva:** `fy8-12/tuntematon` (800 pulssia/min, d½ = 12 mm luetaan).
- **Esimerkki:** Mikä on nettopulssitaajuus, kun samaa ainetta on 30,0 mm? **141 pulssia/min**
- **Arvotaan:** d 13,0–45,0 mm; toisessa variantissa läpäisyosuus 2,00–40,0 % (10 %: 39,9 mm).
- **Tyypillinen virhe:** puoliintumispaksuuksien määrällä jaetaan suoraan: 800 / (2 · 2,5) = 160.

## 9. Säteilyannos (fy8-13) · yksi kuvallinen variantti
- **Harjoitellaan:** D = E/m, H_T = w_R D, H_E = w_T H_T; kuvavariantti: annos = annosnopeus · aika.
- **Kuva:** `fy8-13/vaimennus` (annosnopeus betonin takana).
- **Esimerkki A:** Keuhkoihin (1,1 kg) absorboituu alfasäteilystä 1,8 mJ; w_R = 20, w_T = 0,12. Mikä on efektiivinen annos? **3,9 mSv**
- **Esimerkki B (kuva):** Työntekijä on 3,50 h betoniseinän takana, jonka paksuus on 10 cm. Minkä annoksen hän saa? **70 µSv**
- **Arvotaan:** E 1,0–5,0 mJ, m 1,0–1,5 kg; t 1,00–8,00 h.
- **Tyypillinen virhe:** w_R unohtuu (0,20 mSv).

## 10. Massa ja energia (fy8-10, fy8-11)
- **Harjoitellaan:** E = Δm c²; variantit: massavaje (u) → energia (MeV); voimalan teho ja aika → massan muutos.
- **Esimerkki A:** Reaktiossa massa pienenee 0,00550 u. Kuinka paljon energiaa vapautuu? **5,12 MeV**
- **Esimerkki B:** Reaktorin lämpöteho on 3,00 GW. Kuinka paljon polttoaineen massa pienenee 30,0 vuorokaudessa? **86,5 g**
- **Arvotaan:** Δm 0,00100–0,0200 u; P 1,00–4,00 GW, t 10,0–90,0 d.
- **Tyypillinen virhe:** c:tä ei koroteta toiseen (B: 2,6·10¹⁰ g).
- Sidosenergia tunnetuille nuklideille ei sovi pohjaksi: nuklideja on liian vähän 50 riviin.

## 11. Hajoamisyhtälöt (fy8-8) · monivalinta
- **Harjoitellaan:** A:n ja Z:n säilyminen α-, β⁻- ja β⁺-hajoamisessa.
- **Esimerkki:** Mikä ydin syntyy, kun radium-226 (Z = 88) hajoaa alfahajoamisella? **radon-222**
- **Arvotaan:** emoydin kontekstina (noin 8 nuklidia hajoamislajia kohti); vaihtoehdot muodostetaan tyypillisistä virheistä.
- **Tyypillinen virhe:** Z pienenee mutta A ei, tai β⁻-hajoamisessa Z pienenee.

## 12. Punasiirtymä ja etäisyys (fy8-16) · kuva · **tarvitsee yksikön Mpc**
- **Harjoitellaan:** v = cz, v = H₀d, H₀ luetaan kuvaajasta.
- **Kuva:** `fy8-16/hubble-t` (suora pisteen 250 Mpc; 18 000 km/s kautta, H₀ = 72 km/s/Mpc).
- **Esimerkki:** Galaksin punasiirtymä on 0,0150. Kuinka kaukana se on kuvan aineiston perusteella? **62 Mpc**
- **Arvotaan:** z 0,0100–0,0500.
- **Tyypillinen virhe:** nopeutta cz ei jaeta H₀:lla tai käytetään valon nopeutta nopeutena.

## Suhde FY9:n pohjiin
FY9:n julkaistuissa pohjissa ja PR:issä #1419, #1705, #1724, #1730 ja #1747 ei ole tyyppejä 1–5 eikä 10–12. Lähellä ovat nämä:

- **7 ja 8** (#1730 `puoliintumisaika`, `puoliintumispaksuus`): FY9:ssä vain kokonaiset puolitukset (¼, ⅛, 1/16). FY8:n ydintaito on eksponenttilaki mielivaltaisella ajalla tai paksuudella ja kuvaajasta lukien.
- **6 ja 9** (FY9:n tuleva erä aktiivisuus ja annos): FY8:ssa mennään pidemmälle: aktiivisuus massasta ja puoliintumisajasta sekä painotuskertoimet w_R ja w_T. Kuvavariantti 9B on lähimpänä FY9:n perustehtävää; se voidaan siirtää FY9:lle, jolloin FY8:ssa on 5/12 kuvallista tyyppiä (42 %).
- **1–3** (FY9:n tuleva fotonienergiaerä): pelkkää E = hf- tai E = hc/λ -laskua ei ole FY8:n tyyppinä.

## Generaattorista puuttuu
| Puute | Tyypit | Ehdotus |
|---|---|---|
| eksponentti- ja logaritmifunktio (tai murtolukupotenssi) | 7, 8 | `exp` ja `ln` kuten `sqrt` (#1772); jaettu oma PR |
| yksikkö `Mpc` | 12 | samaan PR:ään |
| yksiköt `eV`, `MeV`, `Bq`, `Sv`, neliöjuuri | 1–4, 6, 9, 10 | tulevat #1772:ssa (ja #1706) |
| yksikkö `u` | 10 | ei tarvita: Δm pohjassa dimensiottomana, 931,5 MeV vakiona |
| lukujen linkit (`LINK_LUVUT`) | kaikki | FY8:n luvut samaan jaettuun PR:ään |

Vakiot annetaan pohjassa kiinteäarvoisina muuttujina (kuten g FY9:ssä). Näytön yksiköt `s^-1` ja `min^-1` (tyypit 3 ja 8) tarkistetaan selaimessa pohjia tehtäessä.

## Päätettävät
1. Hyväksytkö 12 tyyppiä, vai poistetaanko tai lisätäänkö jotain? Suositus: kaikki 12.
2. Lisätäänkö generaattoriin `exp`, `ln` ja `Mpc`? Suositus: kyllä. Ilman niitä tyypit 7, 8 ja 12 jäävät pois (jäljelle 9 tyyppiä, joista 3 kuvallista, 33 %).
3. Pidetäänkö 6 ja 9 FY8:ssa, vaikka FY9:ään tulee aktiivisuus- ja annoserä? Suositus: kyllä, ja FY9:n erä pysyy perustasolla.
4. Lisätäänkö lukujen linkit FY8:aan? Suositus: kyllä.
