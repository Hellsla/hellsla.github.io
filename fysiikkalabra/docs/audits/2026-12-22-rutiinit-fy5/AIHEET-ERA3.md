# FY5:n rutiiniharjoitukset: uudet tyypit erään 3 (ehdotus, työjono 103.5)

Hyväksytyn aiheluettelon ([AIHEET.md](AIHEET.md)) kaikki 12 tyyppiä on tehty erissä 1 (#1784) ja 2 (#1878), lisävariantit mukaan lukien. Tässä on kahdeksan uutta, joista **viisi on kuvallisia**. Pohjia ei ole tehty. Vastaukset lasketaan tiedostossa `laske_era3.py`. Tekstit ovat luonnoksia.

| # | Tyyppi | Luku | Kuva |
|---|---|---|---|
| 1 | Jousivakio venymästä | fy5-8 | **kyllä** |
| 2 | Värähtelijän paikka hetkellä t | fy5-7 | ei |
| 3 | Suurin nopeus tasaisessa kaarteessa | fy5-4 | **kyllä** |
| 4 | Keskuskappaleen massa kiertoajasta | fy5-6 | ei |
| 5 | Vahvistava vai heikentävä interferenssi | fy5-12 | **kyllä** |
| 6 | Melualtistuksen vertailuaika | fy5-16 | ei |
| 7 | Järistyksen etäisyys P- ja S-aaltojen aikaerosta | fy5-17 | **kyllä** |
| 8 | Vinon voiman momentti | fy5-1 | **kyllä** |

### 1. Jousivakio (fy5-8)
- **Harjoitellaan:** tasapainoehto mg = kΔl.
- **Esimerkki:** Jouseen ripustetaan 0,350 kg:n punnus, ja jousi venyy 8,40 cm. Mikä on jousivakio? **40,9 N/m.**
- **Virheet:** massa painon paikalla; senttimetrit muuntamatta.

### 2. Paikka hetkellä t (fy5-7)
- **Harjoitellaan:** x = A sin(2πt/T), laskin radiaanitilassa.
- **Esimerkki:** A = 6,50 cm, T = 2,40 s. Missä kappale on hetkellä 0,370 s? **5,36 cm.** Arvotaan t < T/2, jotta vastaus on positiivinen.
- **Virheet:** laskin asteissa; 2π puuttuu.

### 3. Suurin nopeus kaarteessa (fy5-4)
- **Harjoitellaan:** lepokitka antaa normaalikiihtyvyyden: v = √(μ₀gr).
- **Esimerkki:** μ₀ = 0,450, r = 65,0 m. Mikä on suurin nopeus? **16,9 m/s** (toinen variantti km/h: **61,0 km/h**).
- **Virheet:** juuri unohtuu; g puuttuu.

### 4. Keskuskappaleen massa (fy5-6)
- **Harjoitellaan:** M = 4π²r³/(γT²), vuorokaudet sekunneiksi.
- **Esimerkki:** Kuu kiertää planeettaa 4,22·10⁸ m:n säteisellä radalla 1,77 vuorokaudessa. Mikä on planeetan massa? **1,90·10²⁷ kg.**
- **Virheet:** aika vuorokausina; r tai T väärässä potenssissa. Käyttää generaattorin `kymmenpotenssit`-muotoa.

### 5. Interferenssi (fy5-12), valinta
- **Harjoitellaan:** matkaero aallonpituuksina.
- **Esimerkki:** Etäisyydet lähteisiin ovat 3,90 m ja 2,55 m, λ = 0,900 m, lähteet samassa vaiheessa. **Heikentävä** (Δs = 1,5λ). Arvotaan vain tapaukset nλ ja (n + ½)λ.
- **Virheet:** etäisyyksien summa; puolikas monikerta tulkitaan vahvistavaksi.

### 6. Vertailuaika (fy5-16)
- **Harjoitellaan:** t = 8 h / 2ⁿ, n = (L − 85 dB)/3 dB.
- **Esimerkki:** Melutaso korvalla on 96,5 dB(A). Mikä on vertailuaika? **33,7 min.**
- **Virheet:** aika jaetaan luvulla n eikä 2ⁿ; 3 dB:n askel puuttuu.

### 7. Järistyksen etäisyys (fy5-17)
- **Harjoitellaan:** d = Δt / (1/v_S − 1/v_P).
- **Esimerkki:** v_P = 6,00 km/s, v_S = 3,50 km/s, aikaero 24,5 s. **206 km.**
- **Virheet:** d = v_S Δt; nopeuksien erotus kertaa Δt.

### 8. Vinon voiman momentti (fy5-1)
- **Harjoitellaan:** varsi r = d sin α ja M = Fr.
- **Esimerkki:** 85,0 N:n voima, etäisyys akselista 0,320 m, kulma varteen 55,0°. **22,3 Nm.**
- **Virheet:** M = Fd; kosini sinin paikalla.

FY9:n pohjissa ei ole näitä taitoja (verrattu `rutiinit/FY9`:n tiedostonimiin).

## Päätettävät
1. Hyväksytäänkö kahdeksan tyyppiä erään 3? Suositus: kyllä.
2. Jos karsitaan: ensin tyyppi 4 (suuret kymmenpotenssit tekevät siitä laskinharjoituksen).
