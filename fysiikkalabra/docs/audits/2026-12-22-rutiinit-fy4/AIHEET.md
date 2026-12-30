# FY4:n rutiiniharjoitukset: ehdotetut tehtävätyypit (työjono 103.4, vaihe 1)

Kaksitoista tyyppiä, joista **kahdeksan on kuvallisia** (67 %). Pohjia ei ole vielä kirjoitettu. Esimerkit ovat luonnoksia: lopulliset tekstit ja kuvat tulevat erikseen hyväksyttäviksi. Vastaukset on laskettu koodilla, g = 9,81 m/s².

| # | Nimi ja luku | Mitä harjoitellaan | Esimerkkitehtävä → vastaus | Arvottavat suureet ja rajat | Tyypillinen virhe (palaute) | Kuva |
|---|---|---|---|---|---|---|
| 1 | Nopeus (t,x)-kuvaajasta (fy4-1, fy4-12) | nopeus kulmakertoimena ja paikka jatketulla suoralla | Kärry A jatkaa samalla nopeudella. Missä se on hetkellä 15 s? → **90 m** (kuvasta v = 6,0 m/s) | A: hetki 11–30 s; B: hetki, jolloin B on paikassa 1,0–18 m, t = (40 − x)/2,0 | Ruudun arvo luettu nopeudeksi (x/t ilman alkupaikkaa, B:llä) | **kyllä**: `fy4-12/kaksi_karrya` |
| 2 | Kohtaaminen (fy4-12) | yhteinen koordinaatisto, lähestymis- ja saavutusnopeus | Kaksi juoksijaa on 120 m päässä toisistaan ja juoksee toisiaan kohti nopeuksilla 5,0 m/s ja 3,0 m/s. Kauanko kohtaamiseen kuluu? → **15 s** | d 50–900 m; v 2,0–9,0 m/s; takaa-ajossa v₁ − v₂ ≥ 1,0 m/s | Nopeudet vähennetty, vaikka pitää laskea yhteen (tai päinvastoin) | ei |
| 3 | Tasaisesti kiihtyvä liike: matka ja aika (fy4-2) | s = v₀t + ½at² ja ajan ratkaiseminen levosta | Auto kulkee alussa 4,00 m/s ja kiihtyy 1,50 m/s² 6,00 s ajan. Kuinka pitkän matkan se kulkee? → **51,0 m**. Levosta 45,0 m, a = 2,50 m/s²: aika **6,00 s** | v₀ 0–15 m/s; a 0,50–4,0 m/s²; t 2,0–12 s; s 10–200 m | ½ tai neliö unohtunut; neliöjuuri unohtunut | **kyllä**: `fy4-2/area` (ei lukuja) |
| 4 | Kytketyt kappaleet (fy4-13) | yhteinen kiihtyvyys ja langan jännitys | Kitkattomalla pöydällä on 0,800 kg:n kärry, johon on kytketty väkipyörän yli 0,200 kg:n punnus. Kiihtyvyys → **1,96 m/s²**; jännitysvoima → **1,57 N** | m₁ 0,20–2,0 kg; m₂ 0,050–0,50 kg | Jännitys = punnuksen paino; kiihtyvyydessä vain kärryn massa | **kyllä**: `fy4-13/tilanne` |
| 5 | Kalteva taso (fy4-6) | painon komponentit ja liukuminen ilman kitkaa | 12,0 kg:n laatikko on tasolla, jonka kaltevuuskulma on 25,0°. Painon tason suuntainen komponentti → **49,8 N**; tukivoima → **107 N** | m 1,0–50 kg; α 10,0–40,0° | sin ja cos vaihdettu; massa painon paikalla | **kyllä**: `fy4-6/kalteva` |
| 6 | Kitkakerroin (fy4-6) | μ = F/N tasaisella nopeudella | 8,50 kg:n laatikkoa vedetään vaakasuoraan lattialla tasaisella nopeudella 25,0 N:n voimalla. Mikä on liukukitkakerroin? → **0,300** | m 2,0–40 kg; μ 0,10–0,80 (F lasketaan näistä) | Jaettu massalla eikä painolla | ei |
| 7 | Rekyyli (fy4-10) | liikemäärän säilyminen levosta lähdettäessä | Kaksi lepäävää vaunua työntyy jousen voimasta erilleen. 0,600 kg:n vaunu saa nopeuden 1,50 m/s. Mikä on 0,400 kg:n vaunun nopeus? → **2,25 m/s** | massat 0,20–2,0 kg (vähintään 20 % ero); v₁ 0,30–3,0 m/s | Massasuhde väärin päin | ei |
| 8 | Kelluminen (fy4-17) | upoksissa oleva osuus ρ_kappale/ρ_neste | Puupalikan tilavuus on 2,40 dm³ ja tiheys 650 kg/m³. Kuinka suuri osa tilavuudesta on upoksissa vedessä (1,00 · 10³ kg/m³)? → **1,56 dm³** (65,0 %) | ρ 400–900 kg/m³; V 0,50–8,0 dm³ | Vedenpäällinen osa annettu upoksissa olevana | **kyllä**: `fy4-17/kaava` ilman lukua 0,60 |
| 9 | Mekaanisen energian häviö (fy4-8) | energiaperiaate: mgh − ½mv² | 55,0 kg:n laskija laskee levosta 4,00 m alaspäin ja saa nopeuden 7,00 m/s. Paljonko mekaanista energiaa muuttuu muiksi muodoiksi? → **811 J** | m 30–90 kg; h 2,0–10 m; häviö 10–60 % (v lasketaan näistä) | Vastaukseksi potentiaali- tai liike-energia | **kyllä**: `fy4-8/laakso` |
| 10 | Nopeus energian säilymisestä (fy4-7, fy4-8) | v = √(v₀² + 2gh) | Pallo heitetään 5,00 m korkealta parvekkeelta nopeudella 3,00 m/s. Millä nopeudella se osuu maahan, kun ilmanvastus jätetään huomiotta? → **10,3 m/s** | v₀ 1,0–10 m/s; h 1,0–20 m | v = v₀ + √(2gh); neliöjuuri unohtunut | ei |
| 11 | Impulssi ja keskivoima (fy4-9) | F = Δp/Δt, kun suunta vaihtuu | 0,430 kg:n pallo osuu seinään nopeudella 12,0 m/s ja kimpoaa takaisin nopeudella 8,00 m/s. Kosketus kestää 0,0150 s. Keskimääräinen voima → **573 N** | m 0,060–0,60 kg; v 5,0–30 m/s (paluu pienempi); Δt 0,0050–0,050 s | Nopeudet vähennetty, vaikka suunta vaihtuu | **kyllä**: `fy4-9/kimpoaminen` |
| 12 | Pysähtymismatka (fy4-11) | reaktio- ja jarrutusmatka | Auto ajaa 80,0 km/h. Reaktioaika on 1,00 s ja hidastuvuus 7,00 m/s². Pysähtymismatka → **57,5 m** | v 30,0–120 km/h; t_r 0,70–2,0 s; a 3,0–9,0 m/s² | km/h sijoitettu sellaisenaan; reaktiomatka unohtunut | **kyllä**: `fy4-11/tv` (ei lukuja) |

Kaikki tilanteet ja luvut ovat omia; YTL:n tai oppikirjojen tehtäviä ei ole käytetty. Kuvat ovat FY4:n nykyisiä kuvia, jotka muunnetaan pieniksi PNG- tai WebP-tiedostoiksi (`assets/pics/fy4/`, englanninkielinen versio niihin, joissa on sanoja). Kuva on sama kaikilla arvotuilla luvuilla.

## Päällekkäisyys FY9:n pohjien kanssa

Tarkistettu mainin pohjat ja PR:t #1419, #1705, #1724, #1730 ja #1747. FY9:ssä on jo keskinopeus, kiihtyvyys ja loppunopeus, F = ma, resultantti, paino, liukukitkavoima, tukivoima (hissi), noste, liike- ja potentiaalienergia, työ, teho, hyötysuhde, liikemäärä, kimmoton törmäys (toinen levossa) ja nousukorkeus. Niitä ei ehdoteta uudelleen. Lähellä olevat ja miksi ne ovat mukana:

- 3: FY9 laskee loppunopeuden, ei matkaa eikä aikaa.
- 6: FY9 laskee kitkavoiman, massan tai vetovoiman, ei kerrointa; kitkakertoimen määrittäminen on FY4:n mittaus.
- 7: FY9:ssä kappaleet tarttuvat yhteen; tässä ne erkanevat.
- 8: FY9:n noste laskee voiman; kelluminen on eri taito.
- 9 ja 10: FY9 laskee energiat erikseen ja nousukorkeuden; tässä käytetään energiaperiaatetta.
- FY1:n ja FY2:n muunnos-, teho- ja hyötysuhdepohjia ei toisteta.

## Generaattorista puuttuu (jaettu muutos, oma PR ennen pohjia)

| Puute | Tyypit | Tila |
|---|---|---|
| Neliöjuuri | 3 (aika), 10 | #1772 lisää |
| Prosenttivastaus | 8:n osuusvariantti (valinnainen) | #1706 lisää |
| sin ja cos asteina | 5 | puuttuu |
| Yksikötön vastaus | 6 | puuttuu (#1706:n % ei riitä) |
| "Harjoittele lisää" -linkki FY4:n luvuista (`LINK_LUVUT`) | kaikki | puuttuu |

Lisäksi: generaattori pudottaa negatiiviset vastaukset, joten tyypissä 1 kysytään paikkaa ja hetkeä eikä etumerkillistä nopeutta. Muut yksiköt (m/s, m/s², N, J, dm³, km/h) toimivat nyt.

## Päätettävät

1. Hyväksytkö kaksitoista tyyppiä, vai poistetaanko tai lisätäänkö jotain? Suositus: hyväksy kaikki.
2. Lisätäänkö generaattoriin sin, cos ja yksikötön vastaus? Suositus: kyllä; kalteva taso ja kitkakerroin ovat FY4:n ydintaitoja.
3. Lisätäänkö lukujen linkit? Suositus: kyllä.
