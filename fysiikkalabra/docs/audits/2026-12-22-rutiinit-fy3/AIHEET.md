# FY3:n rutiiniharjoitukset: ehdotetut tehtävätyypit (työjono 103.3, vaihe 1)

12 tyyppiä, joista **7 on kuvallisia** (58 %). Pohjia ei ole kirjoitettu. Esimerkit ovat omia luonnoksia (ei YTL:n tehtäviä). Lopulliset tekstit ja kuvat tuodaan hyväksyttäviksi erikseen. Jokainen esimerkin vastaus ja virhearvo on laskettu koodilla.

Kuva on pohjassa sama kaikilla arvotuilla luvuilla. Siksi kuvasta luetaan pysyvä tieto ja arvottavat luvut tulevat tekstistä. Arvoalueet ovat ehdotuksia: lopulliset rajat tarkistetaan generaattorilla (vähintään 50 riviä varianttia kohden).

## Suhde FY9:n pohjiin

FY9:ssä on jo tai tulossa (myös #1419, #1705, #1747) yksivaiheiset W = Fs, G = mg, p = F/A, p = ρgh, Q = cmΔT, Q = sm ja Q = rm, W = pΔV, pV = nRT (p, V, n), kahden tilan kaasulait, lämmitysaika ja hyötysuhde W_a/W_o. **Näitä ei ehdoteta sellaisinaan.** FY3:n tyypit harjoittelevat sitä, mikä FY9:stä puuttuu: kuvasta lukemista, monivaiheisia energiataseita ja FY3:n omia aiheita. Jokaisessa kohdassa kerrotaan ero tai perustelu.

## Tyypit

### 1. Työ (s, F)-kuvaajasta (fy3-2)
- **Harjoitellaan:** työ on kuvaajan alle jäävä pinta-ala, kun voima muuttuu.
- **Esimerkki:** Kuvan mukaisella voimalla vedetään kelkkaa 0–8,50 m. Kuinka suuren työn voima tekee? **175 J** (150 J + 25 J).
- **Arvotaan:** loppumatka 6,10–9,90 m (kolme merkitsevää numeroa). Toinen variantti: tehty työ 151–189 J annetaan ja matka ratkaistaan.
- **Virhe:** koko matka kerrotaan alkuvoimalla (213 J) tai loppuvoimalla (85 J).
- **Kuva:** kyllä, `fy3-2/pull-steps` (25 N välillä 0–6 m, 10 N välillä 6–10 m).
- **FY9:** `fy9-r-tyo` käyttää vain vakiovoimaa ilman kuvaajaa.

### 2. Kokonaispaine syvyydessä (fy3-4)
- **Harjoitellaan:** p = p₀ + ρgh, eli ilmanpaine lisätään hydrostaattiseen paineeseen.
- **Esimerkki:** Sukeltaja on meressä 12,0 m:n syvyydessä. Meriveden tiheys on 1030 kg/m³ ja ilmanpaine 101,3 kPa. Mikä on paine sukeltajan kohdalla? **223 kPa**.
- **Arvotaan:** h 2,00–40,0 m; ρ 1000, 1030 tai 1260 kg/m³ (kontekstit järvi, meri, glyserolisäiliö); p₀ 98,0–103 kPa. Toinen variantti: syvyys ratkaistaan.
- **Virhe:** ilmanpaine unohtuu (121 kPa) tai se vähennetään (19,9 kPa).
- **Kuva:** ei.
- **FY9:** `fy9-r-hydrostaattinen-paine` laskee vain ρgh:n. p₀ on FY3:n oma taito (suoran yhtälö, jossa on vakiotermi).

### 3. Loppulämpötila sekoituksessa (fy3-6)
- **Harjoitellaan:** luovutettu lämpö = vastaanotettu lämpö, ja c luetaan pylväskuvasta.
- **Esimerkki:** 0,250 kg alumiinia (95,0 °C) upotetaan 0,400 kg:aan vettä (18,0 °C). Lämpöhäviöitä ei ole. Mikä on loppulämpötila? **27,1 °C**.
- **Arvotaan:** metallin massa 0,100–0,500 kg ja lämpötila 60,0–99,0 °C; veden massa 0,200–0,800 kg ja lämpötila 10,0–25,0 °C. Variantit alumiini, rauta, kupari.
- **Virhe:** lämpötilojen keskiarvo (56,5 °C) tai pelkkä massoilla painotettu keskiarvo (47,6 °C).
- **Kuva:** kyllä, `fy3-6/c-bars`.
- **FY9:** ei sekoitustehtävää. Vaatii °C-vastausyksikön (ks. puutteet).

### 4. Ominaislämpökapasiteetti lämmityskuvaajasta (fy3-6)
- **Harjoitellaan:** c = PΔt/(mΔT), kun ΔT/Δt luetaan suorasta.
- **Esimerkki:** 1,50 kg:n metallikappaletta lämmitetään 150 W:n teholla, ja lämpötila muuttuu kuvan mukaisesti. Mikä on c? **450 J/(kg·K)**.
- **Arvotaan:** P 50,0–500 W; m 0,500–2,00 kg; rajoite 120 ≤ c ≤ 2 500 J/(kg·K). Toinen variantti: teho ratkaistaan annetusta c:stä.
- **Virhe:** ΔT:ksi otetaan loppulämpötila 60 °C (300 J/(kg·K)) tai aika unohtuu (2,50).
- **Kuva:** kyllä, `fy3-6/heating-line` (20 → 60 °C, 180 s).
- **FY9:** `fy9-r-lammitysaika` ratkaisee t:n, P:n tai ΔT:n annetusta c:stä. Tässä c määritetään mittauskuvaajasta.

### 5. Lämmitys, johon kuuluu sulaminen (fy3-7)
- **Harjoitellaan:** energia lasketaan vaiheittain: Q = cmΔT + sm + cmΔT.
- **Esimerkki:** 0,200 kg jäätä (−10,0 °C) lämmitetään 20,0 °C:n vedeksi. c(jää) = 2100 J/(kg·K), s = 334 kJ/kg, c(vesi) = 4190 J/(kg·K). Paljonko energiaa tarvitaan? **87,8 kJ**.
- **Arvotaan:** m 0,100–0,900 kg; jään lämpötila −5,0…−25 °C; veden loppulämpötila 10,0–40,0 °C.
- **Virhe:** sulaminen unohtuu (21,0 kJ) tai jään lämmitys unohtuu (83,6 kJ).
- **Kuva:** ei.
- **FY9:** `fy9-r-olomuodon-lampo` laskee vain yhden vaiheen.

### 6. Pituuden lämpölaajeneminen (fy3-8)
- **Harjoitellaan:** Δl = αl₀ΔT molempiin suuntiin.
- **Esimerkki A:** Kuvan mittaus on tehty 5,00 m pitkällä palkilla. Mikä on α? **1,2 · 10⁻⁵ 1/K** (3,0 mm / (5,00 m · 50 K)).
- **Esimerkki B:** 25,0 m:n teräskisko (α = 1,2 · 10⁻⁵ 1/K) lämpenee −20 °C:sta 35 °C:seen. Paljonko se pitenee? **16,5 mm**.
- **Arvotaan:** l₀ 2,00–50,0 m; talvilämpötila −30…−5 °C ja kesälämpötila 20–40 °C; α taulukosta materiaaleittain.
- **Virhe:** A: ΔT:ksi 70 K (8,6 · 10⁻⁶). B: miinusmerkki häviää, ΔT = 15 K (4,5 mm), tai ΔT = 35 K (10,5 mm).
- **Kuva:** A kyllä, `fy3-8/length-graph`; B ei.
- **FY9:** ei lämpölaajenemista.

### 7. Kaasun tila, kun p, V ja T muuttuvat (fy3-9, fy3-10)
- **Harjoitellaan:** p₁V₁/T₁ = p₂V₂/T₂, ja celsiusasteet muutetaan kelvineiksi.
- **Esimerkki:** 2,50 L kaasua (101 kPa, 20,0 °C) puristetaan 1,80 L:aan, ja lämpötila nousee 60,0 °C:seen. Mikä on uusi paine? **159 kPa**.
- **Arvotaan:** p₁ 90,0–300 kPa; V₁ 1,00–5,00 L; V₂/V₁ 0,40–0,90; t₁ 10,0–25,0 °C; t₂ 40,0–150 °C.
- **Virhe:** celsiusasteet kaavaan (421 kPa), tilavuussuhde väärin päin (82,6 kPa) tai lämpötilan muutos unohtuu (140 kPa).
- **Kuva:** ei.
- **FY9:** `fy9-r-kaasulaki-vakio` pitää aina yhden suureen vakiona ja antaa T:n valmiiksi kelvineinä. Muunnos °C → K on FY3:n yleisin virhe.

### 8. Ainemäärä ja massa ideaalikaasun yhtälöstä (fy3-10)
- **Harjoitellaan:** A: p ja T luetaan kuvaajasta, n = pV/(RT). B: m = MpV/(RT).
- **Esimerkki A:** Kuvan kaasu A on 5,00 L:n astiassa. Mikä on sen ainemäärä? **0,150 mol**.
- **Esimerkki B:** 2,00 L:n pullossa on hiilidioksidia (M = 44,0 g/mol), p = 101 kPa ja t = 20,0 °C. Mikä on kaasun massa? **3,65 g**.
- **Arvotaan:** A: V 2,00–9,00 L, kaasu A tai B. B: p 101–300 kPa; V 1,00–5,00 L; t 0–40 °C; kaasu CO₂, O₂, N₂ tai He.
- **Virhe:** A: T:hen lisätään vielä 273,15 (0,0893 mol) tai kPa jää muuntamatta (0,000150 mol). B: moolimassa unohtuu (0,0829 g) tai °C kaavaan (53,4 g).
- **Kuva:** A kyllä, `fy3-10/pt-suorat`; B ei.
- **FY9:** `fy9-r-tilanyhtalo` ratkaisee p:n, V:n tai n:n annetuista luvuista. Uutta ovat kuvan lukeminen ja massa.

### 9. Lämpöopin ensimmäinen pääsääntö (fy3-5, fy3-11)
- **Harjoitellaan:** ΔU = Q + W ja etumerkit (W = työ, joka tehdään systeemiin).
- **Esimerkki:** Kaasuun siirretään lämpöä 2,00 kJ, ja se laajenee kuvan mukaisesti. Paljonko sisäenergia muuttuu? W = −750 J, joten **ΔU = +1,25 kJ**.
- **Arvotaan:** Q 1,00–5,00 kJ. Toinen variantti ilman kuvaa: Q ja työ annetaan sanallisesti (puristus tai laajeneminen), rajoite ΔU > 0.
- **Virhe:** työn merkki väärin (2,75 kJ) tai vastaukseksi pelkkä työ (0,750 kJ).
- **Kuva:** kyllä, `fy3-11/pv-isobaari` (250 kPa, 1,0 → 4,0 L).
- **FY9:** ei ensimmäistä pääsääntöä. `fy9-r-kaasun-tyo` harjoittelee vain W = pΔV:n.

### 10. Lämpöteho rakenteen läpi (fy3-12)
- **Harjoitellaan:** P = UAΔT.
- **Esimerkki:** Ikkunan U-arvo on 1,0 W/(m²·K) ja pinta-ala 12,0 m². Sisällä on 21,0 °C ja ulkona −15,0 °C. Mikä on lämpöteho ulos? **432 W**.
- **Arvotaan:** U rakenteittain (seinä 0,17, ikkuna 0,80–1,4); A 2,00–80,0 m²; sisälämpötila 19,0–23,0 °C; ulkolämpötila −25…+5 °C. Toinen variantti: energia vuorokaudessa (kWh).
- **Virhe:** lämpötilaero väärin, kun ulkona on pakkasta (72 W), tai pinta-ala unohtuu (36 W).
- **Kuva:** ei.
- **FY9:** ei U-arvoa.

### 11. Suhteellinen kosteus ja tiivistyvä vesi (fy3-7, fy3-10)
- **Harjoitellaan:** φ = p/p_k taulukkoarvoista sekä tiivistyvä massa tilanyhtälöllä.
- **Esimerkki A:** 20 °C:ssa vesihöyryn osapaine on 1,50 kPa (p_k = 2,339 kPa). Mikä on suhteellinen kosteus? **64,1 %**.
- **Esimerkki B:** 40,0 m³ ilmaa (20 °C, φ = 70,0 %) jäähtyy 10 °C:seen (p_k = 1,227 kPa). Paljonko vettä tiivistyy? **108 g**.
- **Arvotaan:** φ 55–95 %; V 20,0–80,0 m³; lämpötilaparit 30→20, 30→10 ja 20→10 °C (vain fy3-7:n taulukon arvot); rajoite: vettä tiivistyy.
- **Virhe:** A: osamäärä väärin päin (156 %). B: molemmat ainemäärät lasketaan samassa lämpötilassa (125 g) tai vain alkutilan vesimäärä (484 g).
- **Kuva:** ei.
- **FY9:** ei kosteutta. B on FY3:n täsmennys B 321; jos se on rutiiniksi liian monivaiheinen, pidetään vain A.

### 12. Voimalaitoksen energiaketju (fy3-15)
- **Harjoitellaan:** A: kokonaishyötysuhde luetaan pylväistä ja lasketaan tarvittava polttoaine-energia. B: peräkkäiset hyötysuhteet kerrotaan.
- **Esimerkki A:** Kuvan laitos tuottaa 70,0 MWh sähköä. Paljonko polttoaine-energiaa kuluu? **200 MWh** (η = 140/400).
- **Esimerkki B:** Polttoaineteho on 750 MW ja vaiheiden hyötysuhteet 88,0 %, 42,0 % ja 96,0 %. Mikä on sähköteho? **266 MW**.
- **Arvotaan:** A: sähköenergia 10,0–99,0 MWh. B: P_o 100–900 MW; η₁ 85,0–92,0 %; η₂ 35,0–48,0 %; η₃ 95,0–99,0 %.
- **Virhe:** A: kerrotaan hyötysuhteella (24,5 MWh) tai luetaan väärä pylväs (187 MWh). B: vain yksi vaihe (315 MW).
- **Kuva:** A kyllä, `fy3-15/chain-bars`; B ei.
- **FY9:** `fy9-r-hyotysuhde` käsittelee yhtä vaihetta.

## Mitä generaattorista puuttuu

| Puute | Tyypit | Tila |
|---|---|---|
| `%`, `MWh`/`GWh`/`kWh` | 11, 12 (ja 10:n energiavariantti) | `%` ja wattitunnit tulevat #1706:ssa; se (ja #1772) pitää olla mainissa ennen pohjia |
| `°C` vastauksen näyttöyksikkönä | 3 | **puuttuu** kummastakin. Laskenta toimii K-yksiköllä, mutta sivu näyttäisi "K". Lisäys samalla tavalla kuin `%` (ei `yksikot.json`:iin) |
| °C → K -muunnos kaavassa | 7, 8 | ei puutu: vakiomuuttuja T0 = 273,15 K, kuten R FY9:n pohjassa. Kokeiltava ensimmäisessä pohjassa |
| Pieni luku (α ≈ 10⁻⁵) | 6 A | vastaus näkyisi muodossa 0,000012. Tarkistettava näyttö ja syöttö (1,2·10⁻⁵) selaimessa; tarvittaessa pieni jaettu muutos |
| Negatiivinen vastaus | (9) | generaattori pudottaa ei-positiiviset. Ehdotuksessa vastaukset on rajattu positiivisiksi, joten muutosta ei tarvita |
| Yksiköt J/(kg·K), W/(m²·K), 1/K | 4, 10, 6 | ei puutu: kirjoitetaan `J/kg/K`, `W/m^2/K`, `K^-1` |

Lisäksi kuvista tehdään pienet PNG- tai WebP-tiedostot kansioon `assets/pics/fy3/`, ja sanoja sisältävistä kuvista `.en`-versio (#1706). Lukujen "Harjoittele lisää" -linkit vaativat FY3:n rivin `LINK_LUVUT`-luetteloon (jaettu muutos).

## Päätettävät

1. Hyväksytkö 12 tyyppiä? Suositus: kyllä. Jos määrää karsitaan, ensin pois 2 ja 10 (lähinnä sijoitustehtäviä).
2. Tehdäänkö `°C`-näyttöyksikkö (tyyppi 3)? Suositus: kyllä, samassa jaetussa PR:ssä FY3:n lukulinkkien kanssa.
3. Pidetäänkö tyypin 11 B-variantti (tiivistyvä vesi)? Suositus: ei ensimmäiseen erään; A riittää rutiiniksi.
4. Lisätäänkö lukujen linkit? Suositus: kyllä.
