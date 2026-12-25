## FY7

| Luku | Otsikko | Varmoja virheitä | Todennäköisiä ongelmia | Laskettu uudelleen | Väärä näytetty lopputulos |
|---|---|---|---|---|---|
| /fy7-1 | Magneetit, magneettinen dipoli ja magneettikenttä | 4 | 14 | 3 esimerkkiä, 17 laskutehtävää | ei |
| /fy7-2 | Varatun hiukkasen liike sähkö- ja magneettikentässä | 4 | 11 | 3 esimerkkiä, 25 tehtävää, testitehtävät | ei (2-20:n monivalinnan avain kiistanalainen) |
| /fy7-3 | Virtajohtimen ja käämin magneettikenttä | 4 | 8 | 3 esimerkkiä, 24 tehtävää, testitehtävät | ei (3-9:n monivalinnan avain kiistanalainen) |
| /fy7-4 | Voima virtajohtimeen: sähkömoottori ja kaiutin | 1 | 8 | 3 esimerkkiä, 22 tehtävää, 4 testitehtävää | ei |
| /fy7-6 | Lenzin laki ja pyörrevirrat | 4 | 10 | 3 esimerkkiä, 16 laskutehtävää, monivalinnat | ei |
| /fy7-7 | Generaattori ja vaihtovirta | 5 | 9 | 3 esimerkkiä, 22 tehtävää, testitehtävä | ei |
| /fy7-8 | Muuntaja ja sähköenergian siirto | 6 | 10 | 3 esimerkkiä, 23 tehtävää, testitehtävät | ei |
| /fy7-9 | Sähkömagneettinen säteily ja mustan kappaleen spektri | 3 | 7 | 3 esimerkkiä, 26 tehtävää | ei |
| /fy7-10 | Valon heijastuminen ja taittuminen | 2 | 9 | 3 esimerkkiä, 23 tehtävää | ei (10-17:n monivalinnassa kaksi puolustettavaa vaihtoehtoa) |
| /fy7-11 | Dispersio: prisma ja sateenkaari | 3 | 11 | 3 esimerkkiä, 17 laskutehtävää | **kyllä: 11-17, näytetty 0,98°, tarkka arvo 0,97°** |
| /fy7-12 | Kokonaisheijastuminen ja valokuitu | 4 | 10 | 3 esimerkkiä, 24 tehtävää | ei numeerisia (12-19:n monivalinnan avain kiistanalainen) |
| /fy7-14 | Ohuen kalvon interferenssi | 2 | 8 | 3 esimerkkiä, 24 tehtävää, 3 testitehtävää | ei |
| /fy7-15 | Valon polarisaatio | 2 | 10 | esimerkit 3–5, 25 tehtävää | ei |
| /fy7-16 | Soveltava luku: langaton lataus, induktioliesi ja kuituyhteys | 3 | 10 | 3 esimerkkiä, 23 tehtävää | ei |

Lukujen /fy7-5 ja /fy7-13 havainnot ovat liitteessä A.

### Kurssin vakavimmat havainnot

1. /fy7-11, tehtävä 11-17 (varma virhe). Vastauksena on ”$0{,}98^\circ$”. Pyöristämättömillä välituloksilla lähtökulmat ovat 34,839° (punainen) ja 35,804° (violetti), joten ero on 0,966° eli 0,97°. Arvo 0,98° syntyy vain, koska tehtävä käskee pyöristämään välivaiheet (”Laske välivaiheiden kulmat sadasosa-asteen tarkkuudella”); sivu myöntää tämän itse ja neuvoo muualla päinvastoin (”Älä pyöristä välituloksia”). Korjaus: poista pyöristysohje, anna vastaukseksi 0,97° ja varmista, että tarkistin hyväksyy sen.
2. /fy7-12, tehtävä 12-19 (varma virhe). ”Kerroin 4,9 on yli”: kulkuaika on 1,47 · 1,00 · 10⁵ m : 3,00 · 10⁸ m/s = 4,9 · 10⁻⁴ s, ja avain on 10⁻³ s. Opiskelija, joka lukee suuruusluokan kymmenpotenssimuodosta, valitsee tarjotun 10⁻⁴ s. Lisäksi virhepäätelmä t = L : c = 3,3 · 10⁻⁴ s antaa sivun omalla säännöllä saman 10⁻³ s (3,3 > √10 ≈ 3,16), joten tehtävä ei erota oikeaa fysiikkaa väärästä. Korjaus: valitse luvut niin, että kerroin on kaukana kolmesta (esimerkiksi L = 200 km), tai kysy aika millisekunteina.
3. /fy7-10, teorian kohta Näennäinen syvyys ja selitystehtävän mallivastaus (todennäköinen ongelma). ”pilli näyttää katkeavan vedenpinnan kohdalla”: tasaisen vedenpinnan läpi katsottuna pinnassa oleva pillin kohta näkyy oikeassa paikassaan ja näennäinen nousu kasvaa tasaisesti syvyyden mukana, joten pilli näyttää taittuvan, ei katkeavan sivusuunnassa. Sivuttainen hyppäys syntyy, kun vedessä oleva osa nähdään lasin kaarevan sivuseinän läpi; avauskuva esittää juuri tämän tapauksen, mutta teoria ja mallivastaus selittävät sen vedenpinnan taittumisella. Korjaus: joko vaihda ilmiöksi ”pilli näyttää taittuvan” ylhäältä katsottuna ja piirrä avauskuva uudelleen, tai selitä katkeaminen kaarevan sivuseinän taittumisella.
4. /fy7-2 tehtävä 2-20 ja /fy7-3 tehtävä 3-9 (todennäköinen ongelma, sama kuvio kuin 12-19). Tehtävässä 2-20 säde on 5,8 · 10⁻² m ja avain 10⁻¹ m (”Kerroin $5{,}8$ on yli $3$”), vaikka vaihtoehtona on myös 10⁻² m; tehtävässä 3-9 tulos on 5,0 · 10⁻³ T ja avain 10⁻² T. Pyöristyssääntö kerrotaan vasta lukitussa ratkaisussa. Korjaus: muuta lähtöarvoja niin, että tulos on selvästi yhden kymmenpotenssin sisällä (2-20: B = 3,0 mT → 1,9 cm; 3-9: I = 0,50 A → 1,3 mT), tai kerro sääntö tehtävänannossa.
5. /fy7-10, tehtävä 10-17 (todennäköinen ongelma). ”Valitse väärä rivi tai viimeinen vaihtoehto”: myös rivi 4 on virheellinen väite, ja mallivastaus myöntää, että ”väärä arvo antaa väärän kulman”. Puolustettavia vaihtoehtoja on kaksi. Korjaus: ”Valitse rivi, jolla virhe tehdään (ensimmäinen virheellinen rivi)”.
6. /fy7-2, tehtävät 2-2, 2-7 ja 2-8 (varma virhe). Elektronille annetaan ”varaus $1{,}602 \cdot 10^{-19}\,\text{C}$”, vaikka teoria määrittelee, että $q$ on varaus etumerkkeineen, ja tehtävät 2-9, 2-17 ja 2-20 kirjoittavat asian oikein. Korjaus: ”varauksen suuruus” tehtävänantoihin ja $|q|$ tehtävien 2-7 ja 2-8 ratkaisuihin.
7. /fy7-8, simulaation Laskennan selitys ja teorian kohta Muuntaja ja siirtohäviö (varma virhe). Simulaatiossa ”Nostomuuntajan muuntosuhde on $N_2 : N_1 = U : 20\,\text{kV}$”, teoriassa ”Suhde $N_1 : N_2$ on muuntosuhde”. Sama käsite määritellään kahdella tavalla, ja simulaation lukema on teorian määritelmän käänteisluku. Korjaus: käytä simulaatiossa suhdetta $N_1 : N_2$.
8. /fy7-7, simulaation Laskennan selitys sekä tehtävien 7-4 ja 7-17 vastaukset (varmoja virheitä). Tekstissä näkyy rivinvaihdon ohjausmerkkejä (”induktiolailla\n\n”), tehtävän 7-4 vastauksen selitys alkaa ”; lukema” ja tehtävän 7-17 vastaus on katkennut muotoon ”Nopeassa työnnössä ja”. Korjaus: oikeat kappalejaot; 7-4:n selitys kokonaiseksi virkkeeksi; 7-17: ”2,0 mV nopeassa työnnössä ja 0,50 mV hitaassa.”
9. /fy7-16, teoria ja testitehtävä vastaan tehtävät 16-20 ja 16-23 (todennäköinen ongelma). Teorian mukaan teräs lämpenee hyvin, koska virrat kulkevat ohuessa kerroksessa, ”jonka resistanssi on suuri”; tehtävissä 16-20 ja 16-23 teho on $e_0^2 : (2R)$, ja ”Kattilan C resistanssi on kaksinkertainen, joten sen teho on puolet”. Kumpikin pätee omalla oletuksellaan (kelan virta annettu tai indusoitunut jännite annettu), mutta sivu ei sano tätä, joten opiskelija näkee ristiriidan. Korjaus: yksi sovittava virke tehtävään 16-23 c.
10. /fy7-6, simulaation mallin oletukset ja mallivastaus (todennäköinen ongelma). ”Rakoputkessa mallin $k$ on arviona kymmenesosa”: malli lyhentää putoamisajan 6,68 s:sta 0,82 s:iin (vapaa pudotus 0,45 s), ja ennusteen avain on ”Se lyhenee paljon”. Todellisessa kokeessa kapea pitkittäisrako heikentää jarrutusta selvästi vähemmän, koska virrat sulkeutuvat seinämässä raon kummallakin puolella, joten luokan oma koe voi näyttää sivun vääräksi merkitsemän vaihtoehdon. Samassa mallivastauksessa alumiiniputken aika ”$4{,}24\,\text{s}$” ei vastaa ilmoitettua kerrointa 0,63 (laskemalla 4,22 s). Korjaus: mittaa yksi rakoputki ja käytä miedompaa kerrointa, kirjoita ”lyhenee selvästi” ja anna alumiinin ajaksi 4,2 s.

### /fy7-1 Magneetit, magneettinen dipoli ja magneettikenttä

**Varmat virheet**
- Tehtävä 1-14 b, sijoitus: ”$\dfrac{45{,}8\,\mu\text{T}}{6{,}23\,\mu\text{T}}$” ja tulos 7,3. Näytetyillä luvuilla 45,8 : 6,23 = 7,35 eli 7,4; arvo 7,3 syntyy vain pyöristämättömistä arvoista (tan 73° : tan 24° = 7,346). Korjaus: näytä 45,79 ja 6,233 tai kirjoita 7,35 ≈ 7,3 ja mainitse pyöristämättömät välitulokset.
- Tehtävä 1-23, periaate: ”kenttä osoittaa napa poispäin eli etelään”. Kirjoitusvirhe. Korjaus: ”navasta poispäin”; samassa virkkeessä ”vastakkain Maan kentän kanssa” → ”vastakkaiseen suuntaan kuin Maan kenttä”.
- Pohjatiedot: otsikko ”Suorakulmaisen kolmion sini ja kosini”, mutta kortissa on vain kosini ja tangentti (”= viereinen : hypotenuusa”), vaikka siniä tarvitaan myöhemmin (B_v = B sin I). Korjaus: otsikoksi ”sini, kosini ja tangentti” ja sini mukaan.
- Yhdyssanojen kirjoitus vaihtelee: ”itä–länsi-suuntaisesti”, ”itä–länsisuuntaisena”, ”pohjois–eteläsuuntaan”. Korjaus: yhdysmerkki ajatusviivaparin jälkeen kaikkialla (pohjois–etelä-suuntaan).

**Todennäköiset ongelmat**
- Etäisyyslaki kysytään mutta ei opeteta. Teoria sanoo vain ”vaikutus heikkenee nopeasti”, mutta ennuste 1, koe 1 sekä tehtävät 1-13, 1-14 ja 1-23 riippuvat siitä, kuinka nopeasti kenttä pienenee; 1/r³ esiintyy ensimmäisen kerran tehtävän 1-14 ratkaisussa (”kuten kentän, joka pienenee kuin”). Kerroin välillä 10 cm → 20 cm on tehtävässä 1-13 noin 9,8 ja 1/r³-laissa 8. Korjaus: lyhyt teoriakappale (kaukana dipolista B ∝ 1/r³, lähellä sauvamagneettia riippuvuus on toinen) ja maininta, että r mitataan magneetin keskipisteestä.
- Tehtävät 1-14 ja 1-23: ”kun kompassin etäisyys magneetista on”. Etäisyyden mittauskohtaa ei määritellä, vaikka simulaatio mittaa magneetin keskeltä ja tulo B · r³ riippuu valinnasta. Korjaus: ”magneetin keskipisteestä”.
- Tehtävä 1-11: aineiston vaakakomponentti on √(12² + 18²) = 21,6 µT ja inklinaatio 65,7°, kun sivun omat Suomen arvot ovat 14 µT ja 73°–79°. Ratkaisu sanoo silti ”ja lähellä Suomen arvoa noin” 52 µT ja olettaa ”kun puhelin on vaakasuorassa”, mitä tehtävänanto ei kerro. Korjaus: esimerkiksi (9; −11; −50) µT, jolloin B = 52,0 µT ja I = 74°, ja maininta, että puhelin on pöydällä vaakasuorassa.
- Tehtävän 1-6 ratkaisu: ”Magneetti vetää puoleensa vain ferromagneettisia aineita.” Yleistää liikaa; teoria on varovaisempi. Korjaus: ”huomattavasti vain ferromagneettisia aineita”.
- Tehtävät 1-13 ja 1-23: ”kahdella merkitsevällä numerolla kuten kulmat”. Kulman 10° tangentti on ± 0,5°:n lukematarkkuudella epävarma noin ± 5 %, joten kerroin 9,8 on välillä 9,3–10,4, ja tehtävän 1-23 kulmassa 8° on yksi numero. Korjaus: ”noin 10” ja perustelu lukematarkkuudella.
- Esimerkki 1, vaihe 7: ”mikä sopii magneetille, joka on noin kymmenen senttimetrin päässä”. Esimerkissä ei anneta etäisyyttä. Korjaus: poista tai anna etäisyys tehtävässä.
- Tavoite ilman tehtävää: tavoitteissa ”piirtämään ja tulkitsemaan” kenttäviivoja ja itsearvioinnissa ”Osaan piirtää ja tulkita magneettikentän kenttäviivoja”, mutta yksikään tehtävä ei pyydä piirtämään. Korjaus: lisää piirtotehtävä (kaksi sauvamagneettia, N–S ja N–N vastakkain) mallikuvineen.
- Ylin taso jää YO-tasosta: tehtävä 1-19 (”Laske vaakasuoran kokonaiskentän pohjoiskomponentti mikrotesloina”) on vähennyslasku 14 − 25 = −11, ja tehtävä 1-23 ratkaistaan kuuden tulon keskiarvona ilman linearisointia. Korjaus: 1-19 alemmalle tasolle; 1-23:een kuvaaja B_m suureen 1/r³ funktiona, sovitus ja kulmakerroin yksikköineen.
- Sama asia (Maan maantieteellisen pohjoisnavan luona on mallin S-napa) kysytään teoriassa, virhekäsityslaatikossa, tiivistelmässä, tehtävissä 1-7 ja 1-9 sekä testitehtävässä 2; 1-7 ja testitehtävä 2 ovat lähes sama tehtävä. Korjaus: vaihda toinen kenttäviiva- tai erantotehtäväksi.
- Teoria, Maan magneettikenttä: virkettä ”Neula osoittaa vain likimain maantieteelliseen pohjoiseen” seuraa heti sama asia toisin sanoin (”Magneettiset navat eivät ole täsmälleen”), ja erantoa kuvataan nimeämättä sitä. Korjaus: yhdistä virkkeet ja lisää termi ”eranto (deklinaatio)”.
- Käsitekortit: ”Tämän luvun käsitteet (2)”. Dipoli, ferromagnetismi, alkeisalue, kenttäviiva ja inklinaatio puuttuvat, ja magneettikenttä määritellään alueeksi. Korjaus: lisää kortit ja määrittele kenttä ilman sanaa ”alue”.
- Kieli: ”kenttä pienenee noin” 7,3 ”-kertaisesti eikä vain puoleen” → ”pienenee noin seitsemäsosaan”; vastauksen selitys alkaa yksikkösanalla ”Kertaa, kaksi merkitsevää numeroa”; ”Mitkä navat kummassakin palassa on?” → ”ovat”; ”Oppilas tutkii” muualla käytetyn opiskelijan sijasta; ”Nämä ovat kurssin pyöristetyt arvot” (LOPS 2019: moduuli).
- Testitehtävän 3 kuva: vasemman ja oikean magneetin sisimmät viivat yhtyvät keskiviivalla yhdeksi paksuksi viivaksi, mikä näyttää kenttäviivojen yhtymiseltä ja suurimmalta tiheydeltä kaukana magneeteista, vastoin luvun omia sääntöjä. Korjaus: piirrä viivat erilleen viuhkaksi.
- Maan kenttää esittävä kuva: vaihtoehtoinen teksti sanoo ”viivat painuvat siellä jyrkästi maahan”, mutta korkeille leveysasteille ei ole piirretty yhtään viivaa, ja kompassi on puhelimessa liian pieni luettavaksi. Korjaus: lisää yksi viiva kompassin kohdalle ja suurenna kompassia.

**Makuasiat**
- Esimerkissä 1 on seitsemän vaihetta yhtä kertolaskua varten, ja ”MUUNNOKSET Ei tarvita” toistuu lähes joka ratkaisussa.
- ”miksi magneetti voittaa sen kilpailun”: kilpailulla ei ole viittauskohdetta.
- Tehtävän 1-17 kuvassa vain joka toinen ruutuviiva on numeroitu, vaikka ruutu on 5 µT.

### /fy7-2 Varatun hiukkasen liike sähkö- ja magneettikentässä

**Varmat virheet**
- Tehtävät 2-2, 2-7 ja 2-8: elektronin ”varaus $1{,}602 \cdot 10^{-19}\,\text{C}$” positiivisena, vaikka teorian mukaan ”missä $q$ on hiukkasen varaus etumerkkeineen”. Lopputulokset eivät muutu. Korjaus: ”varauksen suuruus” ja ratkaisuihin $|q|$.
- Tehtävä 2-8, järkevyystarkistus: ”$= 1{,}79 \cdot 10^{-9}\,\text{s}$”. Näytetyllä säteellä 2π · 1,42 · 10⁻³ m : 5,0 · 10⁶ m/s = 1,784 · 10⁻⁹ s eli 1,78. Korjaus: näytä r = 1,4215 · 10⁻³ m tai kirjoita 1,78 ≈ 1,8 ns.
- Tehtävä 2-25 a: ”$3{,}07 \cdot 10^{-13}\,\text{J}$”. Näytetty sijoitus ½ · 1,673 · 10⁻²⁷ kg · (1,92 · 10⁷ m/s)² antaa 3,08 · 10⁻¹³ J; 3,07 syntyy pyöristämättömästä vauhdista 1,915 · 10⁷ m/s. Tarkistuksessa arvoa 3,08 · 10⁻¹³ J sanotaan sitten samaksi kuin E_k. Lopputulos 1,05 µs on oikein. Korjaus: kuljeta v = 1,915 · 10⁷ m/s ja kirjoita tarkistukseen ”lähes sama”.
- Tehtävä 2-20, ratkaisu: ”elektronin vauhti on kohtisuorassa kenttää vastaan”. Vauhti on skalaari. Korjaus: ”nopeus”.

**Todennäköiset ongelmat**
- Tehtävä 2-20: säde on 5,84 · 10⁻² m, avain 10⁻¹ m perusteluna ”Kerroin $5{,}8$ on yli $3$”. √10-pyöristystä ei opeteta sivulla, ja oikein laskenut opiskelija valitsee tarjotun vaihtoehdon 10⁻² m; se ei myöskään vastaa mitään virhepäätelmää. Korjaus: B = 3,0 mT (r ≈ 1,9 cm) tai vaihtoehdot ”6 mm / 6 cm / 60 cm / 6 m”.
- Tehtävä 2-18: ”piste on korkeudella $r = 15{,}7\,\text{cm}$”. Kolmea merkitsevää numeroa ei voi lukea kuvaajasta, jonka ruutuviivat ovat 5 cm:n välein; rehellinen lukema 15,5–16 cm antaa 3,3–3,4 · 10⁻²⁷ kg. Korjaus: varmista, että tarkistin hyväksyy myös arvon 3,3.
- Tehtävä 2-19 b: aurinkotuulen protoni (4,0 · 10⁵ m/s) lasketaan maanpinnan 50 µT:n kentässä, jonne se ei todellisuudessa pääse; revontulten valon tuottavat pääosin magnetosfäärissä kiihtyneet elektronit. Korjaus: sano tehtävänannossa, että kyse on ajatuslaskusta.
- Ydinpolun johtopäätös nojaa valinnaiseen aineistoon: ydintehtävä kysyy ”Miksi nopeusvalitsimen läpi kulkivat suoraan”, mutta nopeusvalitsinkoe (Koe 2) on vasta sen jälkeen kokoon painetussa osassa Lisää tutkittavaa. Korjaus: siirrä Koe 2 ydinpolulle ennen johtopäätöstä tai poista nopeusvalitsin johtopäätöksestä.
- Kierrosajan kaavaa käytetään mutta ei opeteta: teoriassa on vain ”Kierrosaika on radan pituus jaettuna vauhdilla.”, vaikka tason 1 tehtävä 2-8 sekä tehtävät 2-16, 2-22 ja 2-25 tarvitsevat tulosta T = 2πm : (|q|B). Korjaus: kolmen rivin johto ja Pysähdy ja mieti -kysymys säteen kaavan jälkeen.
- Aukot sivun itse linkittämiin YO-tehtäviin nähden: ei kierrerataa (nopeus ei kohtisuorassa kenttää vastaan), ei yhdensuuntaisia E- ja B-kenttiä, ei nopeusvalitsimen kenttien suuntien valintaa eikä poikittaisen sähkökentän paraabelirataa, vaikka otsikko lupaa sähkökentän. Korjaus: yksi tehtävä kustakin tai maininta, missä luvussa asia käsitellään.
- Tehtävä 2-19: neljä alakohtaa, ulkoinen lähde, noin 90 rivin mallivastaus, ja taso on 2; vain b-kohta tarkistetaan automaattisesti. Korjaus: erota aineiston lukeminen ja fysiikka eri tehtäviksi.
- Simulaation käyttöohje: ”voimanuolista pidempi on aina yhtä pitkä” on käsittämätön (tarkoitus: pidempi nuoli piirretään vakiopituisena), ja ”Nopeus muuttaa vain animaation tahtia.” luetaan hiukkasen nopeudeksi. Korjaus: ”pidempi voimanuoli piirretään aina vakiopituisena”; ”Säädin Nopeus …”.
- ”Taulukossa vauhti on yksikössä” Mm/s: yksikkö on harvinainen ja yhden ison kirjaimen päässä tehtävän 2-13 vastausyksiköstä mm/s. Korjaus: 10⁶ m/s kuten sivun kuvaajissa.
- Termit ja kieli: syklotronin litteä spiraali on ”kierreradalle” ja revontulihiukkasen kierre ”kierteistä rataa” (käytä syklotronille sanaa spiraalirata); ”yksittäin positiivisesti varattuja ioneja” on käännöslaina (→ ”kerran ionisoituneita”); vastausten selitykset alkavat katkelmilla ”Kertaa, kolme merkitsevää numeroa” ja ”On protonin ympyräradan säde”.
- Tavutusvihjeet yhdyssanojen sisällä ovat väärissä kohdissa sanoissa mittausasemalla (sallii jaon mittau-sasemalla) ja Massaspektrometri (Mas-saspektrometri). (lainausta ei vahvistettu) Korjaus: tavutuskohta yhdysosien rajalle.

**Makuasiat**
- Johdantokysymyksessä ionit tulevat kenttään samalla vauhdilla (r ∝ m), tehtävässä 2-21 samalla jännitteellä kiihdytettyinä (r ∝ √m); yksi yhdistävä virke estäisi sekaannuksen.
- Syklotronikuvassa raon molemmat nuolet osoittavat oikealle, myös alemmassa ylityksessä, jossa hiukkanen liikkuu vasemmalle.
- Otsikko ”KUVAAJAN LUKEMINEN” tehtävissä 2-14 ja 2-15, joissa aineisto on taulukko.

Ei arvioitu: simulaation toiminta, ulkoiset linkit (YTL, Ilmatieteen laitos) ja tehtävän 2-19 väite yksiköiden vastaavuudesta R/1350 = nT/s; vastauskenttien hyväksymisvälit.

### /fy7-3 Virtajohtimen ja käämin magneettikenttä

**Varmat virheet**
- Tehtävä 3-7, järkevyystarkistus: ”$2{,}5 \cdot 1{,}9\,\text{mT} \approx 4{,}7\,\text{mT}$”. 2,5 · 1,9 = 4,75, joka pyöristyy arvoon 4,8. Lopputulos 4,7 mT on oikein (4,712 mT). Korjaus: ”2,5 · 1,88 mT ≈ 4,7 mT”.
- Tehtävä 3-9, tehtävänanto: ”minkä suuruusluokan magneettivuon tiheys käämin sisällä on teslaa” on kieliopin vastainen. Korjaus: ”Arvioi päässä magneettivuon tiheyden suuruusluokka tesloina.”
- Avauskuvan vaihtoehtoinen teksti: ”ruosteista autonromua”, joka nostetaan romukasan päältä; kuvassa on ehjä vaaleanpunainen auto paljaan hiekan yllä ja romukasat vain taustalla. Korjaus: kirjoita teksti kuvan mukaiseksi.
- Tehtävä 3-24, ratkaisu: ”joten käämi on riittävän pitkä. b)”. Alakohdan tunnus b) on liimautunut edellisen virkkeen perään, kun a) ja c) ovat omilla riveillään. Korjaus: rivinvaihto.

**Todennäköiset ongelmat**
- Tehtävä 3-9: B = 5,03 mT ja avain 10⁻² T; vaihtoehtoa 10⁻³ T ei ole, ja pyöristyssääntö (”kerroin alle noin $3$ jää samaan kymmenpotenssiin”) on vasta lukitussa ratkaisussa. Ratkaisun oma pääarvio 4 · 10⁻³ T ei ratkaise vastausta (”tarkka lasku ratkaisee”), vaikka tehtävä pyytää arvioimaan päässä. Korjaus: I = 0,50 A (1,3 mT) tai sääntö tehtävänantoon.
- Tehtävä 3-18: ratkaisu lukee suoralta pisteen (2,0 A; 5,0 mT) ja saa N = 497 eli 5,0 · 10², mutta pidemmältä väliltä (2,5 A; 6,2 mT) tulee 6,2 : 2,5 = 2,48 mT/A ja N ≈ 493 eli 4,9 · 10². Ratkaisu kirjoittaa ”$6{,}2\,\text{mT} : 2{,}5\,\text{A} = 2{,}5\,\tfrac{\text{mT}}{\text{A}}$”. Korjaus: piirrä suora tarkkojen ruutupisteiden kautta tai ilmoita hyväksytty väli kuten tehtävässä 3-14.
- Tehtävä 3-14: ”Sovitettu suora kulkee likimain pisteiden” (0 A; 0,06 mT) ja (3,0 A; 7,59 mT) kautta: pisteet esitetään silmämääräisen suoran lukemina, vaikka ne ovat pienimmän neliösumman sovituksen arvoja, joita ei voi lukea 0,01 mT:n tarkkuudella. Väite Maan kentästä, ”joka on osa vakiotermiä”, esitetään tietämättä käämin asentoa. Korjaus: ”esimerkiksi” ja luettavat arvot (0,05; 7,6).
- Tavoite 3 (suureen määritys ”ja sen epävarmuuden”) ei harjaannu: epävarmuus esiintyy vain Tutki-tehtävässä, ei yhdessäkään numeroidussa tehtävässä. Korjaus: epävarmuuskohta tehtävään 3-14 tai 3-18.
- Tavoite 1 (suunta) on ohut: 24 tehtävästä vain 3-6 kysyy suuntaa, mikään ei kysy käämin napoja kuvasta eikä yhdistä kahden johtimen kenttiä vektoreina eri suunnissa (3-13 ja 3-22 ovat samalla suoralla). Korjaus: lisää kaksi kuvatehtävää.
- Tasot 1–2 toistavat: 3-1, 3-2, 3-3, 3-4, 3-5, 3-7, 3-10, 3-11 ja testitehtävä 3 ovat yhden kaavan sijoituksia, ja 3-12 ja 3-24 perustuvat samaan ideaan (langan pituus → N). Tasolla 3 ei ole laajaa kirjallista selitystehtävää kohtaa 3-23 c lukuun ottamatta.
- Termit: kierrosten lukumäärästä N käytetään sanoja ”Kierrosluku” ja ”Kierrosmäärä” (kierrosluku tarkoittaa yleensä pyörimisnopeutta); tehtävässä 3-24 ”Opiskelija suunnittelee sähkömagneettia” ilmasydämiselle käämille, vaikka teoria määrittelee sähkömagneetin rautasydämiseksi (”Tällainen käämi on sähkömagneetti”); keksityt yhdyssanat ”sisäkenttä” ja ”keskikenttä”; tehtävän 3-14 yksikkö µVs/(Am) on epästandardi.
- Tehtävän 3-9 ratkaisu: ”on oppitunnin arvo” ja selittämätön herkkyysväli ”Jos kierrokset ovat” 450…550, vaikka arvot on annettu tarkkoina. Korjaus: poista tai perustele.

**Makuasiat**
- Tarkkuusperustelut: tehtävässä 3-15 ”Kaksi merkitsevää numeroa kuten mittaustulokset.”, vaikka arvossa 161 µT on kolme.
- Jokaisessa ratkaisussa on koko runko, myös ”Ei tarvita” ja otsikko ”KUVAAJAN LUKEMINEN” tehtävissä 3-15 ja 3-23, joissa ei ole kuvaajaa.
- Tutki-mittauksen ja tehtävän 3-18 kuvaaja on sama, vaikka käämit ovat eri (N = 320, l = 16,0 cm ja l = 0,250 m).

Ei arvioitu: viisi YO-viitettä (ei verrattu YTL:n aineistoon); tehtävän 3-18 tarkistimen hyväksymisväli.

### /fy7-4 Voima virtajohtimeen: sähkömoottori ja kaiutin

**Varmat virheet**
- Tehtävä 4-12, järkevyystarkistus: ”noin $36\,\text{g}$”. Voima on 0,36 N, ja 0,36 N : 9,81 m/s² = 36,7 g eli noin 37 g; 36 g tulee vain arvolla g = 10 m/s². Lopputulos 18 m/s² on oikein. Korjaus: ”noin 37 g”.

**Todennäköiset ongelmat**
- Tehtävä 4-21: ”Sovitettu suora kulkee likimain pisteiden” (4,0 A; 1,78 m/s²) ja (12,0 A; 9,26 m/s²) kautta ja leikkaa akselin kohdassa −1,96 m/s². Arvot ovat pienimmän neliösumman sovituksen tuloksia kolmella numerolla, vaikka aineisto on kaksinumeroista, eikä hyväksyttyä väliä anneta. Silmämääräinen suora antaa helposti B = 0,33–0,37 T ja µ = 0,15–0,25. Korjaus: lukemat ”noin 1,8 ja 9,3” ja hyväksytty väli B:lle ja varsinkin µ:lle.
- Tehtävä 4-7: johtimeen ”kohdistuu toisen johtimen kentässä” 0,60 N:n voima metrin matkalla 4,0 cm:n etäisyydellä. Se vaatii kumpaankin johtimeen virran √(F · 2πr : (µ₀l)) ≈ 346 A, mitä tehtävä ei kerro eikä kommentoi. Korjaus: 0,60 mN (noin 11 A).
- Moottorin momenttia ei käsitellä määrällisesti, vaikka pohjatiedoissa on ”Voiman momentti $M = Fr$ kääntää kappaletta” ja YO-laatikko ohjaa tehtäviin ”virtasilmukan momentti kiertokulman funktiona” ja ”kommutaattorin merkitys tasavirtamoottorissa”. Koko sivun ainoa moottoritehtävä on yksi kolmen vaihtoehdon monivalinta, vaikka moottorin selittäminen on yksi kolmesta tavoitteesta. Korjaus: yksi esimerkki (voimapari suorakulmaisessa silmukassa, momentti kulman funktiona) ja 2–3 tehtävää, joista yksi kommutaattorin selitystehtävä.
- Taso 3 on epätasainen: 4-18 (I = mg : (lB)) ja 4-19 (sama lasku kuin esimerkissä 3 ja tehtävässä 4-9) ovat yhden vaiheen tehtäviä; 4-20, 4-21 ja 4-22 ovat YO-tasoa. Korjaus: siirrä 4-18 ja 4-19 tasolle 2.
- Tavoitteelle 2 (yhdensuuntaisten johtimien välisen voiman suunta) ei ole kuvallista suuntatehtävää; 4-7, 4-9, 4-19 ja 4-22 kysyvät vain muistisäännön. Korjaus: yksi kuvatehtävä, jossa teorian kaksivaiheinen päättely tehdään itse.
- Kieli: tehtävässä 4-15 ”mikä on lähellä luvun kaiutinkelan kierroslukua” (→ kierrosten lukumäärää); teoriassa ”Luvussa Virtajohtimen ja käämin magneettikenttä johtimen” 1 kenttä kiertää sitä (edellisessä luvussa ei ole johdinta 1; → ”Kuten edellisessä luvussa opittiin, …”); ”positiiviselle varatulle hiukkaselle” → ”positiivisesti varatulle”; tehtävässä 4-13 ”Kenttä on laboratoriomagneetin tyypillinen” → ”laboratoriomagneetille tyypillinen”.
- Käsitekortti virtasilmukka: ”Suljettu johdinsilmukka, jonka vastakkaisiin sivuihin magneettikenttä kohdistaa” voimat. Määritelmä ei mainitse virtaa ja määrittelee kappaleen sen kautta, mitä kenttä sille tekee. Korjaus: ”suljettu johdinsilmukka, jossa kulkee sähkövirta”.
- Oikean käden säännön kuvan oikea paneeli: nuolet I, B ja F näyttävät olevan samassa tasossa, eikä mikään näytä, että B tulee kohti katsojaa (vaihtoehtoinen teksti: ”vinosti piirretty nuoli tulee kohti katsojaa”); asetelma on myös eri kuin vasemmassa paneelissa. Korjaus: piirrä käsi tai merkitse B pisteellä ympyrässä ja käytä samaa asetelmaa.

**Makuasiat**
- Kulma 30° toistuu ennusteessa, kokeessa, teoriassa, esimerkissä 2, tehtävässä 4-11 ja testitehtävässä 3; testitehtävä 3 on Pysähdy ja mieti -tehtävä, jossa vain B on vaihdettu.
- Tehtävä 4-19: ”Ilmoita voima positiivisena, jos kiskot vetävät toisiaan puoleensa” on vastauskenttää varten keksitty merkkisopimus.
- Sähkömoottorin valokuva esittää vaihtovirtamoottoria tasavirtamoottoria käsittelevässä luvussa.

Ei arvioitu: simulaatio ei käynnistynyt tarkastuksessa, joten sen toimintaa ja ruudun kuvia ei arvioitu (vain tekstit ja mallivastaus).

### /fy7-6 Lenzin laki ja pyörrevirrat

**Varmat virheet**
- Tehtävä 6-22, sijoitus: ”Summa on $4{,}805\,\tfrac{\text{W}}{\text{mm}^2}$”. Näytetyt suhteet 1,21 + 1,19 + 1,24 + 1,17 = 4,81, pyöristämättömät 4,8055 eli 4,806; 4,805 ei ole kumpikaan. Tulokset k = 1,201 ja 0,15 W eivät muutu. Korjaus: 4,806.
- Tehtävä 6-17, vastaus 100 mW ja perustelu ”Kaksi merkitsevää numeroa kuten luetussa voimassa”. Muodossa 100 mW numeroita on yksi tai kolme; sivun oma tapa muualla on 1,0 · 10² (tehtävä 6-3). Korjaus: 1,0 · 10² mW tai vastaus watteina (0,10 W).
- Itsearviointi: ”Osaan selittää Lenzin lailla, miksi induktiovirta vastustaa muutosta.” on kehäpäätelmä; tavoite sanoo ”selittämään energian säilymisellä”. Korjaus: ”Osaan selittää energian säilymisellä, miksi …”.
- Tehtävä 6-13: ”Putkien keskiaikojen ero”. Keskiaika on historian aikakausi. Korjaus: ”putoamisaikojen keskiarvojen ero”.

**Todennäköiset ongelmat**
- Simulaation mallivastaus: ”Alumiiniputkessa putoaminen kestää $4{,}24\,\text{s}$”, vaikka oletusten mukaan ”alumiiniputken $k$ on $0{,}63$ -kertainen”. Kun kuparin loppuvauhti on 0,15 m/s, alumiinille tulee 0,238 m/s ja 1,00 m:n putkessa 4,22 s. Muut mallivastauksen arvot täsmäävät. Korjaus: yhdenmukaista kerroin ja simulaatio tai anna 4,2 s.
- Rakoputken malli: ”Rakoputkessa mallin $k$ on arviona kymmenesosa”, jolloin aika lyhenee 6,68 s:sta 0,82 s:iin; ennusteen avain on ”Se lyhenee paljon” ja teoria sanoo ”magneetti putoaa paljon nopeammin”. Todellinen kapea rako heikentää jarrutusta selvästi vähemmän, joten oikea koe voi näyttää vääräksi merkityn vaihtoehdon. Korjaus: miedompi, mitattu kerroin; ”lyhenee selvästi”; maininta, että vaikutuksen suuruus riippuu putkesta.
- Tehtävä 6-21: ”sen vauhti mitataan videolta eri ajanhetkillä”, vaikka magneetti on läpinäkymättömän kupariputken sisällä. Korjaus: mittaus putken ympärille asetetuilla käämeillä tai maininta, että aineisto on simuloitu.
- Tavoite 1 harjaantuu vain puoliksi: teoria opettaa kolmivaiheisen menetelmän, joka päättyy tulokseen ”Virta kiertää silmukassa vastapäivään”, mutta yksikään tehtävä ei kysy virran suuntaa (6-2, 6-6, 6-14, 6-16 ja testitehtävä 2 kysyvät vain navan ja hylkiikö vai vetääkö). Korjaus: 2–3 kuvatehtävää (kiskopiiri, käämi ja galvanometri, kentästä poistuva silmukka).
- Toisto: sama kysymys on teoriassa (”Magneetin S-napaa työnnetään kohti kuparirengasta.”), tehtävässä 6-2 ja testitehtävässä 2 (”Sauvamagneetin S-napa työnnetään nopeasti kohti rengasta.”). Korjaus: vaihda testitehtävä.
- Tehtävä 6-23: ”Samaan alumiiniputkeen pudotetaan” viittaa tehtävään 6-17, joka on eri tasolohkossa. Korjaus: tee 6-23:sta itsenäinen.
- Termit: loppunopeus on ”magneetin loppuvauhti” (6-11, simulaatio) ja ”magneetin rajavauhti” (6-21) eri tunnuksin, ja mallivastauksen ”loppuvauhdit ovat vain” tarkoittaa vauhtia putken alapäässä. Korjaus: yksi termi ja tunnus (rajavauhti).
- Kieli: ”Muoviputki ja magnetoimaton teräskappale eivät jarrutu.” (putki ei ole se, jota jarrutetaan); pohjatiedoissa ”Jos paino putoaa ilman vastusvoimia” (paino on muualla voima; → kappale); ”miksi teräsmutteri putoaa saman putken läpi jarruttamatta” (→ jarruuntumatta); tehtävässä 6-21 ”kahden pisteen kulmakerroin on keskeisdifferenssi” on numeerisen analyysin termi (→ kahden pisteen kautta kulkevan suoran kulmakerroin on keskikiihtyvyys).
- Induktiolieden kuva: vaihtoehtoinen teksti sanoo ”Lasipinnan alla näkyy leikkauskuvana kuparinen kela”, mutta kuvassa ei ole nimiöitä: kela on rivi oransseja suorakulmioita, ja kattilan pohjan violettia rengasta ei mainita. Korjaus: nimiöt ”kela” ja ”pyörrevirta” ja rengas vaihtoehtoiseen tekstiin.
- Kertaa luvun käsitteet -osiossa on yksi kortti, ja se käyttää sanaa ”Indusoitunut virta”, kun sivu puhuu induktiovirrasta. Korjaus: lisää kortit ja yhdenmukaista termi.

**Makuasiat**
- Tehtävä 6-10: ”käämin läpi kulkeva magneettivuo kasvaa tasaisesti”; tehtävät 6-8 ja 6-15 sanovat ”yhden kierroksen läpi”, joten N:llä kertominen jää epäselväksi.
- Tehtävä 6-15: ”Jännitemittari näyttää työnnön aikana keskimääräisen induktiojännitteen”; tavallinen mittari ei näytä keskiarvoa.
- Tehtävän 6-23 ratkaisu lukee kaksi pistettä ruutuviivojen välistä, vaikka piste (0,25 m/s; 0,40 N) on ruutujen risteyksessä.

Ei arvioitu: simulaatiota ei ajettu; sen arvot on arvioitu mallivastauksesta ja ilmoitetuista oletuksista.

### /fy7-7 Generaattori ja vaihtovirta

**Varmat virheet**
- Tehtävä 7-10, järkevyystarkistus: ”joten $e_0 \approx 23\,\text{V}$”. Tarkistuksen omilla pyöristetyillä luvuilla 0,19 Wb · 125 1/s = 23,75 eli 24 V. Lopputulos 23 V (22,62 V) on oikein. Korjaus: ”noin 24 V, sama suuruusluokka kuin 23 V”.
- Simulaation Laskennan selitys: tekstissä näkyvät ohjausmerkit ”induktiolailla\n\n” ja ”\n\nhyvin lyhyellä aikavälillä”. Korjaus: oikeat kappalejaot.
- Tehtävä 7-4, vastaus: selitys alkaa puolipisteellä ja pienellä kirjaimella, ”; lukema $1500$ kierrosta minuutissa on tarkka”. Korjaus: kokonainen virke kuten tehtävässä 7-7.
- Tehtävä 7-17, vastaus: arvo 2,0 mV ja sen jälkeen virkkeen katkelma ”Nopeassa työnnössä ja $0{,}50\,\text{mV}$ hitaassa.” Korjaus: ”2,0 mV nopeassa työnnössä ja 0,50 mV hitaassa.”
- Tehtävä 7-14: lohkon otsikko on ”KUVAAJAN LUKEMINEN”, mutta siinä luetaan taulukkoa (”Taulukossa jännite on nolla ja nousemassa hetkellä”), eikä tehtävässä ole kuvaajaa. Korjaus: ”TAULUKON LUKEMINEN”.

**Todennäköiset ongelmat**
- Teoria vastaan tehtävä 7-4: teoria sanoo varauksetta ”Jännitteen taajuus on sama kuin pyörimistaajuus”, ja tehtävän 7-4 järkevyystarkistus sitten ”joten tällaisessa generaattorissa on kaksi napaparia” (25 Hz:n akseli, 50 Hz:n jännite). Napapareja ei opeteta. Korjaus: rajaa sääntö (”yhden käämin ja yhden napaparin mallissa”) ja lisää virke f = p · n tai poista huomautus.
- Tehtävä 7-13: ”Kaksi merkitsevää numeroa, koska tuotanto $19{,}8\,\text{TWh}$ on ilmoitettu kolmella numerolla ja tulos on arvio.” Kolmen numeron lähtöarvo ei perustele kahden numeron tulosta. Korjaus: oikea syy (vuoden lopun kapasiteetti ei ole koko vuoden kapasiteetti).
- Tehtävä 7-22: ”$= \dfrac{(21{,}33\,\text{V})^2}{8{,}0\,\Omega}$” ja tulos 56,8 W; näytetystä arvosta tulee 56,87 eli 56,9 W (pyöristämättömänä 56,85 W). Lopputulos 57 W on oikein. Korjaus: näytä U₂ = 21,326 V tai laske P = e₀² : (2R).
- Kulman tunnus vaihtuu: teoriassa ”Kun käämi on kääntynyt kulman $\varphi$ asennosta”, johdossa ”missä $\theta$ on nopeuden ja kentän välinen kulma” ja simulaatiossa ”Kulma $\theta$ on käämin tason normaalin ja kentän välinen kulma”. Kulmat ovat yhtä suuret, mutta sitä ei sanota. Korjaus: yksi tunnus ja yksi yhdistävä virke.
- Taso 3 jää YO-tasosta: 7-18 (”Kuinka suuri on käämin jännite, kun käämi on kääntynyt tästä asennosta”) on yksi sijoitus e = e₀ sin 30°, 7-19 on P = U₀² : (2R) ja 7-20 yksi suhde; vain 7-21 ja 7-22 ovat monivaiheisia. Puuttuu: huippujännitteen johtaminen, e(t):n piirtäminen Φ(t)-kuvaajasta, jännite annetulla hetkellä (radiaanit), sisäinen resistanssi. Korjaus: siirrä 7-18–7-20 tasolle 2 ja lisää kaksi YO-tyyppistä tehtävää.
- Yksikään tehtävä ei käytä vuota tai jännitettä ajan funktiona, joten ensimmäinen tavoite (sinimuotoisen jännitteen selittäminen) harjaantuu vain valinnaisessa selitystehtävässä.
- Tehtävä 7-9: kirjaimin merkityt vaihtoehdot ovat järjestyksessä B, A, D, C (”Kuvaaja B” ensin), mikä näyttää puhelimessa virheeltä. Korjaus: sekoita kuvaajat, pidä kirjaimet aakkosjärjestyksessä.
- Simulaation lähtöarvot: ”kierroksia: $500$ kierrosta, magneettikenttä =” 0,2 T: sekaisin kaksoispiste ja yhtäsuuruusmerkki, toisto kierroksia: 500 kierrosta ja tehtävätekstin merkitsevät numerot (0,20 T; 1,0 Hz) kadonneet.
- Kieli: tehtävässä 7-13 ”Vuodessa 2024 oli” 366 vuorokautta (→ Vuosi 2024 oli karkausvuosi); ”koska taajuus on jaksonaikaa vastaava käänteisluku” (→ jaksonajan käänteisluku); ”Vuo muuttuu pyöriessä epätasaisesti” (vuo ei pyöri); tehtävässä 7-21 ”perustelu suoran origokulusta”; tehtävässä 7-9 ”mikä on luvun yleinen virhe” ja ”kahden peräkkäisen samaan suuntaan tapahtuvan nollakohdan välistä” (→ nousevan nollakohdan); ”Kuvaajat piirtyvät” 2,0 s:n ”jaksoissa” (jakso tarkoittaa tässä luvussa jaksonaikaa); esimerkissä 3 ”Käämit pysyvät paikallaan ja magneetti pyörii”, vaikka käämejä on yksi.

**Makuasiat**
- Tehtävän 7-6 oikea vaihtoehto ”koska se tuottaa saman tehon kuin tasajännite” on väljä (→ yhtä suuri tasajännite).
- Tehtävä 7-12: ”Retkeilijä lataa akkua käsin pyöritettävällä generaattorilla”; akkua ei ladata vaihtojännitteellä ilman tasasuuntaajaa.
- Väite ”ja sen keskiarvo on puolet huippuarvosta” perustellaan vain kuvan symmetrialla.

Ei arvioitu: tuulivoimatilastojen (1835 voimalaa, 8358 MW, 19,8 TWh) vastaavuus lähteeseen; simulaatio ei käynnistynyt tarkastuksessa.

### /fy7-8 Muuntaja ja sähköenergian siirto

**Varmat virheet**
- Simulaation Laskennan selitys vastaan teoria: ”Nostomuuntajan muuntosuhde on $N_2 : N_1 = U : 20\,\text{kV}$” ja ”Suhde $N_1 : N_2$ on muuntosuhde”. Muuntosuhde määritellään kahdella tavalla. Korjaus: $N_1 : N_2$ myös simulaation tekstiin ja lukemaan.
- Tehtävät 8-18 ja 8-22: sama lähtöarvo on kerran ”virroissa kolme kuten tehossa $200\,\text{MW}$” ja kerran ”kaksi merkitsevää numeroa kuten tehossa $200\,\text{MW}$”; tehtävässä 8-7 ”Kaksi merkitsevää numeroa kuten häviötehossa” 840 kW, vaikka 230 V ja 110 kV lasketaan muualla kolminumeroisiksi. Korjaus: yksi sääntö loppunollille ja muoto 2,0 · 10² MW, kun tarkoitetaan kahta.
- Tehtävä 8-21, järkevyystarkistus: tehot 100 MW ja 331 MW ”antavat virrat $455\,\text{A}$ ja $826\,\text{A}$”. 331 MW : 400 kV = 827,5 A eli 828 A; 826 A tulee pyöristämättömästä arvosta 330,6 MW. Korjaus: 828 A tai teho 330,6 MW.
- Tehtävä 8-23, sijoitus: ”$= \sqrt{2954\,\text{kW}^2}$”. Näytetyllä kertoimella 0,6 : (2,03 · 10⁻⁴) = 2956 kW² ja juuri 54,37 kW; sivun 54,35 kW tulee pyöristämättömästä kertoimesta. Lopputulos 54 kW ei muutu. Korjaus: näytä a = 2,031 · 10⁻⁴ tai √2956.
- Tehtävä 8-13, periaate: ”on kierrosluvun $N_2$ suora verrannollisuus” ei ole suomea. Korjaus: ”U₂ on suoraan verrannollinen kierrosten lukumäärään N₂”.
- Tehtävä 8-23, sijoitus: ”hyötysuhteet rivillä”, vaikka rivejä on viisi. Korjaus: ”riveillä”.

**Todennäköiset ongelmat**
- Tehtävät 8-9 ja 8-11: ”$= 826\,400\,\text{W}$” ja ”$= 0{,}9917 \cdot 10^{6}\,\text{W}$”, mutta näytetty sijoitus virralla 454,5 A antaa 826 281 W ja 0,9915 · 10⁶ W. Lopputulokset (8,3 · 10² kW; 0,99 %) eivät muutu. Korjaus: näytä 454,55 A tai mainitse, että välitulokset kuljetetaan pyöristämättöminä.
- Pohjatiedot: kortti ”Lenzin laki” sisältää tekstin ”Muuttuva magneettikenttä synnyttää metalliin pyörrevirtoja, jotka lämmittävät sitä.” Se kuvaa pyörrevirtoja, ei Lenzin lakia. Korjaus: otsikoksi ”Pyörrevirrat” tai itse laki.
- Tehtävä 8-14, vastaus: ”häviöteho on lähes vakio”, vaikka häviöt ovat 2,1; 2,3; 2,5; 2,8 ja 3,2 W eli kasvavat noin 50 %. Korjaus: ”häviössä on vakio-osa (sydänhäviö, noin 2 W) ja kuormasta riippuva osa”.
- Uskottavuusväitteet: tehtävässä 8-12 ”Alle ohmin resistanssi on uskottava muutaman metrin vastuslangalle”, vaikka vastuslangan resistanssi on tyypillisesti ohmeja metriä kohti; tehtävässä 8-17 ”Muutaman ohmin resistanssi sopii satojen kilometrien voimajohdolle”, vaikka sivun omalla arvolla 0,040 Ω/km 4,0 Ω vastaa 100 km:ä. Korjaus: muotoile väitteet lukujen mukaisiksi.
- Mallin oletukset: ”Jos häviöteho olisi suurempi kuin lähetetty teho, siirto ei onnistu” sekoittaa tapaluokat, eikä kerrota, että malli (I = P : U) lakkaa pätemästä jo aiemmin. Samassa kohdassa ideaalisuus sanotaan kahdesti (”muuntajat oletetaan ideaalisiksi” ja ”Muuntaja on ideaalinen”).
- Tasot: tason 1 tehtävä 8-5 vaatii kaavan P = √3 · U · I · cos φ, joka on luvun yksinkertaistetun mallin ulkopuolella, ja tason 2 tehtävä 8-18 (neljä osaa, ulkoinen lähde, kolmivaihe) on raskaampi kuin tason 3 tehtävät 8-19…8-21. Korjaus: siirrä tehtävät tasoa ylemmäs.
- Toisto: esimerkit 2 ja 3 sekä tehtävät 8-9, 8-11, 8-16, 8-17, 8-19, 8-20, 8-21 ja 8-22 ovat sama yhteys P_h = R · P² : U². Puuttuu vastaanottopään jännite tai teho (U − RI, P − P_h), muuntajan ja johdon ketju todellisella hyötysuhteella ja kirjallinen selitys levysydämestä.
- Kolmivaiheosio tuo pääjännitteen ja tehokertoimen kahta tehtävää varten; kuorma ylittää LOPS 2019:n ydinsisällön.
- Tehtävä 8-17: lukupiste (200 kV; 2,0 %) on käyrän loivalla osalla, jossa 0,3 prosenttiyksikön lukuvirhe siirtää resistanssia 0,6 Ω. Korjaus: piste jyrkältä osalta (100 kV; 8 %).
- Kieli: tehtävässä 8-18 d ”miksi pitkät matkat siirretään” (→ miksi sähkö siirretään pitkät matkat); vastausten katkelmat ”On häviöteho pääjännitteellä”; tehtävän 8-13 tarkistus ”antaisivat $U_2 = 6{,}00\,\text{V}$” on kehäpäätelmä; ”kummankin johtimen yhteenlaskettu resistanssi” (→ johtimien yhteenlaskettu); tehtävässä 8-13 otsikko ”KUVAAJAN LUKEMINEN”, vaikka aineisto on taulukko.

**Makuasiat**
- ”Nykyaikainen laturi muuttaa verkkojännitteen ensin hyvin suuritaajuiseksi”: hakkurilaturi tasasuuntaa ensin; tehtävä 8-10 olettaa silti tavallisen 230 V → 5 V -muuntajan.
- Termit ”kierrosten lukumäärä” (tavoite) ja ”kierrosluku” (itsearviointi ja tehtävät) vaihtelevat.
- Ilmaukset ”noin” 29 ”-osaan” ja 840 ”-osaan” sekä ”johtoon hukkuva energia”.

Ei arvioitu: simulaatio ei käynnistynyt tarkastuksessa, joten sen lukemataulukko jäi tyhjäksi; toiminta kannattaa tarkistaa oikealla puhelimella.

### /fy7-9 Sähkömagneettinen säteily ja mustan kappaleen spektri

**Varmat virheet**
- Tehtävä 9-16, järkevyystarkistus: ”tehtävän L2-01 pizzauunin holvin huippu”. Sisäinen tunnus on jäänyt tekstiin; pizzauunitehtävä on 9-11. Korjaus: ”tehtävän 9-11”.
- Tehtävä 9-6, mallivastaus: ”Väite, että magneettikenttä pysyy vakiona, on väärä”, mutta sellaista vaihtoehtoa ei ole; vaihtoehto on ”Vain sähkökenttä värähtelee, koska magneettikenttää syntyy vain kestomagneeteista.” Korjaus: ”Väite, että vain sähkökenttä värähtelee, on väärä, koska …”.
- Tehtävä 9-17: ”Kolme merkitsevää numeroa kuten mittausten aallonpituuksissa.”, mutta taulukon rivillä 3200 K arvo on 0,89 µm eli kaksi numeroa. Vastaus 2,90 on lukuna oikein (keskiarvo 2,897). Korjaus: taulukkoon 0,890 tai toinen perustelu.

**Todennäköiset ongelmat**
- Radioaalto vastaan sivun oma spektritaulukko: taulukossa mikroaallot ovat 1 mm – 1 m, ja tehtävä 9-1 perustelee ”Arvo on yli metri, kuten radioaalloilla pitää.” Tehtävä 9-8 kysyy silti ”Kuinka suuri on radioaallon aallonpituus tällä taajuudella?” taajuudella 3,5 GHz ja saa 8,6 cm; sama tehtävissä 9-7 ja 9-21. Korjaus: sano teoriassa kerran, että mikroaallot ovat radioaaltojen lyhytaaltoinen pää, tai kirjoita ”mikroaallon”.
- Esimerkki 1: ”Sen spektrin huippu on aallonpituudella $502\,\text{nm}$” on yksinkertaisesti b : 5772 K eikä mitattu arvo, joten vaiheen 7 toteamus ”joten tulos on sopusoinnussa sen kanssa” (2,898 · 10⁻³ m·K : 502 nm = 5773 K) on kehäpäätelmä. Korjaus: sano, että 502 nm on mustan kappaleen mallin arvo, ja käytä riippumatonta tarkistusta.
- Tehtävät 9-12 ja 9-19: ”Käyrän korkein kohta on pystysuoralla ruudukon viivalla”. 2415 K:n käyrä on huipulta hyvin laakea (arvot 1,1; 1,2 ja 1,3 µm:n kohdalla eroavat noin 2 %), joten huippua ei puhelimessa voi paikantaa tarkemmin kuin ± 0,1 µm, mikä antaa 2,2–2,6 · 10³ K. Korjaus: merkitse huippu pisteellä tai katkoviivalla tai varmista, että hyväksymisväli kattaa ± 0,1 µm.
- Ylin taso jää YO-tasosta: 9-22, 9-23 ja 9-24 ovat yhden vaiheen sijoituksia (9-24, ”Kuinka kaukana heijastin on Maasta?”, on s = ct : 2). Stefanin–Boltzmannin laki mainitaan vain sanoin ilman kaavaa ja tehtävää, vaikka linkitetyt YO-tehtävät koskevat säteilytasapainoa. Korjaus: yksi P = σAT⁴ -tehtävä tai maininta, että laki kuuluu toiseen lukuun; 9-24 tasolle 1.
- Käsitekortit: ”Tämän luvun käsitteet (2)”; musta kappale, Wienin siirtymälaki, sähkömagneettinen spektri, lämpösäteily ja ionisoiva säteily puuttuvat.
- Kieli: tehtävässä 9-19 ”Lämpötila putoaa noin” 2,4 ”-kertaisesti” (→ noin 2,4-osaan); ”Myös röntgenputki on kiihtyvän varauksen lähde” (→ röntgenputkessa säteilyn lähteenä on kiihtyvässä liikkeessä oleva varaus); tehtävässä 9-10 ”ihminen ei hehku näkyvää valoa” (→ ei säteile).
- Termit: ”kurssilla Aine, säteily ja kvantittuminen” ja ”opintojaksossa Aine, säteily ja kvantittuminen”; yksikkö on välillä luku, välillä oppitunti (”kuten oppitunnin tummanpunaisella hehkulla”); Auringon lämpötila on 5772 K, 5773 K ja ”Auringon pinta on noin” 5800 K.

**Makuasiat**
- ”Celsiusasteet ovat” t = T − 273,15 K: oikea puoli on kelvineinä.
- Tehtävän 9-18 vaihtoehto noin 13 K suurempi on nimellisarvoilla täsmälleen oikea (865,1 − 852,4 = 12,7 K) ja väärä vain epävarmuusperustelun kautta.
- ”pään- ja hihansuut”: päänsuu ei ole sana (→ pääntie ja hihansuut).

Ei arvioitu: Sentinel-2-taulukon arvot, Ylen artikkelin sisältö, kolme YTL-linkkiä ja vastauskenttien hyväksymisvälit.

### /fy7-10 Valon heijastuminen ja taittuminen

**Varmat virheet**
- Tehtävä 10-4, järkevyystarkistus: ”$\approx 0{,}866$”. 1,52 · sin 34,7° = 0,8653 eli 0,865, ei 0,866 (= sin 60,0°). Korjaus: ”≈ 0,865 ≈ sin 60,0° = 0,866 (ero pyöristyksestä)” tai kulma 34,73°.
- Tehtävä 10-15, järkevyystarkistus: ”Oikealla kulmalla $1{,}33 \cdot \sin 35{,}2^\circ = 0{,}766$”. Tulo on 0,7667 eli 0,767. Korjaus: ”≈ 0,767 ≈ 0,766” tai kulma 35,17°.

**Todennäköiset ongelmat**
- Luvun avauskysymys selitetään väärällä mekanismilla. Teoria: ”pilli näyttää katkeavan vedenpinnan kohdalla”; mallivastaus: ”Koska katsot vinosti, ylemmäs nostettu osa näkyy samalla sivuun siirtyneenä.” Tasaisen vedenpinnan läpi pilli näyttää taittuvan, koska näennäinen nousu kasvaa jatkuvasti syvyyden mukana; sivuttainen hyppäys syntyy lasin kaarevan sivuseinän läpi katsottaessa. Avauskuva (”Pillin vedessä oleva osa näyttää siirtyneen sivuun”) on sivukuva eli juuri sivuseinätapaus, ja valokuvan kuvateksti myöntää seinämän vaikutuksen (”Vedenpinnan yläpuolella kuvaa vääristää lasin seinämä.”). Korjaus: joko ilmiöksi ”pilli näyttää taittuvan” ylhäältä katsottuna ja uusi avauskuva, tai katkeamisen selitys kaarevan sivuseinän taittumisella.
- Selitystehtävän mallivastaus: ”Pilli näyttää katkeavan juuri vedenpinnan kohdalla, koska siinä valo vaihtaa ainetta.” Syy on, että vain vedessä oleva osa nähdään veden läpi; arviointikriteeri sanoo tämän oikein. Korjaus: mallivastaus kriteerin mukaiseksi.
- Tehtävä 10-13: ”astelevyltä luetut kulmat ovat noin asteen tarkkoja, joten kolmas numero on jo epävarma”, vaikka astelevyssä on viivat vain kymmenen asteen välein. ± 1°:n tarkkuudella n = sin 51° : sin 29° = 1,60 … sin 49° : sin 31° = 1,47, joten jo toinen numero on epävarma. Korjaus: vastaus ”n ≈ 1,5” (hyväksy 1,47–1,60) tai yhden asteen jaotus.
- Tehtävä 10-9: ”Hae MAFY-taulukosta veden taitekerroin”; ratkaisu käyttää arvoa 1,333 (36,2°), mutta luvun omassa taulukossa on 1,33, jolla tulee 36,3°. Korjaus: hyväksy 36,2–36,3°.
- Sama kuvaaja luetaan kahdella tavalla: mittausosassa ”Sovitettu suora kulkee likimain origon ja pisteen” (0,60; 0,89) kautta, tehtävässä 10-18 samasta kohdasta luetaan 0,90 ja saadaan k = 1,50 ja 22,5°. Lukema 0,89 antaa 1,475–1,49 ja 22,7–22,9°. Korjaus: lue pisteet yhdenmukaisesti ja ilmoita hyväksytty väli (noin 22,3–22,9°).
- Tehtävä 10-17: ”Valitse väärä rivi tai viimeinen vaihtoehto, jos laskussa ei ole virhettä.” Myös rivi 4 on väärä väite; mallivastaus: ”Rivi 4 on laskettu oikein rivin 3 arvosta, mutta väärä arvo antaa väärän kulman.” Kaksi puolustettavaa vaihtoehtoa. Korjaus: ”Valitse rivi, jolla virhe tehdään (ensimmäinen virheellinen rivi)”.
- Näennäisen syvyyden kuva vastaan tehtävä 10-22: kuvassa näennäinen paikka on siirtynyt selvästi katsojaa kohti, mutta vaihtoehtoinen teksti sanoo ”ne kohtaavat kolikon yläpuolella” ja tehtävä 10-22 ”Oletetaan, että esine näyttää olevan suoraan todellisen paikkansa yläpuolella.” Eroa ei selitetä. Korjaus: yksi virke tehtävään (kahdella silmällä katsottaessa …) ja vaihtoehtoiseen tekstiin ”ja hieman katsojan puolella”.
- Termit ja otsikot: ”Oppilas laskee säteen taitekulman ilmassa.” (muualla opiskelija); ”mittapisteet” ja ”kulmanmittarilla” muualla käytettyjen sanojen mittauspisteet ja astelevy rinnalla; otsikko ”KUVAAJAN LUKEMINEN” tehtävissä 10-13 (astelevyn kuva) ja 10-14 (lasketut sinit).
- Tehtävän 10-13 astelevykuva: asteikon numerot ovat pientä harmaata tekstiä (noin 10 px puhelimessa), ja alempi 20 osuu taittuneen säteen päälle. Korjaus: suurenna numerot ja lisää jaotusta.

**Makuasiat**
- ”Laki seuraa aaltorintamien kääntymisestä” todetaan johtamatta; Huygensin kahden kolmion johto mahtuisi viiteen riviin.
- ”Siksi järven pinta peilaa iltaisin rannan puut”: ilta ei liity annettuun syyhyn (loiva katselukulma).
- Epävarmuutta käsitellään kolmella tavalla (sovituksen ΔA, min–max tehtävässä 10-16, ”kolmas numero on jo epävarma”) ilman yhdistävää virkettä.

Ei arvioitu: vastauskenttien hyväksymisvälit (10-9, 10-13, 10-18).

### /fy7-11 Dispersio: prisma ja sateenkaari

**Varmat virheet**
- Tehtävä 11-17: vastaus ”$0{,}98^\circ$”. Tarkka arvo on 0,966° eli 0,97° (lähtökulmat 34,839° ja 35,804°); 0,98° syntyy ohjeesta ”Laske välivaiheiden kulmat sadasosa-asteen tarkkuudella”, joka on ristiriidassa sivun oman säännön ”Älä pyöristä välituloksia” kanssa. Sivu myöntää eron itse: ”tarkoilla välituloksilla $0{,}966^\circ \approx 0{,}97^\circ$”. Myös järkevyystarkistuksen poikkeamakulmat 29,83° ja 30,81° ovat pyöristyksen tuotetta (tarkat 29,84° ja 30,80°). Korjaus: poista pyöristysohje, vastaukseksi 0,97° ja tarkistin hyväksymään se.
- Tehtävä 11-13, sijoitus: 4 · 39,56° = 158,24°, mutta sivulla ”$= 158{,}25^\circ - 117{,}60^\circ$”; sitten tulos ”$= 15{,}65^\circ$” ja vastaus 15,6°, mikä näyttää viitosen pyöristämiseltä alaspäin. Tarkat arvot: β = 39,5615°, θ = 40,646°, h = 15,646°, joten lopputulos 15,6° on oikein mutta välivaiheet eivät. Korjaus: näytä β = 39,561° ja θ = 40,646°.
- Sateenkaarikuvaajan vaihtoehtoinen teksti ja tehtävä 11-18: tekstissä ”punaisen valon (n = 1,332)” ja maksimi 42,3°. Taitekertoimella 1,332 maksimi on 42,22° eli 42,2°; 42,3° kuuluu leipätekstin arvolle 1,3315. Tehtävä 11-18 käyttää samoin arvoa 1,332 ja vertaa tulosta kulmaan 42,3°. Korjaus: 1,3315 molempiin.

**Todennäköiset ongelmat**
- Sivusateenkaari: ”punainen on sisäreunalla noin” 50°:n ja violetti ulkoreunalla noin 54°:n kulmassa. Sivun omilla taitekertoimilla minimit ovat 50,5° ja 53,5°, joten pyöristys vastakkaisiin suuntiin tekee kaaren leveydeksi 4° oikean 3°:n sijasta. Korjaus: ”noin 50,5°” ja ”noin 53,5°”.
- Tehtävä 11-10: ”todellinen lyhyt välähdys etenee hieman hitaammin ryhmänopeudella”. Kysytylle suureelle ero ei ole pieni: N-BK7-lasin ryhmätaitekertoimilla (1,5348 ja 1,5820) saapumisero 5,00 km:n kuidussa on noin 790 ns eli kolminkertainen mallivastaukseen 265 ns verrattuna. Korjaus: sano, että todellinen ero on moninkertainen, tai kysy vaihenopeuksilla laskettujen kulkuaikojen eroa.
- Taitekerrointaulukko: ”Ilman taitekerroin on” 1,0003, ”joten se on pyöristetty ykköseksi”, mutta taitekertoimet annetaan viidellä numerolla, jolloin 1,0003 vaikuttaa; veden sarake näyttää tyhjiöön ja lasin sarake ilmaan verratulta. Korjaus: alaviite tai nelinumeroiset arvot.
- Tasoja 2–3 kantaville taidoille ei ole esimerkkiä: esimerkit 1–3 ovat yhden pinnan taittumisia, mutta prisman poikkeamakulma (11-11, 11-17, 11-21) ja sateenkaaren kaava θ = 4β − 2α (11-5, 11-13, 11-15, 11-18, 11-19, 11-20) jäävät ilman. Korjaus: korvaa esimerkki 3 koko prisman läpikululla tai lisää neljäs esimerkki.
- Johdon aukko: ”heijastuksessa kulman $180^\circ - 2\beta$” todetaan kertomatta, miksi kulma takapinnalla ja ulostulossa on jälleen β (kahden säteen muodostama tasakylkinen kolmio). Korjaus: yksi virke ja β merkittynä kuvaan kaikkiin kolmeen kohtaan.
- Koe 2 jää ilmaan: ”pienin poikkeama” esiintyy vain kokeen otsikossa; johtopäätös ja teoria eivät käsittele sitä, vaikka simulaatio näyttää sen. Korjaus: yksi teoriavirke ja kohta johtopäätökseen.
- ”Siksi jokainen katsoja näkee oman sateenkaarensa.” ei seuraa edeltävistä värejä koskevista virkkeistä; todellinen syy on, että kaari on suuntien joukko katsojan oman vastapisteen ympärillä.
- Simulaation kuvaus: ”prismassa se hajoaa seitsemäksi värisäteeksi” vahvistaa seitsemän värin virhekäsitystä. Korjaus: malli piirtää jatkuvasta spektristä seitsemän esimerkkiaallonpituutta.
- Termit: pisaran poikkeamakulma on ”Kokonaiskääntymä” (keksitty sana), prismalla poikkeamakulma; ”huippukulma” oppikirjojen taittavan kulman sijasta; pohjatiedoissa ”Snellin laki”, tekstissä taittumislaki; ”vastapiste” puuttuu käsitekorteista, vaikka sitä käytetään kymmeniä kertoja.
- Kieli: ”Valo palaa siis takaisin aurinkoa kohti, mutta kääntyneenä.” (miten kääntyneenä?); esimerkissä 2 ”Taitekerroin olisi pitänyt kertoa eikä jakaa” on väärin päin; tehtävässä 11-14 ”kolmen lasityypin taitekertoimet”, vaikka akryyli on muovi; ”Taulukon aallonpituudet ovat tyhjiössä.” ennen kuin taulukkoa on näytetty.
- Otsikon Ydinajatus alla on ennusteeseen vastaamattomalle lukijalle vain tilaviesti ”Et ole vielä vastannut: siirry ennusteeseen.”, joten otsikolla ei ole sisältöä.

**Makuasiat**
- Tehtävä 11-19: yhdellä rivillä kaksi vastausta, 1,66° ja 1,7°; tehtävä 11-14: välitulos 0,765° ja vastaus 0,76° näyttää alaspäin pyöristykseltä (tarkka 0,7646°).
- Dispersio on LOPS:ssa pieni asia, mutta luku kantaa prisman geometrian, sateenkaaren johdon, vastapisteen ja sivusateenkaaren; 7 tehtävää 21:stä on sateenkaarikulman laskemista.
- Avauskuvassa sivusateenkaari lähes koskettaa pääkaarta (todellinen väli noin 8°).

### /fy7-12 Kokonaisheijastuminen ja valokuitu

**Varmat virheet**
- Tehtävä 12-19: kaksitasoisessa tehtävässä on kaksi puolustettavaa vaihtoehtoa. t = 4,9 · 10⁻⁴ s, avain 10⁻³ s (”Kerroin 4,9 on yli”), mutta kymmenpotenssimuodosta luettuna suuruusluokka on tarjottu 10⁻⁴ s; sääntö annetaan rajalla 3, vaikka se on √10 ≈ 3,16. Virhepäätelmä (harhavaihtoehto ”Valo kulkee nopeudella $c$ myös kuidussa”) antaa 3,3 · 10⁻⁴ s ja samalla säännöllä saman 10⁻³ s. Korjaus: L = 200 km (9,8 · 10⁻⁴ s; L : c antaa 6,7 · 10⁻⁴ s) tai aika millisekunteina.
- Tehtävä 12-18: ”Kolme merkitsevää numeroa kuten rajakulma ja valon nopeus”, vaikka ratkaisu itse antaa kuvaajan lukematarkkuudeksi ± 0,02. n₁ = 1,74 ± 0,02 antaa v = (1,72 ± 0,02) · 10⁵ km/s, joten kolmas numero ei ole perusteltu. Korjaus: ”tarkkuutta rajoittaa kuvaajan lukematarkkuus” ja vastaus 1,7 · 10⁵ km/s tai ilmoitettu hyväksymisväli.
- Tehtävät 12-21, 12-23 ja 12-24: pyöristyssääntö vaihtelee. 12-21: ”Kaksi merkitsevää numeroa, koska taitekertoimien erotus” rajoittaa; 12-23 toteaa erotuksen 0,03 olevan ”yhden merkitsevän numeron luku” mutta vastaa 17,3°; 12-24 sanoo ”Tarkkuutta rajoittaa taitekertoimien erotus” mutta antaa 16,1 mm. Taitekertoimien ± 0,005:n epävarmuus muuttaa tuloksia välille 14,1–20,2° ja 14,5–18,1 mm. Korjaus: yksi sääntö; joko nelinumeroiset taitekertoimet tai vastaukset 17° ja 16 mm.
- Tehtävä 12-19, järkevyystarkistus: ”Tyhjiössä sama matka kuluisi ajassa”. Matka ei kulu. Korjaus: ”Tyhjiössä samaan matkaan kuluisi aika 3,3 · 10⁻⁴ s”.

**Todennäköiset ongelmat**
- Rajatapaus α = α_r käsitellään kahdella tavalla: tehtävässä 12-11 ”suurempi kuin rajakulma tai yhtä suuri” ja tehtävässä 12-23 ”vähintään rajakulmassa”, mutta tehtävässä 12-17 täsmälleen rajakulma on erillinen väärä vaihtoehto (”Valo kulkisi pitkin vedenpintaa vain”) ja teoria vaatii aidosti suuremman kulman. Korjaus: yksi teoriavirke siitä, kummalle puolelle raja lasketaan.
- YO-linkki ei vastaa sivua: ainoa viite on ”kangastuksen synty”, mutta kangastusta ei käsitellä luvussa. Korjaus: lyhyt kappale ja tehtävä kangastuksesta tai linkki rajakulma- tai kuitutehtävään.
- Arviointikriteeri ”Selitän, että kuoren pienempi taitekerroin saa ytimen pitämään valon” toistaa kriteerit 1 ja 3. Korjaus: erillinen kriteeri (esimerkiksi kulmat mitataan normaalista).
- Itsearviointi: ”Osaan laskea, milloin valo kokonaisheijastuu” ja ”Osaan laskea rajakulman.” ovat lähes sama taito, eikä kulkuaikatavoitteella ole riviä.
- Kokeen 1 vihjeet: ”Vihje 1: ohjaava kysymys” sisältää toteamuksen ja ohjeen (”Etsi taulukosta kohta”), ja ”Vihje 2: mikä yhteys” sisältää ohjaavan kysymyksen; sisällöt ovat vaihtaneet paikkaa.
- Termit ja kieli: käsitekortin otsikko on Kokonaisheijastus ja määritelmässä ”tiheämmästä aineesta” ilman sanaa optisesti (lainausta ei vahvistettu), kun sivun termi on kokonaisheijastuminen (myös tehtävässä 12-24 ”Kokonaisheijastukseen vaaditaan”); tehtävässä 12-23 ”Pyöristä suurin arvo alaspäin” ei kerro, minkä suurin arvo; tehtävien 12-9 ja 12-18 kuvaajan vaihtoehtoisessa tekstissä ”yhden sadasosan kymmenen kerrannaisten”.
- Rajakulmaa esittävä kuva: kulmassa α = α_r pintaa pitkin kulkeva säde on piirretty vahvana ja heijastunut himmeänä, vaikka rajakulmassa heijastuu jo lähes kaikki. Korjaus: vaihda viivojen vahvuudet.
- Timanttikuva (”palaa ylöspäin ulos kiven yläosasta”): timantista poistuva säde ylittää pinnan suorana ilman taittumista, vaikka n = 2,42; noin 8°:n tulokulmalla taittumista puuttuu noin 11°. Korjaus: piirrä taittuminen.
- Tehtävän 12-24 kuva: nimiö R + a on katkoviivan vieressä nimiön R − a lähellä, joten puhelimessa ne näyttävät kuuluvan samaan janaan. Korjaus: siirrä nimiö oikean janan viereen.
- Tehtävien 12-9 ja 12-18 kuvaaja: puhelimessa yksi 5°:n ruutu on noin 6 px, ja 15°:n nimiö puuttuu, joten ilmoitetut lukematarkkuudet (± 1°, ± 0,02) ovat optimistisia. Korjaus: suurenna kuvaajaa tai rajaa aluetta.

**Makuasiat**
- Ennuste 2: 30°:n kulmasta akseliin nähden ei sanota, onko se ilmassa vai ytimessä; vain kuva ratkaisee.
- Avausilmiö on merikaapeli (yksimuotokuitu), mutta koko malli on säteiden siksak; puoli virkettä mallin rajasta riittäisi.
- ”Vaarallisin on säde” (→ kriittisin).

Ei arvioitu: simulaatio ei käynnistynyt tarkastuksessa, joten sitä ei voitu arvioida; vastauskenttien hyväksymisvälit.

### /fy7-14 Ohuen kalvon interferenssi

**Varmat virheet**
- Tehtävä 14-14, periaate: ”Taitekerroin pitää olla saippuavedelle sopiva”. Nesessiivilauseessa on genetiivi. Korjaus: ”Taitekertoimen pitää olla …”.
- Tehtävä 14-17, järkevyystarkistus: ”Pinnoite vähentää heijastusta yli puoleen”. Vähennys on 1 − 1,3 : 4,3 ≈ 70 % eli alle kolmasosaan; ”yli puoleen” luetaan päinvastoin. Korjaus: ”yli puolella” tai ”alle kolmasosaan”.

**Todennäköiset ongelmat**
- Tehtävä 14-10, järkevyystarkistus: ”joten kalvo näyttää tässä kohdassa sinivihreältä”. 240 nm:n kalvon heijastusmaksimi on noin 426 nm:ssä ja heijastus 550 nm:ssä enää noin neljännes maksimista, joten väri on sininen; sivun oma värikaista on sininen välillä 220–260 nm, ja viereistä 250 nm:n kalvoa sanotaan sinivioletiksi ja sinertäväksi. Korjaus: ”siniseltä”.
- Tehtävä 14-6, periaate: ”Kääntyminen ei riipu siitä, tuleeko valo kohtisuoraan.” Yleisenä väitteenä väärä (p-polarisoidun valon vaihe muuttuu Brewsterin kulmassa), ja seuraava luku on polarisaatio. Korjaus: ”Kääntyminen ei johdu kohtisuorasta tulosta, vaan taitekertoimien järjestyksestä.”
- Tehtävä 14-24: ”$\lambda_\text{min} \approx 466\,\text{nm}$” ja ”kolme merkitsevää numeroa kuten taitekerroin”. Kuvaajasta, jonka ruutuviivat ovat 50 nm:n välein, ei lueta arvoja 466 ja 621 nm; tulos kestää lukuvirheen (k = 2, d = 346–353 nm), mutta tarkkuus on ristiriidassa tehtävän 14-17 kanssa. Korjaus: lukemat ”noin 465 nm” ja ”noin 620 nm”, vastaus ”noin 350 nm” ja hyväksytty väli näkyviin.
- Esimerkki 3 ja tehtävä 14-22 a: ”puuttuu oranssi valo” ja ”puuttuu punainen”. Öljykalvon (n = 1,47) heijastuksen minimi vedellä on 2,0 % ja maksimi 5,7 %, kuten sivu itse laskee kohdassa 14-22 c; valo heikkenee noin kolmasosaan, ei puutu. Korjaus: ”heijastuu heikoimmin”.
- Testaa ja arvioi, laskutehtävä 3 (”Saippuakalvon ( $n = 1{,}33$ ) paksuus on eräässä kohdassa”) on tehtävä 14-15 b samoilla luvuilla (250 nm, vastaus 443 nm). Korjaus: vaihda paksuus (esimerkiksi 290 nm → 514 nm).
- Termi ”koskettumisviiva” tehtävässä 14-23 ja sen kuvassa on keksitty. Korjaus: ”kosketusviiva”.
- Vastausten katkelmat: tehtävässä 14-8 ”Aallonpituutta, kolme merkitsevää numeroa kuten paksuus”; tehtävässä 14-24 virke alkaa ”Ja $d \approx 350\,\text{nm}$” ja vastauslohko näyttää arvon k = 2, vaikka vastauskenttä kysyy nanometrejä.
- Teoria: ”heijastus pienenee pinnasta noin” on kömpelö. Korjaus: ”pinnan heijastus pienenee noin 4,3 %:sta noin 1,3 %:iin”.

**Makuasiat**
- Tehtävä 14-14: hyväksytty väli 1,27–1,36 hukkaa numeron, jonka aineisto tukee (kaikki rivit antavat 1,327…1,342); origon kautta pakotettu suora antaisi 1,33.
- Otsikko ”Hyvin ohut kalvo on musta” liioittelee; leipäteksti sanoo oikein lähes mustalta.
- Tehtävä 14-18: ”Kerroin 9,96 on yli” kolmen: √10-sääntöä käytetään selittämättä, ja harhavaihtoehto 10² m ei ole uskottava.

Ei arvioitu: simulaatio ei käynnistynyt tarkastuksessa, joten kolmen kokeen taulukot jäivät tyhjiksi; toiminta kannattaa tarkistaa oikealla puhelimella.

### /fy7-15 Valon polarisaatio

**Varmat virheet**
- Tehtävä 15-17: ”Kolme merkitsevää numeroa kuten mittauspisteiden kulmat”. Taulukon kulmat ovat 0, 15, 30 … 90 (kaksi numeroa), tavoite 40 % ja mittausarvot 0,51 ja 0,26 kaksinumeroisia, joten perustelu vastaukselle 50,8° ei pidä. Korjaus: vastaus 51°, ja 50,8° vain Malusin lain tarkistuksena.
- Testitehtävä 2: ”Mikä tämä ero kertoo aalloista?” Korjaus: ”Mitä tämä ero kertoo aalloista?”

**Todennäköiset ongelmat**
- Tehtävä 15-17: ”koska käyrä on näillä pisteillä lähes suora”. Ratkaisun omalla perusteella pisteiden (45°; 0,51) ja (60°; 0,26) välinen suora antaa 45° + 15° · (0,51 − 0,40) : 0,25 = 51,6°, joten huolellinen opiskelija lukee 52°, ei 51°. Korjaus: lukema ”noin 51–52°” ja hyväksymisväli sen mukaan, tai arvot 0,50 ja 0,25.
- Tehtävä 15-5: välitulos ”$= 67{,}55^\circ$” ja vastaus 67,5°. Tarkka arvo on 67,548°, joten kumpikin on oikein, mutta näytetystä välituloksesta opiskelija pyöristää 67,6°. Korjaus: näytä 67,548° tai 67,5°.
- Teoria, Malusin laki mittausaineistossa: tehtävä antaa epävarmuuden ΔA = 2,4 lx ja vakiotermin B = 14,6 lx mutta ei kulmakerrointa, ja ratkaisu tuo sen ulkopuolelta: ”Ohjelman laskema tarkka arvo on” 360,7 lx. Kuvaajasta voi lukea vain noin 360 lx. Korjaus: vastaus 360 lx kuvaajasta ja 360,7 lx vahvistuksena, tai anna A tehtävässä.
- Tunnuksella I₀ on kaksi merkitystä: ”$I_1 = \tfrac{1}{2} I_0$” (I₀ polarisoimaton lampun valo) ja Malusin laissa ”missä $I_0$ on analysaattoriin tulevan polarisoituneen valon intensiteetti”. Juuri tätä sekaannusta esimerkki 4 testaa. Korjaus: Malusin laki muodossa I = I₁ cos² θ kaikkialla.
- Tehtävä 15-11: ”Kolme merkitsevää numeroa kuten taitekertoimessa.”, vaikka n₂ = 1,520 on annettu neljällä numerolla; rajoittava arvo on n₁ = 1,00. Korjaus: oikea perustelu.
- Tehtävien merkintä: 22 tehtävää 25:stä on merkitty syventäviksi, myös kaikki yhdeksän otsikon ”Taso 1 · perusharjoitus” alla; ydinpolulla on vain 15-1, 15-6 ja 15-20. Korjaus: merkitse perustason tehtävät ydintehtäviksi.
- Teoria: ”Kahdella polarisaattorikalvolla voi siis tutkia, onko valo polarisoitunutta”, vaikka tutkimiseen riittää yksi kalvo; kaksi tarvitaan polarisoidun valon tuottamiseen ja analysointiin. Korjaus: muotoile uudelleen.
- Taso 3 on enimmäkseen yhden kaavan sijoituksia (15-21, 15-22, 15-23); vain 15-24 ja 15-25 ovat moniosaisia. Puuttuu osittain polarisoitunut valo, todellisen kalvon läpäisy ja mittauksen suunnittelu.
- Kieli: ”kirkkaus muuttuu kiertäessä” (→ linssiä kierrettäessä); ”polarisaatiosuodatin” ja ”polarisaatiosuodin” vaihtelevat; virke ”Todellisissa mittaussarjoissa mittauspisteet eivät yleensä sijaitse täsmälleen samalla suoralla mittausepävarmuuden vuoksi.” toistuu sanasta sanaan kolmesti, kerran tehtävänannon keskellä.
- Ennusteen 1 kuvaajan vaihtoehtoinen teksti: ”käyrä laskee aluksi loivasti ja sitten jyrkemmin arvosta 1 arvoon 0”; piirretty cos²-käyrä loivenee uudelleen lähellä 90°:ta, joten teksti kuvaa eri muotoa. Korjaus: lisää loppuosan loiveneminen.

**Makuasiat**
- Tehtävä 15-24: ”Kolme ihanteellista polarisaattoria on peräkkäin”, ja sitten niiltä ”mitataan” hajontaa sisältäviä arvoja.
- Käsitekortteja on yksi (Polarisaatio); läpäisysuunta, analysaattori ja Brewsterin kulma puuttuvat.
- Kuvien viivoitus merkitsee läpäisysuuntaa, mikä muistuttaa juuri korjattua aitamallia; yksi virke kuvatekstiin auttaisi.

Ei arvioitu: simulaatiota ei ajettu (vain oletustila); MAFY-taulukon arvo 1,520; tehtävän 15-17 hyväksymisväli.

### /fy7-16 Soveltava luku: langaton lataus, induktioliesi ja kuituyhteys

**Varmat virheet**
- Koe 1, vihje 3 vastaan ratkaisu: vihje ”$0{,}869\,\text{V} : 4{,}40\,\text{V}$ ja tulos prosentteina.” antaa 19,75 % eli 19,8 %, ratkaisu nelinumeroisilla lukemilla 19,74 % eli 19,7 % ja perustelee sen sanoilla ”kolmella merkitsevällä numerolla kuten lukemat”. Vihjettä seuraava opiskelija päätyy pyöristysrajan toiselle puolelle. Korjaus: sama tarkkuus vihjeeseen ja ratkaisuun (tai ”noin 20 %”) ja oikea tarkkuusperustelu.
- Pohjatiedot: kortti ”Lenzin laki” sisältää tekstin ”Muuttuva kenttä synnyttää metalliin pyörrevirtoja, jotka lämmittävät sitä.”, joka kuvaa pyörrevirtojen lämmitystä eikä Lenzin lakia. Korjaus: otsikoksi ”Pyörrevirrat” tai itse laki.
- Tehtävä 16-17, tehtävänanto: ”päässä laturista” edellä mitat 3 mm ja 6 mm ilman genetiivin päätettä. Korjaus: ”3 mm:n ja 6 mm:n päässä”.

**Todennäköiset ongelmat**
- Resistanssin rooli on teoriassa ja ylimmän tason tehtävissä vastakkainen: teoria ja testitehtävä sanovat, että virrat kulkevat ohuessa kerroksessa, ”jonka resistanssi on suuri”, joten pohja lämpenee nopeasti; tehtävissä 16-20 ja 16-23 ”Kattilan C resistanssi on kaksinkertainen, joten sen teho on puolet”. Kumpikin pätee omalla oletuksellaan, mutta sivu ei sano sitä. Korjaus: virke tehtävään 16-23 c (mallissa jännite on annettu; liedessä kelan virta on annettu, ja silloin suuri resistanssi lisää tehoa).
- Pysähdy ja mieti -vastaus: ”Pienempi vuo ja sen muutos indusoivat pienemmän jännitteen.” Vuo itse ei indusoi mitään, vain sen muutosnopeus. Korjaus: ”Vuon huippuarvo pienenee, joten vuo muuttuu hitaammin ja jännite on pienempi.”
- Tehtävä 16-18: kuvaajasta luetaan puolittumismatka 10 km ja sitten lasketaan seitsemän puolittumista. Lukema 9,5 km antaa 0,61 % ja 10,5 km 0,98 %, kun vastaus on 0,78 % kahdella numerolla, eikä käyrään ole merkitty pisteitä. Korjaus: sano, että puolittumismatka osuu ruutuviivalle, tai hyväksy leveä väli. Lisäksi kysymyksessä on ”saman kuidun pituus” ja ratkaisussa ”uuden kuidun pituus”.
- Tehtäväsarja on vino: noin puolet 23 tehtävästä on kahta kaavaa A = aL ja A = 10 dB · lg(P₀ : P) (16-1, 16-2, 16-7, 16-8, 16-10, 16-14, 16-15, 16-18, 16-19, 16-21); yksikään ydintehtävä (16-2, 16-6, 16-10, 16-13) ei käytä luvun omaa induktiokaavaa, eikä mikään tehtävä kokonaisheijastumista, vaikka ensimmäinen tavoite nimeää sen.
- YO-taso saavutetaan vain osin: 16-22 ja 16-23 ovat hyviä moniosaisia tehtäviä, mutta sivun linkittämä YO-tehtävä (induktiolieden energiatehokkuus) on selitä ja perustele -tehtävä, eikä sarjassa ole yhtään avointa kirjallista selitystehtävää liedestä.
- Termit: ”Kokonaisheijastus pitää valon kuidussa” (muualla kokonaisheijastuminen); tehtävässä 16-17 ”taajuus, kierrosluku ja lähetinkäämin virta eivät muutu” (→ kierrosten lukumäärä); lieden kela on tekstissä ”litteä kuparikela” ja kuvatekstissä ”Lasin alla olevassa käämissä kulkee vaihtovirta”; etäisyys on simulaatiossa z ja tehtävissä 16-13 ja 16-22 d.
- ”Siksi laturin ja puhelimen väli on vain muutamia millimetrejä.” seuraa kuvan värejä selittävää virkettä, joten ”Siksi” ei viittaa mihinkään. Korjaus: siirrä virke ennen kuvan kuvausta.
- Langattoman laturin kuva (3 mm / 20 mm): tekstin mukaan ”vihreä kolmio näyttää kentän suunnan käämin keskellä”, mutta kolmio näkyy vain oikeassa paneelissa; vasemmassa sen kohdalla on valkoinen nimiölaatikko, joka myös katkaisee kenttäviivat. Korjaus: kolmio molempiin paneeleihin ja nimiö sivuun.
- Tehtävän 16-17 kuva: tehtävä vaatii laskemaan kuusi tummennettua viivaa kapeasta kaistasta johdinpisteiden vieressä; puhelimen leveydellä niitä ei erota luotettavasti edes suurennettuna. Korjaus: suurennos välistä tai numeroidut viivat.
- Viimeistelemätöntä tekstiä: otsikko ”3. Laskutehtävä: Laske: talon kuitu” (kaksinkertainen nimiö); valokuvatiedoissa ”Induktionshäll. Grillo. lähde, CC BY-SA 3.0” (ruotsinkielinen tiedostonimi ja irrallinen sana lähde); osion 1. Pohdintatehtävä toinen kohta on lasku (”Kuidun lopussa valon teho on sadasosa alun tehosta.”).

**Makuasiat**
- ”Ei tarvita” esiintyy ratkaisuissa 14 kertaa, ja yhden rivin tehtävillä on koko kahdeksanosainen ratkaisurunko.
- Tehtävässä 16-11 on yhtä aikaa ΔT = 85 K ja η = 85 %.
- ”Kenttäviivat on piirretty yhtä suurin vuoaskelin”: vuoaskel on keksitty sana.

Ei arvioitu: simulaatio ei käynnistynyt tarkastuksessa (sen lukemat laskettiin erikseen ja ne täsmäävät); lähdeviitteen ”Yootech-latausalustalla ja…” katkeaminen voi olla tarkoituksellinen lyhennys; Corningin ja Cinian lukuja ei verrattu lähteisiin.

### Tarkistuksessa kumoutuneet väitteet

- /fy7-2, avauskuvan vaihtoehtoinen teksti ”kaksi eri korkuista piikkiä”: väite kirjoitusvirheestä ei pidä, sillä sekä erikorkuinen että eri korkuinen ovat kielenhuollon ohjeiden mukaan hyväksyttyjä.
- /fy7-2, tehtävä 2-22 ”laske protonien kiertotaajuus”: kiertotaajuus on käypä termi, joten termihuomautusta ei otettu mukaan.
- /fy7-3, tehtävä 3-14, väite pyöristyksestä 1,255 → 1,26: pienimmän neliösumman kulmakertoimella tulos on 1,256, joten näytetty 1,26 on oikein.
