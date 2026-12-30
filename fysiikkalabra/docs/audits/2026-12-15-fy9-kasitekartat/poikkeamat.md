# FY9-käsitekartat: kaavat, jotka on kirjoitettu toisin kuin jakson tekstissä

Koneellisesti koottu (`python3 tarkista.py --md`) karttojen tiedostoista (`POIKKEAMAT`). Kaikki muut karttojen kaavat ovat jakson tekstissä (`content/fi/units/<jakso>/unit.md`) samassa muodossa. Jaksojen tekstejä ei ole muutettu.

## 1 Mittaaminen, epävarmuus ja kuvaajat (`fy9-mittaaminen`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}$ | MAFY: keskiarvo. Jakson tekstissä on vain tunnus; kaava on jaksossa fy9-kokeellisuus. |
| $\varepsilon = \frac{\Delta x}{\vert \bar{x}\vert }$ | Opettaja 2026-12-15: merkintä yhtenäiseksi kartan 2 kanssa; kuvaohje 01.03 käyttää itseisarvoa. Jaksossa lisäksi kerroin 100 %. |
| $b = y(0)$ | Jaksossa sanoin: vakiotermi b on y:n arvo, kun x = 0. |
| $x = \frac{a}{2} \cdot t^2$ | Opettaja 2026-12-15 (01.09–01.12): sama paikan tunnus x kaikissa kuvissa; jakson tekstissä s. |
| $v = \frac{\Delta x}{\Delta t}$ | Jakson tekstissä tunnuksella s; tässä kartassa paikan tunnus on x (opettaja 01.09–01.12). |
| $v_\text{k} = \frac{x_2 - x_1}{t_2 - t_1}$ | Opettaja 2026-12-15: erota hetkellinen nopeus ja keskinopeus. Sekantin kahden pisteen koordinaatein; jaksossa fy9-liike muodossa v_k = Δx/Δt, missä Δx = x_2 − x_1. |
| $(t, v)\!:\ \Delta x \qquad (t, F)\!:\ I$ | Ei kaava: mitä pinta-ala tarkoittaa eri akseleilla (opettaja 2026-12-15). |
| $(s, F_\parallel)\!:\ W \qquad (t, P)\!:\ E$ | Ei kaava: mitä pinta-ala tarkoittaa eri akseleilla (opettaja 2026-12-15). Opettaja 2026-12-15 (toinen tarkistus): työ on siirtymän suuntaisen voimakomponentin F∥ kuvaajan ala; jaksossa: F(x)-kuvaajasta työ W. |

## 2 Kokeellinen työ ja sen arviointi (`fy9-kokeellisuus`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $T = 2\pi\sqrt{\frac{l}{g}}$ | Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä. MAFY: matemaattisen heilurin jaksonaika, jaksossa fy9-aallot. |
| $T^2 = \frac{4\pi^2}{g}\,l$ | Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä. Edellinen neliöitynä: linearisoitu malli. |
| $\bar{T} = \frac{T_1 + T_2 + T_3}{3}$ | Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä. Jakson kaava (MAFY: keskiarvo) kolmelle ajanotolle. |
| $\bar{T} \pm \Delta T$ | Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä. Jakson merkintä x̄ ± Δx jaksonajalle (kuvaohje 02.03). |
| $k = \frac{\Delta(T^2)}{\Delta l}$ | Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä. Jakson kaava k = Δy/Δx akseleilla l ja T² (kuvaohje 02.05). |
| $T^2 = k\,l + b$ | Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä. Jakson sovitussuora y = kx + b akseleilla l ja T² (kuvaohje 02.06: nimeä vakiotermi b:ksi). |
| $k = \frac{4\pi^2}{g}$ | Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä. Linearisoidun mallin kulmakerroin. |
| $g = \frac{4\pi^2}{k}$ | Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä. Kulmakertoimesta ratkaistu putoamiskiihtyvyys. |
| $\varepsilon = \frac{\Delta x}{\vert \bar{x}\vert }$ | Opettaja 2026-12-15: merkintä yhtenäiseksi kartan 1 kanssa; kuvaohje 01.03 käyttää itseisarvoa. Jaksossa ilman itseisarvoa. |
| $T = \frac{t_{10}}{10}$ | Heiluriesimerkki (opettaja 2026-12-15: käytä läpi kartan esimerkkiä putoamiskiihtyvyyden määrittämisestä heilurilla); ei jakson tekstissä. Jaksossa fy9-mittaaminen muodossa T = t₁₀/10; tässä jaksossa sanoin (aika mitataan kymmenestä heilahduksesta). |

## 3 Energia, teho ja hyötysuhde (`fy9-energia`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k} + \Delta U$ | opettaja 2026-12-15: kokonaisenergia säilyy, vaikka mekaaninen energia vähenee; jakson tekstissä tämä on sanoina ('kaikkien energialajien summa, myös sisäenergian'). Tunnukset kuten jaksossa fy9-sailymislait ja ΔU kuten jaksossa fy9-lampo |
| $W = Fs\cos\alpha$ | opettaja 2026-12-15: työn yhtälö täsmennetään muotoon W = Fs cos α; jakson tekstissä on MAFY:n W = Fs (voima liikkeen suuntainen) |
| $P_\text{ka} = \frac{\Delta E}{\Delta t}$ | opettaja 2026-12-15: keskiteho erotetaan hetkellisestä tehosta; jakson tekstissä sama kaava on P = ΔE/Δt ja lause 'epätasaisessa käytössä kaava antaa keskitehon', eikä keskiteholla ole siinä omaa tunnusta. Alaindeksi ka kuten keskivoimassa F_ka jakson fy9-sailymislait kartassa; P_k sekoittuisi liike-energian tunnukseen E_k (riippumaton arvio 2026-12-15) |
| $P = Fv$ | MAFY: hetkellinen teho P = Fv (F on nopeuden suuntainen voima); ei jakson tekstissä. Opettaja 2026-12-15: lisätään olemassa olevaan laatikkoon |

## 4 Lämpö ja olomuodon muutokset (`fy9-lampo`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $T = (\theta + 273{,}15)\,\text{K}$ | opettaja 2026-12-15 (toinen tarkistus): θ on celsiuslämpötilan lukuarvo, joten yksikkö K kuuluu koko summalle; sama muoto kuin kartassa 5 (fy9-kaasut); jaksossa: T = θ + 273,15 (ilman yksikköä) |

## 5 Paine, kaasut ja lämpövoimakone (`fy9-kaasut`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $p_\text{kok} = p_0 + \rho g h$ | opettaja 2026-12-15: hydrostaattinen paine ja kokonaispaine erotetaan; jakson tekstissä kokonaispaine on lauseke p_0 + ρgh ilman omaa tunnusta |
| $T = (\theta + 273{,}15)\,\text{K}$ | opettaja 2026-12-15 (toinen tarkistus): θ on celsiuslämpötilan lukuarvo, joten yksikkö K kuuluu koko summalle; sama muoto kuin kartassa 4 (fy9-lampo); jaksossa: T = θ + 273,15 K |
| $\eta = \frac{W_\text{k}}{Q_1}$ | opettaja 2026-12-15: lämpövoimakoneen työllä sama tunnus kaikissa yhtälöissä ja kuvissa; jakson tekstissä ja MAFY:ssa kaava on η = W/Q_1, ja teksti sanoo, että tämä W on koneen tekemä työ W_k |

## 6 Liike kuvaajina (`fy9-liike`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $\Delta x = A_1 - A_2$ | Opettaja 2026-12-15: siirtymän ja matkan ero kuvaajalla, jossa nopeus vaihtaa merkkiä. Jaksossa sanoin: akselin alapuolinen osa lasketaan negatiivisena. |
| $s = A_1 + A_2$ | Opettaja 2026-12-15: siirtymän ja matkan ero. Jaksossa sanoin (matka on reitin pituus, ei koskaan negatiivinen); matkan tunnus s on MAFY:n. |
| $a = 2A,\ \ v_0 = B,\ \ x_0 = C$ | Opettaja 2026-12-15: yhdistä sovite liikkeen yhtälöön. Jaksossa vain a = 2A. |
| $(t, x),\ \ (t, v),\ \ (t, a)$ | Ei kaava: jakson kolme kuvaajaa. |
| $v = \frac{\Delta x}{\Delta t}$ | Jaksossa sanoin (tangentin kulmakerroin k); sama merkintä kuin kartassa fy9-mittaaminen. |
| $\Delta v = a\,t$ | Jaksossa sanoin: pinta-ala on edellisen suureen muutos. Seuraa kaavasta v = v0 + at. |

## 7 Newtonin lait ja voimakuvio (`fy9-voimat`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $\text{rajanopeudella: }F_\text{v} = G$ | jaksossa sama yhtälö lauseessa 'Rajanopeudella kiihtyvyys on nolla, joten F_v = G'; ehto kirjoitetaan kaavariville, jottei yhtälöä lueta ilmanvastuksen määritelmäksi (riippumaton arvio 2026-12-15) |
| $G_y = -mg\cos\alpha$ | opettaja 2026-12-15 (toinen tarkistus): etumerkillinen komponentti, kun y-akseli osoittaa pinnasta ulospäin; jaksossa: G_y = mg cos α 'rinnettä kohti' (komponentin suuruus) |
| $G_x - F_\mu = ma$ | kokonaisen voimakuvion liikeyhtälö x-akselin suuntaan (jakson yleinen muoto: ΣF_x = ma_x); opettaja 2026-12-15: kokonainen voimakuvio ja koordinaatiston valinta |
| $N + G_y = 0$ | opettaja 2026-12-15 (toinen tarkistus): saman voimakuvion yhtälö y-akselin suuntaan etumerkillisellä komponentilla G_y = −mg cos α; jaksossa: N = mg cos α |
| $F_\mu \le \mu_0 N$ | jaksossa sanoin: lepokitka on enintään lähtökitkan suuruinen; opettaja 2026-12-15: erota lepokitka, lähtökitka ja liukukitka |

## 9 Tasapaino, ympyräliike ja gravitaatio (`fy9-ympyraliike`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $\Sigma F_\text{n} = m\frac{v^2}{r}$ | opettaja 2026-12-15: ympyräliikkeessä säteen suuntainen voimayhtälö ΣF_n = mv²/r (jaksossa ΣF = ma_n = mv²/r) |

## 11 Tasavirtapiirit ja sähköenergia (`fy9-tasavirta`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $I_1 = I_2 + I_3$ | opettaja 2026-12-15: Kirchhoffin 1. laki kuvan haarautumispisteelle; jaksossa vain yleinen muoto |
| $E - U_1 - U_2 = 0$ | opettaja 2026-12-15: Kirchhoffin 2. laki kuvan silmukalle (ideaalinen lähde, kierto myötäpäivään); jaksossa E - R_s I - RI = 0 |
| $P = UI = RI^2 = \frac{U^2}{R}$ | opettaja 2026-12-15: vastuksen tehon kolme muotoa yhtenä ketjuna; jakso johtaa muodot RI^2 ja U^2/R erikseen |
| $W = P\Delta t$ | jaksossa muodossa P = W/Δt; ratkaistu energian suhteen, jotta käyttöehto voidaan sanoa |
| $W = QU$ | MAFY: sähkökentän tekemä työ W = QU; jaksossa samat tekijät järjestyksessä W = UQ |

## 12 Sähkökenttä ja kondensaattori (`fy9-sahkokentta`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $Q = \pm ne$ | opettaja 2026-12-15: elektronin varaus on -e ja kuvan kappaleen Q = -4e; jaksossa Q = ne (suuruus) |
| $E = \frac{F_E}{\vert Q\vert }$ | opettaja 2026-12-15 (toinen tarkistus): suuruusyhtälössä varauksen itseisarvo, koska F_E on voiman suuruus (Q ≠ 0); jaksossa E = F_E/Q |
| $F_E = k\,\frac{\vert Q_1 Q_2\vert }{r^2}$ | opettaja 2026-12-15: voiman suuruudessa varausten tulon itseisarvo; jaksossa ja MAFY:ssa ilman itseisarvoa |
| $W = QU_{AB}$ | jaksossa W = QU, missä U = U_AB = V_A - V_B; indeksi yhdistää työn pääkäsitteen kaavaan ja kuvan pisteisiin |

## 13 Magnetismi, induktio ja valo (`fy9-magnetismi-valo`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $F_\text{M} = \vert Q\vert vB_\perp$ | opettaja 2026-12-15: voiman suuruudessa varauksen itseisarvo; jaksossa ja MAFY:ssa F_M = QvB_⊥ |
| $r = \frac{mv}{\vert Q\vert B}$ | opettaja 2026-12-15: säteessä varauksen itseisarvo; jaksossa r = mv/(QB) |
| $\Phi = AB_\perp = BA\cos\theta$ | MAFY: magneettivuo Φ = AB⊥ (pintaan nähden kohtisuora magneettivuon tiheys); opettaja 2026-12-15: kulma pinnan normaalista, B⊥ = B cos θ. Jaksossa vain erikoistapaus Φ = BA. |
| $P_\text{h} = RI^2$ | jaksossa P = RI² tasavirran jaksossa ja täällä ketjun osana; rivi näyttää, mistä häviöteho tulee (yhteys tasavirtakarttaan) |
| $P_\text{h} = \frac{RP^2}{U^2}$ | jaksossa ketjuna P_h = R(P/U)² = RP²/U²; tässä ketjun viimeinen muoto |

## 14 Kvantti-ilmiöt, ydin ja säteily (`fy9-moderni`)

| Kartassa | Miksi eri kuin jakson tekstissä |
|---|---|
| $A = A_0 e^{-\lambda t}$ | MAFY: hajoamislaki aktiivisuudelle A = A_0 e^{−λt} (A_0 on alkuaktiivisuus); ei jakson tekstissä. Opettaja 2026-12-15: lisätään olemassa olevaan laatikkoon |
| $\Delta m = Z\,m_\text{H} + N\,m_\text{n} - m_\text{atomi}$ | ei jakson tekstissä; opettaja 2026-12-15: määrittele massavaje ja sen etumerkki. Muoto on luvun Massavaje ja ytimen sidosenergia (fy8-10) ja sanaston |
| $E_\text{b} = \Delta m\,c^2$ | MAFY: ytimen sidosenergia E_b = Δmc²; luvussa Massavaje ja ytimen sidosenergia (fy8-10) tunnus on E_B |
| $\frac{\dot{H}_2}{\dot{H}_1} = \frac{r_1^2}{r_2^2}$ | jaksossa johdon osana: annosnopeuksien suhteen ketjun ensimmäinen ja viimeinen jäsen |
