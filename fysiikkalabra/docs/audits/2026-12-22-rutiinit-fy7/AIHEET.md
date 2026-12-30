# FY7:n rutiiniharjoitukset: ehdotetut tehtävätyypit (työjono 103.7, vaihe 1)

Kaksitoista tyyppiä, joista **kymmenen on kuvallisia** (83 %): yhdeksän sivuston nykyisellä kuvalla ja yksi uudella kuvaajalla. Pohjia ei ole kirjoitettu. Esimerkit ovat luonnoksia, ja lopulliset tekstit ja kuvat hyväksytään erikseen. Vastaukset ja virhearvot on laskettu: `python3 laske.py`.

| # | Nimi | Luku | Kuva | Generaattori |
|---|---|---|---|---|
| 1 | Suoran johtimen magneettikenttä | fy7-3 | `fy7-3-wire-field` | #1772 (T) |
| 2 | Käämin magneettikenttä | fy7-3 | `fy7-3-coil-dims` | #1772 (T) |
| 3 | Kahden virtajohtimen välinen voima | fy7-4 | `fy7-4-wires` | riittää (vakio T·m/A: #1772) |
| 4 | Protonin ympyräradan säde | fy7-2 | `fy7-2-circle-path` | #1772 (T) |
| 5 | Nopeusvalitsin | fy7-2 | `fy7-2-spectrometer` | #1772 (T) |
| 6 | Induktiojännite vuon kuvaajasta | fy7-5 | **uusi kuvaaja** | riittää |
| 7 | Liikkuvan johtimen jännite | fy7-5 | `fy7-5-rod` | #1772 (T) |
| 8 | Generaattorin huippu- ja tehollinen arvo | fy7-7 | `fy7-7-generator` | #1772 (T, `sqrt`) |
| 9 | Siirtojohdon tehohäviö | fy7-8 | `fy7-8-grid` | #1772 (Ω) |
| 10 | Wienin siirtymälaki | fy7-9 | ei | riittää |
| 11 | Aallonpituus hilakokeesta | fy7-13 | `fy7-13-setup` | #1772 (`sqrt`) |
| 12 | Taittumislaki | fy7-10 | `fy7-10-interface` | **puuttuu: sin, arcsin, asteet** |

Kuvat ovat kansiossa `assets/pics/fy7/` (13–53 kt, alle 150 kt:n rajan). Niissä ei ole lukuja eikä sanoja, joten sama kuva sopii kaikille arvotuille luvuille eikä englanninkielisiä versioita tarvita. Luvun sivulla symbolit piirretään kuvan päälle, rutiinisivulla ne jäävät pois: vaihtoteksti kertoo, mitä nuolet ja janat ovat.

## Tyypit

Muuttujien rajat ovat lähtöehdotuksia. Generaattori pudottaa lisäksi rivit, joiden merkitsevät numerot olisivat monitulkintaisia.

### 1. Suoran johtimen magneettikenttä (fy7-3)
- **Harjoitellaan:** B = μ₀I/(2πr); variantit B, I tai r.
- **Esimerkki:** Pitkässä suorassa johtimessa kulkee 12,0 A:n virta. Mikä on magneettivuon tiheys 2,50 cm:n etäisyydellä johtimesta? **96,0 µT**
- **Arvotaan:** I 2,00–50,0 A; r 1,00–20,0 cm.
- **Tyypillinen virhe:** 2π puuttuu (603 µT), tai senttimetrejä ei muunneta metreiksi (0,960 µT).

### 2. Käämin magneettikenttä (fy7-3)
- **Harjoitellaan:** B = μ₀NI/l pitkässä käämissä; variantit B, I tai N/l.
- **Esimerkki:** Käämissä on 500 kierrosta, sen pituus on 25,0 cm ja virta 1,20 A. Mikä on magneettivuon tiheys käämin sisällä? **3,02 mT**
- **Arvotaan:** N 150–900; l 15,0–60,0 cm; I 0,200–5,00 A.
- **Tyypillinen virhe:** kierrosluku puuttuu (0,00603 mT), tai pituus jää senttimetreiksi (0,0302 mT).

### 3. Kahden virtajohtimen välinen voima (fy7-4)
- **Harjoitellaan:** F = μ₀I₁I₂l/(2πd); variantit voima ja etäisyys, sekä valinta "vetävätkö vai hylkivätkö".
- **Esimerkki:** Kahdessa yhdensuuntaisessa johtimessa kulkee 15,0 A:n ja 20,0 A:n virta samaan suuntaan. Johtimet ovat 4,00 cm:n päässä toisistaan. Kuinka suuri voima kohdistuu 2,50 m:n pituiseen osaan? **3,75 mN** (vetävä)
- **Arvotaan:** I₁, I₂ 5,00–100 A; d 1,00–20,0 cm; l 1,00–10,0 m.
- **Tyypillinen virhe:** pituus puuttuu (1,50 mN), tai etäisyys jää senttimetreiksi (0,0375 mN). Valinnassa: samansuuntaisten virtojen luullaan hylkivän.

### 4. Protonin ympyräradan säde (fy7-2)
- **Harjoitellaan:** r = mv/(qB); variantit säde, nopeus ja B.
- **Esimerkki:** Protoni (m = 1,673·10⁻²⁷ kg, q = 1,602·10⁻¹⁹ C) liikkuu nopeudella 2,50·10⁶ m/s kohtisuorassa 0,150 T:n magneettikenttää vastaan. Mikä on radan säde? **17,4 cm**
- **Arvotaan:** v 0,500–10,0 ·10⁶ m/s; B 0,0500–1,50 T.
- **Tyypillinen virhe:** osamäärä kääntyy, r = qB/(mv) (arvo metreinä 5,75).

### 5. Nopeusvalitsin (fy7-2)
- **Harjoitellaan:** v = E/B; variantit v, E tai B.
- **Esimerkki:** Nopeusvalitsimessa sähkökentän voimakkuus on 41,0 kV/m ja magneettivuon tiheys 0,120 T. Millä nopeudella hiukkaset kulkevat suoraan läpi? **342 km/s**
- **Arvotaan:** E 10,0–99,0 kV/m; B 0,0500–0,500 T.
- **Tyypillinen virhe:** kertolasku E·B (4,92) tai käänteinen osamäärä B/E (0,00293). Kilovoltin unohtuminen ei erotu, koska kV/m jaettuna teslalla antaa suoraan km/s.

### 6. Induktiojännite vuon kuvaajasta (fy7-5)
- **Harjoitellaan:** kuvaajasta ΔΦ ja Δt, sitten e = NΔΦ/Δt (suuruus); variantit kasvava osa, laskeva osa ja vaakasuora osa (valinta).
- **Kuva:** uusi kiinteä kuvaaja Φ(t): 0 → 12 mWb ajassa 0–0,40 s, vakio 0,40–0,60 s, takaisin nollaan 0,60–0,80 s.
- **Esimerkki:** Käämissä on 250 kierrosta, ja kuvaaja näyttää yhden kierroksen läpi kulkevan vuon. Kuinka suuri jännite käämiin indusoituu aikavälillä 0–0,40 s? **7,5 V**
- **Arvotaan:** N 100–900 (jyrkemmällä osalla sama kuvaaja antaa 15 V, kun N = 250).
- **Tyypillinen virhe:** N puuttuu (0,030 V), tai ajaksi otetaan koko kuvaajan 0,80 s (3,8 V).

### 7. Liikkuvan johtimen jännite (fy7-5)
- **Harjoitellaan:** e = Blv; variantit e, v tai B.
- **Esimerkki:** 25,0 cm pitkä sauva liikkuu kiskoilla nopeudella 3,20 m/s kohtisuorassa 0,450 T:n kenttää vastaan. Kuinka suuri jännite sauvaan indusoituu? **0,360 V**
- **Arvotaan:** B 0,100–1,20 T; l 10,0–80,0 cm; v 0,500–15,0 m/s.
- **Tyypillinen virhe:** pituus jää senttimetreiksi (36,0 V).

### 8. Generaattorin huippu- ja tehollinen arvo (fy7-7)
- **Harjoitellaan:** e₀ = NBA·2πf ja U = e₀/√2.
- **Esimerkki:** Generaattorin käämissä on 150 kierrosta ja sen pinta-ala on 120 cm². Käämi pyörii 50,0 Hz:n taajuudella 0,200 T:n kentässä. Mikä on jännitteen huippuarvo ja tehollinen arvo? **113 V** ja **80,0 V** (pohjassa kaksi erillistä varianttia)
- **Arvotaan:** N 50–500; B 0,0500–0,500 T; A 50,0–400 cm²; f 10,0–60,0 Hz; lisäksi rajoite e₀ ≤ 400 V.
- **Tyypillinen virhe:** 2π puuttuu (18,0 V), tai tehollinen arvo lasketaan kertomalla √2:lla (160 V).

### 9. Siirtojohdon tehohäviö (fy7-8)
- **Harjoitellaan:** I = P/U ja P_h = RI²; variantit virta, häviöteho ja häviö kaksinkertaisella jännitteellä.
- **Esimerkki:** Voimalaitos lähettää 12,0 MW:n tehon 115 kV:n jännitteellä. Johtimien yhteisresistanssi (meno ja paluu) on 8,50 Ω. Mikä on tehohäviö? **92,6 kW**
- **Arvotaan:** P 2,00–50,0 MW; U 105–420 kV; R 2,00–30,0 Ω.
- **Tyypillinen virhe:** P_h = U²/R siirtojännitteellä (1 560 MW).

### 10. Wienin siirtymälaki (fy7-9)
- **Harjoitellaan:** λ_max = b/T ja T = b/λ_max.
- **Esimerkki:** Tähden pintalämpötila on 5 770 K. Millä aallonpituudella sen spektrin huippu on? **502 nm** (b = 2,898·10⁻³ m·K)
- **Arvotaan:** T 2,50–12,0 kK; hehkuvat kappaleet 0,800–2,50 kK.
- **Tyypillinen virhe:** celsiusasteina annettua lämpötilaa ei muunneta kelvineiksi (erillinen variantti; jos sama tähti annettaisiin lukuna 5 497 °C, tulos olisi 527 nm).

### 11. Aallonpituus hilakokeesta (fy7-13)
- **Harjoitellaan:** kulma varjostimen mitoista, sin θ = x/√(x² + L²), ja d sin θ = kλ.
- **Esimerkki:** Hilavakio on 2,00 µm. Ensimmäinen maksimi näkyy 0,500 m:n päässä keskimaksimista varjostimella, joka on 1,50 m:n päässä hilasta. Mikä on valon aallonpituus? **632 nm**
- **Arvotaan:** d ∈ hilavakiot 1,67–5,00 µm; L 1,00–3,00 m; x niin, että λ on 400–700 nm (rajoite).
- **Tyypillinen virhe:** sinin tilalla x/L (667 nm).
- **Raja:** hilan viivatiheyttä (viivaa/mm) generaattori ei tue, joten pohja antaa hilavakion.

### 12. Taittumislaki (fy7-10)
- **Harjoitellaan:** n₁ sin α₁ = n₂ sin α₂; variantit taitekulma ja taitekerroin.
- **Esimerkki:** Valo tulee ilmasta veteen (n = 1,33) 40,0°:n tulokulmassa. Mikä on taitekulma? **28,9°**
- **Arvotaan:** α₁ 15,0–75,0°; aine vesi 1,33, lasi 1,50, timantti 2,42.
- **Tyypillinen virhe:** kulmat jaetaan suoraan, 40,0° : 1,33 (30,1°), tai taitekerroin on väärällä puolella (58,7°).
- **Vaatii** generaattoriin sin- ja arcsin-funktiot ja asteet (jaettu muutos).
- **Vaihtoehto ilman muutosta:** heijastuksenestopinnoite d = λ/(4n), fy7-14: λ = 550 nm, n = 1,38 → **99,6 nm**; virhe 138 nm (n puuttuu) tai 199 nm (λ/(2n)).

## Päällekkäisyys FY9:n pohjien kanssa

Pois jätettiin, koska FY9:llä on jo sama taito (#1730): muuntajan käämisuhde, F = BIl, c = fλ ja n = c/v (valo aineessa). Läheisiä mutta eri taitoja:
- **Tyyppi 6** ja `fy9-r-induktiojannite`: FY9 sijoittaa annetut luvut, tässä ΔΦ ja Δt luetaan kuvaajasta ja valitaan oikea aikaväli.
- **Tyyppi 4** ja `fy9-r-ratasade`: FY9 päättelee verrannolla, tässä säde lasketaan kaavasta.
- **Tyyppi 9** ja FY2:n siirtohäviö (#1704): FY2 lukee häviöprosentin kuvasta, tässä lasketaan RI².

## Mitä generaattorista puuttuu

- **#1772 ja #1706** on yhdistettävä ennen pohjia: #1772 tuo yksiköt T, Ω, Wb ja `sqrt`:n (mainissa `T` on vain etuliite tera).
- **sin, arcsin ja asteet:** vain tyyppi 12.
- **Luonnonvakiot** (μ₀, q, m_p, b): toimivat jo kiinteinä muuttujina (kokeiltu #1772:n koodilla), joten muutosta ei tarvita. π kirjoitetaan kaavaan lukuna.
- **Linkit luvuista:** `rutiini_sivu.py`:n `LINK_LUVUT` sallii vain FY1:n (#1706:n jälkeen myös FY2:n). FY7:n linkit (fy7-2, -3, -4, -5, -7, -8, -9, -10, -13) ovat pieni jaettu muutos.

## Päätettävät

1. Hyväksytäänkö kaksitoista tyyppiä? Suositus: kyllä.
2. Lisätäänkö sin, arcsin ja asteet generaattoriin tyyppiä 12 varten? Suositus: kyllä, taittumislaki on FY7:n ydinlaskuja. Muuten tilalle tulee pinnoitetyyppi.
3. Tehdäänkö tyyppiin 6 uusi kuvaaja? Suositus: kyllä, nykyistä vuokuvaajakuvaa ilman lukuja ei ole `assets/pics/fy7/`:ssä.
4. Lisätäänkö linkit FY7:n luvuista? Suositus: kyllä, samaan jaettuun PR:ään kuin kohta 2.
