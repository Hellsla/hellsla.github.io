# FY1–FY4: vastausrajojen korjaukset, NYT/UUSI (2026-12-23)

Raportin [FY1-4.md](FY1-4.md) tehtäväkohtaiset korjaukset valmiina paikkoina. **Mitään ei ole viety kurssihaaroihin, ja tekstimuutokset odottavat opettajan hyväksyntää** ([OPETTAJALLE-FY1-4.md](OPETTAJALLE-FY1-4.md)).
Mukana on 38 tehtävää. Paikat muuttavat fi-, en- ja fi-easy-versiot sekä tarvittaessa `answers.py`:n.

| Kurssi | Paikka | Tarkistettu haaran versiota vasten | Oppitunnit |
|---|---|---|---|
| FY1 | `patch-fy1.diff` | `32a68ba71` (#1944) | fy1-1, 3, 8 |
| FY2 | `patch-fy2.diff` | `38c71a4e7` (`main`) | fy2-2, 3, 5, 6, 7, 8 |
| FY3 | `patch-fy3.diff` | `88d7f91b1` (#1769) | fy3-3, 5, 6, 8, 10, 15, 16 |
| FY4 | `patch-fy4.diff` | `de8167a7f` (#1881) | fy4-2, 3, 6, 8, 9, 13, 16, 17 |

Käyttö kurssihaarassa repon juuressa: `git apply fysiikkalabra/docs/audits/2026-12-23-vastausrajat/patch-fy1.diff`.

**Ajettu:** `git apply --check`, `answers.py`, `lint_lesson.py`, `check_i18n.py` ja `check_latex.py` 24 oppitunnille sekä `answers_shown.py` koko sivustolle. Virheitä ei ole.
Lisäksi sivun oma tarkistin (`virhe.js`, #1989:n versio) hyväksyy kaikilla kolmella kielellä oikeat arvot ja hylkää väärät 32 tehtävässä: 405 vertailua, ei poikkeamia. Lopuissa kuudessa muuttuu vain ratkaisun teksti.
**Ei ajettu:** selain- ja taittotestit. fy4-6-L2-01:n uusi voimakuvio on piirretty ja katsottu erikseen, mutta ei valmiilla sivulla.
**Huomaa:** muutos vanhentaa näiden 24 oppitunnin tehtäväsarjojen katselmoinnit.

Merkinnät: "tol" = `tolerance`, "exact" = `"exact": true`, "avain" = `answer`. "Hylätään" sisältää palautteen "Lähellä".

## FY1

| Tehtävä | NYT | UUSI | Miksi |
|---|---|---|---|
| fy1-1-L2-06 | 21 | exact | 20,8 hyväksyttiin |
| fy1-1-L3-02 | 20 | exact | kokonaisluku; 19 ja 21 olivat "Lähellä" |
| fy1-3-L2-05 | tehtävä pyytää muodon T̄ ± ΔT | lisäys "Kirjoita vastauskenttään vain keskiarvo sekunteina." | kenttä lukee yhden luvun |
| fy1-3-L2-07 | 14 | exact | pyöristämätön 13,5 hyväksyttiin |
| fy1-8-L2-03 | paikat 90 cm ja 342 cm, 0,42 m/s | 110 cm ja 362 cm, 0,42 m/s; Järkevyys: s₀ = 0,26 m | s : t = 0,4275 hyväksyttiin, nyt 0,4525 |
| fy1-8-L3-03 | 4.0 | 4, exact | lukumäärä; 3,5 ja 4,4 hyväksyttiin |

## FY2

| Tehtävä | NYT | UUSI | Miksi |
|---|---|---|---|
| fy2-2-L3-01 | 6 | exact | pyöristämätön 5,64 hyväksyttiin |
| fy2-3-L2-05 | tol 0,02 | tol 0,03 | ratkaisun oma 2,0 kWh hylättiin |
| fy2-5-L3-05 | tol 0,01; 3429 − 2491 = 938 kg | tol 0,02; 3428,6 − 2491,3 = 937 kg | tehtävä käskee käyttää pyöristämättömiä massoja; 0,01 ei vaikuta |
| fy2-6-L2-07 | tuulivoima 12 g/kWh, 2,0 TWh, 1,6 milj. t | aurinkosähkö 45 g/kWh, 2,2 TWh, 1,7 milj. t (avain 1,705) | uuden sähkön päästön unohtaminen 1,64 hyväksyttiin, nyt 1,804 |
| fy2-7-L3-04 | verkon häviö 9,0 %, 6,6 MWh | pieni kaukolämpöverkko, 20 %, 7,5 MWh | kertominen 1,09:llä antoi 6,54, nyt 1,20:lla 7,2 |
| fy2-8-L2-02 | tuulisähkö 12 g/kWh, 2,9 t | kattopaneelit 41 g/kWh, 2,8 t (avain 2,8044) | päästön unohtaminen 2,95 t hyväksyttiin |
| fy2-8-L3-04 | kenttään pitoisuus 458 ppm, tol 0,01 | kenttään kasvu 44 ppm, tol 0,02 | väärän suoran 446 oli "Lähellä"; kasvuna se on 32 |

## FY3

| Tehtävä | NYT | UUSI | Miksi |
|---|---|---|---|
| fy3-3-L2-08 | tol 0,08, "84–98 °C hyväksytään" | tol 0,05, "87–95 °C hyväksytään" | verrannollisuus celsiusasteisiin (97,6 °C) hyväksyttiin |
| fy3-5-L2-02 | "koska lämpö 20 kJ on annettu vain niin tarkasti" | "koska energia 2,0 kW · 90 s = 180 kJ tunnetaan kahdella merkitsevällä numerolla" | 20 kJ:n nolla on merkitsevä |
| fy3-5-L3-04 | 18,7 J, kolme numeroa | 19 J (laskettu 18,72 J), kaksi numeroa | matka 0,20 m |
| fy3-6-L3-04 | tol 0,04 | tol 0,02 | väärällä ominaislämpökapasiteetilla 78,6 W |
| fy3-8-L2-07 | "Anna vastaus metreinä."; ratkaisu alkaa 10,42 m | "…kymmenesosametrin tarkkuudella ylöspäin pyöristettynä."; "vähintään 10,5 m" | 11 m oli "Lähellä" eikä tarkkuutta kerrottu |
| fy3-8-L3-03 | avain 460 | avain 457 | γ = α (469) hyväksyttiin |
| fy3-8-L3-04 | "(alaraja pyöristetään ylöspäin: vähintään 14 mm)" | "Kokonaisina millimetreinä raon on oltava vähintään 14 mm." | kenttä pyytää arvon 13,2 |
| fy3-8-L3-05 | tol 0,03 | tol 0,02 | ilman pallon laajenemista 77,8 mm |
| fy3-10-L1-07 | avain 2,3 | avain 2,313753 | paineen muutoksen unohtaminen (2,25) hyväksyttiin |
| fy3-15-L2-01 | avain 109 | avain 108,6624 | generaattorin unohtaminen (110,9) hyväksyttiin |
| fy3-15-L2-05 | polttoaine 2022: 2500 GWh | 2550 GWh; vastaus yhä 90,0 % | väärän vuoden 88,4 % hyväksyttiin, nyt 86,7 % |
| fy3-16-L3-05 | tol 0,03 | tol 0,02 | jään jäähtymisen unohtaminen 576 kW |

## FY4

| Tehtävä | NYT | UUSI | Miksi |
|---|---|---|---|
| fy4-2-L1-09 | √2,5 ≈ 1,6; 2,02 : 1,6 ≈ 1,27 | √2,53 ≈ 1,59; 2,02 : 1,59 ≈ 1,27 | 2,02 : 1,6 = 1,26 |
| fy4-3-L1-04 | 240 N, kaksi numeroa | 240 N, kolme numeroa | loppunollat ovat merkitseviä |
| fy4-3-L2-01 | 13 N, kaksi numeroa | 13,0 N, kolme numeroa | 8,0 + 5,0 = 13,0 |
| fy4-3-L3-04 | 480 N, kaksi numeroa | 480 N, kolme numeroa | voimat annettu newtonin tarkkuudella |
| fy4-6-L2-01 | 12°, 3,0 m/s, 0,13, tol 0,04 | 20°, 8,0 m/s, 0,15 (avain 0,14701), tol 0,02; voimakuvio päivitetty | N = mg antoi 0,1315, nyt 0,138 |
| fy4-8-L3-02 | huipun nopeus 2,0 m/s, enintään 31,5 m | 6,0 m/s, enintään 33,1 m (avain 33,165) | nopeuden unohtaminen 31,33 m hyväksyttiin |
| fy4-9-L3-02 | 58 km/h | enintään 57 km/h (avain 57,6 ennallaan) | 58 km/h ylittää rajan 10 kN |
| fy4-13-L3-01 | avain 19000, 19 kN | avain 18835,2; 18,8 kN, kolme numeroa | 800 kg on kolmen numeron arvo |
| fy4-16-L2-01 | tol 0,02; 1,06 m/s² | tol 0,04; 1,1 m/s² | erotus 6,5 kg on kahden numeron; 1,1 hylättiin |
| fy4-16-L2-09 | tol 0,02 | tol 0,03 | g = 9,8 antaa 0,63, joka hylättiin |
| fy4-16-L3-05 | tol 0,03 | tol 0,02 | loppuliike-energian unohtaminen 2,25 kN |
| fy4-17-L2-03 | avain 4901,96 | avain 4900 | veden tiheydellä 1000 saatu 5000 m³ hyväksyttiin |
| fy4-17-L3-01 | 1,01 · 10⁴ m³ | 1,0 · 10⁴ m³ | meriveden tiheys tunnetaan kymmenien tarkkuudella |

## Ei paikoissa

| Asia | Miksi |
|---|---|
| fy3-8-L2-04, L2-05, L2-06 (kymmenpotenssi yksikössä) | korjattu yhteisesti: `virhe.js`, #1989 |
| fy4-16-L1-05, fy4-9-L3-05 | erottuva luku olisi epärealistinen |
| fy3-8-L2-01, fy3-8-L3-01, fy3-8-L3-04, fy4-6-L1-07 sekä fy4-8-L3-02 (rajan väärä puoli hyväksytään 2–3 %:n verran) | vaatii tarkistimeen yhteisen raja-kentän, joka on opettajan päätös |
| `mistakes`-palautteen pyöristys (fy4-5-L1-02, fy4-9-L3-01, fy4-12-L2-04) | ei vaikuta hyväksymiseen |
