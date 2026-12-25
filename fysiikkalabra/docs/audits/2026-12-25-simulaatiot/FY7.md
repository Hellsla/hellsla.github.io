# FY7: simulaatioiden luenta (työjono 111.4)

Lukija: haara `claude/sim-luku-4`, 2026-12-25. Vain raportti: koodia, tekstejä ja kuvia ei muutettu.
Luettu tila: `claude/korjauslista-fy7`, `-fy8` ja `-selain` yhdistettynä paikallisesti (ilman ristiriitoja) ja rakennettuna `build.py --all`:lla. Rivinumerot ovat tästä tilasta, polut kansiosta `fysiikkalabra/`.

## P0-viat ensin

Yksikään laskettu fysikaalinen suure ei ollut väärä. P0-viat ovat vääriä väitteitä, yksi väärä kappalemäärä ja kaksi kuvavikaa.

| Luku | Vika | Lasku |
|---|---|---|
| fy7-14 | Paljas lasi (kokeen 2 alkutila): ”Aallon kääntäviä heijastuksia: 2” | Yksi pinta, yksi heijastus: R = (0,52 : 2,52)² = 4,26 %; oikea määrä on 1 |
| fy7-16 | R₁ = 35 ja 40 mm: uloin kenttäviiva taittuu kulmaksi (kokeen 2 säteet) | Hakuraja 70 mm katkaisee viivan: sen vuo on rajalla suurempi kuin viivan oma arvo (R₁ 40 mm, suunnassa 75° vaakatasosta 1,68-kertainen), eli piirretyt pisteet eivät ole samalla viivalla |
| fy7-11 | Vesiprisma: ”Osa väreistä … takaisin lasiin. Ulos pääsee 0 väriä” | 1,3315·sin(70° − 14,9°) = 1,09 > 1 jo punaiselle: mikään väri ei pääse ulos, ja aine on vettä |
| fy7-11 | Varjostimella valkoinen läiskä, vaikka käyttöohje lupaa spektrin | Kuva: värit lisätään (`ADD`) lähes valkoiseen, jolloin summa leikkautuu valkoiseksi; Δδ = 3,92° näkyy vain säteissä |
| fy7-13 | ”maksimia ei synny, koska 2λ > d”, kun 2λ = d | N = 1000 1/mm, λ = 500 nm: 2·500 nm = 1000 nm = d; oikea merkki on ≥ |
| fy7-8 | ”häviö olisi suurempi kuin lähetetty teho”, P_h > P, kun RI = U | 20 kV, 100 MW, 100 km: I = 5000 A, R = 4,0 Ω, P_h = 4,0·5000² = 100 MW = P |
| fy7-3 | Palaute: koulun käämin kenttä ”satoja kertoja” Maan kenttää voimakkaampi | 1 mT : 50 µT = 20 ja 5 mT : 50 µT = 100 |

Kaksi viimeistä ovat lieviä. fy7-11:n varjostin on tulkinnanvarainen P0/P1: lukemat ovat oikein, mutta kuvan päähavainto puuttuu.

## Mallin tulos ja kokeellinen todiste

Palautteissa on ”Mallin arvot tukevat/kumoavat”, ja mallivastaukset nimeävät arvot mallin laskemiksi. Poikkeukset: fy7-1 (”mittaustesi”, ”on mitattu”) ja fy7-6 (”Kirjaa mittaus”), molemmat P2.

## Miten luettiin

Luvut fy7-1–8 ja fy7-9–16 luki kumpikin oma lukuagentti (koodi, tekstit, omat laskut, ajot, kuvat). Tämän raportin kokoaja toisti itse kaikki P0-viat ja tarkisti P1-viat ajamalla, kuvasta tai koodista; myös ehdotusten mallivastausten simulaatioluvut ajettiin uudelleen. Pelkästään lukuagentin varassa ovat virheettömiksi merkityt kohdat ja ”Tarkistettu”-kappaleiden luvut. Englannin- ja helpotetun suomen tekstit katsottiin vain P0-tekstivikojen kohdalta.

## Vikojen määrät

P0 7 · P1 12 · P2 4 · epävarmoja taulukoissa 2. Ehdotukset eivät ole mukana määrissä.

| Luku | P0 | P1 | P2 | Epävarma | Ehdotus |
|---|---|---|---|---|---|
| fy7-1 | – | – | 1 | – | on |
| fy7-2 | – | – | – | – | – |
| fy7-3 | 1 | – | – | – | on |
| fy7-4 | – | 1 | – | – | – |
| fy7-5 | – | 1 | – | – | – |
| fy7-6 | – | – | 1 | – | – |
| fy7-7 | – | 2 | – | – | – |
| fy7-8 | 1 | – | 1 | – | on |
| fy7-9 | – | 1 | 1 | – | – |
| fy7-10 | – | 1 | – | – | – |
| fy7-11 | 2 | 2 | – | 1 | – |
| fy7-12 | – | – | – | 1 | – |
| fy7-13 | 1 | 2 | – | – | on |
| fy7-14 | 1 | – | – | – | – |
| fy7-15 | – | 1 | – | – | – |
| fy7-16 | 1 | 1 | – | – | on |

Toisto: `run.py <id> '<askeleet>'` tarkoittaa lukijan ajuria, joka avaa rakennetun luvun sivun (1280 px, ellei toisin mainita), asettaa
säätimet kutsulla `simAdapter.set({...})` ja lukee `window.simState`:n ja lukemarivin samasta kuvasta; samat asetukset voi antaa selaimen konsolissa.
Ajuria ei ole viety repoon.

## Simulaatiot

### fy7-1 Magneetit, magneettinen dipoli ja magneettikenttä
**Tarkistettu:** Kaksi napaa ±4 cm, kenttä ∝ 1/d², skaalaus 30,0 µT (10 cm akselilla), Maan vaakakomponentti 14 µT. Oma / simulaatio: r = 10 cm, φ = 0°: 30,00 µT ja 64,98° / 30,0 ja 64,98; r = 24 cm, φ = 345°: 1,566 µT, 6,13° / 1,566, 6,13; r = 10 cm, φ = 300°: B = 4,860 µT, −57,83° / 4,860, −57,83. Kokeen 1 luvut (30,0; 15,5; 9,1; 2,9 µT; 65°, 48°, 33°, 12°; suhde 10,4) ja kokeen 2 suunnat (90°, 13°, −90°, 167°, 90°) vastaavat ajoa. Kuvat: kenttäviivat N → S, neula, ruudukko ja lukemat samassa tilassa samat. Pienin kokonaiskenttä säätöalueella on 2,8 µT, joten suunta on aina määritelty. Tehtävien virhe, siirto ja niiden mistakes-arvot laskettu (22,8 µT; 37,6°; 55,0; 59,0; 52,4): oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `content/fi/FY7/fy7-1/inquiry.json:266` ”Selitä **mittaustesi** avulla” ja `:187` (kokeen 1 ratkaisu) ”Molemmat kentät **on mitattu** samalla suoralla” | P2 | ”Selitä taulukoidesi avulla” ja ”Molemmat kentät ovat samalla suoralla magneetin akselilla” | Mallilaatikko sanoo arvojen olevan simulaation laskemia. Muut ryhmän luvut käyttävät sanaa ”taulukoidesi/taulukkosi”. | tekstihaku | en- ja fi-easy-vastineet |

**Inventaario:** ohjaimet Heilauta, r, φ, magneetti, Maan kenttä, Nopeus, 2 valintaruutua, raahaus ja nuolinäppäimet · lukemat r, φ, B_m, B_h, B, θ · kuvaaja ei · vienti Kopioi taulukko, `export` ei · mallilaatikko on, ei puutteita · testit 23; kompassiruudukon ja kenttäviivojen suuntaa ei testata.

**Ehdotus (P2), aineiston analyysi:** perusteltu, koska luvun väite ”paljon nopeammin kuin neliön mukaan” jää yhden suhteen varaan.
*Tehtävä:* Aseta kompassi magneetin akselille ($\varphi = 0^\circ$) ja kirjaa $B_\text{m}$ etäisyyksillä $10\,\text{cm}$, $12\,\text{cm}$, $16\,\text{cm}$, $20\,\text{cm}$ ja $24\,\text{cm}$. Laske jokaiselle riville tulot $B_\text{m} r^2$ ja $B_\text{m} r^3$ ($r$ desimetreinä). Kumpi tulo lähestyy vakiota? Mitä tuloksesta voi päätellä oikeasta magneetista?
*Mallivastaus:* Kentät ovat $30{,}0\,\mu\text{T}$, $15{,}5\,\mu\text{T}$, $5{,}9\,\mu\text{T}$, $2{,}9\,\mu\text{T}$ ja $1{,}6\,\mu\text{T}$. Tulo $B_\text{m} r^2$ pienenee koko ajan: $30$, $22$, $15$, $12$ ja $9{,}2\,\mu\text{T}\cdot\text{dm}^2$. Tulo $B_\text{m} r^3$ on $30$, $27$, $24$, $23$ ja $22\,\mu\text{T}\cdot\text{dm}^3$, joten sen muutos hidastuu ja se lähestyy vakiota. Kaukana mallin magneetin kenttä on siis lähes kääntäen verrannollinen etäisyyden kuutioon. Lähellä näin ei ole, koska lähempi napa on selvästi lähempänä kuin kauempi. Tulos kertoo mallista: kahden navan kentät on ohjelmoitu simulaatioon, joten se ei todista, että oikea magneetti käyttäytyy näin. Siihen tarvitaan mittaus.

### fy7-2 Varatun hiukkasen liike sähkö- ja magneettikentässä
**Tarkistettu:** Newtonin laki, F = q(E + v × B), Boris-menetelmä. Oma numeerinen integrointi (RK, CODATA) / simulaatio: protoni 1,0 Mm/s, 0,20 T: d = 10,44 cm / 10,44; 2,0 Mm/s: 20,88 / 20,89 (ero massan pyöristyksestä); 0,5 Mm/s, 0,40 T: 2,61 / 2,61; 0,5 Mm/s, 0,40 T, 300 kV/m: y = 1,299 cm ja v = 0,998 Mm/s / 1,30 ja 0,998; B = 0, 2,0 Mm/s, 50 kV/m: osuu yläreunaan, 2,478 Mm/s / 2,478; 300 kV/m: 4,106 / 4,104 Mm/s (1,4 % valon nopeudesta, kuten mallilaatikko sanoo). Nopeusvalitsin: y = 0 kaikilla neljällä hiukkasella, voimat 24 ja 48 fN. Suunta: B ulos, q > 0, v oikealle → voima alas (oikein). Voimanuolet lähtevät hiukkasesta ja ovat samassa mittakaavassa, rata ja osuma d-asteikolla samat kuin lukemassa. Tehtävien luvut (4,57 ja 6,46 cm; 0,225 T; 6,2 cm; virhearvot) laskettu: oikein.

| Havainto | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Ei vikoja | – | – | – | – | – |

**Inventaario:** ohjaimet Laukaise, hiukkanen, v, B, suunta, E, Nopeus · lukemat q, m, v nyt, F_m, F_s, tulos · kuvaaja ei (rata mittakaavassa, d-asteikko cm) · vienti Kopioi taulukko, `export` ei · mallilaatikko on, ei puutteita · testit 28.

### fy7-3 Virtajohtimen ja käämin magneettikenttä
**Tarkistettu:** Oma lasku summaa yksittäiset ympyrävirrat (Biot–Savart, N silmukkaa). Oma / simulaatio: oletus 1,2322 mT / 1,2322; 400 kierrosta, 3 A, 10 cm: 14,001 / 14,001; 100 kierrosta, 0,1 A, 40 cm, x = 30 cm: 0,0003 / 0,00029. Kokeet: 2,46 → 1,25 mT (l 20 → 40 cm); x = 5, 10, 12, 15 cm: 2,41, 1,25, 0,36, 0,09 mT, kaikki kuten teksteissä. Oikean käden sääntö: virta etupuolella alas → kenttä oikealle, N oikealla (oikein), suunnan vaihto kääntää. Kuvaajan piste ja lukema samat, asteikko 8/16 mT ei leikkaa (suurin 14,0). Mittausaineiston sovitus laskettu itse: k = 2,4651 mT/A, B₀ = 0,0352 mT, Δk = 0,0121; μ₀ = 1,233 · 10⁻⁶, epävarmuus 1,7 %, korjauskerroin 0,983: oikein. Aineisto on merkitty esimerkkiaineistoksi.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `content/fi/FY7/fy7-3/inquiry.json:354` (Etsi virhe, 4. palaute): ”Koulun käämien kentät ovat tyypillisesti millitesloja, **satoja kertoja** Maan kenttää voimakkaampia” | P0 (lievä, suuruusluokka) | ”…millitesloja, kymmeniä kertoja tai noin sata kertaa Maan kenttää voimakkaampia” | 1 mT : 50 µT = 20 ja 5,0 mT : 50 µT = 100. Saman tehtävän oikea vastaus sanoo ”noin satakertainen”. Kokeiden 1,25–2,46 mT on 25–49-kertainen. | tekstihaku | en ja fi-easy: sama rivi 354, sama virhe |

**Inventaario:** ohjaimet I, N, l, x, virran suunta, Nopeus (ei toimintopainiketta, ei tarvita) · lukemat B, n, suunta · kuvaaja B(x), x −30…30 cm, B 0–8 tai 0–16 mT · vienti Kopioi taulukko, `export` ei · mallilaatikko on, ei puutteita · testit 32.

**Ehdotus (P2), mallin rajat:** perusteltu, koska oppitunnin mittaustehtävä päätyy juuri tähän poikkeamaan (98 %).
*Tehtävä:* Kaava $B = \mu_0 \tfrac{NI}{l}$ pätee, kun käämi on paljon pidempi kuin paksu. Aseta $N = 200$, $I = 2{,}0\,\text{A}$ ja $x = 0\,\text{cm}$. Kirjaa $B$ pituuksilla $10\,\text{cm}$, $20\,\text{cm}$ ja $40\,\text{cm}$ ja laske, kuinka monta prosenttia se on kaavan arvosta. Käämin halkaisija on $4{,}0\,\text{cm}$. Kuinka pitkä käämin pitää olla, jotta kaavan virhe on enintään noin $2\,\%$?
*Mallivastaus:* Kaava antaa $5{,}03\,\text{mT}$, $2{,}51\,\text{mT}$ ja $1{,}26\,\text{mT}$. Simulaatio antaa $4{,}67\,\text{mT}$, $2{,}46\,\text{mT}$ ja $1{,}25\,\text{mT}$ eli noin $93\,\%$, $98\,\%$ ja $99{,}5\,\%$ kaavan arvosta. Virhe on noin $2\,\%$, kun pituus on $20\,\text{cm}$ eli viisi kertaa halkaisija, ja pienenee, kun käämi pitenee. Lyhyessä käämissä kenttä jää pienemmäksi, koska kierroksia puuttuu läheltä kummastakin suunnasta. Vertailu koskee kahta laskumallia, ei mittausta.

### fy7-4 Voima virtajohtimeen
**Tarkistettu:** F = IlB sin α, m = m₀ + F/g. Oma / simulaatio: I = 0: 245,30 g / 245,30; magneetti A, ±6 A: 247,75 ja 242,85 / samat; magneetti B, ±6 A: 248,97 ja 241,63 / samat; B, 2,5 cm, 45°: 246,60 / 246,60. Kokeet: 1,22 g (3 A ja 30°), 2,45 g, 2,12 g (60°), 0 g (0°), F = 0,0240 N, B = 0,080 T: vastaavat. Suunta: virta poispäin katsojasta, kenttä vasemmalle → voima ylös, vaaka näyttää enemmän (Newtonin III laki): oikein, ja sivu- ja yläkuva ovat keskenään yhtäpitävät. Voimanuoli alkaa johtimesta, pituus 2500 px/N. Siirto 0,60 N, kaksi muuta laskua ja virhearvot: oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-4/sim.js:126`: magneetti B, α = 90°, l = 5,0 cm, I = −5…−6 A: punainen tunnus F̄ osuu tummanharmaan ikeen päälle ja erottuu huonosti. `run.py fy7-4 '[{"set":{"magneetti":"B","I":-6},"shot":"B-6"}]'`, sama 390 px:llä | P1 | tunnuksen alle vaalea reuna tai tausta (kuten nuolella ja fy7-2:n tunnuksilla) | laskettu kontrasti `#c92a2a` ikeen sävyihin 1,1–1,4 : 1 | kuvapari; ei nykyistä testiä | – |

**Inventaario:** ohjaimet I, α, magneetti, l (ei Nopeus-valintaa, koska ei animaatiota) · lukemat m, I, α, l · kuvaaja ei · vienti Kopioi taulukko, `export` ei · mallilaatikko on, ei puutteita · testit 20.

### fy7-5 Sähkömagneettinen induktio
**Tarkistettu:** e = −N ΔΦ/Δt. Oma / simulaatio: oletus (10, 0,20 T, 0,10 m/s): −20,0 mV, 1,00 s, Φ = 2,0 mWb / samat; 0,05 m/s: −10,0 mV, 2,00 s / samat; 20 kierrosta, 0,50 T, 0,20 m/s: −200,0 mV, 0,50 s, 5,0 mWb / samat. Kokeen luvut −20, −40, −10 (N = 5) mV ja e·Δt = −20 mWb vastaavat; 0,15 m/s: −30,0 mV ja 0,67 s. Etumerkit: sisään −, sisällä 0, ulos +. ”Liikuta itse”: 0,3 m/s sisään −60 mV, 0,4 m/s ulos +80 mV, takaisin 0,2 m/s −40 mV (oma lasku samat). Kuva, molemmat kuvaajat ja lukemat samassa tilassa (t = 1,23 s: Φ = 1,45 mWb, e = −20 mV). Tehtävien luvut (0,72 V; 4,8 V; 0,50 V; virhearvot): oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-5/sim.js:188`: nopeusnuolen pituus on aina 52 px, myös 0,05 ja 0,20 m/s:ssa. Aja `{"set":{"v":0.05},"shot":"hidas"}` ja `{"set":{"v":0.2},"shot":"nopea"}` | P1 (vähäinen) | pituus suoraan verrannollinen vauhtiin, esim. 52 px = 0,20 m/s, käsin liikuttaessa yläraja | Koe 1 muuttaa vain vauhtia, mutta nopeusvektori ei muutu. fy7-2:ssa nuoli on verrannollinen vauhtiin. | uusi: nuolen pituus `simState`:en | opettajan hyväksyntä (ulkoasu) |

**Inventaario:** ohjaimet Käynnistä, v, B, N, Nopeus, Liike, raahaus ja nuolinäppäimet · lukemat e, Φ, t, läpikulun e, Δt, e sisällä · kuvaajat Φ(t) ja e(t), 0–8 s, asteikko säätöjen mukaan · vienti Kopioi taulukko, `export` ei · mallilaatikko on (mallissa ei ole reunakenttää, se kerrotaan) · testit 34.

### fy7-6 Lenzin laki ja pyörrevirrat
**Tarkistettu:** m dv/dt = mg − kv. Oma numeerinen ratkaisu / simulaatio: kupari 6,682 s, 0,150 m/s, Q = 195,98 mJ / 6,682, 0,150, 195,98; alumiini 4,241 s, 0,237 m/s, 195,64 mJ / samat; rako 0,819 s, 1,493 m/s, 173,91 mJ / samat; muovi ja teräs 0,4515 s, 4,429 m/s, 0 mJ / samat. ΔE_p = E_k + Q kaikissa. Kaikki tekstien luvut (0,45; 4,24; 6,68; 0,82 s; 196,0; 173,9; 196,2 mJ) vastaavat. Lenz: N alaspäin, alapuolinen virta ylhäältä katsottuna vastapäivään, yläpuolinen myötäpäivään: oikein piirretty. Voimanuolet alkavat kappaleesta, ja G = F_j rajavauhdissa on yhtä pitkä. Kuva, kuvaaja ja palkit samassa tilassa. Mallilaatikko kertoo, että k ja raon kymmenesosa on valittu, ei mitattu. Laskut 21 kN ja 42 mW ja virhearvot: oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `content/fi/FY7/fy7-6/inquiry.json:103` (howto): ”Kirjaa **mittaus** vasta, kun lukemissa lukee…” | P2 | ”Kirjaa tulos vasta, kun…” | Saman luvun mallilaatikko: ”mallin laskemia arvoja, eivät mittauksia”. fy7-5 käyttää sanaa ”tulos”. | tekstihaku | en- ja fi-easy-vastineet |

**Inventaario:** ohjaimet Pudota, putki, kappale, Nopeus · lukemat t, v, ΔE_p, E_k, Q, tila · kuvaaja y(t), 0–8 s, 0–1 m; energiapalkit · vienti Kopioi taulukko, `export` ei · mallilaatikko on, ei puutteita · testit 27.

### fy7-7 Generaattori ja vaihtovirta
**Tarkistettu:** Φ = BA cos θ, e = −N ΔΦ/Δt. Oma (NBA·2πf) / simulaatio: f = 2 Hz: e₀ = 2,513 V, U = 1,777 V / samat; pienin ajettu f = 1 Hz: 1,257, 0,889 / samat; suurin (1000, 0,30 T, 5 Hz): 18,850, 13,329 / 18,850, 13,329. Kokeet: 1,26, 2,51, 5,03 V ja B = 0,10/0,20/0,30 T: 1,26, 2,51, 3,77 V vastaavat. Sivujen suunnat: v × B antaa pisteen/ristin samoin päin kuin e:n merkki ja Φ:n normaali (oikein). Hetkelliset θ, Φ, e ja kuvaajien pisteet yhtäpitävät. Laskut (16 V; 12,3 A; 325 V; virhearvot): oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `content/fi/FY7/fy7-7/inquiry.json:106` (calc): ”hetkellä t = 0 se [θ] on nolla … θ = 2πft”, mutta `assets/sims/fy7/fy7-7/sim.js:55` jatkaa saavutetusta kulmasta, kun N, B tai f muuttuu. Toisto: `run.py fy7-7 '[{"set":{"f":1},"wait":5600,"shot":"f1taysi"}]'`: t = 0 kohdalla Φ ≈ −0,39 mWb eikä +0,40; myös kokeen 1 Alkutila-painike (f 2 → 1 Hz) aiheuttaa tämän: ajettu θ − 360°·f·t kolmella painalluksella: 321°, 142° ja 319°; pitäisi olla 0° (painike vain asettaa säätimet, `templates/inquiry.js:476`, ei kutsu `reset()`) | P1 | `sim.js:55`: `th0 = 0; t = 0;` muutoksen jälkeen | kuva ja laskuohje ristiriidassa; θ = 0 alussa antaa puhtaan kosinin ja sinin, joihin myös tarkistuskysymys 3 nojaa | uusi: f:n muutoksen jälkeen θ = 360°·f·t | sim.js:n muutos vanhentaa katselmoinnit |
| `sim.js:126`: e-akseli on aina ±20 V. Kokeen 1 aloituksessa (1,0 Hz, e₀ = 1,26 V) käyrän korkeus on noin 4 px (65 px · 1,26 : 20), viiva 2,5 px ja piste 10 px. Sama kuva | P1 | asteikko e₀:n mukaan, esim. ±8 V, kun e₀ ≤ 8 V (kokeen 1 kaikki taajuudet: enintään 6,28 V), muuten ±20 V; fy7-3 tekee samoin (8/16 mT) | Koe 1 pyytää pysäyttämään kuvan, ”kun jännitteen kuvaaja on huipussaan”, mutta huippua ei erota käyrästä. Nyt se onnistuu vain lukemasta. | uusi: piirretty amplitudi vähintään 10 px, kun e₀ ≥ 1,26 V | kuvapari opettajalle |

Epävarma (P1, vähäinen): sivujen nopeusnuolen pituus on 14 + 8f px (`sim.js:107`), joten f 1 → 5 Hz kasvattaa sen 22 → 54 px eikä viisinkertaiseksi. Howto ei väitä nuolta mittakaavaiseksi. Suurilla taajuuksilla nuoli ulottuu napakappaleen päälle.

**Inventaario:** ohjaimet Pysäytä/Jatka, N, B, f, Nopeus · lukemat e₀, U, T, θ, Φ, e · kuvaajat Φ(t) ±0,6 mWb, e(t) ±20 V, 0–2 s · vienti Kopioi taulukko, `export` ei · mallilaatikko on; alkukulma ks. yllä · testit 20; vaihetta säädön jälkeen ja kuvaajan luettavuutta ei testata.

### fy7-8 Muuntaja ja sähköenergian siirto
**Tarkistettu:** I = P/U, P_h = RI², R = 0,040 Ω/km · l. Oma / simulaatio: 400 kV, 200 MW, 150 km: 500 A, 1,50 MW, 0,75 % / samat; 50 kV: 4000 A, 96,0 MW, 48,0 % / samat; 400 kV, 50 MW, 10 km: 125 A, 0,00625 MW, 0,0125 % / samat; 20 kV, 500 MW, 300 km: RI = 300 kV > 20 kV → siirto ei onnistu (oikein). Kokeen luvut 24, 6,0 ja 1,5 MW, 2000/1000/500 A vastaavat. Muuntaja: 500/100, 50 Ω: 46,0 V, 0,920 A, 0,184 A, 42,3 W; 200/500, 20 Ω: 575 V, 28,75 A, 71,9 A, 16,5 kW; 1000/50, 200 Ω: 11,5 V, 0,0575 A, 2,875 mA (oma lasku samat; U₁I₁ = U₂I₂). Palkit ja lukemat samat. Laskut (1,5 MW, 720 kW, 0,26 A, virhearvot): oikein. Taajaman jännite lasketaan jo johdon jännitehäviöstä (19,9 kV oletuksena, 10,4 kV 50 kV:lla; oma 19,85 ja 10,4).

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-8/sim.js:24` ja `:269`, `lang/fi.json:2574`: rajatapauksessa RI = U näytetään ”häviö olisi **suurempi** kuin lähetetty teho” ja ”P_h > P”, vaikka P_h = P. Toisto: `run.py fy7-8 '[{"set":{"U":20,"P":100,"l":100},"shot":"raja"}]'`: I = 5000 A, R = 4,0 Ω, P_h = 4,0 · 5000² = 100 MW = P | P0 (lievä, väärä väite rajatapauksessa) | ”häviö olisi vähintään yhtä suuri kuin lähetetty teho” ja ”P_h ≥ P”; ehto ennallaan | Lukijan oma lasku annetuista I:stä ja R:stä kumoaa viestin. 16 säätöyhdistelmää (l·P = 25U²), mm. 30 kV, 250 MW, 90 km. | uusi: 20 kV, 100 MW, 100 km → viesti ja tunnus | `lang/en.json:2409`, `lang/fi-easy.json:2409`; mallilaatikko `inquiry.json:108` (”suurempi kuin”) samalla |
| `content/fi/FY7/fy7-8/inquiry.json:108` (model): kuvassa laskumuuntajan alla on oletuksena ”19,9 kV” ja 50 kV:lla ”10,4 kV”, mutta howto ja mallilaatikko eivät kerro, mikä luku on | P2 | lisäys: ”Laskumuuntajan muuntosuhde on kiinteä, joten johdon jännitehäviö R I pienentää myös kaupungin puolen jännitettä.” | muuntajat kerrotaan ideaalisiksi, joten 20 kV → 19,9 kV näyttää ilman selitystä virheeltä | tekstihaku | teksti opettajalle; en ja fi-easy |

**Inventaario:** ohjaimet Näkymä, U, P, l tai N₁, N₂, R (ei animaatiota, ei Nopeus-valintaa) · lukemat P_h, osuus, I, R, P_perille, N₂ : N₁ tai U₁, U₂, I₁, I₂, P · kuvaaja ei; palkit 0–500 MW · vienti Kopioi taulukko, `export` ei · mallilaatikko on; puuttuu taajaman jännite · testit 21; rajatapausta RI = U, taajaman jännitettä ja muuntajanäkymän lukuja ei testata.

**Ehdotus (P2), avoin tehtävä:** perusteltu, koska ainoa koe muuttaa vain jännitettä, vaikka tehoa ja pituutta voi säätää.
*Tehtävä:* Uusi voimajohto saa hukata enintään $2{,}0\,\%$ siirrettävästä tehosta. Tutki simulaatiolla, kuinka pitkä johto voi olla, kun teho on $100\,\text{MW}$ ja jännite $110\,\text{kV}$. Valitse sitten itse yksi muutos (teho tai jännite) ja selvitä, miten suurin pituus muuttuu. Perustele tulos kaavoilla.
*Mallivastaus:* Kun $U = 110\,\text{kV}$ ja $P = 100\,\text{MW}$, virta on $909\,\text{A}$. Pituudella $60\,\text{km}$ häviö on $1{,}98\,\%$ ja pituudella $70\,\text{km}$ $2{,}31\,\%$, joten suurin pituus on säätimen tarkkuudella $60\,\text{km}$. Häviön osuus on $\tfrac{P_\text{h}}{P} = \tfrac{R I^2}{P} = \tfrac{R P}{U^2}$, ja $R$ on verrannollinen pituuteen. Kun teho kaksinkertaistuu $200\,\text{MW}$:iin, pituus puolittuu: $30\,\text{km}$ antaa jälleen $1{,}98\,\%$. Kun jännite kaksinkertaistuu $220\,\text{kV}$:iin ja teho on $100\,\text{MW}$, pituus nelinkertaistuu: $240\,\text{km}$ antaa $1{,}98\,\%$ ja $250\,\text{km}$ $2{,}07\,\%$. Luvut ovat yksinkertaistetun kaksijohtimisen mallin arvoja; todellinen johto on kolmivaiheinen, ja sen resistanssi riippuu johtimista.

### fy7-9 Sähkömagneettinen säteily ja mustan kappaleen spektri
**Tarkistettu:** Planckin laki M_λ ja huipun numeerinen haku. Oma Wienin laki b/T / simulaatio: 5800 K 499,62 / 499,616 nm; 200 K 14 488,9 / 14 488,9 nm; 10 000 K 289,78 / 289,777 nm. Näkyvän valon osuus (oma integraali): 5800 K 43,92 / 43,917 %; 3000 K 10,90 / 10,900 %; 10 000 K 39,10 / 39,099 %. Kokeiden luvut 966, 644, 483 ja 9659 nm sekä λ_max·T = 2,90·10⁶ nm·K täsmäävät. Siirto 1072 nm, laava 1107 °C ja virhetehtävä 2,47 µm oikein. Kuvat 5800, 800, 300, 200 ja 10 000 K: käyrä, huippu ja lukema samat, akselin etuliite vaihtuu oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-9/sim.js:43–44`: 800 K:ssa lukema on ”Hehkun väri: tummanpunainen”, mutta pallo on kylmän raudan harmaa. Toisto: `run.py fy7-9 '[{"set":{"T":800},"shot":"800"},{"set":{"T":900}}]'` → 800 K: `vari v1`, `glow 0`; 900 K: `glow 0,205`. Koe 2 pyytää mittaamaan väliltä 600–900 K ja katsomaan hehkun väriä, joten opiskelija osuu tähän. | P1 | Hehkun alaraja hieman 800 K:n alle (esim. `lum(750)`), jolloin 800 K:ssa hehku on heikko mutta näkyvä | Kuva ja lukema ristiriidassa samassa tilassa | 800 K: `glow > 0`; 700 K: `glow === 0` (jo testissä) | – |
| `assets/sims/fy7/fy7-9/sim.js:70` ja `content/fi/FY7/fy7-9/inquiry.json:197` (mallivastaus ja kriteeri 4): kappale ei hehku, ”koska näkyvää valoa on alle 0,01 %”. Sama lukema ”alle 0,01 %” näkyy myös 900 K:ssa, jossa väri on tummanpunainen. Oma lasku: 300 K 7,1·10⁻²² %, 800 K 9,3·10⁻⁶ %, 900 K 9,5·10⁻⁵ %. | P2 | Mallivastaukseen: 300 K:ssa näkyvää valoa on käytännössä nolla; 900 K:ssa osuus on yhä alle 0,01 %, mutta säteilyteho on niin suuri, että silmä näkee sen pimeässä | Kokeen 2 kaksi riviä antavat saman osuuden mutta eri hehkun, joten perustelu ei riitä | Tekstimuutos | Teksti opettajalle |

**Inventaario:** ohjaimet T (200–10 000 K, 100 K), aallonpituusalue · lukemat λ_max, T, t, näkyvän osuus, väri · kuvaaja M_λ(λ), pystyasteikko mukautuu · vienti: Kopioi taulukko; `export` ei · mallilaatikko on, kattava · testit 27; ei testata: 800 K:n hehkun näkyvyys, akselin etuliite.

### fy7-10 Valon heijastuminen ja taittuminen
**Tarkistettu:** Snell ja Fresnel (polarisoimaton). Oma / simulaatio: ilma–vesi 40° α₂ 28,901° / 28,9011°, R 2,415 / 2,4152 %; 89° α₂ 48,744° / 48,7435°, R 89,60 / 89,6047 %; timantti–ilma 24° α₂ 79,835° / 79,8347°, R 42,89 / 42,89 %; 25° kokonaisheijastus (2,42·sin 25° = 1,023). Kokeiden luvut 22,1; 28,9; 40,6; 48,7 ja 35,2; 30,9; 30,3; 18,5° täsmäävät. Mittausaineiston suora omalla sovituksella: A = 1,4895, ΔA = 0,016, B = −0,004, kuten tekstissä. Säteiden kulmat, kaaret ja kirkkaus vastaavat lukemia.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-10/sim.js:90`: kun kummallakin puolella on sama aine, R = 0,0 %, mutta kuvassa on silti heijastunut säde nuolineen ja kulma β. Toisto: `run.py fy7-10 '[{"set":{"m1":"lasi","m2":"lasi","alpha":40},"shot":"lasilasi"}]'` → R = 9·10⁻³¹ %, α₂ = 40,0°. | P1 | Kun n₁ = n₂, heijastunutta sädettä, β:aa ja sen kaarta ei piirretä; lukemaan esim. ”sama aine: ei rajapintaa, valo jatkaa suoraan” | n₁ = n₂ → Fresnelin amplitudit 0: säteessä ei ole valoa. Howto: kirkkaus kertoo osuuden, ja tässä osuus on nolla | sama aine: nimiöissä ei ole β:aa | Teksti opettajalle |

**Inventaario:** ohjaimet α₁ (0–89°), kaksi ainevalintaa · lukemat α₁, β, α₂, sinit, R · kuvaaja ei · vienti: Kopioi taulukko; `export` ei · mallilaatikko on, kattava · testit 21; ei testata: heijastuneen säteen piirto samalla aineella.

### fy7-11 Dispersio: prisma ja sateenkaari
**Tarkistettu:** Snell kahdessa pinnassa, δ = α₁ + α₄ − A. Oma / simulaatio (kruunulasi): A 60°, α₁ 50° δ_p 38,436 / 38,4368°, δ_v 39,832 / 39,8322°; A 70° Δδ 4,446 / 4,44626°; A 60°, α₁ 80° 50,252 / 50,2527°. Vesi A 70°, α₁ 20°: kaikki värit kokonaisheijastuvat (sama). Kokeiden ja mallivastausten luvut (0,53; 1,40; 4,4; 3,9; 0,85; 40,0; 38,4; 50,3°) täsmäävät. Sateenkaari omalla laskulla 42,3° ja 40,6°, allas 25,4 mm, oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-11/sim.js:145` (`blendMode(ADD)` rivillä 135): varjostimella näkyy valkoinen läiskä, ei spektriä. Howto (`content/fi/FY7/fy7-11/inquiry.json:103`): ”Oikealla olevaan varjostimeen osuu spektri.” Toisto: `run.py fy7-11 '[{"shot":"oletus"},{"set":{"aine":"flint"},"shot":"fl"}]'`; flintillä säteet ovat selvästi erillään, mutta varjostimen pikselit x = 589, y = 324–348 ovat (255, 253–255, 255). | P0 (kuva, ei luku) | Varjostimen täplät omalla värillään `BLEND`-tilassa (tai varjostin tummana), täplän korkeus värien välin mukaan | Värit lisätään lähes valkoiseen (252, 249, 242), joten jokainen summa leikkautuu valkoiseksi, vaikka värit osuisivat eri kohtiin. Dispersion päähavainto puuttuu varjostimelta | flint, A 60°, α₁ 50°: varjostimen ylin ja alin täplä eivät ole valkoisia (punainen r > b, violetti b > g) | A 70°, α₁ 50° (koe 1): spektri menee varjostimen alareunan ohi; howtoon lause tai pidempi varjostin |
| `lang/fi.json:2651` (`lukemat_tir`), `sim.js:95` ja mallilaatikko `content/fi/FY7/fy7-11/inquiry.json:104` (”heijastuneena takaisin lasiin”): vesiprismassa teksti sanoo ”heijastuu takaisin lasiin”, ja kun mikään väri ei pääse ulos, se sanoo ”Osa väreistä ei pääse ulos … Ulos pääsee 0 väriä seitsemästä”. Toisto: `run.py fy7-11 '[{"set":{"aine":"vesi","A":70,"a1":20}}]'` → `ulos 0`. | P0 (väärä sana) | ”takaisin prismaan”; oma teksti, kun k = 0: ”Mikään väri ei pääse ulos …” | Oma lasku: 1,3315·sin(70° − 14,9°) = 1,09 > 1 ja 1,3431·sin(70° − 14,8°) = 1,10 > 1. Kaikki värit, ei osa; aine on vettä | vesi 70°/20°: lukemassa ei ole ”lasiin” eikä ”Osa” | `lang/en.json:2524`, `lang/fi-easy.json:2503` |
| `sim.js:147`: kokonaisheijastunut säde piirretään aina 60 px pitkänä, joten se menee prisman kannan läpi ulos taittumatta. Toisto: A 70°, α₁ 20° kruunulasi (38 px kannan ali), vesi 70°/20° (28 px), kruunulasi 65°/20° (15 px; kulma normaalista 5,6°, taittuneena olisi 8,4°). | P1 | Katkaise säde kantaan (`meet(Q, refl, B1, B2)`) | Teksti sanoo valon palaavan prismaan, kuva näyttää sen tulevan ulos | A 70°, α₁ 20°: säteen loppu y ≤ kannan y | – |
| `sim.js:162` ja nimiö ”400 nm”: valkoinen säde kulkee väriasteikon ja nimiön ”400 nm” yli, kun α₁ = 80° ja A = 60° (kokeen 2 pyydetty mittauspiste). Toisto: `run.py fy7-11 '[{"set":{"a1":80},"shot":"80"}]'`. | P1 | Asteikko oikeaan alakulmaan tai prisman alle | Nimiö on osittain lukukelvoton; nimiöiden törmäystesti ei tunne säteitä | kuva | – |
| Epävarma: flinttilasin violetti n = 1,6499 on sovituksen ekstrapolaatio. SCHOTT F2:n Sellmeier-kertoimilla (muistista, tarkista datalehdestä) 404,7 nm: 1,6506, jolloin Δδ = 4,00° eikä 3,92°. Luvun tehtävissä käytetään arvoa 1,6498. | epävarma | Sovita myös 405 nm:n arvoon, tai kerro mallilaatikossa, että flintin violetti on arvio | Neljästä desimaalista kaksi viimeistä eivät ole luotettavia | – | Mallivastauksen ”3,9°” ja tehtävien 1,6498 samalla |

**Inventaario:** ohjaimet A (30–70°), α₁ (20–80°), aine · lukemat δ_p, δ_v, Δδ, n_p, n_v · kuvaaja ei · vienti: Kopioi taulukko; `export` ei · mallilaatikko on; puuttuu: flintin arvojen alkuperä · testit 18; ei testata: varjostimen värit, kokonaisheijastuksen teksti ja säteen pituus.

### fy7-12 Kokonaisheijastuminen ja valokuitu
**Tarkistettu:** Oma / simulaatio: θ 10°, n₂ 1,46 α 83,262 / 83,262°, α_r 80,570 / 80,57°; θ 60°, n₂ 1,47 α 54,186 / 54,1862°, α_r 83,336 / 83,3357°; θ 30°, n₂ 1,00 α 70,255 / 70,2548°, α_r 42,507 / 42,5066°. Raja 14° pysyy (80,592 > 80,570), 15° vuotaa (79,928), laskettu raja 14,03°. Kaikki kokeiden luvut täsmäävät. Kävin läpi kaikki 61 × 48 tilaa: missään α ja α_r eivät pyöristy samaksi, joten lukemien ”>” ja ”<” pitävät aina. Kuvissa säteet, normaali ja kaari vastaavat lukemia. Kulkuaika 5,743 ms ja rajakulma 69,98° oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Epävarma: θ = 0° (kokeen 1 alkuarvo) antaa ”Tulokulma seinään α = 90,00°”, vaikka säde kulkee akselia pitkin eikä osu seinään (`simState.hits = 0`, kuvassa ei α:aa). `assets/sims/fy7/fy7-12/sim.js:19`. Ennusteen 1 kolmas palaute sanoo samoin ”akselin suuntainen valo osuu seinään lähes 90°:n tulokulmassa”. | P1, epävarma | Palautteeseen ”lähes akselin suuntainen”; lukemaan θ = 0:lla ”säde ei osu seinään” | 90° on raja-arvo, joten luku ei ole väärä, vain osuma puuttuu | – | Opettajan ratkaistava, kannattaako |

**Inventaario:** ohjaimet θ (0–60°), n₂ (1,00–1,47) · lukemat α, α_r, θ₁, pysyykö · kuvaaja ei · vienti: Kopioi taulukko; `export` ei · mallilaatikko on, kattava (himmeneminen nimetään havainnollistukseksi) · testit 22; ei testata: vuotavan säteen suuntaa β.

### fy7-13 Valon interferenssi ja diffraktio
**Tarkistettu:** Oma / simulaatio: N 300, 650 nm, L 1 m θ₁ 11,2447 / 11,2447°, x₁ 19,882 / 19,8817 cm, 11 maksimia; N 1000 θ₁ 40,5416 / 40,5416°, x₁ 85,534 / 85,5337 cm; N 600, 532 nm 18,6146 / 18,6146°. L 0,5 ja 2 m: x₁ 9,94 ja 39,76 cm. Kaikki kokeiden luvut täsmäävät. Esimerkkimittaus 532,7 nm, rajat 529,7–535,7 nm; k = 1: 530,9 nm (526,0–535,9), oikein. Yhden raon ensimmäinen minimi: b 2 µm 34,37 / 34,3656 cm. Kuva mittakaavassa, täplät asteikolla oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-13/sim.js:80`, `lang/fi.json:2710`, `lang/fi-easy.json:2583` (`r_2_none`): lukema ”maksimia ei synny, koska 2λ > d”, vaikka 2λ = d. Toisto: `run.py fy7-13 '[{"set":{"N":1000,"lambda":500}},{"set":{"N":800,"lambda":625}}]'`. | P0 (väärä väite) | ”koska 2λ ≥ d” (calc-laatikon ehto kλ < d on jo oikein) | N 1000, λ 500 nm: 2·500 = 1000 nm = d. N 800, λ 625 nm: 1250 nm = d. Silloin sin θ = 1 eli θ = 90°, eikä maksimi osu varjostimelle | N 1000, λ 500: lukemassa ≥ | `lang/en.json:2573` |
| `sim.js:80` ja intensiteettikäyrä kahden raon tilassa: lukema antaa kertaluvun 2 paikaksi 31,5 cm, mutta kuvaajan huippu on 28,1 cm:ssä. Toisto: `run.py fy7-13 '[{"set":{"raot":"kaksi","d":9,"b":4,"L":2,"lambda":700},"shot":"kaksi2"}]'`. k = 1: 15,6 / 14,5 cm. Tilan oletusarvoilla ero on pieni (6,51 / 6,43 ja 13,11 / 12,92 cm). | P1 | Mallilaatikkoon lause: leveällä raolla yhden raon diffraktio siirtää huippuja vähän keskelle päin, ja lukemat ovat suuntia d sin θ = kλ | Oma lasku I = sinc²·cos²: 31,5 cm:ssä I = 0,015 ja huipussa (28,1 cm) 0,036. Lukema ja kuvaaja näyttävät eri paikan | – | Teksti opettajalle |
| `sim.js:83`: yhden raon tilassa lukemariviä ei ole lainkaan (`display: none`), vaikka howto lupaa lukemat ja `simState.xMin1` on laskettu. Toisto: `{"set":{"raot":"yksi"}}` → lukemat tyhjä. Kahden ja yhden raon tiloille ei ole koetta. | P1 | Lukema ”Ensimmäinen tumma kohta x = … cm” (arvo on jo valmiina), kun λ < b | Ainoa tila näissä kahdeksassa simulaatiossa ilman lukemia; raon leveyden vaikutus jää silmämääräiseksi | yksi rako, b 2 µm: lukemassa 34,4 cm | Voi olla tarkoituksellista (oppimäärän raja), opettaja päättää |

**Inventaario:** ohjaimet raot, N, λ, L, d, b (näkyvät tilan mukaan) · lukemat d, θ₁, x₁, θ₂, x₂, maksimien määrä · kuvaaja: suhteellinen intensiteetti (raot), ei lukuasteikkoa · vienti: Kopioi taulukko; `export` ei · mallilaatikko on; puuttuu verhokäyrän vaikutus huippuihin · testit 45; ei testata: kahden ja yhden raon tiloja ollenkaan.
**Ehdotus (P2), avoin tehtävä:** perustelu: tilat ovat valmiina, mutta mikään tehtävä ei käytä niitä, ja käsitekysymys 1 kysyy juuri tätä.

*Tehtävä: Kuinka leveälle kapea rako levittää valon?* Valitse *Raot: yksi rako*. Suunnittele itse koe, jolla selvität, miten raon leveys $b$ vaikuttaa keskimmäisen valoalueen leveyteen. Kerro, mitä pidät vakiona. Lue kuvaajasta ja varjostimen asteikolta ensimmäisen tumman kohdan etäisyys $x$ keskeltä vähintään kolmella raon leveydellä. Puolittuuko valoalue, kun rako levenee kaksinkertaiseksi? Mitä kuvaaja jättää kertomatta valon määrästä?

*Mallivastaus:* Pidän vakiona aallonpituuden $650\,\text{nm}$ ja etäisyyden $L = 1{,}00\,\text{m}$. Ensimmäinen tumma kohta on noin $85\,\text{cm}$:n päässä keskeltä, kun $b = 1{,}0\,\mu\text{m}$, noin $34\,\text{cm}$:n päässä, kun $b = 2{,}0\,\mu\text{m}$, ja noin $16\,\text{cm}$:n päässä, kun $b = 4{,}0\,\mu\text{m}$. Kapeampi rako levittää valon laajemmalle. Kun rako levenee arvosta $2{,}0\,\mu\text{m}$ arvoon $4{,}0\,\mu\text{m}$, valoalue kapenee suunnilleen puoleen ($34 : 16 \approx 2{,}1$), mutta arvosta $1{,}0\,\mu\text{m}$ arvoon $2{,}0\,\mu\text{m}$ enemmän ($85 : 34 = 2{,}5$). Leveys varjostimella ei siis ole tarkasti kääntäen verrannollinen raon leveyteen, koska suurilla kulmilla $x = L\tan\theta$ kasvaa nopeammin kuin $\sin\theta$. Kuvaaja näyttää intensiteetin suhteessa kuvion suurimpaan arvoon, joten siitä ei näe, että kapeasta raosta pääsee vähemmän valoa ja kuvio on himmeämpi. Arvot on luettu mallin kuvaajasta, eivätkä ne ole mittauksia.
(Ajetut arvot `xMin1`: 85,53; 34,37; 16,47 cm.)

### fy7-14 Ohuen kalvon interferenssi
**Tarkistettu:** Yhden kerroksen tarkka kaava, oma / simulaatio: saippua 103 nm 7,7110 / 7,71102 %; 20 nm 0,7426 / 0,742554 %; 207 nm 1,0·10⁻⁴ / 1,048·10⁻⁴ %; pinnoite 0 nm 4,2580 / 4,258 %; 100 nm 1,2602 / 1,26018 %; 199 nm 4,2579 / 4,25794 %. Koe 3 (200 nm): 5,83 % (400 nm), 0 % (532 nm), 3,77 % (700 nm), täsmää. Aaltokuvat (käännös, vaihe, summa), R(λ)-käyrä, piste ja väri vastaavat lukemia. Öljykalvo 204,1 nm ja 443,3 nm oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-14/sim.js:44, 47, 73`: paljas lasi (pinnoite, d = 0, kokeen 2 alkutila) näyttää ”Ei pinnoitetta: paljas lasi” ja samalla ”Aallon kääntäviä heijastuksia: 2”. Kuvassa on ohut kerros ”pinnoite, n = 1,38”, kaksi ½λ-merkkiä ja kaksi heijastunutta aaltoa. Toisto: `run.py fy7-14 '[{"set":{"tilanne":"pinnoite","d":0},"shot":"p0"}]'`. | P0 (väärä luku) | Tilassa `paljas`: kääntäviä heijastuksia 1, yksi säde ja aalto, nimiö ”ilma–lasi” | Paljaalla lasilla on yksi pinta ja yksi heijastus: R = (0,52 : 2,52)² = 4,26 %. Heijastuksia on yksi, ja se kääntää aallon | pinnoite, d = 0: lukemassa kääntäviä 1 | R on oikein, joten kokeen taulukko ei muutu |

**Inventaario:** ohjaimet tilanne, d (0–1000 nm), λ (400–700 nm) · lukemat vaihe, 2nd, 2nd : λ, käännökset, R · kuvaaja R (%) – λ (nm) · vienti: Kopioi taulukko; `export` ei · mallilaatikko on, kattava · testit 33; ei testata: käännösten määrää paljaalla lasilla.

### fy7-15 Valon polarisaatio
**Tarkistettu:** I₁ = I₀/2 ja Malusin laki, oma / simulaatio: 30° 37,5 / 37,5 %; 15° 46,651 / 46,6506 %; 90° 0 / 1,9·10⁻³¹ %; θ₁ 10°, θ₃ 170° (väli 20°) 44,151 / 44,1511 %; kolme kalvoa 0/45/90° 12,5 / 12,5 %, 0/30/90° 9,375 / 9,375 %. Kaikki ennusteiden, kokeiden ja mallivastausten luvut täsmäävät. Mittausaineiston suora omalla sovituksella A = 360,72 lx, ΔA = 2,37 lx, B = 14,64 lx, kuten tekstissä. Näkymien nuolet, katkoviivat ja prosentit vastaavat lukemia.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-15/sim.js:123` ja howto `content/fi/FY7/fy7-15/inquiry.json:143` (”Ruskea aalto … sen leveys kuvaa sähkökentän amplitudia”): vaakasuunnassa (90°) aalto litistyy suoraksi viivaksi säteen päälle, joten sama kuva syntyy kaikilla amplitudeilla. Toisto: `run.py fy7-15 '[{"set":{"theta1":90,"theta3":90},"shot":"vaaka"},{"set":{"n":"3","theta1":0,"theta2":45,"theta3":90},"shot":"kolme"}]'`: 50,0 % ja 12,5 % näyttävät samalta. Kokeessa 3 θ₃ on aina 90°. | P1 | Howtoon: ”Vaakasuuntainen värähtely näkyy sivulta viivana; katso amplitudi alhaalta ympyröistä”, tai loivempi projektio, jossa vaakasuunta saa myös pystykomponentin | `uy = −cos 90° = 0`, joten siirtymä on vain säteen suuntainen | – | Teksti tai kuvapari opettajalle |

**Inventaario:** ohjaimet määrä, θ₁, θ₂, θ₃ (0–180°, 5°); θ₂ säätyy myös kahdella kalvolla, merkitty ”(pois)” · lukemat I₁, I₂, I₃, välinen kulma, cos² · kuvaaja ei · vienti: Kopioi taulukko; `export` ei · mallilaatikko on, kattava · testit 26; ei testata: kuvan amplitudeja.

### fy7-16 Soveltava luku: langaton lataus
**Tarkistettu:** Kahden samankeskisen silmukan vuo elliptisillä integraaleilla (scipy) ja e₀ = N₂·2πf·Φ₀. Oma / simulaatio: z 3 mm, R₁ 20 mm Φ₀ 0,50062 / 0,500621 µWb, e₀ 4,4037 / 4,4037 V; z 40 mm 0,24957 / 0,249573 V; z 20 mm, R₁ 40 mm 1,2293 / 1,22927 V; z 20 mm, R₁ 10 mm 0,28468 / 0,284683 V. Kaikki tekstien luvut täsmäävät (19,7 %; puolet noin 9 mm:ssä: 48,9 %; paras säde 35–36 mm; ratkaisun 6 mm: 2,95 V). Oikean käden sääntö: virta oikealla sisään, vasemmalla ulos → kenttä keskellä ylös, oikein. Viivamäärät 6 ja 1 oikein. B₀ 0,775 mT, kuitu 25,1 %, energialisä 47,3 % oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy7/fy7-16/sim.js:39, 41`: suurilla lähetinkäämeillä (R₁ 35 ja 40 mm) uloin kenttäviiva taittuu kuvassa jyrkästi kulmaksi ja jatkuu 70 mm:n ympyrän kaarta. Toisto: `run.py fy7-16 '[{"set":{"z":20,"R1":40},"shot":"r40"},{"set":{"R1":35},"shot":"r35"}]'`: kulma kohdassa x ≈ 314, y ≈ 62 px ja peilikuva x ≈ 42. Koe 2 pyytää katsomaan, ”miltä kenttäviivat näyttävät suurella käämillä”. | P0 (kuva) | Hakurajan `hi` kasvatus (esim. 200 mm) tai viivan katkaisu rajalla sen sijaan, että raja lisätään pisteeksi | Viivan pitäisi olla vakiovuon käyrä. Oma lasku piirretyissä pisteissä (R₁ 40 mm): vuo on 1,14; 1,32 ja 1,50 kertaa viivan oma arvo. Kenttäviivassa ei voi olla kulmaa tyhjässä tilassa | jokaisella R₁ jokaisen näkyvän pisteen vuo = viivan vuo (±1 %) | Lukemat eivät muutu |
| `sim.js:121`: vihreä nuolenkärki leijuu käämin keskellä ilman viivaa (kaikki tilat), eikä howto kerro, mitä se tarkoittaa. Varsinaisissa kenttäviivoissa ei ole suuntanuolia. | P1 | Nuolenkärjet viivoille (esim. sisimpään vastaanottimen läpi kulkevaan) tai lyhyt viiva akselille ja lause howtoon | Koodin kommentti puhuu akselin viivasta, mutta sitä ei piirretä; nuoli on irti kentästä | – | Kuvapari opettajalle |

**Inventaario:** ohjaimet z (3–40 mm), R₁ (10–40 mm, 5 mm) · lukemat Φ₀, e₀, osuus (piilossa kokeessa 1 tarkoituksella) · kuvaaja e₀ (V) – z (mm) · vienti: Kopioi taulukko; `export` ei · mallilaatikko on, kattava · testit 21; ei testata: kenttäviivojen muotoa.
**Ehdotus (P2), aineiston analyysi ja mallin rajat:** perustelu: jännite näyttää kahdella viimeisellä pisteellä noudattavan 1/z²-lakia, vaikka se ei pidä; tämä on aito ansa juuri tässä aineistossa.

*Tehtävä: Kelpaako yksinkertainen laki?* Opiskelija ehdottaa: ”Vastaanotinkäämin jännite on kääntäen verrannollinen etäisyyden neliöön.” Lähetinkäämin säde on $20\,\text{mm}$. a) Kirjaa $e_0$ etäisyyksillä $3$, $10$, $20$, $30$ ja $40\,\text{mm}$ ja laske joka rivillä tulo $e_0 z^2$. b) Miksi pelkät kaksi viimeistä riviä johtaisivat harhaan? c) Toista koe säteellä $10\,\text{mm}$ etäisyyksillä $10$–$40\,\text{mm}$. Mitä päättelet opiskelijan laista? d) Mitä mallin oletuksia pitäisi muuttaa, jotta tulos vastaisi oikeaa puhelinta?

*Mallivastaus:* a) Jännitteet ovat $4{,}404\,\text{V}$, $1{,}957\,\text{V}$, $0{,}869\,\text{V}$, $0{,}445\,\text{V}$ ja $0{,}250\,\text{V}$. Tulot $e_0 z^2$ ovat $39{,}6$, $196$, $348$, $401$ ja $400\,\text{V}\cdot\text{mm}^2$. Jos laki pätisi, tulo olisi sama joka rivillä, mutta se kymmenkertaistuu. b) Riveillä $30\,\text{mm}$ ja $40\,\text{mm}$ tulo on lähes sama, joten niistä yksin laki näyttäisi pätevän. Kaksi pistettä ei riitä lain osoittamiseen. c) Säteellä $10\,\text{mm}$ jännitteet ovat $0{,}615\,\text{V}$, $0{,}285\,\text{V}$, $0{,}138\,\text{V}$ ja $0{,}073\,\text{V}$, ja tulot ovat $61{,}5$, $114$, $124$ ja $117\,\text{V}\cdot\text{mm}^2$. Tulo ensin kasvaa ja sitten pienenee, joten laki ei päde. Lähellä käämiä jännite pienenee hitaammin ja kauempana nopeammin kuin $1 : z^2$. d) Mallissa vastaanottimessa ei kulje virtaa, lähettimen virta pysyy samana ja ferriittilevyt puuttuvat. Oikeassa puhelimessa ferriitti ohjaa vuota ja latausvirta muuttaa kenttää, joten luvut olisivat erilaiset. Arvot ovat mallin laskemia, eivät mittauksia.
(Opettajalle: oma lasku säteellä 20 mm liu'un alueen ulkopuolella: tulo e₀z² pienenee 100 mm:ssä noin arvoon 248 V·mm², koska kaukana e₀ ∝ 1/z³.)

## Kysymykset opettajalle

1. fy7-13: lisätäänkö yhden raon tilaan lukema ensimmäisen tumman kohdan paikasta (arvo on jo laskettu), vai onko lukeman puute tarkoituksellinen?
2. fy7-7: saako jännitekuvaajan asteikko vaihtua (±8 V / ±20 V), jotta huippu näkyy kokeessa 1?
3. fy7-15: riittääkö käyttöohjeen lause siitä, että vaakasuuntainen värähtely näkyy viivana, vai muutetaanko kuvaa?
4. Otetaanko tehtäväehdotukset käyttöön: fy7-1, fy7-3, fy7-8, fy7-13, fy7-16?
