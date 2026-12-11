# Kuvavaihtoehdot, FY3: tarkka lista (työjono 61.5)

Perusta: `2026-12-06-kuvavaihtoehdot-suunnitelma.md` ja FY4:n lista `2026-12-06-kuvavaihtoehdot-fy4.md` (sama menetelmä;
**sääntö: kuvavaihtoehtoisessa monivalinnassa on aina 4 vaihtoehtoa**, opettaja 2026-12-07). Vaihtoehdon teksti, järjestys,
`reveal`, `justify` ja palautteet eivät muutu; vain neljäs vaihtoehto lisättiin kolmeen tehtävään (viimeiseksi, omalla
palautteellaan, kolmella kielellä).

Luettu: FY3:n kaikki monivalinnat, 168 kpl (luvun `inquiry.json` fy3-1…fy3-16 ja tehtäväpankin `exercises.json`).
Suunnitelman kolme ehtoa: (1) vaihtoehdot eroavat piirrettävällä asialla, (2) jokainen vaihtoehto saa eri kuvan,
(3) kuva ei kerro oikeaa vastausta eikä korvaa ajattelua. Kuvat ovat uusia piirroksia: ne odottavat opettajan hyväksyntää
(B-rivi) ennen `approve-figures`-komentoa ja katselmointeja.

## Valitut: 8 tehtävää, 32 kuvaa (rajaus: parhaat 8–9, loput jätetty)

| # | Tehtävä | Vaihtoehdot ja kuvat | Huomio |
|---|---|---|---|
| 1 | fy3-7 L1-06 (pankki; sulavan jään lämpötila) | nousee tasaisesti · laskee · nousee ja laskee · pysyy samana: neljä (t, T) -kuvaajaa | samat akselit, katkoviiva alkulämpötilalle |
| 2 | fy3-7 `pred-1` (kiehumisen teho kaksinkertaistuu) | yli 100 °C · 100 °C, puolet ajasta · 100 °C, sama aika · **uusi:** 100 °C, kaksinkertainen aika | harmaa katkoviiva = vanha kiehuminen, piste = vesi kiehunut pois |
| 3 | fy3-7 `check-1` (vesimolekyylit höyrystyessä) | liike nopeutuu · etääntyvät · hajoavat H:ksi ja O:ksi · laajenevat | neste ja höyry rinnakkain molekyylikuvina |
| 4 | fy3-16 `check-1` (veden lämpötila jään sulettua) | pysyy 0 °C · nousee · laskee · hyppää ulkolämpötilaan | (t, T) -kuvaajat, 0 °C ja $T_\text{ulko}$ katkoviivoina |
| 5 | fy3-9 L1-06 (pankki; isoterminen (V, p)) | laskeva suora · nouseva suora · laskeva kaari · vaakasuora | sama pohja kuin vanhassa L2-08:ssa mutta uudet piirrokset (`pick-iso-…`) |
| 6 | fy3-8 `check-c2` (reikä kuumenevassa levyssä) | pienenee · pysyy · suurenee · **uusi:** muuttuu soikeaksi | katkoviiva = kylmä levy ja reikä |
| 7 | fy3-12 L1-08 (pankki; lämpö seinän läpi) | kylmyys ulkoa sisään · yhtä paljon kumpaankin · nettona sisältä ulos · vain aukon kautta | nuolen paksuus kuvaa suuruutta |
| 8 | fy3-12 `check-c2` (tulen lämpö kasvoille) | johtuminen · konvektio · säteily · **uusi:** säteily lämmittää ensin ilmaa | |

Kuvat: `lessons/FY3/<luku>/figures.py` (`_melt_option`, `_boil_option`, `_vapour_option`, `_after_option`, `_iso_option`,
`_hole_option`, `_wall_option`, `_heat_option`; jokaiselle `REUSE`-rivi "safe …"). Kuvatekstit en ja fi-easy:
`figures.json`. Uusia käyttöliittymätekstejä ei ole. Ennen–jälkeen-kuvat 360 ja 1280 px:
`2026-12-10-kuvavaihtoehdot-fy3/ennen/` ja `…/jalkeen/` (`<luku>-<n>-<leveys>.png`, n = taulukon järjestys luvun sisällä:
fy3-7 1–3, fy3-12 1 = L1-08 ja 2 = `check-c2`).

**Paljastuminen:** kuvissa ei ole oikeaa vastausta merkitsevää väriä, nimikettä tai tarkempaa piirtotapaa. Kaksi kuvaa on
luokiteltu `reveals`: fy3-9 `pick-iso-curve` (oikea hyperbeli) ja fy3-12 `pick-wall-net` (paksu ja ohut nuoli): ne ovat
tehtävän oikea vastaus piirrettynä, mutta sama tieto on jo tekstissä. Opettaja arvioi.

## Hylätyt tai epäselvät (ryhmittäin)

| Ryhmä | Tehtävät | Syy |
|---|---|---|
| Lukuarvot, laskennalliset | `pr-…`, `kertaus`, fy3-1…fy3-16 lähes kaikki `pred`-, `virhe`- ja suuruusluokkatehtävät, pankin L1-10/L2-10 | vaihtoehdot lukuja |
| Syy, väite, virhe, selitys | `virhe`, `check-1`/`check-c2` pääosa (fy3-3, -4, -5, -9, -10, -11, -14, -15), pankin L1-06…L1-08 pääosa | vaihtoehdot eroavat selityksellä |
| `models`-asettelu | fy3-9 `pred-3` (kuvaajat, mutta kolme nimettyä oppilasta), fy3-13 `ennuste-1`, fy3-2/-3/-4/-5/-7/-8/-11/-12/-15/-16 `pred`-malleja | kilpailevat selitykset (suunnitelma) |
| Kaksi vaihtoehtoa samaa kuvaa | fy3-3 `check-1` (hiukkaset 0 °C:ssa: vaihtoehdot 1 ja 4 sama kuva), fy3-7 `check-c2` (kaksi eri syytä, sama käyrä) | tekstiksi |
| Annetun aineiston lukeminen | fy3-5 "pylväät" (`question`), fy3-13 jyrkin ääriviiva, taulukkotehtävät | kuva toistaisi tehtävänannon |
| Epäselvä, ei tehty | fy3-11 L1-06 (työ = suorakulmion ala (V, p)-kuvaajassa): oikea vaihtoehto olisi ainoa varjostettu pinta, kriteeri 3 | koordinaattorille |
| Jo kuvina (ennallaan) | fy3-1 L1-09, fy3-9 L2-08 | vanhat tehtävät |

Mitta-arvio: suunnitelman arvio FY3:lle oli 2–4 tehtävää; valittu 8, koska FY3:n lämpötila–aika-, paine–tilavuus- ja
molekyylikuvat sopivat hyvin kuvavaihtoehdoiksi ja kolmeen tehtävään lisättiin uskottava neljäs vaihtoehto.

## Asettelukorjaus (check_layout 360 px)

fy3-7 `opt-above/half/same/double` ja fy3-16 `opt-stay/rise/fall/jump`: akselin oikea reuna 28 yksikköä vasemmalle, koska
"t"-etiketti ylitti kuvan reunan 2 px. Sisältö ennallaan. Ennen–jälkeen yhdelle kuvalle:
`2026-12-10-kuvavaihtoehdot-fy3/asettelukorjaus/fy3-7-opt-above-ennen-jalkeen.png`. Koordinaattori on esittänyt, että
opettajan B 360 kattaa korjauksen; uusi `approve-figures` ei ole vielä ajettu näille kahdelle luvulle (ks. PR).
fy3-7:n L3-05-ratkaisun kaava ylittää 360 px:ssä 6 px: tiedosto on ennallaan `main`iin verrattuna eikä kaava ole
`docs/clipped-formulas/FY3.tsv`:ssä, joten se ei johdu tästä PR:stä.
