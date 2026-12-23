# Voimanuolet: tarkistus 23.12.2026 (B 815, rajaus B 820 tapa A)

Opettaja (B 815, sanatarkasti): "Huom voimia ei piirretä irti kappaleista". Koordinaattorin välittämä rajaus (B 820, tapa A):
työntö-, paine- ja vastusvoiman nuoli saa tulla ulkopuolelta, kun **kärki koskettaa** kappaletta, ja ΣF saa olla kappaleen
vieressä. Listalla on siis vain nuolet, jotka eivät kosketa kappaletta lainkaan (**selvät**), sekä nuolet, joita voi luulla
voimiksi, ja epäselvät tapaukset (**rajatapaukset**). Vain tarkistus: kuvia, sivuja, skriptejä tai testejä ei muutettu.

**Yhteensä:** selviä 33 sivukuvaa (10 irti selvästi, 23 pikselirakoa) ja 6 simulaatiota (5 irti selvästi,
1 pikselirako); rajatapauksia 9 sivukuvaa ja 2 simulaatiota.

Kontaktiarkit: [arkki-selvat-1.png](arkki-selvat-1.png), [arkki-selvat-2.png](arkki-selvat-2.png), [arkki-selvat-3.png](arkki-selvat-3.png), [arkki-selvat-4.png](arkki-selvat-4.png), [arkki-rajatapaukset-1.png](arkki-rajatapaukset-1.png). Arkin ruudun tunnus on sama kuin taulukon #. Pikselirako ei
aina näy arkin koossa.

## Selvät virheet: sivukuvat

| # | kurssi | kuva / simulaatio | sivu | WebP | koko | mikä vialla | ehdotettu korjaus |
|---|---|---|---|---|---|---|---|
| S1 | FY1 | interactions | fy1-1.html | kyllä | pikselirako | gravitaatio- ja sähkömagneettisen paneelin kolmen voimanuolen häntä jää noin 2 yksikköä irti Maasta, ytimestä ja elektronista (nuolet on maalattu WebP-kuvaan). | Tiedostossa lessons/FY1/fy1-1/figures.py, interactions(): hännät kappaleen reunaan (ex-13 → ex-10, ex-14 → ex-11, nx+21 → nx+18) ja pics/fy1/fy1-1-interactions.webp tehdään uudestaan. |
| S2 | FY3 | system | fy3-3.html | kyllä | irti selvästi | kaksi painenuolta (p) leijuu kaasussa rajapinnan alla eikä koske mäntään, jota paine työntää (kärki y=158, männän alapinta y=150). | Siirrä nuolet niin, että kärki koskee männän alapintaa (f.arrow(x, 170, x, 151, ...) funktiossa system(), fysiikkalabra/lessons/FY3/fy3-3/figures.py, p-nimiön paikka tarkistaen) ja uusi WebP fy3-3-system. |
| S3 | FY3 | pressure-area | fy3-4.html, fy9-kaasut-pankki.html | kyllä | pikselirako | molemmat voimanuolet F (työntö tiileen) päättyvät juuri tiilen yläpinnan yläpuolelle, kärki ei koske. | Muuta kärki top - 3 -> top - 1 funktiossa pressure_area(), fysiikkalabra/lessons/FY3/fy3-4/figures.py, ja uusi WebP fy3-4-pressure-area. |
| S4 | FY5 | ovi | fy5-1.html, fy9-ympyraliike-pankki.html | ei | pikselirako | Oven pään suuntaisen voiman F3 kärki jää 6 yksikköä irti oven päästä. | Muuta lessons/FY5/fy5-1/figures.py:n door_hinge_view()-funktiossa F3:n kärjeksi (hinge[0] + D, 250) ja häntä vastaavasti. |
| S5 | FY5 | fy5-5/pick-equal | fy5-5.html | ei | irti selvästi | Maahan vaikuttavan voiman F2 häntä ei kosketa Maan ympyrää (rako noin 7 yksikköä 400:sta). | Siirrä lessons/FY5/fy5-5/figures.py:n _pick_pair-funktiossa F2:n häntä Maan ympyrään (x=147 -> noin 139, kun y=90) tai siirrä nuoli keskikorkeudelle alkamaan x=147, y=120 (Maa-teksti väistäen). |
| S6 | FY5 | fy5-5/pick-large | fy5-5.html | ei | irti selvästi | Maahan vaikuttavan voiman F2 häntä ei kosketa Maan ympyrää (rako noin 7 yksikköä 400:sta). | Siirrä lessons/FY5/fy5-5/figures.py:n _pick_pair-funktiossa F2:n häntä Maan ympyrään (x=147 -> noin 139, kun y=90) tai siirrä nuoli keskikorkeudelle alkamaan x=147, y=120 (Maa-teksti väistäen). |
| S7 | FY5 | fy5-5/pick-small | fy5-5.html | ei | irti selvästi | Maahan vaikuttavan voiman F2 häntä ei kosketa Maan ympyrää (rako noin 7 yksikköä 400:sta). | Siirrä lessons/FY5/fy5-5/figures.py:n _pick_pair-funktiossa F2:n häntä Maan ympyrään (x=147 -> noin 139, kun y=90) tai siirrä nuoli keskikorkeudelle alkamaan x=147, y=120 (Maa-teksti väistäen). |
| S8 | FY5 | pari | fy5-8.html | kyllä | pikselirako | Käteen vaikuttavan jousen voiman F häntä jää noin 3 yksikköä irti kädestä. | Muuta lessons/FY5/fy5-8/figures.py:n pari()-funktiossa F:n häntä kohdasta x=462 kohtaan x=466 (ja kärki 376) ja uusi WebP-peruskuva. |
| S9 | FY5 | jousi | fy5-9.html | kyllä | irti selvästi | Jousivoiman F nuolet (ääriasennot x = A ja x = −A) leijuvat kappaleen yläpuolella (14 yksikköä) eivätkä kosketa sitä. | Piirrä lessons/FY5/fy5-9/figures.py:n spring()-funktiossa F alkamaan kappaleesta (häntä kappaleen keskipisteessä tai yläpinnalla, y=top eikä top−14), a saa jäädä erilleen, ja uusi WebP-peruskuva. |
| S10 | FY6 | coulomb | fy6-10.html | kyllä | pikselirako | Kaikkien neljän voimanuolen hännän ja varauspallon reunan väliin jää hiusrako (häntä x±26, säde 24). | Aloita nuolet pallon reunasta tai keskipisteestä (x±24 tai pienempi) funktiossa coulomb, fysiikkalabra/lessons/FY6/fy6-10/figures.py. |
| S11 | FY6 | fy6-10/opt-half | fy6-10.html | ei | pikselirako | Punaisten voimanuolten F (ja harmaiden vertailunuolten F0) häntä jää noin 3 yksikön päähän pallon reunasta. | Muuta hännän alkukohta ra + 4 arvoksi ra (nuolen pituus ennallaan) funktiossa _opt_dist, fysiikkalabra/lessons/FY6/fy6-10/figures.py. |
| S12 | FY6 | fy6-10/opt-quarter | fy6-10.html | ei | pikselirako | Punaisten voimanuolten F (ja harmaiden vertailunuolten F0) häntä jää noin 3 yksikön päähän pallon reunasta. | Muuta hännän alkukohta ra + 4 arvoksi ra (nuolen pituus ennallaan) funktiossa _opt_dist, fysiikkalabra/lessons/FY6/fy6-10/figures.py. |
| S13 | FY6 | fy6-10/opt-same | fy6-10.html | ei | pikselirako | Punaisten voimanuolten F (ja harmaiden vertailunuolten F0) häntä jää noin 3 yksikön päähän pallon reunasta. | Muuta hännän alkukohta ra + 4 arvoksi ra (nuolen pituus ennallaan) funktiossa _opt_dist, fysiikkalabra/lessons/FY6/fy6-10/figures.py. |
| S14 | FY6 | fy6-10/opt-slight | fy6-10.html | ei | pikselirako | Punaisten voimanuolten F (ja harmaiden vertailunuolten F0) häntä jää noin 3 yksikön päähän pallon reunasta. | Muuta hännän alkukohta ra + 4 arvoksi ra (nuolen pituus ennallaan) funktiossa _opt_dist, fysiikkalabra/lessons/FY6/fy6-10/figures.py. |
| S15 | FY6 | influenssi | fy6-10.html | kyllä | irti selvästi | Molemmat punaiset voimanuolet F leijuvat metallipallon ja ilmapallon yläpuolella. | Aloita nuolet kappaleesta (pallon keskipisteestä (214, 151) vasemmalle ja ilmapallon (394, 176) keskeltä tai reunasta oikealle) tiedostossa fysiikkalabra/lessons/FY6/fy6-10/figures.py (influenssi). |
| S16 | FY6 | kentta | fy6-10.html | kyllä | irti selvästi | Kummankin paneelin voimanuoli F on piirretty testivarauksen yläpuolelle (24 yksikköä) eikä kosketa sitä. | Aloita nuoli testivarauksesta (tx, cy) kenttäviivan suuntaan funktiossa kentta, fysiikkalabra/lessons/FY6/fy6-10/figures.py. |
| S17 | FY6 | electron | fy6-11.html | kyllä | pikselirako | Voimanuoli F alkaa hieman elektronin yläpuolelta eikä kosketa sitä. | Aloita F-nuoli elektronin reunasta tai sisältä (esim. ye - 8) funktiossa, joka piirtää electron-kuvan, fysiikkalabra/lessons/FY6/fy6-11/figures.py (sama siirto a-nuolelle pitää parin yhtenäisenä). |
| S18 | FY6 | fy6-11/opt-both-down | fy6-11.html | ei | pikselirako | Voimanuolen F häntä jää noin 3 yksikön päähän elektronin reunasta. | Muuta nuolen alku cy + s * 18 arvoksi cy + s * 14 (kärki ennallaan) funktiossa _opt_electron, fysiikkalabra/lessons/FY6/fy6-11/figures.py. |
| S19 | FY6 | fy6-11/opt-both-up | fy6-11.html | ei | pikselirako | Voimanuolen F häntä jää noin 3 yksikön päähän elektronin reunasta. | Muuta nuolen alku cy + s * 18 arvoksi cy + s * 14 (kärki ennallaan) funktiossa _opt_electron, fysiikkalabra/lessons/FY6/fy6-11/figures.py. |
| S20 | FY6 | fy6-11/opt-e-down-f-up | fy6-11.html | ei | pikselirako | Voimanuolen F häntä jää noin 3 yksikön päähän elektronin reunasta. | Muuta nuolen alku cy + s * 18 arvoksi cy + s * 14 (kärki ennallaan) funktiossa _opt_electron, fysiikkalabra/lessons/FY6/fy6-11/figures.py. |
| S21 | FY6 | test | fy6-11.html | kyllä | pikselirako | Kummankin testivarauksen voimanuolen häntä jää noin yhden yksikön päähän varauksen reunasta. | Muuta px + 14 ja px - 14 arvoiksi px ± 12 tai pienemmiksi funktiossa testivaraus, fysiikkalabra/lessons/FY6/fy6-11/figures.py. |
| S22 | FY6 | work | fy6-11.html | kyllä | pikselirako | Voimanuolen F = qE häntä jää noin yhden yksikön päähän varauksen q reunasta. | Muuta nuolen alku top + 44 arvoksi top + 42 tai pienemmäksi funktiossa tyo, fysiikkalabra/lessons/FY6/fy6-11/figures.py. |
| S23 | FY6 | kentta | fy6-12.html | kyllä | pikselirako | Voimanuolten mg ja qE häntä jää noin 1–2 yksikön päähän pallon ja varauksen reunasta. | Aloita nuolet y = 108 (mg) ja y = 103 (qE) tai keskipisteistä funktiossa, joka piirtää fy612-kentta-kuvan, fysiikkalabra/lessons/FY6/fy6-12/figures.py. |
| S24 | FY7 | speaker | fy7-4.html | kyllä | irti selvästi | kumpikin voimanuoli F leijuu raossa irti puhekelasta ja sen rungosta. | Aloita F-nuolet kelasta (y = 143 ja 217 rungon päällä tai virtamerkin reunasta) tiedostossa lessons/FY7/fy7-4/figures.py, speaker(). |
| S25 | FY7 | swing | fy7-4.html | kyllä | pikselirako | vasemman paneelin voimanuolen F häntä (x=140) ei yllä johtimen ympyrään (reuna noin x=143). | Muuta hännän x arvoon 144 (f.arrow(144, 180, 98, 180, ...)) tiedostossa lessons/FY7/fy7-4/figures.py, swing(). |
| S26 | FY7 | rod | fy7-5.html | kyllä | pikselirako | F_s:n ja F_m:n hännät (y=168 ja 192) eivät yllä elektroniin (säde 9, keskipiste y=180); lisäksi tangon päiden +/- näkyvät kahdentuneina. | Aloita nuolet ympyrän reunasta (y = 171 ja 189) ja korjaa +/- -merkkien kahdentuminen (WebP-peruskuva ja SVG-päällyste) tiedostossa lessons/FY7/fy7-5/figures.py, rod(). |
| S27 | FY7 | ring | fy7-6.html | kyllä | irti selvästi | kummassakin paneelissa voimanuoli F on magneetin alapuolella eikä kosketa magneettia. | Aloita F-nuoli magneetista (esim. y = my + 0,8*mh magneetin sisällä, v-nuoli pysyy erillään) tiedostossa lessons/FY7/fy7-6/figures.py, lenz_ring(). |
| S28 | FY7 | tube | fy7-6.html | kyllä | irti selvästi | G ja F_j alkavat putken ulkopuolelta magneetin vierestä eivätkä kosketa magneettia. | Siirrä G:n ja F_j:n häntä magneettiin (x = cx:n tuntumaan, ylä- ja alareunaan) ja väistä B_ind-nuolet tiedostossa lessons/FY7/fy7-6/figures.py, tube(). |
| S29 | FY9 | kartta | fy9-kaasut.html | ei | pikselirako | paine-kortin (p = F/A) oranssin voimanuolen F kärki jää noin 1 px irti levyn yläpinnasta. | lessons/units/fy9-kaasut/figures.py _ka_paine(): iarr(f, 32, 8, 32, 37) -> kärki y = 39. |
| S30 | FY9 | kartta-2 | fy9-kaasut.html | ei | pikselirako | paine-kortin (p = F/A) oranssin voimanuolen F kärki jää noin 1 px irti levyn yläpinnasta. | lessons/units/fy9-kaasut/figures.py _ka_paine(): iarr(f, 32, 8, 32, 37) -> kärki y = 39. |
| S31 | FY9 | kartta-3 | fy9-kaasut.html | ei | pikselirako | paine-kortin (p = F/A) oranssin voimanuolen F kärki jää noin 1 px irti levyn yläpinnasta. | lessons/units/fy9-kaasut/figures.py _ka_paine(): iarr(f, 32, 8, 32, 37) -> kärki y = 39. |
| S32 | FY9 | levyt | fy9-sahkokentta.html | kyllä | pikselirako | protonin ja elektronin voimanuolet alkavat 1 yksikön (noin 1 px) irti hiukkasen reunaviivasta. | lessons/units/fy9-sahkokentta/figures.py levyt(): p[1] + 17 -> p[1] + 15 ja q[1] - 17 -> q[1] - 15, ja fy9-sahkokentta-levyt.webp uusitaan. |
| S33 | FY9 | geo | fy9-ympyraliike.html | kyllä | pikselirako | satelliittiin vaikuttavan gravitaatiovoiman F nuolen häntä alkaa noin 3 yksikköä (noin 2 px) satelliitin reunan alapuolelta. | lessons/units/fy9-ympyraliike/figures.py geo(): voimanuolen alku sx + 14*ux, sy + 14*uy -> 10 (reunan sisään) ja fy9-ympyraliike-geo.webp uusitaan. |

## Selvät virheet: simulaatiot

| # | kurssi | kuva / simulaatio | sivu | tiedosto | koko | mikä vialla | ehdotettu korjaus |
|---|---|---|---|---|---|---|---|
| SIM1 | FY3 | sim fy3-1 | fy3-1.html | lessons/FY3/fy3-1/sim.js r. ~119 | irti selvästi | G on punnuksen vieressä (Maassa ja Kuussa pelkkä pieni kolmio), ei ala punnuksesta. | G alkamaan punnuksen keskeltä alaspäin; vähimmäispituus niin, että varsi näkyy. |
| SIM2 | FY5 | sim fy5-5 | fy5-5.html | assets/sims/fy5/fy5-5/sim.js r. ~118 | irti selvästi | F1 ja F2 leijuvat kappaleiden yläpuolella, vain katkoviiva yhdistää. | Nuolet alkamaan m1:n ja m2:n keskeltä; a-nuolet saavat jäädä erilleen. |
| SIM3 | FY5 | sim fy5-9 | fy5-9.html | assets/sims/fy5/fy5-9/sim.js r. ~185 | irti selvästi | Jousi ja kappale: F on kappaleen yläpuolella. | F alkamaan kappaleesta keskikorkeudelta; v ja a ennallaan. |
| SIM4 | FY6 | sim fy6-10 | fy6-10.html | assets/sims/fy6/fy6-10/sim.js r. ~120 | irti selvästi | F21 ja F12 varausten yläpuolella (hylkivä ja vetävä). | Nuolet alkamaan varauksista. |
| SIM5 | FY6 | sim fy6-12 | fy6-12.html | assets/sims/fy6/fy6-12/sim.js r. 152 | pikselirako | F on hiukkasen vasemmalla puolella (häntä x = pxc − 15, säde pienempi): muutaman pikselin rako sivusuunnassa. | F alkamaan hiukkasen keskeltä tai alareunasta; v saa jäädä sivuun. |
| SIM6 | FY7 | sim fy7-6 | fy7-6.html | assets/sims/fy7/fy7-6/sim.js r. 150–154 | irti selvästi | G ja F_j putoavan magneetin vieressä, putken ulkopuolella. | Molemmat alkamaan magneetista (G alas, F_j ylös). |

## Rajatapaukset: sivukuvat

| # | kurssi | kuva / simulaatio | sivu | WebP | koko | mikä vialla | ehdotettu korjaus |
|---|---|---|---|---|---|---|---|
| R1 | FY1 | error-types | fy1-3.html | ei | – | Punainen Δt_sys-nuoli ei ole voima vaan systemaattisen virheen siirtymä aika-akselilla, mutta värinsä vuoksi se näyttää voimanuolelta. | Halutessa nuolen väri neutraaliksi tai mittaviivaksi tiedostossa lessons/FY1/fy1-3/figures.py. |
| R2 | FY3 | two-ways | fy3-5.html | kyllä | – | punaiset hiukkasten nopeusnuolet (ei voimia) näyttävät samanvärisinä voimanuolilta (oikea W-nuoli on energiansiirtoa, ei kirjattu). | Vaihda hiukkasten nopeusnuolet tummiksi (INK) funktion two_ways() apufunktiossa particles(), fysiikkalabra/lessons/FY3/fy3-5/figures.py, ja uusi WebP. |
| R3 | FY3 | work-sign | fy3-5.html | kyllä | – | leveät oranssit nimeämättömät nuolet (mäntään kohdistuva työntö tai männän liikesuunta, epäselvä) eivät kosketa mäntää: pieni rako kärjen (puristus) ja hännän (laajeneminen) kohdalla. | Jos nuolet tarkoittavat voimaa, vie kärki ja häntä mäntään kiinni funktiossa work_sign(), fysiikkalabra/lessons/FY3/fy3-5/figures.py, ja uusi WebP. |
| R4 | FY3 | particles | fy3-8.html | kyllä | – | punaiset (ja siniset) kaksipäiset värähtelynuolet leijuvat hiukkasten alla; ne eivät ole voimia, mutta punainen on sivustolla voiman väri. | Vaihda lämpimän rivin värähtelynuolet ei-punaisiksi (esim. oranssi HEAT tai INK) funktiossa particles(), fysiikkalabra/lessons/FY3/fy3-8/figures.py, ja uusi WebP. |
| R5 | FY4 | c17.4 (työntävä F, komponentit) | fy4-5.html | ei | – | Työntävän F:n komponentit F_x ja F_y (katkoviiva) lähtevät F:n hännästä eivätkä kosketa laatikkoa; itse F koskettaa kärjellään. | Piirrä komponentit vaikutuspisteestä (scripts/fbd.py FBD.component antaa nyt työntövoiman komponenteille hännän; muutos on jaettuun tiedostoon) tai jätä, koska F itse on sallittu. |
| R6 | FY4 | fy4-5/hissi-c | fy4-5.html | kyllä | – | Voimakuviossa on punainen nopeusnuoli v, joka näyttää voimalta (tahallinen väärä vastausvaihtoehto, "nopeus piirretty voimaksi"). | Jätetään ennalleen, ellei opettaja halua nuolta siniseksi (lessons/FY4/fy4-5/figures.py, hissi_c ja WebP-peruskuva). |
| R7 | FY4 | kimpoaminen | fy4-9.html | kyllä | – | Impulssivektori I on punainen erillinen nuoli liikemäärävektorikuviossa ja voi näyttää ilmassa leijuvalta voimalta. | Jätetään ennalleen tai vaihdetaan I:n väri muuksi kuin voiman punaiseksi (lessons/FY4/fy4-9/figures.py, kimpoaminen ja WebP-peruskuva). |
| R8 | FY5 | rakenteet | fy5-5.html | kyllä | – | Tihentymien ympärillä on irrallisia punaisia virtausnuolia, jotka eivät ole voimia mutta näyttävät voimanuolilta. | Vaihda lessons/FY5/fy5-5/figures.py:n rakenteet()-funktiossa nuolten väri FORCE muuhun kuin voiman väriin (esim. MUTED tai INK) ja uusi WebP-peruskuva. |
| R9 | FY8 | fuusio | fy8-11.html | kyllä | – | Sinisten, nimeämättömien nopeusnuolien yläpuolella lukee vain "hylkivät", joten nuolet voi lukea ydinten välisiksi voimiksi (vieläpä vetovoimiksi, koska ne osoittavat toisiaan kohti). | fysiikkalabra/lessons/FY8/fy8-11/figures.py fuusio(): nimeä nuolet v-vektoreiksi tai siirrä "hylkivät" pois nuolten välistä (esim. "varaukset hylkivät, nopeus suuri"). |

## Rajatapaukset: simulaatiot

| # | kurssi | kuva / simulaatio | sivu | tiedosto | koko | mikä vialla | ehdotettu korjaus |
|---|---|---|---|---|---|---|---|
| RSIM1 | FY3 | sim fy3-1 | fy3-1.html | lessons/FY3/fy3-1/sim.js | – | Jousivaa’an osoitin on pitkä punainen nuoli, joka näyttää voimalta. | Osoitin tummaksi viivaksi ilman kärkeä (samalla kun G korjataan). |
| RSIM2 | FY4 | sim fy4-5 | fy4-5.html | assets/sims/fy4/fy4-5/sim.js | – | Työnnettäessä komponentit F_x ja F_y lähtevät F:n hännästä irti laatikosta (F itse koskettaa). | Komponentit vaikutuspisteestä, tai jätetään (päätös sama kuin vastaavalla sivukuvalla). |

## Tarkistetut, ei kirjattu

- FY4: koordinaattorin aiemmin nimeämät sivukuvat (l3, l4, l5, l14, l17) ja simulaatiot: katsotuissa nuoli koskettaa
  kappaletta kärjellään tai hännällään tai on ΣF vieressä, eli sallittu rajauksen A mukaan.
- FY5: fy5-2/lankku, fy5-8/suunta ja fy5-2-, fy5-8-simulaatiot: kärki koskettaa. **fy5-2/hirsi** (N_A pyöristetyssä
  kulmassa): FY5-kalvotyöntekijä näkee raon, tarkistaja näki suurennettuna kosketuksen (koodissa enintään 1–3 yksikköä);
  jos se halutaan varmuudella kiinni, X(0.0)+1 hieman sisemmäs (lessons/FY5/fy5-2/figures.py).
- FY7: fy7-4 `wires` (koodissa noin 2 yksikön laskennallinen rako, renderöidyssä kuvassa nuolet koskettavat) ja `motor`.
  Sivuhuomio: fy7-4 `motor` ja fy7-5 `rod` -kuvissa +/− näkyy kahdentuneena.
- FY2: kasvihuonekuvien leveät punaiset säteilynuolet eivät näytä voimilta.

## Kattavuus

| kurssi | sivukuvia katsottu | joista WebP-pohjaisia | simulaatioita tarkistettu (piirtää voimia) | selviä: sivukuva | selviä: simulaatio | rajatapauksia |
|---|---|---|---|---|---|---|
| FY1 | 99 | 36 | 6 (0) | 1 | 0 | 1 |
| FY2 | 64 | 20 | 5 (0) | 0 | 0 | 0 |
| FY3 | 145 | 68 | 12 (3) | 2 | 1 | 4 |
| FY4 | 342 | 76 | 15 (9) | 0 | 0 | 4 |
| FY5 | 216 | 91 | 15 (7) | 6 | 2 | 1 |
| FY6 | 180 | 79 | 13 (3) | 14 | 2 | 0 |
| FY7 | 194 | 89 | 16 (3) | 5 | 1 | 0 |
| FY8 | 150 | 55 | 15 (0) | 0 | 0 | 1 |
| FY9 | 129 | 30 | 0 | 5 | 0 | 0 |
| FY10 | 105 | 62 | 0 | 0 | 0 | 0 |
| FY14 | 29 | 28 | 2 (1) | 0 | 0 | 0 |

Yhteensä 1653 erilaista sivukuvaa ja 102 simulaatiota.

**Menetelmä:** `build.py --all` (haaran kanta 96573a9d), jokaisen suomenkielisen FY-sivun (214 sivua: luvut, koe, Sovella,
rutiinit, yksiköt, tutkimukset) jokainen vähintään 150 × 80 yksikön SVG-kuva kuvakaapattiin sivulla näkyvänä (WebP-pohjat
mukana) kaikki avattavat osat auki, ja arkit katsottiin kurssi kerrallaan. Simulaatioista voimia piirtävät katsottiin
selaimessa.

**Mitä tämä ei kata:** pienemmät kuin 150 × 80 kuvat; en- ja fi-easy-sivut (samat kuvat); simulaatiot vain 1100 px:n
leveydellä eivätkä kaikissa säädinyhdistelmissä (fy14/photoelectric, transatlantic/space-timeline ja csi/kuvamittari vain
koodihaulla); hero-kuvat pääosin vain pienessä koossa; osa pienimmistä raoista (FY6 test, work, fy6-12 kentta) on päätelty
lähdekoodin koordinaateista.
