# FY5:n rutiiniharjoitukset: ehdotetut tehtävätyypit (työjono 103.5, vaihe 1)

Kaksitoista tyyppiä, joista **kahdeksan on kuvallisia** (67 %). Pohjia, sivuja ja jaettuja muutoksia ei ole tehty. Esimerkkitehtävät ovat luonnoksia; lopulliset tekstit ja kuvat tulevat erikseen hyväksyttäviksi. Vastaukset lasketaan tiedostossa `laske.py`. Arvotuissa väleissä luvuilla on 3 merkitsevää numeroa, ellei toisin sanota.

## Yhteenveto

| # | Tyyppi | Luku | Kuva | FY9:ssä |
|---|---|---|---|---|
| 1 | Tukivoimat momenttiehdosta | fy5-2 | **kyllä** | lähellä (momenttiehto) |
| 2 | Ratanopeus kierrosajasta tai pyörimistaajuudesta | fy5-3 | ei | ei |
| 3 | Tukivoima nyppylällä ja notkossa | fy5-4 | **kyllä** | lähellä (tukivoima) |
| 4 | Gravitaatiovoima ja putoamiskiihtyvyys | fy5-5 | ei | ei |
| 5 | Satelliitin ratanopeus ja kiertoaika | fy5-6 | **kyllä** | ei |
| 6 | Värähtelyn kuvaajan lukeminen | fy5-7, fy5-8 | **kyllä** | ei |
| 7 | Jousivärähtelijän ja heilurin jaksonaika | fy5-9 | ei | ei |
| 8 | Värähtelijän suurin nopeus | fy5-9 | ei | ei |
| 9 | Aallon nopeus valokuvakuvaajasta | fy5-10 | **kyllä** | lähellä (aaltoyhtälö) |
| 10 | Seisovan aallon ylävärähtely kuvasta | fy5-13 | **kyllä** | lähellä (ominaistaajuus) |
| 11 | Intensiteetti ja intensiteettitaso | fy5-15 | **kyllä** | ei |
| 12 | Etäisyys kaiun kulkuajasta | fy5-17 | **kyllä** | ei |

## Tyypit

### 1. Tukivoimat momenttiehdosta (fy5-2), kuva
- **Harjoitellaan:** momenttipisteen valinta toisen tuen kohdalle ja tukivoima voimien varsista.
- **Esimerkki:** Tasa-aineinen 18,0 kg:n lankku on kahden tuen varassa. Tuki 1 on 1,50 m:n ja tuki 2 0,900 m:n päässä painopisteestä. Kuinka suuri on tuen 1 tukivoima? **Vastaus: 66,2 N** (tuen 2 voima 110 N).
- **Arvotaan:** m 5,00–50,0 kg; r₁ 0,500–2,00 m; r₂ 0,300–1,50 m, r₂ < r₁. Variantit: N₁, N₂.
- **Tyypillinen virhe:** tukivoimalle kerrotaan oma varsi (N₁ = G r₁/(r₁ + r₂)), jolloin voimat menevät ristiin; massa painon paikalla.
- **Kuva:** `fy5-2/lankku`.
- **FY9:** `momenttiehto` (PR #1705) on yksi vipuyhtälö F₁r₁ = F₂r₂. Tässä momenttipiste pitää valita ja varsien summa muodostaa.

### 2. Ratanopeus (fy5-3), ei kuvaa
- **Harjoitellaan:** v = 2πr/T ja v = 2πrf; halkaisijasta säteeksi.
- **Esimerkki:** Karusellin istuin kiertää 4,50 m:n säteistä ympyrää, ja yksi kierros kestää 8,20 s. Mikä on ratanopeus? **Vastaus: 3,45 m/s.** Toinen variantti: linkousrummun halkaisija on 48,0 cm ja pyörimistaajuus 23,5 1/s; vaipan ratanopeus **35,4 m/s**.
- **Arvotaan:** r 1,50–9,00 m, T 3,00–15,0 s; rumpu: d 36,0–56,0 cm, f 11,0–25,0 1/s.
- **Tyypillinen virhe:** v = r/T (2π puuttuu); halkaisija säteen paikalla; taajuudella jaetaan.

### 3. Tukivoima nyppylällä ja notkossa (fy5-4), kuva
- **Harjoitellaan:** liikeyhtälö, kun kiihtyvyys osoittaa alas (nyppylä) tai ylös (notko).
- **Esimerkki:** 1,25 tonnin auto ajaa nopeudella 15,0 m/s notkon pohjan kautta, kaarevuussäde 45,0 m. Kuinka suuri on tien tukivoima? **Vastaus: 18,5 kN.** Nyppylän huipulla samoilla luvuilla **6,01 kN**.
- **Arvotaan:** m 1,05–1,95 t; v 8,00–18,0 m/s (myös km/h); r 30,0–90,0 m; ehto v²/r ≤ 7,0 m/s².
- **Tyypillinen virhe:** nyppylän ja notkon etumerkki vaihtuu; N = mg; pelkkä mv²/r.
- **Kuva:** `fy5-4/nyppyla`, rajattuna yhteen tilanteeseen.
- **FY9:** `tukivoima` (PR #1747) saa kiihtyvyyden valmiina. Tässä se lasketaan nopeudesta ja säteestä.

### 4. Gravitaatiovoima ja putoamiskiihtyvyys (fy5-5), ei kuvaa
- **Harjoitellaan:** F = γm₁m₂/r², etäisyys keskipisteiden välillä; g eri planeetalla.
- **Esimerkki:** Kahden pallon massat ovat 158 kg ja 0,730 kg, ja keskipisteiden väli on 23,0 cm. Kuinka suuri on gravitaatiovoima? **Vastaus: 146 nN.** Toinen variantti: planeetan massa on 4,20 Maan massaa ja säde 1,60 Maan sädettä; g = **16,1 m/s²** (vaatii yksiköttömän muuttujan).
- **Arvotaan:** m₁ 110–190 kg, m₂ 0,500–0,950 kg, r 15,0–35,0 cm; massakerroin 1,10–9,00, sädekerroin 1,10–2,50.
- **Tyypillinen virhe:** etäisyyttä ei neliöidä; etäisyys senttimetreinä; kertoimet väärin päin.

### 5. Satelliitin ratanopeus ja kiertoaika (fy5-6), kuva
- **Harjoitellaan:** r = R + h, v = √(γM/r), T = 2πr/v.
- **Esimerkki:** Satelliitti kiertää Maata ympyrärataa 412 km:n korkeudella (R = 6371 km, γM = 3,986·10¹⁴ N·m²/kg). Mikä on ratanopeus? **Vastaus: 7,67 km/s.** Kiertoaika **92,7 min**.
- **Arvotaan:** h 310–990 km (ja toisena kontekstina 19 100–23 900 km). Vakiot kiinteitä.
- **Tyypillinen virhe:** h säteen paikalla (ilman R:ää); neliöjuuri unohtuu.
- **Kuva:** `fy5-6/orbit` ilman voimalauseketta.

### 6. Värähtelyn kuvaajan lukeminen (fy5-7, fy5-8), kuva
- **Harjoitellaan:** amplitudin ja jaksonajan lukeminen (x, t)-kuvaajasta ja luetun arvon käyttö.
- **Esimerkki:** Kuvaajan värähtelijän jousivakio on 25,0 N/m. Kuinka suuri on suurin jousivoima? Kuvasta A = 4,0 cm. **Vastaus: 1,0 N.** Toinen variantti: mikä on kappaleen massa? Kuvasta T = 0,80 s; **0,41 kg**.
- **Arvotaan:** k 12,0–80,0 N/m. Kuva pysyy samana, joten A ja T ovat kiinteät ja vastauksessa on 2 merkitsevää numeroa.
- **Tyypillinen virhe:** huipusta huippuun amplitudina (8,0 cm); puoli jaksoa jaksonaikana; senttimetrit muuntamatta.
- **Kuva:** `fy5-7/kuvaaja` ilman T- ja A-nuolia.

### 7. Jaksonaika (fy5-9), ei kuvaa
- **Harjoitellaan:** T = 2π√(m/k) ja T = 2π√(l/g).
- **Esimerkki:** 0,350 kg:n punnus värähtelee jousessa, k = 28,0 N/m. Mikä on jaksonaika? **Vastaus: 0,702 s.** Heiluri, l = 1,65 m: **2,58 s**.
- **Arvotaan:** m 0,110–0,950 kg, k 12,0–80,0 N/m; l 0,250–9,50 m.
- **Tyypillinen virhe:** m ja k väärin päin; neliöjuuri unohtuu; heiluriin sijoitetaan massa.

### 8. Värähtelijän suurin nopeus (fy5-9), ei kuvaa
- **Harjoitellaan:** energian säilyminen ½mv² = ½kA² ja ratkaisu v = A√(k/m).
- **Esimerkki:** 0,280 kg:n kappale värähtelee jousessa, k = 45,0 N/m ja amplitudi 6,50 cm. Mikä on suurin nopeus? **Vastaus: 0,824 m/s.**
- **Arvotaan:** A 2,00–9,50 cm, k 15,0–90,0 N/m, m 0,110–0,950 kg.
- **Tyypillinen virhe:** amplitudi senttimetreinä; neliöjuuri unohtuu; A² jää juuren tulokseen.

### 9. Aallon nopeus kuvaajasta (fy5-10), kuva
- **Harjoitellaan:** aallonpituus (x, y)-kuvaajasta ja v = fλ.
- **Esimerkki:** Kuvaaja on narun valokuva. Aallon taajuus on 3,40 Hz. Mikä on aallon nopeus? Kuvasta λ = 1,5 m. **Vastaus: 5,1 m/s.**
- **Arvotaan:** f 1,10–8,00 Hz; toisessa variantissa v 2,00–12,0 m/s, kysytään f. 2 merkitsevää numeroa (λ kuvasta).
- **Tyypillinen virhe:** huipun ja pohjan väli aallonpituutena; amplitudi aallonpituutena; v = f/λ.
- **Kuva:** `fy5-10/valokuva`.
- **FY9:** `aaltoyhtalo` (PR #1724) antaa λ:n lukuna. Tässä taito on lukeminen.

### 10. Seisovan aallon ylävärähtely (fy5-13), kuva
- **Harjoitellaan:** puolikkaiden aallonpituuksien laskeminen kuvasta, λ = 2L/n ja f = v/λ.
- **Esimerkki:** 0,650 m pitkä kieli värähtelee kuvan mukaisesti (kolme kupua), ja aallon nopeus kielessä on 285 m/s. Mikä on taajuus? **Vastaus: 658 Hz.**
- **Arvotaan:** L 0,300–0,990 m, v 140–480 m/s; variantit n = 2 ja n = 3 omilla kuvillaan.
- **Tyypillinen virhe:** perustaajuus v/2L; λ = L/n; solmut lasketaan kupuina.
- **Kuva:** `fy5-13/kieli`, yksi värähtelytapa rajattuna ilman kaavatekstejä.
- **FY9:** `ominaistaajuus` (PR #1724) on vain perustaajuus.

### 11. Intensiteetti ja intensiteettitaso (fy5-15), kuva
- **Harjoitellaan:** I = P/(4πr²), L = 10 lg(I/I₀) dB ja käänteinen lasku.
- **Esimerkki:** Pistemäisen äänilähteen teho on 0,250 W. Mikä on intensiteetti 8,00 m:n päässä? **Vastaus: 0,311 mW/m².** Muut variantit: I = 3,20·10⁻⁴ W/m² vastaa tasoa **85,1 dB**; taso 85,0 dB vastaa intensiteettiä **0,316 mW/m²**.
- **Arvotaan:** P 0,100–2,00 W, r 2,00–20,0 m; I 0,0100–9,99 mW/m²; L 50,0–99,9 dB.
- **Tyypillinen virhe:** pinta-alana πr²; r ei neliöidy; I₀ puuttuu logaritmista; luonnollinen logaritmi.
- **Kuva:** `fy5-15/kartio` (intensiteettivariantti).
- **FY9:** `etaisyyslaki` (PR #1730) on vain kahden etäisyyden suhde.

### 12. Etäisyys kaiun kulkuajasta (fy5-17), kuva
- **Harjoitellaan:** d = vt/2, mikrosekunnit ja millisekunnit.
- **Esimerkki:** Ultraäänipulssin kaiku palaa anturiin 48,0 µs:n kuluttua, ja äänen nopeus kudoksessa on 1540 m/s. Kuinka syvällä rajapinta on? **Vastaus: 3,70 cm.**
- **Arvotaan:** ultraääni t 15,0–150 µs; kaikuluotain t 12,0–99,0 ms, v = 1,48 km/s; lepakko t 6,00–40,0 ms, v = 343 m/s.
- **Tyypillinen virhe:** kahdella jakaminen unohtuu (7,39 cm); µs tulkitaan millisekunneiksi.
- **Kuva:** `fy5-17/kaiku`.

## Päällekkäisyys FY9:n kanssa

Verrattu mainin pohjiin ja PR:iin #1419, #1705, #1724, #1730 ja #1747. Jätetty pois, koska sama taito on jo FY9:ssä: momentti M = Fr, normaalikiihtyvyys v²/r, jousen energia ½kx², jaksonaika toistoista, Dopplerin ilmiö (FY5:ssä laskukaavat ovat lisätietoa). Taulukon "lähellä"-rivit (1, 3, 9, 10) on perusteltu tyypin kohdalla.

Varalla, jos jokin tyyppi karsitaan: interferenssin matkaero (vahvistava vai heikentävä, valinta, `fy5-12/matkaero`) ja melualtistuksen vertailuaika (fy5-16).

## Mitä generaattorista puuttuu

Kokeiltu PR:n #1772 versiolla `scripts/rutiini.py`.

| Puute | Tyypit | Tila |
|---|---|---|
| Neliöjuuri `sqrt` | 5, 7, 8 | PR #1772 lisää |
| Logaritmi `lg` ja potenssi 10^x | 11 (dB-variantit) | puuttuu |
| Yksikkö `dB` | 11 (dB-variantit) | puuttuu |
| Yksikötön muuttuja (kerroin, lukumäärä) | 4 (planeettavariantti) | puuttuu |
| FY5:n luvut listaan `LINK_LUVUT` (`rutiini_sivu.py`) | linkit luvuista | puuttuu; #1706 muuttaa samaa listaa |

Toimii ilman muutosta: π kirjoitetaan kaavaan lukuna, ja suuret vakiot ilmaistaan etuliiteyksiköllä (γM = 398,6 TN·m²/kg, γ = 66,74 pN·m²/kg², v = 1,540 km/s). Kokonaisluvut, joiden lopussa on nolla (esim. 1540), generaattori hylkää monitulkintaisina.

Kuvat: nykyiset SVG-kuvat muunnetaan pieniksi kuviksi kansioon `assets/pics/fy5/`, ja tekstillisistä tehdään englanninkielinen versio (#1706). Rajaukset tehdään pohjien vaiheessa.

## Päätettävät

1. Hyväksytkö kaksitoista tyyppiä? Suositus: kyllä.
2. Tehdäänkö logaritmi, 10^x ja dB generaattoriin (jaettu muutos, oma PR)? Suositus: kyllä, intensiteettitaso on FY5:n ydintaito. Muuten tyyppiin 11 jää vain intensiteettivariantti.
3. Lisätäänkö yksikötön muuttuja (tyypin 4 planeettavariantti)? Suositus: kyllä samassa PR:ssä; ilman sitä variantti jää pois.
4. Linkit luvuista fy5-2 … fy5-17 rutiinisivulle? Suositus: kyllä, niihin lukuihin, joilla on tyyppi.
