# Liite A. Edellisen kierroksen raportti (13 lukua, FY6-koe, kieliversiot, simulaatiot, saavutettavuus)

Teksti on sellaisenaan edelliseltä kierrokselta. Kaksi sen kohtaa on tarkentunut: suuruusluokan sääntö "yli noin 3" opetetaan luvussa /fy1-1 (ei opettamaton, vaan vain siellä), ja väärien näytettyjen vastausten määrä on koko sivustolla kaksi (ei nolla).

### 1. Yhteenveto

Laajennetussa otoksessa (13 oppituntia seitsemältä kurssilta, koko FY6-esimerkkikoe, kolme kieliversiota, kahdeksan simulaatiota) laskin uudelleen noin 400 tehtävää ja esimerkkiä, enkä löytänyt yhtään väärää lopputulosta. Virheet ovat perusteluissa, taulukkoarvoissa ja monivalintojen avaimissa. Tärkein korjaus on merkitsevien numeroiden ja suuruusluokan säännöt: sivusto soveltaa niitä ristiriitaisesti, ja kahdessa monivalinnassa oppilaan oikea päättely merkitään vääräksi. Toiseksi tärkein on ylin tehtävätaso, joka jää useimmissa luvuissa yhden tai kahden sijoituksen laskuiksi, vaikka sivujen omat YO-linkit vaativat sovitusta, johtamista ja usean luvun yhdistämistä. Kolmanneksi teoria, käsitekortit ja tehtävät eivät osu yksiin: käsitelistoissa on termejä, joita luku ei opeta, ja teoriassa asioita, joita mikään tehtävä ei harjoita. Englanninkielinen versio on numeroiltaan identtinen mutta kieleltään käännösmäinen, eikä Selkeä suomi ole selkokieltä vaan samaa tekstiä lyhyemmin virkkein.

### 2. Arvosanat

| Osa-alue | Arvosana | Perustelu |
|---|---|---|
| a) Fysiikan ja matematiikan oikeellisuus | 8 | Lopputulokset ovat oikein koko otoksessa, mutta pyöristys- ja suuruusluokkasäännöt, yksi taulukkoarvo ja muutama määritelmä ontuvat. |
| b) Pedagogiikka | 8 | Ennusta–tutki–päättele-ketju ja virhekäsitysten käsittely ovat vahvoja, mutta ratkaisupohja kuormittaa ja taso 3 on liian helppo. |
| c) Opetussuunnitelman vastaavuus | 7 | Sisällöt kattavat kurssit, mutta YO-tason soveltaminen ja osa keskeisistä käsitteistä (lämpöpumppu, Φ = BA cos α, haihtuminen) puuttuu. |
| d) Kieli | 8 (FI), 6 (EN), 7 (Selkeä suomi) | Suomi on selkeää mutta mallipohjaista; englannissa on käännössuomea ja suomenkielisiä jäänteitä. |
| e) Kuvat ja ulkoasu | 7 | Kuvat ovat mittakaavassa ja luettavia, mutta osa on puhelimella pieniä ja generoidut alt-tekstit vuotavat virheitä. |
| f) Käytettävyys ja saavutettavuus | 8 | Kaikki 1 094 osoitetta ja 4 047 sisäistä linkkiä toimivat ja axe löytää vähän, mutta sivut ovat puhelimella 20 000–26 000 px pitkiä. |

### 3. Havainnot vakavuusjärjestyksessä

Merkintä (A) tarkoittaa, että havainto on arvioijan lukema enkä tarkistanut lainausta itse sivun tekstistä. Kaikki muut lainaukset tarkistin. Osoitteet ovat muotoa ruukkilab.fi/…

#### 3.1 Varmat virheet

**Fysiikka ja matematiikka**

1. **/fy3-7, tehtävät 8-5 ja 8-10.** Luku käyttää jään ominaissulamislämpönä arvoa 334 kJ/kg ja kutsuu sitä "taulukon arvoksi" (8-5). Tehtävän 8-10 ratkaisu taas ottaa samasta lähteestä "s = 333 kJ/kg (MAFY-taulukko…)". Korjaus: yksi arvo koko lukuun.
2. **/fy4-8, Johtopäätöksen mallivastaus.** "mekaaninen energia pieneni 9,19 kJ, mikä on täsmälleen 200 N · 45,9 m". Tulo on 9,18 kJ. Korjaus: poista "täsmälleen" tai käytä pyöristämätöntä matkaa.
3. **/fy7-13, tehtävä 13-13.** Näytetty lasku "1·10⁻³ / 1,679·10⁻⁶ = 595,5" antaa 595,59 eli 596, mutta vastaus on "noin 595". Korjaus: näytä d = 1,6793 µm tai hyväksy 595–596.
4. **/fy5-4, tehtävä 4-21, Järkevyys.** "4 g r = 545,6" ei seuraa annetusta säteestä 13,90 m (tulo on 545,4).
5. **/fy5-4, tehtävä 4-8, Järkevyys.** 9,0 m/s² on sivun mukaan "mahdollinen kuivalla asfaltilla", vaikka se vaatii kitkakertoimen 0,92 ja sivun oma simulaatio käyttää arvoa 0,8 (lähtökitka 11,77 kN, 1500 kg).
6. **/fy2-4, tehtävä 4-7.** "36 kJ − 27 kJ = 9,0 kJ … Kaksi merkitsevää numeroa kuten annetuissa energioissa". Vähennyslaskussa ratkaisee desimaalien määrä, joten tulos on 9 kJ.
7. **/fy2-4, tehtävä 4-1.** "energiat annettiin kahden numeron tarkkuudella", vaikka data on 400 J ja 340 J.
8. **/fy7-13, tehtävä 13-25.** "Kaksi merkitsevää numeroa kuten välimatka 2x". Kaksinumeroinen suure on etäisyys L, ei 2x. Samassa tehtävässä kaava "x = 2x/2" on tautologia.
9. **/fy7-5, Magneettivuo.** "Muutoksen suuruutta mitataan magneettivuolla." Vuo ei mittaa muutosta vaan on se suure, joka muuttuu.
10. **/fy6-8, Esimerkki 1 ja tehtävät 8-10, 8-18, 8-20.** "kaikki suureet ovat perusyksiköissä". V ja Ω ovat johdannaisyksiköitä; kirjoita "SI-yksiköissä".
11. **/fy7-13, Ennuste 2.** "sininen valo taipuu prismassakin eniten". Prismassa valo taittuu, ja sivu itse pitää eron muualla.
12. **/fy7-13, Pohjatiedot.** Otsikko on "Suorakulmaisen kolmion sini ja kosini", mutta luku käyttää siniä ja tangenttia.

**Koe (/FY6-koe)**

13. **Tehtävä 7 d.** Kohta kertoo "Akuston nimellisjännite on noin 51 V", vaikka juuri sitä kysytään kohdassa 7 a. Korjaus: "a-kohdan nimellisjännite".
14. **Tehtävä 3.** Pisteytys vaatii pyöristämään lähtötietojen tarkkuuteen, mutta lähtötiedot ovat kaksinumeroisia (5,0 V; 2,0 V; 68 Ω) ja mallivastaukset kolminumeroisia ("13,6 mA"). Korjaus: anna data muodossa 5,00 V tai pyöristä vastaukset.
15. **Johdanto.** Virke "Arvioi laskutehtävissä lyhyesti myös, onko tulos järkevä." on kahdesti.

**Kieli ja rikkinäinen sisältö**

16. **/fy2-4, "Tämän luvun käsitteet (6)".** Kortit Hukkaenergia, Ottoteho, Antoteho ja Ottoenergia harjoittavat sanoja, joita luvun teksti ei käytä (teksti puhuu häviöistä, otetusta tehosta ja hyötytehosta).
17. **/fy3-7, "Tämän luvun käsitteet (20)".** Härmistyminen ja Kriittinen piste ovat listassa mutta eivät teoriassa. Haihtuminen esiintyy vain tehtävässä 8-7, eikä haihtumisen ja kiehumisen eroa selitetä.
18. **/fy5-4, tehtävien 4-21 ja 4-22 kuvien alt-tekstit.** "kappale on 180 asteen kaltevalla pinnalla" ja "kitka Fμ … 188 asteen kulmassa vaakasuuntaan nähden" ovat generaattorin tulostetta ruudunlukijan käyttäjälle. Kirjoita käsin.
19. **/en/fy6-8, tehtävä 8-17.** Kuvan alt-teksti on suomea ("Kuvaaja mittakaavassa: auton käynnistysakun…"), ja YO-tehtävien kuvaukset sivun lopussa ovat suomeksi (A).
20. **/en/fy6-8.** "the voltage R_s I across the internal resistance of the battery is volts" (sana puuttuu) ja "a flat-pack 4.5 V battery" (väärä sana litteälle paristolle).
21. **/fy3-7.** Esimerkin kysymys "0,30 kg:n vettä höyrystämiseen" on kieliopillisesti rikki.
22. **/fy2-4, tehtävä 4-22.** "moottorin ja voimansiirron yhteenlaskettu hyötysuhde". Peräkkäiset hyötysuhteet kerrotaan; käytä sanaa "kokonaishyötysuhde".
23. **/fi-easy/fy6-8.** Sama merkintä on kerran "VAPAAEHTOINEN" ja muualla "VALINNAINEN".
24. **/fy1-3, 3-9 ja /fy2-4, 4-9.** Tarkistimen sisäinen toleranssi näkyy oppilaalle: "vastaus hyväksytään noin ±4 % tarkkuudella". Lisäksi ei selviä, onko se suhteellinen vai prosenttiyksikköinä.

#### 3.2 Oppimista haittaavat todennäköiset ongelmat

**Säännöt, jotka kulkevat koko sivuston läpi**

25. **Suuruusluokan √10-sääntö opettamatta.** /fy3-7 tehtävä 8-10: "Kerroin 6,7 on yli 3, joten suuruusluokka on 10⁶ J". /fy7-13 tehtävä 13-10: "Kerroin 6,3 on yli 3", vaikka vaihtoehtona on myös 10⁻³ m. Sama kuvio oli ensimmäisellä kierroksella tehtävissä 13-11 (/fy4-15) ja 9-20 (/fy8-9). Oppilas, joka kirjoittaa 6,7·10⁵ ja valitsee 10⁵, saa väärän. Korjaus: opeta sääntö kerran luvussa /fy1-3 tai muuta data niin, että kerroin on lähellä yhtä.
26. **Keskiarvon pyöristykselle kaksi kilpailevaa sääntöä (/fy1-3).** Teoria: "Tulos pyöristetään samaan desimaaliin" kuin virhearvio. Ratkaisut 3-1 ja 3-13: "merkitsevää numeroa kuten mittaustuloksissa". Tehtävässä 3-16 säännöt antavat eri tuloksen, ja siellä "ΔV_B = 0,55 ml" rikkoo luvun omaa yhden numeron sääntöä. Koska tämä on luku, johon muut kurssit nojaavat, päätä sääntö tässä.
27. **Merkitsevät numerot summissa ja erotuksissa.** "Vähiten merkitseviä numeroita" -sääntöä sovelletaan mekaanisesti: /fy3-7 8-12 (278,85 → "280 kJ"), /fy7-5 5-14 ("1,45 V", vaikka Δt = 0,10 s) ja /fy5-13 13-15 b ("0,45 cm" 0,1 cm:n lukemista).
28. **Epävarmuus ja ilmoitettu tarkkuus ristiriidassa (/fy7-13) (A).** Tehtävässä 13-19 lukematarkkuus on ±1 cm mutta vastaus kolminumeroinen; tehtävässä 13-24 vastaus 625 nm on täsmälleen pyöristysrajalla.

**Sisältöaukot**

29. **/fy2-4, "hyötysuhde on enintään 100 %".** Lämpöpumppua ei mainita lainkaan, vaikka sitä markkinoidaan 300–400 %:n luvuilla ja tehtävä 4-6 kysyy, miksi 120 % on mahdoton. Häviöiden syyksi annetaan vain "kitkassa tai johtimissa", mikä ei selitä polttomoottorin 25 %:a. Korjaus: yksi kappale lämpökertoimesta ja yksi virke siitä, että lämpövoimakoneen on pakko luovuttaa lämpöä.
30. **/fy7-5, vuon määritelmä.** Sivulla on vain Φ = BA; kosinia ei esiinny kertaakaan. Silti tehtävät 5-17 ja 5-19 käyttävät etumerkillistä vuota (A). Induktiojännitteen etumerkille (simulaatio näyttää −100,0 mV) ei määritellä positiivista suuntaa (A).
31. **/fy7-5, Testaa-kohdan 4 mallivastaus.** "Paikallaan olevaan tankoon jännitettä ei synny, koska magneettinen voima on nolla" pätee vain vakiokentässä, ja Esimerkki 1 indusoi jännitteen paikallaan olevaan käämiin. Lisää virke muuttuvan kentän synnyttämästä sähkökentästä.
32. **/fy7-13, Hilayhtälö.** "heikensivät, kun se oli (n + ½)λ. Hilan raot ovat tällaisia lähteitä, joten ehto on sama." Tämä pätee vain maksimeihin; hilassa pimeää on lähes kaikkialla maksimien välissä.
33. **/fy3-7.** Teoria opettaa kylläisen höyryn, suhteellisen kosteuden, kastepisteen ja faasikaavion, mutta yksikään 25 tehtävästä ei käytä niitä, vaikka neljä kuudesta linkitetystä YO-tehtävästä koskee juuri niitä (A).
34. **/fy5-4.** Teoria kattaa vain tasaisen ympyräliikkeen, mutta tehtävät 4-16 ja 4-21 ja kaikki YO-linkit ovat pystysilmukoita. Paikkaus "matkustaja on hetkittäin tasaisessa ympyräliikkeessä" on virheellinen sanamuoto. Kallistetulle kaarteelle (4-22) ei ole teoriaa eikä esimerkkiä.
35. **/fy5-13.** Putkista käsitellään vain poikkeaman solmut, painetta ei mainita (A). "vain parittomat ominaistaajuudet" pitäisi olla "perustaajuuden parittomat monikerrat".
36. **/fy1-3.** "yksittäinen tulos voi joskus jäädä sen ulkopuolelle" vähättelee: väli x̄ ± (max − min)/2 jättää ääriarvon ulos lähes aina, kuten Esimerkki 1 itse näyttää. Simulaatio näyttää yhdellä toistolla "Δt = 0,000 s" (näin itse), mikä on ristiriidassa sen kanssa, ettei epävarmuus ole nolla. Epävarmuuden etenemistä kaavassa ei harjoitella (A).

**Tehtävät ja koe**

37. **Taso 3 jää alle YO-tason.** Kuusi arvioijaa totesi saman toisistaan riippumatta. Esimerkkejä (A): /fy5-13 13-19 (262/2), /fy7-5 5-18 (yksi sijoitus), /fy2-4 4-19…4-23 (suhdelaskuja ilman ketjutettuja hyötysuhteita), /fy1-3 3-20 (yksi jakolasku). Kuvaajan piirtämistä ja suoran sovitusta ei vaadita juuri missään; /fy5-4 4-13 käskee piirtämään kuvaajan, mutta ratkaisussa sitä ei ole. Korjaus: yksi sovitustehtävä ja yksi kahden luvun yhdistelmätehtävä jokaisen luvun tasolle 3.
38. **/fy5-4, tehtävä 4-16.** Vaihtoehto D on C lisättynä nopeusnuolella, ja avain hylkää sen perusteella "Kuviossa D nopeus on piirretty voimaksi". Arvioijan mukaan sivun omissa mallikuvioissa on sama sininen nopeusnuoli (A), jolloin D on sivun käytännön mukaan oikein. Piirrä D:n nuoli voimanuolen värillä ja nimellä.
39. **/fy2-4, tehtävä 4-9.** Tason 1 tehtävä vaatii seuraavan luvun kaavan E = Hm, taulukkohaun ja selittämättömän lyhenteen "LHV". Arvo 40,6 MJ/kg kevyelle polttoöljylle on muistini mukaan matalampi kuin yleinen taulukkoarvo (noin 42,7). En saanut MAFY-taulukkoa auki, joten tämä on tarkistamatta.
40. **/FY6-koe.** Termi "suojajänniteraja 120 V" ei ole nykyinen standarditermi (pienoisjännitteen yläraja) (A). "Kuinka suuri teho muuttuu tällöin sisäenergiaksi" ja "Sisäenergiaksi muuttuu satoja kilowatteja" sekoittavat tehon ja energian. Tehtävä 2 d kertoo menetelmän ("Etsi virta, jolla jännitteiden summa on 6,0 V") ja pisteyttää sen (A). Sana "Esimerkkiaineisto." on jokaisen tehtävän 2–7 alussa, myös niissä, joissa ei ole aineistoa. 120 minuuttia 70 pisteelle on noin 1,7 min/piste, kun YO-kokeessa on 3 min/piste.
41. **/FY6-koe, kattavuus (A).** Tehtävävalinnalla 2, 3 ja 7 sähköstatiikkaa tulee vastaan vain monivalinnoissa g–i. Monisilmukkaista Kirchhoff-laskua, resistiivisyyttä ja voimien vektorisummaa ei ole.
42. **Aiemmin lukittujen mallivastausten heikkoudet.** /fy6-8 Johtopäätös käyttää kulmakertoimessa pistettä, jota teksti ei mainitse (A). Kaikissa palautteissa on sama yleislause "Kertaa asia teoriasta ja harjoittele tehtävillä." (A). Tarkistuslistoissa on kriteerejä, joita tehtävä ei kysy (/fy4-15 ja /fy8-1, kriteeri 4) (A).

**Kieliversiot**

43. **/en/fy6-8, termit.** Otsikko on "Electromotive force and internal resistance", mutta teksti käyttää termiä "source voltage" 128 rivillä ja "emf" yhdellä. Jakolasku merkitään kaksoispisteellä 50 rivillä ("I_k = E : R_s"), ja alaindeksit tulevat suomen sanoista (R_s, I_k, R_j) selittämättä. "Matriculation exam" ja "YTL" jäävät ulkomaiselle lukijalle selittämättä.
44. **/fi-easy/fy6-8.** Virkkeet ovat noin neljänneksen lyhyempiä (teoria 11,6 → 8,0 sanaa), mutta pitkien sanojen osuus on sama (6,3 % → 6,1 %) ja 10 tehtävänantoa 22:sta on merkilleen samat (A). "Jännitehäviö" esiintyy 12 kertaa selittämättä. Sanaston määritelmä "Napajännite: … silloin, kun paristosta otetaan virtaa" rajaa käsitteen väärin, koska U = E myös virratta. Sanaston ohje "sinulle vahvimmalla kielellä" viittaa S2-lukijaan, jolle juuri muuttumaton sanasto on este.

**Käytettävyys ja saavutettavuus**

45. **Sivun pituus puhelimella (375 px).** Oppitunnit ovat 20 300–26 600 px ja 9 000–16 300 DOM-solmua kaikki osiot suljettuina (/fy8-9 pisin). Simulaatiot ovat 920–1 210 px korkeita, eli säädin ja lukema eivät mahdu samaan näkymään 740 px:n ruudulla.
46. **axe-core, 21 sivua × kaksi leveyttä.** Kymmenen sivua läpäisi virheittä. Lähes kaikilla oppitunneilla on tyhjä taulukon otsikkosolu (esim. `<th data-plain="I (A)">`), eli otsikossa on vain kaava ilman tekstivastinetta. /FY6-koe: kahdella monivalinnan a valintanapilla ei ole axen mukaan nimeä; omassa DOM-tarkistuksessani `<label>` löytyi, joten syy jäi selvittämättä (luultavasti nimiö, jonka sisältö on vain kuva). /fy5-4 leveällä näytöllä: kaksi liukusäädintä ilman nimiötä, kun kapealla nimiöt olivat. /fy8-9: yksi kontrastivirhe alaindeksissä "1/2".
47. **Suurimmat lataukset.** /tyokalut/arviointi-2026-27-p1 on 2,6 Mt ja /FY9-rutiinit noin 0,94 Mt pakattuna; oppitunnit noin 1 Mt ensilatauksella.

#### 3.3 Viimeistely ja makuasiat

48. **Ratkaisupohjan täyte.** Kahdeksan otsikon pohja on myös yhden kertolaskun tehtävissä: "kysytty η on jo yksin, joten sieventämistä ei tarvita" (/fy2-4), "muunnoksia ei tarvita" 17 rivillä (/fy1-3) (A). Otsikko "KUVAAJAN LUKEMINEN" on taulukko- ja kuvatehtävien päällä (/fy5-13, /fy7-5, /fy7-13, /fy2-4) (A).
49. **Kaksinkertaiset otsikot.** "3. Laskutehtävä: Laske: liikkuva tanko" ja "Esimerkki 3: Sovella uuteen tilanteeseen: …" (/fy7-5, /fy7-13) (A).
50. **Termien horjunta.** "käsikello" 12 rivillä ja "sekuntikello" muualla (/fy1-3); "kierrosluku" kierrosten lukumäärän merkityksessä (/fy7-5, 5-7); T sekä jaksonaika että jännitysvoima (/fy5-4) (A); "silmukka" käytössä määrittelemättä ja kaksi säädintä nimeltä "nopeus" (/fy5-13) (A).
51. **Numerointi.** Tehtävät näytetään järjestyksessä ydintehtävät ensin ja sitten tasot (esim. 8-1, 8-6, 8-12, 8-15, 8-2…), ja /fy3-7:n tehtävät ovat numeroa 8-x. /fy2-4:ssä "Ennuste 2" ja "Koe 2" tulevat ennen ykkösiä (A).
52. **Kuvat (A, ellei toisin mainita).** /fy3-7 faasikaavion värirajaus jatkuu käyrän pään ohi nimeämättömänä rajana; /fy5-4 kuvat 21 ja 23 ovat identtiset eri kitkakertoimilla; /fy2-4 tehtävien 4-18 ja 4-21 ruudukko on puhelimella hyvin haalea; /fy7-5 kuvan 05 ylemmässä kuvaajassa ei ole aika-akselin lukuja.
53. **"Testaa ennuste" simulaatiolla.** Useassa luvussa ennuste testataan mallilla, johon tulos on rakennettu sisään (/fy2-4: η = 5 % on syöte; /fy3-7: "Vertaa ennusteitasi mittauksiin", vaikka arvot ovat mallin laskemia). Sano näkyvässä tekstissä, että kyse on mallista.
54. **/fy5-4.** Vastaukset "210 m" (laskettu 201,4) ja "27 km/h" (27,62) on pyöristetty turvallisuussuuntaan selittämättä.

### 4. Mikä toimii ja kannattaa säilyttää

1. **Laskujen luotettavuus.** Noin 400 uudelleen lasketusta kohdasta ei löytynyt väärää lopputulosta, ja kokeen jokainen pisteytys summautuu oikein (20 + 30 + 20 = 70 p).
2. **Simulaatiot.** Kaikki kahdeksan toimivat puhelinleveydellä näppäimistöllä ilman virheitä, ja lukemat vastaavat mallia ääriasetuksissakin (esim. /fy7-13: 1000 viivaa/mm ja 700 nm → "maksimia ei synny, koska 2λ > d").
3. **Virhekäsitysten järjestelmällinen käsittely.** Keskipakoisvoima (/fy5-4), tan vastaan sin (/fy7-13), keskiarvo ei poista systemaattista virhettä (/fy1-3), λ₁ = L suljetussa putkessa (/fy5-13).
4. **Kokeelliset aineistotehtävät.** Häviöiden poisto kahden tehon erotusmenetelmällä (/fy3-7 8-23), päätykorjauksen eliminointi (/fy5-13 13-15), kokeen tehtävä 6, jonka poikkeama lyhyillä etäisyyksillä vastaa johtavien pallojen teoriaa.
5. **Tekninen eheys.** 1 094 osoitetta vastaa, sisäisissä linkeissä ja ankkureissa ei ole yhtään rikkinäistä, ja kaikki 102 YTL-arkistolinkkiä tehtäväankkureineen toimivat.

### 5. Luetut sivut ja otoksen rajat

**Kokonaan luetut oppitunnit (teksti, kuvat, tehtävät, ratkaisut, lukitut osat avattuina):** /fy1-3, /fy2-4, /fy3-7, /fy4-8, /fy4-15, /fy5-4, /fy5-13, /fy6-8, /fy6-13, /fy7-5, /fy7-13, /fy8-1, /fy8-9. Luin itse kokonaan sivun /fy6-8; muut luki rinnakkainen arvioija, ja tarkistin niiden keskeiset lainaukset sivun tekstistä.

**Muut sivut:** etusivu, /FY4, /FY6, /FY8, /FY6-koe (kaikki tehtävät), /en/fy6-8, /fi-easy/fy6-8, /simulaatiot, haku. Kurssien FY1, FY2, FY3, FY5 ja FY7 sivuilta katsoin vain lukuluettelon.

**Vain koneellisesti tarkistetut (axe, koko, asettelu; sisältöä ei luettu):** /FY4-rutiinit, /FY4-sovella, /FY9, /kaavat, /kasitteet, /nain-opiskelet, /tyokalut.html, /tietoa.

**Kokeillut simulaatiot:** /fy1-3, /fy3-7, /fy4-8, /fy5-4, /fy5-13, /fy6-8, /fy7-5, /fy7-13, /fy8-1, /fy8-9. Sivun /fy7-5 lukemaa (−100,0 mV) en pystynyt varmentamaan, koska käämin mitat eivät näy lukemassa.

**Mitä en voinut arvioida:**
- Kuusi linkkiä osoitteeseen info.ylioppilastutkinto.fi (verkkoni ei päästä sinne).
- MAFY-taulukon arvot (sivu ei auennut), joten kohdat 1 ja 39 nojaavat sivun omaan ristiriitaan ja muistiini.
- LOPS 2021 -perusteiden teksti ja kahden muun oppimateriaalin vertailu ovat muistinvaraisia; vertailuun ei tullut uutta ensimmäisen kierroksen jälkeen.
- Oikea puhelin ja ruudunlukija: kaikki on tehty emuloidulla 375 px:n näkymällä ja axe-corella.
- Kuvat /fy1-3 kuva 02, /fy7-13 yhden raon kuva ja rengaskuva sekä /fy5-13 kuvat 03, 04, 09 ja 12 jäivät katsomatta.
- Otos on 13 oppituntia noin 130:stä, joten kurssien FY1–FY3, FY5 ja FY7 arvio perustuu yhteen tai kahteen lukuun kustakin.