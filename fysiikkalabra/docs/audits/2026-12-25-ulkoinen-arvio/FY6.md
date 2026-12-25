## FY6

| Sivu | Luku | Varmoja virheitä | Todennäköisiä ongelmia | Uudelleen laskettu | Väärä näytetty lopputulos |
|---|---|---|---|---|---|
| /fy6-1 | Virtapiiri, sähkövirta ja jännite | 3 | 17 | 3 esimerkkiä, 23 tehtävää | ei |
| /fy6-2 | Mittaukset virtapiirissä | 5 | 9 | 3 esimerkkiä, 23 tehtävää | ei |
| /fy6-3 | Resistanssi ja Ohmin laki | 6 | 11 | 3 esimerkkiä, 24 tehtävää | ei |
| /fy6-4 | Vastusten sarja- ja rinnankytkennät | 6 | 12 | 3 esimerkkiä, 22 tehtävää | ei |
| /fy6-5 | Kirchhoffin lait ja potentiaali virtapiirissä | 6 | 11 | 3 esimerkkiä, 21 tehtävää | ei |
| /fy6-6 | Sähköteho ja vastuksen lämpeneminen | 3 | 10 | 3 esimerkkiä, 22 tehtävää | ei |
| /fy6-7 | Sähköenergia kotona | 4 | 14 | 3 esimerkkiä, 25 tehtävää | ei |
| /fy6-9 | Akut ja latauspiiri | 1 | 12 | 3 esimerkkiä, 23 tehtävää | ei |
| /fy6-10 | Sähkövaraus ja Coulombin laki | 5 | 11 | 3 esimerkkiä, 25 tehtävää | ei |
| /fy6-11 | Homogeeninen sähkökenttä | 1 | 9 | 3 esimerkkiä, 23 tehtävää | ei |
| /fy6-12 | Potentiaalienergia ja potentiaali sähkökentässä | 1 | 7 | 3 esimerkkiä, 22 tehtävää | ei |
| /fy6-14 | Puolijohteet, diodi, LED ja aurinkokenno | 5 | 6 | 3 esimerkkiä, 22 tehtävää | ei |
| /fy6-15 | Sähköturvallisuus kotona ja työssä | 4 | 13 | 3 esimerkkiä, 23 tehtävää | ei |
| /fy6-16 | Soveltava luku: sähköauto ja kodin sähköjärjestelmä | 8 | 15 | 3 esimerkkiä, 22 tehtävää | ei laskuvirhettä; tehtävän 16-11 vastaus 11 A on ristiriidassa saman tilanteen teoria-arvon 12 A kanssa (laskettu 11,96 A) |

Lukujen /fy6-8 ja /fy6-13 havainnot ovat liitteessä A.

### Kurssin vakavimmat havainnot

1. **/fy6-16, tehtävä 16-11 (varma virhe).** "raja-arvo pyöristetään alaspäin: 12 A ylittäisi pääsulakkeen virran". Teoria vastaa samaan tilanteeseen (3 · 25 A, kiuas 9,0 kW) "Kuormanhallinta pienentää latausvirtaa noin 12 A :iin saunan ajaksi", mutta tehtävän vastaus on 11 A. Laskettu arvo on 25 A − 9000 W : 690 V = 11,96 A, joten katkaisu 11 A:iin hukkaa 8 %, ja teoriasta 12 A oppinut saa kuulla sen olevan väärin. Korjaus: vastaukseksi 12 A (tai 11,9 A) tai teoriaan "enintään noin 12 A"; varminta on valita lähtöarvot, jotka eivät osu rajalle (esimerkiksi kiuas 8,0 kW, jolloin virta on 13,4 A).
2. **/fy6-14, tehtävä 14-9, Järkevyys (varma virhe).** "Etuvastus ei suojaa estosuunnassa olevaa LEDiä, koska vastuksen yli ei ole jännitettä." Perustelu kumoaa itsensä: vastuksessa ei ole jännitettä vain niin kauan kuin virtaa ei kulje. Jos LED lyö läpi noin 5 V:n estojännitteellä, virran rajoittaa juuri 470 Ω:n vastus: (9,0 V − 5 V) : 470 Ω ≈ 8,5 mA. Korjaus: "Vastus ei pienennä LEDin yli olevaa estojännitettä; jos läpilyönti tapahtuu, vastus rajoittaa virtaa, mutta LED voi silti vaurioitua."
3. **/fy6-2, tehtävä 2-21 ja teorian kuva väärästä kytkennästä (todennäköinen ongelma).** "Lamppu sammui, koska sen läpi ei enää kulkenut virtaa." Piirissä on vain paristo ja lamppu, joten lampun rinnalle kytketty virtamittari on myös pariston rinnalla. Sivun oman mallin ihanteellisella paristolla ("Paristot ovat ihanteellisia") lampun jännite ei muuttuisi ja lamppu palaisi edelleen; se sammuu vain, koska todellisen pariston napajännite romahtaa. Mallivastaus opettaa käsityksen, että virta valitsee helpoimman reitin, mikä on väärin piirissä, jossa lähteen rinnalla on kaksi haaraa. Korjaus: lisää piiriin sarjavastus kuten simulaatiossa tai kerro yhdellä virkkeellä, ettei paristo pysty pitämään jännitettään näin suurella virralla.
4. **/fy6-9, simulaatio ja Koe 3 (todennäköinen ongelma).** "Laturin jännite U_lat = 4,5 V". Mallin kenno on täynnä jännitteellä 4,20 V, mutta oletusarvo on 4,5 V ja Koe 3 käskee muuttamaan laturin jännitettä välillä 4,4–5,0 V. Täyden kennon napajännitteeksi tulee mallissa 4,2 V + 0,10 Ω · (U_lat − 4,2 V) : 0,50 Ω eli 4,24 V, 4,26 V ja 4,36 V, kaikki yli rajan, jota sivu itse pitää turvallisuuden perusteena (tehtävä 9-18 d). Opiksi jää, että latausta nopeutetaan jännitettä nostamalla, mikä on todellisen käytännön vastakohta. Korjaus: mallin oletuksiin virke, ettei todellisen litiumionikennon napajännite saa ylittää noin 4,2 V:a ja että pikalataus kasvattaa virtaa, ei loppujännitettä.
5. **/fy6-11, tehtävä 11-17, taulukko (todennäköinen ongelma).** "voimat F = 60,2 ; 59,8 ; 59,5 ; 59,0 ; 58,0 ja 33,0 µN". Aineisto on ristiriidassa luvun oman levymallin kanssa. Kun levyjen väli on 2,0 cm ja levyn pää on 10 cm:n päässä keskeltä, tasapotentiaalilevyjen kenttä poikkeaa 8 cm:n kohdalla keskikohdasta alle 0,1 % (taulukossa 3,7 %) ja levyn päässä voima on noin 45 µN (taulukossa 33,0 µN, pudotus 45 %). Saman sivun teoriakuvaajassa pudotus levyn päässä on 38/50 eli 24 %. Tehtävä opettaa homogeenisen alueen liian pieneksi. Korjaus: mallin mukaiset arvot (esimerkiksi 60,1; 59,9; 60,0; 59,8; 59,6; 44,5 µN) tai 3 %:n piste lähemmäs päätä.
6. **/fy6-16, tehtävä 16-20 (varma virhe).** "t = 7.00 - 22.00 = 9,0 h". Yhtälö on epätosi: 7 − 22 = −15. Korjaus: "kello 22.00–7.00 on 2 h + 7 h = 9,0 h".
7. **/fy6-1, Testaa ja arvioi, laskutehtävä 3, Järkevyys (varma virhe).** "5400 C : 3600 s = 1,5 Ah". Yksiköt eivät täsmää: C : s = A, joten rivi antaa kirjoitettuna 1,5 A eikä 1,5 Ah. Korjaus: 5400 As : 3600 s/h = 1,5 Ah.
8. **Nolliin päättyvien lähtöarvojen merkitsevät numerot vaihtelevat tehtävästä toiseen (varma virhe luvuissa /fy6-7, /fy6-9 ja /fy6-15).** /fy6-15: "Kaksi merkitsevää numeroa kuten tehossa 1500 W" (15-1), mutta 15-18: "Kolme merkitsevää numeroa kuten jännitteessä 230 V" laskussa 800 W : 230 V = 3,48 A. /fy6-9: 3000 mAh on tehtävässä 9-2 neljä numeroa ("Neljä merkitsevää numeroa kuten kapasiteetissa"), muualla 2600 mAh, 4500 mAh ja 5000 mAh kaksi. /fy6-7: 1200 W antaa tehtävässä 7-3 kolme numeroa, testitehtävässä 3 "Kaksi merkitsevää numeroa kuten tehossa 1800 W". Opiskelija ei voi päätellä sääntöä. Korjaus: yksi sääntö koko kurssille ja epäselvät arvot muodossa 1,20 kW, 3,0 Ah tai 0,800 kW.
9. **/fy6-2, virherajan pyöristys ja kolme vastauskenttää (todennäköinen ongelma).** Esimerkki 1: "Suhteelliset virherajat ovat 2 % ja 0,67 %" on laskettu pyöristetyistä virherajoista (pyöristämättömistä 0,0275 : 1,50 = 1,8 % ja 0,0095 : 1,500 = 0,63 %), mutta tehtävä 2-11 sanoo "suhde lasketaan pyöristämättömistä virherajoista". Pyöristetyillä rajoilla 2-11 antaa 0,03 : 0,008 = 3,75 (avain 3,2), 2-18 antaa 0,08 : 0,03 = 2,7 (avain 3,0) ja 2-20 antaa 0,05 V + 0,11 V = 0,16 V (avain 0,15 V). Korjaus: sano teoriassa kerran, että jatkolaskut tehdään pyöristämättömillä rajoilla, laske esimerkki 1 niin ja hyväksy kentissä molemmat arvot.
10. **/fy6-1, tehtävä 1-10, ja /fy6-5, tehtävä 5-16 (todennäköinen ongelma): monivalinnassa kaksi puolustettavaa vaihtoehtoa.** /fy6-1: "Kerroin 6,2 on yli 3 , joten suuruusluokka on 10^17". N = 0,010 C : 1,602 · 10⁻¹⁹ C = 6,2 · 10¹⁶; sääntöä (pyöristys kohdassa √10) ei opeteta sivulla, ja moni lukee suuruusluokaksi 10¹⁶, joka on myös vaihtoehtona. /fy6-5, 5-16: vaihtoehto "Virta ei kulu vastuksissa, joten haaroista palaa miinusnapaan yhteensä 0,30 A." on tosi, ja ratkaisu myöntää sen, mutta se arvioidaan vääräksi. Korjaus: 1-10:ssä virraksi esimerkiksi 16 mA (N = 1,0 · 10¹⁷) tai vaihtoehto 10¹⁶ pois; 5-16:ssa vaihtoehto epätodeksi ("…joten jokaisesta haarasta palaa 0,30 A").

### /fy6-1 Virtapiiri, sähkövirta ja jännite

**Varmat virheet**
- Testaa ja arvioi, laskutehtävä 3, Järkevyys: "5400 C : 3600 s = 1,5 Ah". C : s = A, joten rivi antaa 1,5 A. Korjaus: 5400 As : 3600 s/h = 1,5 Ah.
- Tehtävä 1-23, Järkevyys: "0,019 mm/s· 3600 s ≈ 69 mm". 0,019 · 3600 = 68,4 eli 68 mm; 69 mm syntyy vain pyöristämättömästä arvosta 0,0192 mm/s. Korjaus: kirjoita 0,0192 mm/s tai "≈ 68 mm".
- Tehtävä 1-23, Sijoitus: "= 5,2065 · 10^4 s". Näytetystä jakajasta 1,92 · 10⁻⁵ m/s tulee 1,0 m : 1,92 · 10⁻⁵ m/s = 5,2083 · 10⁴ s; viisi numeroa on näytetty kolminumeroisesta välituloksesta. Korjaus: 5,21 · 10⁴ s → 14,5 h → 14 h (lopputulokset 0,019 mm/s ja 14 h ovat oikein).

**Todennäköiset ongelmat**
- Tehtävä 1-10 (monivalinta): "Kerroin 6,2 on yli 3 , joten suuruusluokka on 10^17". N = 6,2 · 10¹⁶; sääntö esiintyy vain ratkaisussa, ja vaihtoehto 10¹⁶ on yhtä puolustettava. Päässälaskuarvio pääsee tulokseen 10¹⁷ vain pudottamalla kertoimen 1,6 pois, ja tehtävänannon "Arvioi ensin päässä" lupaa toisen vaiheen, jota ei tule. Korjaus: virraksi 16 mA tai 1,6 mA, tai poista vaihtoehto 10¹⁶.
- Tehtävä 1-10, Oletukset: "(MAFY). Pienen LED-lampun virta voi olla 9,5…10,5 mA". "MAFY" on selittämätön lähdemerkintä ja ±0,5 mA:n vaihteluväli perustelematon; ratkaisun väliotsikot poikkeavat sivun muista ratkaisuista. Korjaus: "taulukkokirjasta", vaihteluväli pois ja sama ratkaisupohja kuin muissa.
- Kertaa luvun käsitteet -kortit: "Kahden pisteen välinen sähköinen potentiaaliero." ja kaava U = W/q. Luku määrittelee U = E/Q eikä esittele potentiaalia; myös "Varauksen kulkeutuminen aikayksikköä kohti." on vierasta kieltä. Korjaus: "Siirtynyt energia varausyksikköä kohti, U = E/Q" ja "Poikkileikkauksen läpi aikayksikössä kulkeva varaus".
- Teoria, Virtapiiri: "Virtaa ei synny paristossa eikä". Lukija ymmärtää helposti, ettei paristo aiheuta virtaa, mikä on ristiriidassa simulaation kanssa (enemmän paristoja, suurempi virta). Korjaus: "Varausta ei synny paristossa eikä sitä kulu lampussa."
- Koe 1: "Kolme merkitsevää numeroa kuten varauksessa 2,00 C", vaikka mittari laskee 0,05 C:n pisteitä. Korjaus: tarkkuus lukeman resoluution mukaan.
- Tehtävä 1-22, Vastaus: "a) 12,5 Wh , kolme merkitsevää numeroa." mutta b-kohdassa sama energia on 45 kJ kahdella numerolla. Korjaus: 45,0 kJ tai yksi sääntö.
- Tehtävät 1-14 ja 1-18: "Kuvaajassa jokainen tulo It on suorakulmion pinta-ala virtaviivan alla." Varaus I(t)-kuvaajan pinta-alana esiintyy vain ratkaisuissa, ja 1-18 vaatii kolmion alan. Korjaus: kaksi virkettä ja pieni kuva teoriaan.
- Tehtävä 1-1, Järkevyys: "jossa 21 W : 12 V = 1,75 A" käyttää kaavaa P = UI, jota ei ole vielä opetettu. Korjaus: vertailuarvo ilman tehoa.
- Koe 1, johtopäätös: "Selitä mittaustesi avulla, kuluuko sähkövirta lampussa." Simulaatiossa Q_A = Q_B on mallin ominaisuus, joten koe ei voi kumota virhekäsitystä. Korjaus: viittaa tehtävän 1-17 mittausaineistoon tai käytä sitä tässä.
- Esimerkit: vain esimerkki 1 (Q = It) on laskettu auki; kaavoille U = E/Q, N = Q/e, mAh-muunnokselle ja kuvaajan pinta-alalle ei ole mallia ennen tehtäviä 1-3, 1-8, 1-13 ja 1-14. Korjaus: yksi lyhyt esimerkki lisää.
- Taso 3: 1-19 ja 1-20 ovat yhden vaiheen laskuja ja helpompia kuin tason 2 tehtävät 1-15 ja 1-18; vain 1-22 ja 1-23 lähestyvät ylioppilaskokeen tasoa. Korjaus: siirrä 1-19 ja 1-20 alemmas ja lisää aineistotehtävä.
- Tehtävä 1-16: "pariston plusnapa on yhdistetty johdolla lampun toiseen kantaan." Kaksi piiriä kuvataan vain sanoin, ja lampulla on yksi kanta, jossa on kaksi liitäntää; sama sana tarkoittaa ensin yhtä ja sitten toista. Korjaus: kuva piireistä A ja B sekä "lampun toiseen liitäntään … Lampun toinen liitäntä".
- Teoria: "Samasta virtapiiristä voi siksi piirtää monta oikean näköistä kaaviota." Sanamuoto tarkoittaa oikealta näyttävää; tarkoitus on toinen. Korjaus: "monta erinäköistä, yhtä oikeaa kaaviota".
- Testaa ja arvioi, pohdintatehtävä 1: "Mihin suuntaan elektronit liikkuvat lampun ulkopuolisessa johdossa". Tarkoitetaan pariston ulkopuolista piiriä. Korjaus: "pariston ulkopuolisessa piirissä".
- Koe 1: "Laske taulukon rivin, jossa paristoja on kaksi, varauksesta Q_A lampun läpi kulkeva sähkövirta." Vaikea jäsentää. Korjaus: kaksi virkettä.
- Tehtävä 1-17, vastaus: "virta on molemmin puolin lampun yhtä suuri". Korjaus: "lampun molemmin puolin".
- Tehtävä 1-22, Periaate: "Energiat ja varaukset ovat additiivisia, koska energiaa siirtyy ja varausta kulkee akun läpi koko ajan." Jargonia ja näennäisperustelu. Korjaus: "Tuntien energiat ja varaukset voidaan laskea yhteen."

**Makuasiat**
- "140 J ≈ 1,4 · 10^2 J": luvut ovat yhtä suuret, ≈ on tarpeeton.
- Testin 1500 mAh on "noin kolmasosa tavallisen puhelimen akun varauksesta", mutta tehtävän 1-13 akku on 3000 mAh, josta se on puolet.
- Samat fraasit toistuvat ("kuten pitääkin" 5 kertaa, "Kaksi merkitsevää numeroa kuten" 11 kertaa).

Ei arvioitu: simulaatio ei käynnistynyt, joten sen toimintaa ja kokeen 1 taulukoita ei arvioitu.

### /fy6-2 Mittaukset virtapiirissä

**Varmat virheet**
- Tehtävä 2-23, Vastaus: "eikä kirjoittaa neljää merkitsevää numeroa ilman virherajaa". Opiskelijan arvossa 117,71 Ω on viisi merkitsevää numeroa. Korjaus: "viittä merkitsevää numeroa".
- Tehtävä 2-13, Vastaus: "Alueen 20 V virheraja on 29 mV ja alueen 200 V virheraja 209 mV". Sivun oma sääntö ("Virheraja pyöristetään kuten virhearvio yhteen merkitsevään numeroon, tai kahteen, jos ensimmäinen numero on 1") antaa 30 mV ja 200 mV. Korjaus: 30 mV ja 0,2 V, tai maininta, että arvot ovat pyöristämättömiä välituloksia.
- Tehtävä 2-23: "osamäärän sääntöstä". Korjaus: "säännöstä".
- Tehtävä 2-3: "eri suuruisten mittausten". Korjaus: "erisuuruisten".
- Sana mittausalue tavuttuu väärin (tavutusvihjeet Mit-tau-sa-lue), joten puhelin voi katkaista sen muotoon mittau-salue. Korjaus: tavutuksen poikkeuslistaan mittaus-alue.

**Todennäköiset ongelmat**
- Virherajan pyöristys: esimerkki 1 "Suhteelliset virherajat ovat 2 % ja 0,67 %" on laskettu pyöristetyistä rajoista (pyöristämättömistä 1,8 % ja 0,63 %), tehtävä 2-11 taas "suhde lasketaan pyöristämättömistä virherajoista". Pyöristetyillä rajoilla saa tehtävässä 2-11 arvon 3,75 (avain 3,2), tehtävässä 2-18 arvon 2,7 (avain 3,0) ja tehtävässä 2-20 summan 0,16 V (avain 0,15 V). Korjaus: yksi sääntö teoriaan, esimerkki 1 sen mukaan ja kenttiin molemmat arvot tai tehtävänantoon "käytä pyöristämättömiä arvoja".
- Taattu virheraja pyöristetään alaspäin: "Yksi merkitsevä numero, koska virheraja pyöristetään kuten virhearvio (laskimen arvo 0,0823 V )" antaa 0,08 V; samoin 2-15 (0,08245 → 0,08), 2-13 (11,235 → 11 mV) ja testitehtävä 3 (6,23 → 6 mV). Alaspäin pyöristetty enimmäispoikkeama ei enää ole raja, ja koulukäytäntö pyöristää virheen ylöspäin. Korjaus: pyöristä ylöspäin tai perustele pyöristys lähimpään.
- Tehtävä 2-21: "Lamppu sammui, koska sen läpi ei enää kulkenut virtaa." Ihanteellisella paristolla lamppu ei sammuisi, kun virtamittari on sen rinnalla (ks. kurssin vakavimmat havainnot 3); sama piiri on teorian kuvassa väärästä kytkennästä. Korjaus: sarjavastus piiriin tai virke pariston napajännitteen romahtamisesta.
- Koe 1: "Kokeile lopuksi myös lampun rinnalle" ja kysymys mittarin kohtalosta. Mallin arvoilla (mittari 1,0 Ω lampun 15 Ω rinnalla, sarjassa 30 Ω, 4,5 V) kokonaisvirta on 145,5 mA ja mittarin virta 136,4 mA < 200 mA: lamppu sammuu (teho 1,2 mW < 4 mW), mutta sulake ei pala. Mallivastaus ei vastaa kysymykseen, ja teoria kuvaa palaneen sulakkeen, jota opiskelija ei kolmella paristolla näe. Korjaus: poista alakysymys tai anna mallivastaukseen lukema noin 136 mA.
- Tehtävä 2-14 ja simulaation sulakesääntö: "Kun mittarin läpi kulkee suurempi virta kuin alue näyttää, sulake palaa", mutta tehtävässä 2-14 oikein kytketty mittari näyttää yli 200 mA:n virralla OL ja tehtävässä 2-21 palanut sulake jättää näytön nollaan. Korjaus: kerro, että sulakkeen nimellisvirta on aluetta suurempi (esimerkiksi 250 mA), jolloin OL tulee ensin.
- Tehtävä 2-18: "Lampun valmistaja ilmoittaa nimellisjännitteeksi" 1,45 V. Lampun jännitteen määrää piiri, joten vertailu nimellisarvoon ei ole mielekäs testi. Korjaus: vertailukohteeksi vertailukenno tai säädetty jännitelähde.
- Yhteensopivuuden ehto vaihtelee: "jos arvojen ero on pienempi kuin virheraja" ja toisaalla "jos arvojen ero on enintään lukeman virheraja". Korjaus: yksi muotoilu.
- Tehtäväsarja on kapea: noin 14 tehtävää 23:sta on sama sijoitus virherajan kaavaan; kytkemistä ja väärän kytkennän vaikutusta harjoittaa kolme monivalintaa ja yksi essee, eikä yhdessäkään tehtävässä sijoiteta mittareita annettuun kytkentäkaavioon. Korjaus: lisää kytkentätehtäviä (haarautuva piiri, napaisuus).
- Esitiedot: tehtävät 2-22 ja 2-23 vaativat Ohmin lakia ja virranjakoa, jotka sivu itse siirtää seuraavaan lukuun ("Suure tarkennetaan luvussa Resistanssi ja Ohmin laki"); simulaation selitys käyttää tehoa ("Lamppu palaa mallissa, kun sen teho on vähintään") ennen kuin teho on opetettu. Korjaus: siirrä tehtävät tai anna tarvittava tieto tehtävänannossa.

**Makuasiat**
- Samalle asialle kolme nimeä: "paljas luku", "paljaana lukuna", "puhtaana lukuna".
- Väliotsikko "KUVAAJAN LUKEMINEN" on mittarikuvan lukemisen yllä.
- Tehtävän 2-11 vastausrivi alkaa puolipisteellä kesken virkkeen.

Ei arvioitu: simulaatio ei käynnistynyt; kokeen 1 lukemat on laskettu sivun ilmoittamista mallin arvoista.

### /fy6-3 Resistanssi ja Ohmin laki

**Varmat virheet**
- Tehtävä 3-12, ratkaisu: "puolivälissä ruudukon viivojen 0,10 A ja 0,20 A välissä". Kuvan ruudukon väli on 0,05 A ("Ruudukon väli on 0,05 A ja 0,5 V."), joten piste on ruudukkoviivalla 0,15 A eikä kahden viivan välissä. Korjaus: "ruudukon viivalla 0,15 A, numeroitujen arvojen 0,10 A ja 0,20 A puolivälissä" (vastaus 6,7 Ω on oikein).
- Tehtävä 3-19, mallivastaus: "Kuparin resistiivisyys ρ = 1,678·10^-8 Ωm (MAFY)". Yksikkö on kirjoitettu ilman kertopistettä, vaikka sivu käyttää muualla muotoa Ω·m, ja saman tehtävän vaihtoehtojen palautteessa resistiivisyys on 1,7 · 10⁻⁸ Ωm (palautteen sanamuoto: lainausta ei vahvistettu). Korjaus: yksi arvo ja yksi merkintätapa.
- Koe 3 ja Koe 4, alkutila: "langan pituus = 0,5 m" ja "langan pituus = 1 m" sekä 0,2 mm² ja 0,1 mm², vaikka tehtäväteksti antaa "poikkipinta-ala 0,20 mm^2" ja 1,00 m. Merkitsevät numerot vaihtelevat saman laatikon sisällä. Korjaus: tilan arvot muodossa 0,50 m, 1,00 m ja 0,20 mm².
- Tehtävä 3-19, toisen tason oikea vaihtoehto: "muunnos metreiksi tehdään ennen laskua". Pinta-ala muunnetaan neliömetreiksi. Korjaus: "muunnos neliömetreiksi".
- Vastausrivit: "Kertaa, kaksi merkitsevää numeroa kuten jännitteissä." ja "On taulukon vastuksen resistanssi, kolme merkitsevää numeroa". Vastauspohjasta jääneitä virkkeen katkelmia. Korjaus: "Resistanssi on 2,0-kertainen; kaksi merkitsevää numeroa…".
- Valokuvan tekstivastine: "oranssin keltaisena". Korjaus: "oranssinkeltaisena".

**Todennäköiset ongelmat**
- Teoria, vastaus avauskysymykseen: "Siksi sen resistanssi on suuri, ja juuri lanka lämpenee." Päättely kutsuu sääntöön, että suuri resistanssi lämpenee enemmän, mikä on vakiojännitteellä väärä (230 V ja 52 Ω lämmittää vähemmän kuin 230 V ja 26 Ω). Oikea peruste on sarjaankytkentä: johdossa ja langassa on sama virta, joten lähes koko jännite on langassa (johto noin 0,03 Ω, lanka noin 25 Ω). Myös "Lämmityslangat tehdään kromnikkelistä sen suuren resistiivisyyden vuoksi." jättää pois toisen syyn (kestää hehkumisen ilmassa). Korjaus: lisää kahden rivin sarjaankytkentäperustelu lukuineen.
- Ennuste 1, vaihtoehtokuvaajat: tekstivastine lupaa I-akselin arvoon 0,30 A asti, mutta piirretyssä I-akselissa ei ole lukuja, ja "mittakaavassa" piirretty oikea vaihtoehto (0,11 A → 0,17 A) ei vastaa simulaatiota (0,18 A → 0,25 A). Korjaus: akselille 0,1; 0,2; 0,3 ja oikeaan kuvaan mallin arvot, tai sana "mittakaavassa" pois.
- Tehtävä 3-18 b: "Piirrä mittauksistasi sähkövirran kuvaaja jännitteen funktiona" kääntää akselit toisin päin kuin koko muu luku, jolloin kulmakerroin on 1/R, eikä tehtävä varoita siitä. Korjaus: lisää b-kohtaan "huomaa, että akselit ovat toisin päin kuin luvun ominaiskäyrissä".
- Tehtävä 3-23: "teholedi (LED-diodi)" -aineisto (0,1 mA jännitteellä 1,0 V, 2,5 mA, 21 mA ja vain 98 mA jännitteellä 3,0 V) ei ole uskottava LEDin käyrä; todellinen käyrä nousee kynnyksen jälkeen paljon jyrkemmin. Korjaus: "diodi ja sen etuvastus" tai jyrkempi viimeinen arvo.
- Tehtävä 3-15 b (ydintehtävä): "b) Arvioi resistanssin epävarmuus ΔR pisteiden hajonnan perusteella." Ratkaisun menetelmää ΔR ≈ (R_max − R_min) : 2 ei ole teoriassa eikä esimerkeissä, eikä sanaa virheraja selitetä. Korjaus: kolmen rivin laatikko teoriaan tai vihje tehtävään.
- Esimerkit: vain esimerkki 1 on pakollinen; resistanssin lukemista ominaiskäyrältä ja origon kautta kulkevan suoran sovitusta ei näytetä ennen tehtävää 3-15 ja testitehtävää 3 (esimerkit 2 ja 3 ovat valinnaisia). Korjaus: lyhyt kuvaajanlukuesimerkki pakolliseksi.
- Teoria: kaava U = RI on otsikoitu "Jännitehäviö johtimessa", vaikka se on Ohmin laki mille tahansa vastukselle, eikä jännitehäviötä määritellä. Korjaus: otsikoksi "Ohmin laki" ja jännitehäviölle yhden virkkeen määritelmä.
- Käsitekortti: "kun resistanssi on vakio" tekee Ohmin laista kehäpäätelmän; teoria antaa oikean ehdon (metallijohdin, vakiolämpötila). Korjaus: teorian sanamuoto korttiin.
- Ylin taso ja YO-linkki: taso 3 on sisällöltään YO-tasoa, mutta linkitetty tehtävä ("Syksy 2018 · tehtävä 3.1") on helppo, eikä yksikään tehtävä käsittele jännitemittarin kytkentäpaikan aiheuttamaa systemaattista virhettä. Korjaus: yksi tehtävä todellisista mittareista.
- Termit vaihtelevat: "työpisteessä" (3-23 c) ja toisaalla toimintapisteessä, "sovitussuora" ja "sovitetun suoran", "Oppilas haluaa tutkia" ja "Opiskelija mittasi"; "Ohmisen vastuksen" esiintyy kerran määrittelemättä, ja "LED-diodi" on tautologia. Korjaus: yksi termi kullekin ja "ledi (valodiodi)".
- Tehtävä 3-9: vaihtoehdot ovat järjestyksessä Kuvaaja A, Kuvaaja D, Kuvaaja B, Kuvaaja C. Korjaus: kirjaimin nimettyjä vaihtoehtoja ei sekoiteta.

**Makuasiat**
- "sitä kuumemmaksi lanka kuumenee"; "puolet pienempi pituus".
- Avauskuvassa lämmityslangat näkyvät paahtimen kyljen ikkunasta, tekstivastineen mukaan hehku tulee leipäaukoista.
- Tallennustaulukon sarake "jännite" on ilman tunnusta ja yksikköä sarakkeen I (A) vieressä.

### /fy6-4 Vastusten sarja- ja rinnankytkennät

**Varmat virheet**
- Tehtävä 4-15: "Kaksi merkitsevää numeroa kuten jännitteissä ja virroissa". Neljässä virrassa viidestä (166, 247, 333 ja 414 mA) ja jännitteessä 10,0 V on kolme merkitsevää numeroa; kahden numeron raja tulee arvoista 60 Ω, 2,0 V ja 83 mA. Korjaus: "kuten resistanssissa 60 Ω".
- Tehtävä 4-17 (sama rakenne tehtävissä 4-2, 4-5, 4-8 ja 4-12): rivi "U = RI ⇒ R = …" esittää rinnankytkennän kaavan seurauksena yhtälöstä U = RI, josta se ei seuraa. Opiskelija kopioi tämän kirjallisen päättelyn malliksi. Korjaus: "I = I₁ + I₂ ja I = U/R, I₁ = U/R₁, I₂ = U/R₂, joten …" ilman nuolta.
- Tehtävä 4-22: "joten tulos on suurempi kuin" 667 Ω. Pari 1200 Ω ja 1500 Ω rinnan antaa täsmälleen 1200 · 1500 : 2700 = 666,7 Ω. Korjaus: "vähintään".
- Teoria: "Sarjaankytketyistä vastuksista". Muualla sivulla oikein erikseen. Korjaus: "Sarjaan kytketyistä vastuksista".
- Tehtävä 4-22: "pienempi vastus on vain" ja perässä kaksi arvoa, 100 Ω ja 390 Ω. Lukuvirhe. Korjaus: "tavoitetta pienempiä vastuksia ovat vain 100 Ω ja 390 Ω".
- Tehtävä 4-21: tehtävänannossa "ampeerimittarit antavat taulukon lukemat", ratkaisussa "Virtamittarit kertovat" ja esitiedoissa "Virtamittari kytketään sarjaan"; samassa tehtävässä "ohmimittarilla", tehtävässä 4-13 "yleismittarilla". Korjaus: virtamittari ja yleismittari kaikkialle.

**Todennäköiset ongelmat**
- Tehtävä 4-20, vastaus: teksti alkaa irrallisella "; toinen vastus on" ja perustelee kolminumeroisen vastauksen 150 Ω sanoin "Kaksi merkitsevää numeroa kuten arvossa 60 Ω". Korjaus: "Lähtöarvot tulkitaan tarkoiksi; R = 150 Ω ja 100 Ω."
- Tehtävä 4-13: "ero suhteutetaan mitattuun arvoon ja verrataan virherajaan". Myös laskettu arvo kantaa ±1,5 %:n rajan kummastakin lukemasta, joten vertailu yhden lukeman virherajaan ei ole oikea epävarmuuspäättely (johtopäätös pätee: 0,40 % ja 0,69 %). Korjaus: sano, että kummallakin arvolla on virheraja.
- Kokeen mallivastaus: "4,00 V + 2,00 V = 6,0 V". Tarkkuus vaihtuu yhtälön sisällä. Korjaus: 6,00 V.
- Teoria, lampun ja 20 Ω:n vastuksen ominaiskäyräesimerkki: "ominaiskäyriltä sillä virralla luetut" arvot (0,18 A; 1,4 V; 3,6 V) ovat vain kuvassa, ja ei-ohminen lamppu tulee yhdellä virkkeellä sarjakaavan ja rinnankytkennän johdon väliin. Korjaus: oma lyhyt alaluku tai esimerkki.
- Ylin taso jää YO-tasosta: tehtävät 4-18…4-22 ovat yhden luvun laskuja, eikä mikään vaadi perusteltua vertailua (lamppujen kirkkaus, kun kytkin suljetaan), jota linkitetyt YO-tehtävät kysyvät. Tehtävä 4-21 antaa diagnoosin valmiina ("Kytkentävirhe voi olla vastuksen irtoaminen johtimesta") ja toistaa ydintehtävän 4-14 vian. Korjaus: yksi perusteltava päättelytehtävä ja 4-21:een eri vika.
- Esimerkki 3, vihje 2: "Korvaa rinnakkaiset vastukset ensin yhdellä vastuksella" käyttää tunnuksia R₂ ja R₃, mutta kuvassa vastuksilla on vain arvot 20 Ω, 60 Ω ja 30 Ω. Korjaus: tunnukset kuvaan.
- Tehtävä 4-22: "tarvitaan täsmälleen" 470 Ω, mutta tehtävä hyväksyy 1,3 %:n poikkeaman, ja E12-sarjan vastusten toleranssi on 5–10 %. Korjaus: poista "täsmälleen" tai lisää virke toleranssista.
- Teoria: "josta paristo antaa saman virran" ei ole luontevaa suomea. Korjaus: "jonka läpi paristosta lähtee yhtä suuri virta".
- Koe: "Mainitse lopuksi, että luvut ovat mallin arvoja, ja mitä oletuksia ne vaativat." Rinnastus ontuu ja virke sanelee johtopäätöksen. Korjaus: "Kerro lopuksi, mitä oletuksia mallin arvot edellyttävät."
- Tehtävä 4-22: poikkeama pyydetään "prosentteina arvosta 470 Ω" heti sanojen "poikkeama arvosta 470 Ω" jälkeen. Korjaus: "suhteellinen poikkeama tavoitearvosta prosentteina".
- Tyhjä ratkaisupohjan kohta viidessä tehtävässä (4-13, 4-14, 4-15, 4-21, 4-22): otsikon KUVAAJAN LUKEMINEN alla lukee "Ei kuvaajaa; arvot luetaan". Korjaus: jätä otsikko pois, kun kuvaajaa ei ole.
- Tehtävä 4-22, ratkaisu: luettelo "Parit, joissa on 560 Ω , antavat 382 Ω , 408 Ω ," katkeaa näyttökaavaan ja jatkuu paljaalla luvulla 509 Ω. Korjaus: luettelo yhdelle riville.

**Makuasiat**
- Tehtävän 4-3 tarkistus pyöristää kaikki termit ylöspäin (0,2 + 0,5 + 0,9 = 1,6) ja kutsuu tulosta läheiseksi arvolle 1,50 A.
- Tehtävien 4-17 ja 4-18 vastaukset 500 mA ja 50 mA sanotaan kaksinumeroisiksi; 0,50 A ja 0,050 A näyttäisi sen.
- Tehtävän 4-10 "sarjavastuksen resistanssi": vakiintunut termi on etuvastus.

Ei arvioitu: simulaatio ei käynnistynyt, joten sen toimintaa ja kokeiden 1–2 taulukoita ei arvioitu.

### /fy6-5 Kirchhoffin lait ja potentiaali virtapiirissä

**Varmat virheet**
- Esimerkki 1 (vaihe 4) ja tehtävät 5-8, 5-18, 5-19, 5-20 ja 5-21: "kaikki suureet ovat perusyksiköissä". Voltti ja ohmi ovat johdannaisyksiköitä; perusyksikkö on näistä vain ampeeri. Väärä käyttö toistuu kuusi kertaa. Korjaus: "kaikki suureet ovat jo SI-yksiköissä ilman etuliitteitä".
- Tehtävä 5-20: "= 2,4 W + 0,9 W" ja myöhemmin 0,3 W, vaikka sama ratkaisu ilmoittaa tarkkuudeksi kaksi merkitsevää numeroa: 9,0 V · 0,10 A = 0,90 W ja 30 Ω · (0,10 A)² = 0,30 W. Korjaus: 0,90 W ja 0,30 W.
- Virtalain merkintä: teorian laatikossa indeksit ovat "tulevat" ja "lähtevät", tehtävässä 5-1 "tulo" ja "lähtö"; lisäksi taulukon otsikossa potentiaalin indeksi A on pystykirjaimella, muualla kursiivilla. Korjaus: yksi merkintä.
- Pohdinta: "Johto on paljas metallia". Korjaus: "Johto on paljasta metallia".
- Käsitekortti: "Solmuun tulevien virtojen summa". Sanaa solmu ei käytetä muualla; luvun termi on haarautumispiste. Korjaus: "Haarautumispisteeseen tulevien…".
- "Opiskelija laskee" ja toisaalla "Oppilas valitsee". Korjaus: lukiossa opiskelija.

**Todennäköiset ongelmat**
- Tehtävä 5-21 a, Sijoitus: "joten virta kasvaa, vastuksen R_1 jännite kasvaa". Virran jakautumisesta ei seuraa, että se kasvaa; oikea syy (kuorma pienentää haaran resistanssia) on Periaate-kohdassa. Korjaus: toista syy a-kohdassa.
- Tehtävä 5-16, toinen taso: "Virta ei kulu vastuksissa, joten haaroista palaa miinusnapaan yhteensä 0,30 A." on tosi väite, ja ratkaisu myöntää sen ("on tosi, mutta se ei kerro, miten virta jakautuu"), mutta se arvioidaan vääräksi. Korjaus: tee vaihtoehdosta epätosi ("…joten jokaisesta haarasta palaa 0,30 A").
- Tehtävä 5-13: "Virheellinen on pääjohtimen mittarin lukema 0,50 A, koska se on pienempi kuin haaravirtojen summa." Virtalain ristiriita ei yksin kerro, mikä mittari on väärässä; sen kertoo haaramittarien Ohmin lain tarkistus. Korjaus: "…koska haaramittarien lukemat vastaavat Ohmin lakia".
- Merkitsevät numerot: "Kahden merkitsevän numeron tarkkuudella" vastaukselle 250 Ω (5-21); tehtävässä 5-10 "Kaksi merkitsevää numeroa, koska resistanssit on annettu kahden numeron tarkkuudella" arvoille 200 Ω ja 400 Ω, vaikka U = 12,0 V; tehtävässä 5-5 vastaus 4,0 V luetaan kuvaajasta, jonka ruudukko on 1 V. Korjaus: 2,5 · 10² Ω ja perustelut lähtöarvojen mukaan.
- Kytkentäkaaviot puuttuvat: esimerkki 1 sekä tehtävät 5-14, 5-17, 5-20 ja 5-21 annetaan vain sanoin. 5-20 on sivun vaikein ja ensimmäinen kahden lähteen verkko ("Kummankin lähteen plusnapa on pisteen M puolella"), joten ilman kuvaa siitä tulee lukutehtävä. Korjaus: kaavio jokaiseen tai "piirrä kytkentäkaavio" -vaihe, jonka mallikuva on ratkaisussa.
- Käsiteluettelo: "Tämän luvun käsitteet (2)" sisältää vain kaksi lakia; potentiaali, nollakohta, haarautumispiste, silmukka ja potentiaalikuvaaja jäävät ilman korttia. Korjaus: lisää kortit.
- Käsitekortti: "Suljetun silmukan jännitteiden summa on nolla." Sivun omalla positiivisella jännitteellä väite on kirjaimellisesti epätosi (9 V + 3 V + 6 V ≠ 0), ja teoria puhuu potentiaalin muutoksista. Korjaus: "Suljetun silmukan potentiaalin muutosten summa on nolla."
- Haarautumispiste B: simulaation valinnassa "haarautumispiste B" ja esimerkissä 1 samoin, mutta kuvissa B on avoin mittauspiste johdolla ennen nimeämätöntä haarautumispistettä. Korjaus: siirrä B haarautumispisteen kohdalle tai nimeä se mittauspisteeksi.
- Tekovaiheen merkintöjä tehtävänannoissa: tehtävä alkaa sanalla "Esimerkkitehtävä: sarjassa ovat jännitelähde", muualla "Esimerkkikytkennässä", "Esimerkkipiirissä" ja "(esimerkkiaineisto)". Korjaus: "Kytkennässä…", "Piirissä…".
- "Vertaa ennusteitasi kokeiden mallin arvoihin" on kömpelö kaksoisgenetiivi, ja tehtävän 5-4 Järkevyys-kohdan loppu "joten vastus voi olla tällaisessa piirissä" ei tarkista mitään. Korjaus: "simulaation antamiin arvoihin"; täytevirke pois.
- Potentiaalikuvaaja (teoria): pudotuksen merkintä −3,0 V on suoraan pisteen B yläpuolella 6 V:n tasanteella ja −6,0 V on 3 V:n ruudukkoviivalla, joten puhelimessa ensimmäinen luetaan helposti "V_B = −3,0 V". Korjaus: merkinnät kaltevien osien viereen tai muotoon ΔV = −3,0 V.

**Makuasiat**
- Tehtävän 5-5 kuvaajassa vain parilliset asteikkoluvut, vaikka luettavat arvot ovat 9, 7 ja 3.
- Tehtävän 5-11 kuvassa vastukset ovat R2 ja R3, vaikka piirissä ei ole R1:tä.
- "Kirjaa virrat ainakin kahdella arvolla, esimerkiksi 30 Ω, 60 Ω ja 120 Ω": kaksi, mutta kolme esimerkkiä.

Ei arvioitu: Tutki-osan "Lisää tutkittavaa" -lohkon tehtävämäärää (2 tehtävää) ei voitu tarkistaa, koska näkyvissä oli vain Koe 3.

### /fy6-6 Sähköteho ja vastuksen lämpeneminen

**Varmat virheet**
- Tehtävä 6-22, Järkevyys: "26,45 Ω · (7,97 A)^2 = 1681 W" ja "230 V · 7,97 A = 1834 W". Näytetyillä luvuilla 26,45 · 7,97² = 1680,1 W ja 230 · 7,97 = 1833,1 W; painetut tulokset syntyvät pyöristämättömästä virrasta 7,9723 A. Korjaus: kirjoita tarkistukseen I = 7,972 A tai tulokset ≈ 1,68 kW ja ≈ 1,83 kW.
- Tehtävä 6-14, Vastaus: "kaksi merkitsevää numeroa kuten virran ja jännitteen mittauksissa". Käytetyissä virroissa (0,254 A ja 0,346 A) on kolme numeroa; kaksi on vain jännitteissä. Korjaus: "kuten jännitteissä".
- Simulaation ohje: "jomman kumman lasin vesi". Korjaus: "jommankumman".

**Todennäköiset ongelmat**
- Vastauksena näytetään ensin pyöristämätön arvo ja pyöristetty vasta perässä: 6-22 "152,5 W" (neljä numeroa, lähtöarvo 2,4 Ω), 6-21 822 W, 6-14 172 %, 6-13 12,1 K/W ("Pyöristettynä 12 K/W"). Muualla sivu vaatii kahta numeroa. Korjaus: pyöristetty arvo vastaukseksi ja loput tarkistimen toleranssiin.
- Tehtävä 6-21 c: "teho kasvaa kummassakin yhtä paljon". Tehot kasvavat samassa suhteessa (1,21-kertaisiksi), eivät yhtä paljon (+231 W ja +143 W); "vastus R_2 on rajallaan jo valmiiksi" liioittelee, kun kuorma on 91 % rajasta. Korjaus: "samassa suhteessa" ja "lähempänä rajaansa".
- Tehtävä 6-13 (ydintehtävä): lineaarisuus perustellaan sanoin "kuten pienillä lämpötilaeroilla", vaikka ΔT on 58 K; "Sovitettu suora kulkee origon ja pisteen" kautta, mikä on viimeisen pisteen käyttöä eikä sovitus (pienimmän neliösumman suora antaa saman 12,1 K/W); a-kohdan kuvaajaa ei ole ratkaisussa, eikä verrannollisuutta ΔT ∝ P ole teoriassa. Korjaus: sano lineaarisuus likiarvoksi, laske kulmakerroin sovituksesta, näytä kuvaaja ja lisää verrannollisuus teoriaan.
- Tehtävä 6-11: "Raja-arvo pyöristetään alaspäin, jotta raja ei ylity." √250 V = 15,8 V, joten 15,8 tai 16 vastannut on tehnyt fysiikan oikein. Korjaus: tarkistin hyväksyy välin 15–15,8 ja selittää, miksi 16 ei käy.
- Tehtävä 6-20: "Kuinka suuri on toisen vastuksen resistanssi?" heti virkkeen "Toisen vastuksen resistanssi on 6,0 Ω" jälkeen; sama sana nimeää kummankin vastuksen. Korjaus: "Yhden vastuksen … Kuinka suuri on toisen?" tai R₁ ja R₂.
- Tehtävä 6-15: "Kirkkaampi lamppu A kuluttaa vähemmän virtaa kuin lamppu B, joten sen teho on pienempi." Kukaan ei päättele kirkkaammasta pienempää tehoa; todellinen virhekäsitys on, että virta kuluu ja ensimmäinen lamppu saa enemmän. Korjaus: väite, jonka opiskelija oikeasti esittäisi.
- Hyötysuhdetehtävä puuttuu: lämmitystehtävät olettavat "Oleta, että koko sähköenergia lämmittää vettä", mutta ensimmäinen linkitetty YO-tehtävä on "lämmityksen hyötysuhde sähkötehosta ja lämpötehosta". Korjaus: yksi tason 3 tehtävä mitatulla lämpenemisellä ja hyötysuhteella.
- Koe 1, mallivastaus: "Kummassakin kytkennässä vastusten tehot olivat yhteensä lähteen teho", mutta sarjakytkennän taulukossa ei ole saraketta lähteen teholle. Korjaus: lisää sarake.
- Teoria: kaavan P = UI otsikko on "Tehonkulutus johtimessa", ja seuraava virke sanoo kaavan pätevän mille tahansa komponentille. Korjaus: "Sähköteho".
- Käsitekortit: "Sähkövirran tekemä työ aikayksikössä." ja "Resistanssissa kehittyvä lämpöteho." poikkeavat luvun sanastosta (sisäenergiaksi muuttuva teho), ja resistanssi on suure, ei komponentti. Korjaus: luvun sanamuoto ja "vastuksessa".

**Makuasiat**
- Esimerkki 1: "Auton lisälämmittimessä on kaksi lämmitysvastusta", teho yhteensä 14,4 W; istuin- tai peilinlämmitin sopisi lukuihin.
- "yli tuhat kertaa pienempi": selkeämmin alle tuhannesosa.
- "lämpenemisen teho nelinkertaistuu" on keksitty ilmaus.

Ei arvioitu: tehtävän 6-11 tarkistimen hyväksymää väliä ei voitu todeta sivun tekstistä.

### /fy6-7 Sähköenergia kotona

**Varmat virheet**
- Tehtävä 7-18: "Kaksi merkitsevää numeroa, koska arvot luetaan 0,4 kW :n ja 0,25 h :n ruudukkoviivoilta." Jäähdytysvaiheen teho 0,2 kW on ruudukkoviivojen välissä (ruudukon väli 0,4 kW); virke on kopioitu tehtävästä 7-11, jossa se pitää. Korjaus: 0,2 kW:n ruudukko tai "jäähdytysvaiheen teho luetaan ruutuvälin puolivälistä".
- Esimerkki 3: "; tiedot ovat kolmen merkitsevän numeron tarkkuudella kuten energian hinnassa". Siirtohinta 6,0 snt/kWh on kaksinumeroinen, joten peruste on epätosi; rivi alkaa irrallisella puolipisteellä, ja lasku 49,86 € pyöristetään muotoon 49,9 €, vaikka lasku maksetaan sentilleen. Korjaus: vastaus 49,86 € ja "rahasumma ilmoitetaan sentin tarkkuudella".
- Nolliin päättyvät tehot: tehtävä 7-15 "tehoissa 110 W , 800 W ja 1200 W on enemmän numeroita" ja 7-3 "Kolme merkitsevää numeroa kuten jännitteessä 230 V" (lasku 1200 W : 230 V), mutta testitehtävä 3 "Kaksi merkitsevää numeroa kuten tehossa 1800 W ja ajassa 10 min". Korjaus: tehot muodossa 1,20 kW ja 1,8 kW tai yksi julkilausuttu sääntö.
- Tutki 2: "ja saunalle 6,0 kW · 78 h = 468 kWh" ja keittimen 122 kWh jäävät kolmeen numeroon, mutta lamppujen 191,6 kWh pyöristetään kahteen (190 kWh) samantarkkuisista lähtöarvoista. Korjaus: 470 kWh ja 120 kWh (järjestys ei muutu).

**Todennäköiset ongelmat**
- Tehtävä 7-20: 5,76 · 10⁷ J sanotaan suuruusluokaksi 10⁸ perusteella "Kerroin 5,8 on yli 3", jota ei opeteta, eikä 10⁷ ole vaihtoehtona. Toisen tason vaihtoehto "ja tulos luetaan suoraan jouleiksi" antaa 16 J, joka ei vastaa mitään ensimmäisen tason vaihtoehtoa. Korjaus: vaihtoehdot 10¹, 10⁴ ja 10⁷/10⁸ ja sääntö näkyviin, tai kysymys "lähinnä mikä".
- Teoria: "Jääkaappi käy vuorokauden ympäri" on ristiriidassa sivun oman mallin kanssa (kompressori käy 8 h vuorokaudessa, "käy ja sammuu vuorotellen"). Korjaus: "on kytkettynä vuorokauden ympäri".
- Tehtävä 7-17: tehtävä pyytää origon kautta sovitettua suoraa, mutta ratkaisu ottaa viimeisen pisteen. Pienimmän neliösumman suora antaa 299,1 kWh vuodessa (sivulla 299,3), joten tulos on sama mutta sovitusta ei näytetä. Korjaus: kulmakerroin suorasta ja kuva sovituksesta.
- Ennuste 2: vaihtoehdoista puuttuvat päättelyyn tarvittavat tiedot (saunomisen kesto, lamppujen paloaika, valmiustilan 21 h tulee vasta taulukossa), joten ennuste on arvaus. Korjaus: lisää tiedot vaihtoehtoihin.
- Sähkökiuas lasketaan täydellä nimellisteholla koko saunomisen ajan (6 kW · 1,5 h = 9,0 kWh; Tutki 2: 468 kWh), vaikka todellista kiuasta ohjaa termostaatti kuten jääkaappia, jonka sivu analysoi huolella. Korjaus: yksi sivulause teoriaan.
- Ylin taso jää YO-tasosta: 7-21, 7-22 ja 7-23 ovat rutiinisijoituksia, eikä mikään yhdistä sähköenergiaa kaavaan Q = cmΔT, hyötysuhteeseen tai mitattuun aineistoon; vedenkeitin esiintyy noin kymmenesti, mutta ei kertaakaan lämmitä annettua vesimäärää. Korjaus: yksi veden lämmitys- ja hyötysuhdetehtävä.
- YO-linkki: "vaihtojännitteen huippuarvo sähkötehosta ja tehollisesta virrasta". Sivu ei määrittele tehollista arvoa eikä huippuarvoa, joten linkin tehtävää ei voi ratkaista tämän luvun tiedoilla. Korjaus: vaihda linkki tai lisää määritelmät.
- Sama kysymys kahdesti: "Mitä suuretta kilowattitunti mittaa?" on sekä ydintehtävä 7-6 että käsitetesti 2 lähes samoin vaihtoehdoin. Lisäksi yksikkö ei mittaa. Korjaus: toiseen eri kysymys ja muotoilu "Minkä suureen yksikkö kilowattitunti on?".
- Yksitoikkoisuus: noin 20 tehtävää 25:stä on E = Pt, yksikkömuunnos ja hinta, ja jokaisessa on yhdeksän väliotsikon ratkaisupohja; ydintehtävät 7-1, 7-6, 7-15 ja 7-16 ovat ennen tehtävää 7-2. Korjaus: karsi pohjaa lyhyissä tehtävissä ja järjestä numerot.
- Tavoite ja yhteenveto: "miksi kulutuksen ratkaisee energia eikä teho" on kehäpäätelmä, koska kulutus on energiaa. Korjaus: "sähkölaskun suuruuden ratkaisee".
- Tehtävä 7-7: "Kuinka paljon kahvinkeitin maksaa 30 vuorokaudessa?" luetaan laitteen hinnaksi. Korjaus: "kahvinkeittimen käyttö".
- Vastauskentällä kolme nimeä: "Vastauskenttään", "Vastauslaatikkoon" ja "Vastaa laatikkoon". Korjaus: yksi.
- Tutki 2: "joten lamppujen vaihto on toiseksi tehokkain keino, keittimen lyhentäminen kolmanneksi". Lyhennetään käyttöä, ei keitintä, ja "tehokkain" on huono sana luvussa, joka erottaa tehon energiasta. Korjaus: "toiseksi eniten säästää lamppujen vaihto, kolmanneksi keittimen käytön lyhentäminen".
- Kieli: "kilowattitunteja kohti" → "kilowattituntia kohti"; "222 kWh vuodessa eli 38 € vuodessa" rinnastaa energian ja rahan; "Kodin sähkönkulutus ja sähkön hinta mitattiin", vaikka hintaa ei mitata.

**Makuasiat**
- "Erotukset ovat positiivisia, joten mittari toimii oikein": positiiviset erotukset eivät osoita mittarin toimivan.
- "Vastaus kelpaa, kun se on noin ±4 % sisällä": tarkistimen toleranssi näkyy vain yhdessä tehtävässä.
- Mittarin valokuvassa kilvessä lukee 220 V, tekstissä 230 V.

Ei arvioitu: linkitettyä YO-tehtävää ei avattu; arvio perustuu sivun omaan kuvaukseen siitä.

### /fy6-9 Akut ja latauspiiri

**Varmat virheet**
- Tehtävä 9-2 ja muut mAh-arvot: "Neljä merkitsevää numeroa kuten kapasiteetissa" (3000 mAh → 1,080 · 10⁴ C), mutta muualla pyöreä mAh-arvo on kaksinumeroinen: 2600 mAh → 2,6 Ah (9-8), 4500 mAh → 4,5 Ah (9-12), 5000 mAh → 5,0 Ah (teoria), ja testitehtävä antaa 2500 mAh:lle tuloksen "= 9000 C" ilman numeromäärää. Teoriassa lisäksi 3,85 V · 5,0 Ah ≈ 19,3 Wh (kolme numeroa kaksinumeroisesta tekijästä). Korjaus: yksi sääntö (esimerkiksi lähtöarvo 3,0 Ah ja vastaus 1,1 · 10⁴ C) myös teoriaan ja testiin.

**Todennäköiset ongelmat**
- Teoria, Energia latauksessa: "Todellisissa laitteissa se jää usein alle" 100 %. Hyötysuhde on todellisessa laitteessa aina alle 100 %; sama virke puhuu "määriteltyyn hyödylliseen käyttötarkoitukseen". Korjaus: "Todellisissa laitteissa hyötysuhde on aina alle 100 %, koska osa energiasta muuttuu muuksi kuin halutuksi energiaksi."
- Simulaatio ja Koe 3: oletusarvo "Laturin jännite U_lat = 4,5 V" ja ohje muuttaa jännitettä välillä 4,4–5,0 V nostavat täyden kennon napajännitteen arvoihin 4,24–4,36 V, yli sivun oman 4,20 V:n rajan (ks. kurssin vakavimmat havainnot 4). Korjaus: virke mallin oletuksiin todellisen kennon 4,2 V:n rajasta ja siitä, että pikalataus kasvattaa virtaa.
- "Laturin jännite" on epäselvä: U_lat on laturin lähdejännite (R sisältää laturin oman resistanssin), mutta sitä kutsutaan vain laturin jännitteeksi heti lähde- ja napajännitteen erottaneen luvun jälkeen; "Laturin teho on P = U_lat I" sisältää siis laturin sisäisen häviön. Korjaus: "laturin lähdejännite U_lat" tai ihanteellinen laturi.
- Pinta-alasääntö: "Kun virta on vakio, varaus on virran ja ajan kuvaajan alle jäävä pinta-ala." Sääntö pätee aina; vakiovirta on vain tapaus, jossa ala on suorakulmio, ja sivun omassa simulaatiossa virta muuttuu. Korjaus: "Varaus on aina I(t)-kuvaajan alle jäävä pinta-ala; vakiovirralla se on suorakulmio It."
- Käsite: "Akun kapasiteetti eli varaus, jonka vakiovirta siirtää ajassa" määrittelee kapasiteetiksi minkä tahansa varauksen. Korjaus: "Kapasiteetti on varaus, jonka akku luovuttaa täydestä tyhjäksi."
- Taso 3 ei ole tasoa 2 vaikeampi: 9-19, 9-20 ja 9-21 ovat helpompia kuin tason 2 tehtävät 9-14 ja 9-16; vain 9-22 ja 9-23 lähestyvät YO-tasoa. Puuttuu tehtävä jatkuvasti laskevasta I(t)-käyrästä ja varaustason kuvaajan lukemisesta. Korjaus: siirrä 9-19…9-21 tasolle 2 ja lisää nämä kaksi tehtävätyyppiä.
- Avauskysymys: varaus "Todellisen litiumioniakun latausta ohjaa" elektroniikka toistuu kolmesti, joten opiskelijalle jää kaksi selitystä puhelimen latautumiselle; avauksen "Viimeiset kymmenen prosenttia vievät kuitenkin lähes yhtä kauan kuin koko alkuosa" liioittelee. Korjaus: yksi siltavirke (todellisen laturin vakiojännitevaiheessa virta pienenee samasta syystä kuin mallissa) ja toistot pois.
- Tehtävä 9-18 d, mallivastaus: "tarkista sanamuoto aineistosta" ja "syytä tähän ei anneta, koska se jää tämän luvun fysiikan ulkopuolelle". Mallivastaus ei tunne lähdettä, jota se pyytää käyttämään; tekijälle tarkoitettu varaus on jäänyt opiskelijan ratkaisuun. Korjaus: lainaa kaksi Tukesin ohjetta, anna kummallekin fysiikan perustelu ja poista metavirkkeet.
- Termit: "purkuvirta" ja "purkausvirta"; "Litiumkennoa", vaikka muualla puhutaan litiumioniakusta (litiumkenno on yleensä kertakäyttöinen); "laturin ja johdon resistanssi" ja toisaalla johtojen. Korjaus: yksi termi kullekin.
- Tehtävä 9-19: "Käytettävät energiat ovat siis lähes samaa suuruusluokkaa." Suhde on 1,3, eikä kyse ole suuruusluokista. Korjaus: "lähes yhtä suuret".
- "Selitä, miksi todellinen lataus kestää tätä pidempään." ja "todellinen lataus on pitempi": kolmivaiheisen mallin tulosta kutsutaan todelliseksi, ja pidempään/pitempi vaihtelee. Korjaus: "mallin mukainen lataus".
- Valokuva akkukennoista: kennoihin on painettu teksti 60Ah Dummy Bolt, eli ne ovat näyttelykappaleita, mutta kuvateksti sanoo "Jokaisen kennon kapasiteetti on" 60 Ah. Korjaus: "näyttelykappaleita (60 Ah:n kennon malleja)" tai toinen kuva.

**Makuasiat**
- Simulaatio näyttää hetkellä t = 0 hyötysuhteen 0 %; viiva olisi rehellisempi.
- Tehtävä 9-21: "joten häviö on muutamia prosentteja", vaikka 3,24 kJ : 43,2 kJ = 7,5 %.
- Vastausrivit ovat virkkeen katkelmia: "On lyhin latausaika.", "Kertaa, kaksi merkitsevää numeroa".

Ei arvioitu: simulaatiota ei ajettu; sen arvot on laskettu sivun ilmoittamasta mallista.

### /fy6-10 Sähkövaraus ja Coulombin laki

**Varmat virheet**
- Tehtävä 10-19, Periaate: "koska vakio k ja yhteinen varaus 20 nC supistuvat". Viereisessä yhtälössä yhteinen varaus on yhä kummallakin puolella, ja sen tunnukset q_A1 ja q_A2 ovat määrittelemättä ja eri kuin Kaava-kohdan q_A. Korjaus: q_A / r_A² = q_B / r_B², missä q_A = 20 nC.
- Tehtävä 10-18, Kuvaajan lukeminen: "noin 0,06 mN sen yli" ja "(lukema on tarkka noin ± 0,1 mN )". 0,06 mN:n lukemaa ei voi tehdä 1 mN:n ruudukolta, jonka lukematarkkuudeksi sanotaan ±0,1 mN; 5,06 mN on mallin arvo, ei lukema. Korjaus: "käyrä on hieman viidennen ruudukkoviivan yläpuolella, F ≈ 5,1 mN" (antaa 30,1 nC eli edelleen 30 nC).
- Teoria ja tehtävä 10-3: "Coulombi on suuri varaus" ja toisaalla "Varaus 5 C on pieni". Korjaus: 10-3:een "Varaus 5 C ei kuulosta suurelta, mutta …" tai arvio pois.
- Tehtävä 10-14: "Kaksi merkitsevää numeroa kuten mittauksissa". Taulukossa on sekä kaksi- että kolminumeroisia arvoja (13,6 ja 1,52; toisaalta 6,4; 3,4; 2,3; 0,91). Korjaus: koko taulukko samalla tarkkuudella tai perustelu hajonnasta (noin 7 %).
- Termi: "pieneen positiiviseen testivaraukseen" ja tehtävässä "pieni positiivinen koevaraus". Korjaus: testivaraus kaikkialle.

**Todennäköiset ongelmat**
- Tehtävä 10-22: "Kolme merkitsevää numeroa (valittu tarkkuus)", vaikka lähtöarvot ovat nelinumeroisia (tulos 2,268 · 10³⁹). Korjaus: neljä numeroa tai todellinen peruste.
- Pienet pallot 2,0 cm:n etäisyydellä (esimerkki 2, tehtävän 10-14 taulukko): sivun oma varaus sanoo, ettei pistevarausmalli päde lähekkäin oleville johdepalloille. Korjaus: hyvin pienet pallot tai huomautus.
- Tavoitteita 1 ja 3 ei harjoitella: tavoite "kuvailemaan pistevarauksen sähkökenttää kenttäviivojen avulla", mutta yksikään 25 tehtävästä ei koske kenttäviivoja, influenssia, maadoitusta tai polarisoitumista, vaikka neljä kuudesta linkitetystä YO-tehtävästä on juuri laadullisia selitystehtäviä. Korjaus: 3–4 avointa selitystehtävää.
- Kaksiulotteinen superpositio puuttuu: "Kun kaikki varaukset ovat samalla suoralla" rajaa teorian ja kaikki tehtävät (10-21, 10-23, 10-24), vaikka vektorit ovat esitietona. Korjaus: yksi kolmio- tai suorakulmatehtävä.
- Testitehtävä 3 toistaa tehtävän 10-18: "Määritä kuvaajasta pallojen varaus", sama kuvaaja ja sama vastaus 30 nC. Korjaus: toiset varaukset.
- Teorian "Ydinajatus"-otsikon alla on ennusteeseen vastaamattomalle vain teksti "Et ole vielä vastannut: siirry ennusteeseen." Korjaus: ydinajatus näkyviin kaikille.
- Tehtävät 10-15 ja 10-19: "Kahden varausparin välistä voimaa" ja "kahden varausparin A ja B välinen sähköinen voima" luetaan parien A ja B väliseksi voimaksi. Korjaus: "kummankin varausparin pallojen välistä voimaa".
- Tekovaiheen merkintöjä: 10-20 "(annettu; järkevä väli" tehtävässä annetulle arvolle; 10-9 "Vastaus hyväksytään taulukon painoksesta riippumattomalla toleranssilla."; kaksi tehtävää alkaa sanalla "Esimerkkitilanne:". Korjaus: poista.
- Avauskuva: tekstivastine "pysyy kiinni seinässä ilman teippiä", mutta suoraan edestä kuvattu ilmapallo näyttää huoneessa leijuvalta heliumpallolta; kosketusta seinään ei näy, ja kampa leijuu ilman kättä. Korjaus: viisto kuvakulma tai varjo seinään.
- Valokuva ilmapalloista: tekstivastine "pallot ovat erillään", mutta kuvassa pallot lähes koskettavat; hylkiminen näkyy vain lankojen lievänä hajaantumisena. Korjaus: selvempi kuva.
- Voima–etäisyys-kuva: "Pisteiden viereen on merkitty F, F/4, F/9 ja F/16." Murtoluvut ovat puhelimen leveydellä noin 6 kuvapistettä korkeita, joten F/9 ja F/16 ovat tuskin luettavissa. Korjaus: suuremmat merkinnät.

**Makuasiat**
- "Koe 2: varaus ja voima ja vastavoima": kaksi ja-sanaa.
- "Arvo löytyy MAFY-taulukon taulukosta Luonnonvakiot."
- Luettelo "Tämän luvun käsitteet (4)" jättää pois influenssin, polarisoitumisen, pistevarauksen, sähkökentän ja kenttäviivan.

Ei arvioitu: simulaation F-akselin asteikko näkyi arvoon 2,0 mN asti, vaikka Koe 1 pyytää pisteen 3,0 cm (3,99 mN); akselin uudelleenskaalautumista ei voitu tarkistaa.

### /fy6-11 Homogeeninen sähkökenttä

**Varmat virheet**
- Teorian kuva "Homogeeninen kenttä levyjen välissä": vasemman voimanuolen merkinnän valkoinen tausta katkaisee vihreän kenttäviivan ja jättää sen nuolenkärjestä tyngän heti kirjaimen perään, joten merkintä luetaan F′ (F pilkku); sama tausta katkaisee viivan myös ylä- ja alapuolelta. Korjaus: siirrä merkinnät kenttäviivojen väliin tai poista taustat.

**Todennäköiset ongelmat**
- Tehtävä 11-17, taulukko: "voimat F = 60,2 ; 59,8 ; 59,5 ; 59,0 ; 58,0 ja 33,0 µN". Arvot eivät vastaa luvun omaa levymallia: 8 cm:n kohdalla poikkeama on mallissa alle 0,1 % (taulukossa 3,7 %) ja levyn päässä voima noin 45 µN (taulukossa 33,0 µN); ks. kurssin vakavimmat havainnot 5. Korjaus: mallin mukaiset arvot tai 3 %:n piste lähemmäs päätä (x = 9 cm, noin 57 µN).
- Tehtävä 11-17, vastaus: "joten kenttä on levyjen välissä homogeeninen". Keskiarvon osuminen arvoon U : d (pyöristyksen 2,98 → 3,0 jälkeen) ei osoita homogeenisuutta; sen osoittavat b-kohdan poikkeamat. Lisäksi poikkeamat lasketaan kolmella numerolla, vaikka tarkkuudeksi sanotaan "kaksi merkitsevää numeroa kuten testivarauksessa". Korjaus: q = 2,00 nC ja johtopäätös b-kohdan poikkeamista.
- Tehtävä 11-22, vastaus 1,60 · 10⁻¹⁹ C: kolme numeroa, vaikka massat (3,8; 4,6 …) ja d = 8,0 mm ovat kaksinumeroisia ja sivu vaatii muualla kahta. Luku on oikein (keskiarvo 1,602 · 10⁻¹⁹ C). Korjaus: massat kolmella numerolla ja d = 8,00 mm.
- Ilmanvastus puuttuu luvun pääilmiöstä: 11-13 "Suhde kertoo, kumpi voima määrää hiukkasen liikkeen" ja 11-22 d "Hiukkaset pääsevät levylle nopeammin". Noin 10⁻¹⁴ kg:n pölyhiukkanen saavuttaa ilmassa mikrosekunneissa rajanopeuden, joka on verrannollinen tuloon qE; se ei kiihdy tasaisesti. Korjaus: yksi virke, että ilmassa kenttään verrannollinen on ajautumisnopeus, ei kiihtyvyys.
- Tehtävä 11-23: "jolloin kenttä poikkeuttaa sitä sivuun" ja "sivusuunnassa pisara kiihtyy levosta", vaikka levyt ovat vaakasuorat, jolloin poikkeama on pystysuuntainen ja painon suuntainen; varauksen merkkiä ja levyjen napaisuutta ei anneta, joten painon vaikutuksen suunta jää auki. Korjaus: "pystysuunnassa" tai pystysuorat levyt.
- Käsiteluettelo: "Tämän luvun käsitteet (1)" sisältää vain sähkökentän, vaikka luku esittelee kentän voimakkuuden, kenttäviivan, homogeenisen kentän ja testivarauksen. Korjaus: lisää kortit.
- Tarkistimen ohjeita tehtävänannoissa: "Laske homogeenisten pisteiden voimien summa ensin" (11-17), "Laske tulojen summa ensin." (11-15), "Laske suhteiden summa ensin." (11-22). Homogeeniset pisteet ("Homogeenisia ovat pisteet") on lisäksi keksitty ilmaus: kenttä on homogeeninen alueessa, ei pisteessä. Korjaus: poista ohjeet ja kirjoita "pisteet, joissa kenttä poikkeaa alle 3 %".
- Teoria: "Symboli E on sama kuin luvun Lähdejännite ja sisäinen resistanssi lähdejännitteellä" on kömpelö, ja sama huomautus toistuu ("Tunnus E on tästä luvusta alkaen") sanoin symboli ja tunnus. Korjaus: yksi virke, "Tunnus E tarkoitti aiemmin lähdejännitettä; tästä luvusta alkaen se on sähkökentän voimakkuus."
- Tehtävä 11-22 d: "kasvavat samassa suhteessa jännitteeseen". Korjaus: "samassa suhteessa kuin jännite".

**Makuasiat**
- Tehtävä 11-10: "Kymmeniä kilovoltteja on silti uskottava suuruus", vaikka tulos on 12–18 kV.
- Tehtävä 11-21: "noin viidesosa painosta", vaikka tan 10° = 0,176 on noin kuudesosa.
- "mikä on tavallinen koulukokeen kenttä": koulukoe luetaan kokeeksi (tentiksi).

Ei arvioitu: simulaatiota ei ajettu; tehtävän 11-9 taulukkoarvoa 3,0 kV/mm ei tarkistettu taulukkokirjasta.

### /fy6-12 Potentiaalienergia ja potentiaali sähkökentässä

**Varmat virheet**
- Esimerkki 3, Järkevyys: "2 · 2 · 10^-16 J : 2 · 10^-25 kg" neliöjuuren alla. Jakaja on ilman sulkeita, jolloin lauseke luetaan kirjaimellisesti (4 · 10⁻¹⁶ : 2) · 10⁻²⁵; tarkoitettu arvo √(4 · 10⁻¹⁶ : (2 · 10⁻²⁵)) = 4,5 · 10⁴ m/s on oikein, ja tehtävässä 12-11 sulkeet ovat. Korjaus: ": (2 · 10⁻²⁵ kg)".

**Todennäköiset ongelmat**
- Tehtävä 12-20: "Kaksi merkitsevää numeroa kuten lähtötiedoissa." Vastaus 4,3 mm on erotus 20 mm − 15,66 mm, ja erotuksessa ratkaisevat desimaalit: kun d = 2,0 cm tunnetaan millimetrin tarkkuudella, tulos on "noin 4 mm". Korjaus: vastaus noin 4 mm ja virke erotuksen tarkkuudesta, tai lähtöarvot d = 2,00 cm ja v₀ = 3,00 · 10⁵ m/s.
- Kertaa: työ: "Revontulielektroniin vaikuttaa sähköinen voima 2,0 · 10^-15 N". Voima vastaa kenttää 2,0 · 10⁻¹⁵ N : 1,602 · 10⁻¹⁹ C ≈ 1,2 · 10⁴ V/m, joka on laboratoriolevyjen kenttä; revontulielektroneja kiihdyttävät kentät ovat monta kertaluokkaa heikompia. Korjaus: "elektroniin levyjen välissä" tai voima luokkaa 10⁻²² N.
- Tehtävä 12-15: "mikä sopii nopeuksien kolmen numeron hajontaan" ja "kolme merkitsevää numeroa kuten nopeuksissa". Rivien ±3 %:n hajonta tulee aineistoon lisätystä mittaushajonnasta, ei numeroiden määrästä, ja keskiarvo on sen vuoksi tarkka noin ±1 %: rehellinen tulos on 6,7 · 10⁻²⁷ kg, joka yhä tunnistaa He⁺-ionin. Korjaus: "mikä sopii aineiston mittaushajontaan" ja kaksi numeroa.
- Opetettua ei harjoitella: teoria sanoo "Kun varausta siirretään tasapotentiaalipintaa pitkin, kenttä ei tee työtä" ja ettei työ riipu reitistä, mutta yhdessäkään 22 tehtävästä tai testitehtävästä ei ole tasapotentiaalipintaa, vinoa siirtymää tai kahta reittiä. Korjaus: yksi tason 1 tehtävä (siirto tasapotentiaalipintaa pitkin, W = 0) ja yksi tason 2 tehtävä (vino siirtymä tai kaksi reittiä).
- Tehtävä 12-17: "kulkee positiiviselle levylle asti", mutta kuvaajassa levyä ei ole merkitty; opiskelijan on pääteltävä, että levy on suoran päässä kohdassa 5,0 cm. Korjaus: sama päätemerkintä kuin teorian kuvaajassa tai tehtävänantoon "levyjen väli on 5,0 cm".
- Tehtävä 12-6, vaihtoehto: "tekee siirtymän aikana työtä kumpaankin varaukseen positiivisesti". Korjaus: "tekee kumpaankin varaukseen positiivista työtä".
- Tehtävä 12-22: "energian omistaa 71 %". Korjaus: "Vähintään 40 eV:n energia on 71 %:lla elektroneista".

**Makuasiat**
- Tehtävät 12-13 ja 12-22: "(laatikkoon 30,1 V )", vaikka ilmoitettu vastaus on kaksinumeroinen.
- "Matka vaikuttaa vain siihen, kuinka kauan kiihdytys kestää.": matka muuttaa myös kenttää, voimaa ja kiihtyvyyttä.
- "Opiskelija kirjoittaa" ja toisaalla "Oppilas laskee elektronin liike-energian".

Ei arvioitu: simulaatiota ei ajettu, joten väitettä "Nopeudet jäävät alle 7 % valon nopeudesta" ei voitu tarkistaa (pätee, jos jännitteen yläraja on alle noin 1,25 kV); linkitettyä YO-tehtävää ei avattu; Tutki-osan "Lisää tutkittavaa" -lohkon sisältöä ei voitu varmistaa.

### /fy6-14 Puolijohteet, diodi, LED ja aurinkokenno

**Varmat virheet**
- Teorian kuva diodien ominaiskäyristä: piidiodin käyrä kulkee pystysuoraan selitteen tekstien "punainen LED" ja "sininen LED" läpi (sanan LED kohdalta). Korjaus: selite tyhjälle alueelle −2…0 V tai kuvaajan alle.
- Tehtävä 14-9, Järkevyys: "Etuvastus ei suojaa estosuunnassa olevaa LEDiä, koska vastuksen yli ei ole jännitettä." ja heti perään "Tavallinen LED kestää estosuunnassa usein vain noin 5 V". Jos LED lyö läpi, virtaa kulkee ja juuri 470 Ω:n vastus rajoittaa sen: (9,0 V − 5 V) : 470 Ω ≈ 8,5 mA. Korjaus: "Vastus ei pienennä LEDin yli olevaa estojännitettä; jos läpilyönti tapahtuu, vastus rajoittaa virtaa, mutta LED voi silti vaurioitua."
- Termit: luku ja simulaatio käyttävät sanaa "toimintapiste", tehtävä 14-22 sanaa "työpiste", ja sen ratkaisu sanaa "kuormasuora", jota luku ei esittele. Korjaus: toimintapiste kaikkialle ja kuormasuoran selitys teoriaan tai ratkaisuun.
- Merkintä: simulaation tallennustaulukoissa vastuksen jännitteen alaindeksi R on pystykirjain, muualla sivulla (myös simulaation lukemassa) kursiivi. Korjaus: yksi muoto. (lainausta ei vahvistettu)
- Sama virke kahdesti teoriassa: "Lampun langan resistanssi kasvaa sen kuumetessa, joten lamppu rajoittaa itse virtaansa." ja kaksi alalukua myöhemmin "Hehkulampun langan resistanssi kasvaa langan kuumetessa, joten lamppu rajoittaa itse virtaansa." Korjaus: poista toinen.

**Todennäköiset ongelmat**
- Lampun selitys on puolitotuus: "joten lamppu rajoittaa itse virtaansa" (teoriassa kahdesti ja testitehtävän ratkaisussa). Lamppu kestää suoran kytkennän, koska sen langan resistanssi on mitoitettu jännitteelle; ihanteellinen ohminen vastus rajoittaisi virtaansa yhtä hyvin. Opiskelija voi päätellä, että lamppua suojaa Ohmin laista poikkeaminen. Korjaus: "Lampun langalla on resistanssi, joka on mitoitettu lampun jännitteelle, joten virta jää sopivaksi; LEDillä tällaista virtaa rajoittavaa resistanssia ei ole."
- Kynnysjännitteellä on kolme merkitystä: virran alkaminen ("Virta alkaa kulkea, kun diodin jännite saavuttaa kynnysjännitteen"), simulaatiossa "virta on 10 mA komponentin kynnysjännitteellä" ja tehtävässä 14-22 a suoran osan jatke ("Kynnysjännite on noin 2,0 V", jolla taulukon virta on jo 9,8 mA). Tehtävän 14-22 aineisto on lisäksi puhtaasti eksponentiaalinen (41 : 20 = 2,05 ja 20 : 9,8 = 2,04 jokaista 0,05 V:a kohti), joten "jyrkkää suoraa osaa" ei ole ja tulos riippuu valituista pisteistä. Korjaus: sano kerran, että kynnysjännite on sopimuksenvarainen lukema, ja muotoile 14-22 a "jatka kahden viimeisen pisteen kautta kulkevaa suoraa".
- Puolijohdesisältö on ohut YO-tasoon nähden: "Diodissa on kaksi erilaista puolijohdekerrosta" on koko malli (pn-liitosta ja seostusta ei mainita), ja vaikka sivu linkittää YO-tehtävät "diodin toiminta virtapiirissä ja käyttökohteet" ja "diodin ominaiskäyrän mittauksen suunnittelu", mikään tehtävä ei pyydä suunnittelemaan mittauskytkentää tai piirtämään I(U)-kuvaajaa aineistosta. Korjaus: lyhyt pn-liitoksen kuvaus ja yksi mittauksen suunnittelutehtävä.
- "Aurinkokenno on tasajännitelähde" (otsikko, yhteenveto ja ratkaisut, myös "Aurinkopaneeli on tasajännitelähde"). Sivun oma käyrä näyttää lähes vakion virran ja kuormasta vahvasti riippuvan jännitteen, joten sana tuo mieleen paristomallin, jonka seuraava kappale joutuu purkamaan. Korjaus: "Aurinkokenno on tasasähkön lähde".
- Tutki-osa käyttää käsitteitä ennen määritelmää: "irradianssi G", "violetti piste on toimintapiste", ja Koe 5 pyytää oikosulkuvirran ja tyhjäkäyntijännitteen; määritelmät tulevat vasta teoriassa. Korjaus: yhden rivin selitykset käyttöohjeeseen.
- Avauskysymys: "Miksi LED syttyy vain toisin päin kytkettynä" luetaan niin, että LED syttyy vain toisin päin kuin jokin, eikä vertailukohtaa ole; teoria sanoo oikein "Siksi LED palaa vain oikein päin kytkettynä". Korjaus: "vain oikein päin kytkettynä".

**Makuasiat**
- Kaksinumeroiset tulokset kirjoitetaan vaihtelevasti: esimerkissä 1 200 Ω ja tehtävässä 14-10 250 Ω, tehtävässä 14-13 2,1 · 10² Ω.
- Tehtävä 14-8: "Laskimen aurinkokennon pinta-ala on 12 cm^2" ja teho 0,20 W; laskimen kenno antaa paljon vähemmän.
- Kaksi vihreää LEDiä eroaa: tehtävän 14-5 kuvaajassa 10 mA jännitteellä 2,2 V, tehtävän 14-22 taulukossa 9,8 mA jännitteellä 2,00 V.

Ei arvioitu: sitä, näkyykö ratkaisujen Sijoitus-kohdasta kerrallaan vain kapea tai leveä muoto, ei voitu varmistaa.

### /fy6-15 Sähköturvallisuus kotona ja työssä

**Varmat virheet**
- Esimerkki 1, vaihe 7 (Järkevyys): "Arvio 4500 W : 200 V ≈ 22 A on hieman suurempi, koska jakaja on pienempi." 4500 : 200 = 22,5 eli kahdella numerolla 23 A; rinnakkaiset tarkistukset antavat tarkan arvon ("Arvio 1500 W : 200 V = 7,5 A"). Korjaus: "= 22,5 A" tai "≈ 23 A".
- Tehtävä 15-8, Järkevyys: "salaman tai suurjännitejohdon jännitteet ovat tuhansia kertoja suurempia". Sivun omat suurjännitejohdot ovat 20 kV, 25 kV ja 400 kV: jännitteeseen 230 V verrattuna 87-, 109- ja 1740-kertaisia, laskettuun 6 kV:iin verrattuna 3-, 4- ja 67-kertaisia. Ilmaus "tuhansia kertoja" ei päde johdolle kummassakaan luennassa. Korjaus: "kymmeniä tai jopa tuhansia kertoja suurempia kuin pistorasian jännite" tai luvut näkyviin.
- Merkitsevien numeroiden sääntö: "Kaksi merkitsevää numeroa kuten tehossa 1200 W" (Tutki 1) ja "Kaksi merkitsevää numeroa kuten tehossa 1500 W" (15-1), mutta 15-18 "Kolme merkitsevää numeroa kuten jännitteessä 230 V" laskussa 800 W : 230 V = 3,48 A, ja 15-17 perustelee tarkkuuden sulakkeen nimellisvirralla 16 A, joka ei ole laskun I = P/U lähtöarvo. Millään yhdellä säännöllä 1500 W ei ole kaksinumeroinen ja 800 W kolminumeroinen. Korjaus: sääntö kerran näkyviin ja 15-18 b:n vastaukseksi 3,5 A, tai teho muodossa 0,800 kW.
- Tehtävä 15-23: "hänen virtatien resistanssinsa". Korjaus: "hänen virtatiensä resistanssi".

**Todennäköiset ongelmat**
- Tehtävä 15-22 c: 16 A:n "sulake sopii tälle johdolle" perustellaan vain sillä, että 16 A < 20,5 A. Sivun oma sulakemalli sanoo pienestä ylivirrasta "Sulake voi toimia vasta pitkän ajan kuluttua tai ei lainkaan" (esimerkki 1, 19,6 A), ja 20,5 A on 1,28 · 16 A eli alueella, jolla sulakkeen ei tarvitse toimia. Korjaus: lisää "kun virta pysyy enintään nimellisvirrassa" ja virke siitä, että väli 16 → 20,5 A kattaa hitaan ylikuorman.
- Tehtävä 15-23: "vikavirtasuoja laukeaa, kun maahan kulkeva virta ylittää 30 mA" ja viikon 7 (17,0 mA) johtopäätös "joten ote ei välttämättä irtoa, vaikka vikavirtasuoja ei laukea". 30 mA:n suojan on lauettava viimeistään 30 mA:lla, eikä se saa laueta 15 mA:lla; todellinen suoja toimii välillä 15–30 mA, joten 17 mA:lla se voi hyvin laueta. Korjaus: "oletetaan, että suoja laukeaa vasta 30 mA:n virralla (todellinen suoja laukeaa viimeistään silloin)".
- Tehtävä 15-23, Periaate: "Sama virta kulkee ihmisen ja vikavirtasuojan läpi". Suojan läpi kulkee koko kuormavirta; ihmisen virta on vaihe- ja nollajohtimen virtojen ero, jonka suoja havaitsee. Korjaus: "Ihmisen läpi kulkeva virta on se virtojen ero, jonka vikavirtasuoja havaitsee."
- Tehtävä 15-16, Periaate: "eli satoja kertoja pienempi". Satojen milliampeerien ja noin 10 A:n suhde on kymmeniä; tehtävän oma luku on 16 A : 0,115 A = 139. Korjaus: "kymmeniä tai satoja kertoja pienempi".
- Tehtävä 15-18 a: tehtävä kysyy, mitä vaaroja aineisto nimeää, ja mallivastaus sanoo "Aineisto nimeää vaarat; fysiikan perusteella niitä on ainakin kaksi" kertomatta, mitä tiedote nimeää. Lisäksi kehys "Oletetaan, että eräs verkkokauppa myy aurinkopaneeleja" on outo todellisen asiakirjan ympärillä. Korjaus: lainaa vaarat tiedotteesta.
- Tutki 1: tehtävä pyytää "Selvitä sitten, mitkä kahden laitteen yhdistelmät mahtuvat ryhmään", mutta ratkaisu käsittelee vain parin vedenkeitin + mikro ja kaikki viisi laitetta. Rajalla 2300 W mahtuvat kahvinkeitin + mikro (2200 W), kahvinkeitin + paahdin (1900 W), mikro + paahdin (2100 W) ja kaikki parit jääkaapin kanssa; vedenkeittimen kolme muuta paria (3000, 3200 ja 2900 W) eivät. Korjaus: lisää luettelo ratkaisuun.
- Tehtävä 15-10: "ei siis mahdu, mutta jääkaappi mahtuu" viittaa Tutki-taulukon laitteisiin, joita tehtävässä ei ole; jääkaapin tehoa (100 W) ei anneta. Korjaus: tehot tehtävänantoon tai viittaus pois.
- Esimerkit: kaikki neljä ennen tehtäviä laskettua mallia (Tutki 1, esimerkit 1–3) ovat samaa ideaa I = ΣP : U; kehon ja kenkien sarjaresistanssille (15-20), askeljännitteelle kuvaajasta (15-21), linearisoinnille (15-22) ja vikavirtasuojan kynnykselle (15-23) ei ole mallia. Korjaus: yksi esimerkki vaihdetaan.
- YO-linkki: "johdonsuojakatkaisijan laukaisualueet ja niitä vastaavat viat" vaatii aika–virta-käyrän, jota sivulla ei ole kuvaajana eikä tehtävänä. Korjaus: laukaisukäyrä teoriaan tai linkki pois.
- Tehtävä 15-23: "Pyykinkoneen suojamaadoitusjohdin on katkennut". Muualla pesukone. Korjaus: "Pesukoneen".
- Teoria: "resistanssi pienenee märissä oloissa 200 -osaan" näkyy muodossa "200 -osaan". Korjaus: "kahdessadasosaan".
- Tehtävä 15-18: "-kertainen verrattuna virtaan 16 A , jolle sulake on valittu" vertaa tehoa virtaan. Korjaus: "verrattuna lämpötehoon 16 A:n virralla".
- Askeljännitteen kuva: tekstivastineen mukaan "hänen jalkansa ovat eri kaarilla", mutta kävelijän molemmat jalat ovat samojen kahden tasapotentiaalikaaren välissä, joten askeljännitteen merkintä ei ylitä yhtään piirrettyä kaarta. Korjaus: siirrä yksi kaari jalkojen väliin.

**Makuasiat**
- Teorian "joten johdinta ei tarvitse koskettaa saadakseen iskun" seuraa lukua 3 MV/m, josta opiskelija laskee 20 kV:lle alle 1 cm; oikaisu (todelliset turvaetäisyydet ovat metrejä) tulee vasta tehtävässä 15-12.
- Kenkävaroitus toistuu ainakin kuusi kertaa ("Kenkiä ei saa pitää sähköiskulta suojaavana varusteena", "kengät eivät ole suoja").
- Vikatilanteen kuvassa kipinä on piirretty käden ja kuoren kosketuskohtaan, joten se näyttää paljaan johtimen koskettamiselta.

### /fy6-16 Soveltava luku: sähköauto ja kodin sähköjärjestelmä

**Varmat virheet**
- Tehtävä 16-11: "joten raja-arvo pyöristetään alaspäin: 12 A ylittäisi pääsulakkeen virran". Teoria vastaa samaan tilanteeseen "Kuormanhallinta pienentää latausvirtaa noin 12 A :iin saunan ajaksi" ja "autolle jää jokaisessa vaiheessa noin 12 A eli noin 8,3 kW", mutta tehtävän vastaus on 11 A (ja 7,6 kW). Laskettu arvo on 25 − 9000 : 690 = 11,96 A; lisäksi alaspäin pyöristys tehdään kolmella eri tarkkuudella (11,96 → 11; 10,45 → 10,4 tehtävässä 16-13; 7,609 → 7,6 tehtävässä 16-22). Korjaus: vastaus 12 A tai teoriaan "enintään noin 12 A", tai lähtöarvot, jotka eivät osu rajalle.
- Tehtävä 16-13 a, vastaus: "a) Huipputeho on kello 19–20 ." Kysymys pyytää myös huipputehon arvon, ja 6,8 kW puuttuu vastauksesta; väliotsikko KUVAAJAN LUKEMINEN on tehtävässä, jossa on vain taulukko. Korjaus: "a) Huipputeho on 6,8 kW kello 19–20" ja otsikoksi "Taulukon lukeminen".
- Tehtävä 16-20: "t = 7.00 - 22.00 = 9,0 h". 7 − 22 = −15. Korjaus: "kello 22.00–7.00 on 2 h + 7 h = 9,0 h".
- Merkitsevien numeroiden perustelut: 16-15 "kaksi merkitsevää numeroa kuten tehoissa", vaikka taulukon tehoissa 11,0 ja 10,8 on kolme numeroa (summasäännöllä 22,85 → 22,9 kWh, ei 23); 16-9 ja 16-17 "Kaksi merkitsevää numeroa kuten kuvaajasta luetuissa arvoissa", vaikka luetut arvot ovat 2, 5, 7 ja 3 kW. Korjaus: korjaa perustelut tai anna arvot muodossa 2,0 kW.
- Sana latausasema tavuttuu väärin (tavutusvihjeet la-tau-sa-se-ma), joten puhelin voi katkaista sen muotoon latau-sasema. Korjaus: tavutuksen poikkeuslistaan lataus-asema.
- Tehtävä 16-22 b: "Kuinka suuri latausvirta asemalle saa enintään antaa ruuhka-aikaan". Korjaus: "Kuinka suuren latausvirran asemalle saa enintään antaa".
- Esitiedot: "Vakioteholla E = Pt", vaikka koko luku merkitsee energiaa tunnuksella W (W = UQ, W_verkko = Pt). Korjaus: W = Pt.
- Avauskuva: tekstivastine "etuoven alla olevaan latausliitäntään", mutta kaapeli on piirretty etulokasuojaan etupyörän viereen, ja "sähkölinjan pylväs" on suurjännitelinjan ristikkopylväs, jonka johdot kulkevat suoraan talon katolle. Korjaus: tekstivastine kuvan mukaiseksi ja pylvääksi tavallinen pienjännitepylväs.

**Todennäköiset ongelmat**
- Tehtävä 16-9: 11 · 2,0 + 5,5 · 1,0 = 27,5 kWh osuu pyöristysrajalle, ja vastaus on 28 kWh. Korjaus: muuta yhtä arvoa.
- Teoria: "vaiheeseen L_1 jää vain noin 3 A , joten kuormanhallinta keskeyttää latauksen hetkeksi". Syytä (vaihtosähkölataus ei toimi alle 6 A:n virralla) ei kerrota. Korjaus: yksi sivulause.
- Teoria: "Sähköverkosta tuleva kaapeli kulkee mittarin kautta sähkökeskukseen. Keskuksessa ovat ensin pääsulakkeet". Suomalaisessa asennuksessa pääsulakkeet ovat ennen mittaria, ja keskuksen kuvassa mittaria ei ole. Korjaus: järjestys oikein ja mittari kuvaan.
- Tutki, Kolme tapaa ladata: "oma kulutus jakautuu pidemmälle ajalle". Vakiona pysyvä oma kulutus ei jakaudu, vaan kestää pidempään, joten sen energia kasvaa. Korjaus: "oma kulutus kestää pidempään".
- Teoria: "Auton lataus on kodin pisin suuri kuorma" (sähkölämmitys ja varaaja käyvät yhtä pitkään), ja virkkeessä "Jos samassa ryhmässä olisi muitakin pistorasioita, johto ja pistorasia olisivat tuntikausia lähes nimellisvirralla" lähes nimellisvirta tulee laturista, ei muista pistorasioista. Korjaus: kirjoita päättely uudelleen.
- Tehtävä 16-14 (ja 16-7): "Yksivaiheinen asema ottaa verkosta tehon 7,4 kW" eli 32 A yhdestä vaiheesta, mikä on mahdotonta luvun 3 · 25 A:n pääsulakkeiden takana. Korjaus: 3,7 kW tai kolmivaiheinen asema.
- Sama 3 · 25 A:n, kiukaan, keittimen ja latausaseman tilanne ratkaistaan neljästi samoin luvuin (Ennuste 2, Tutki, mallivastaus, teoria ja kuva), ja ennusteen vastaus näkyy Tutki-ratkaisussa ennen teoriaa. Korjaus: vaihda lukuja tai karsi toistoa.
- Taso 3 ei yllä YO-tasolle: 16-18 ja 16-19 ovat yhden kaavan tehtäviä, 16-20…16-22 pidempiä mutta pelkkää laskemista; puuttuu avoin tehtävä, jossa perustellaan tai arvioidaan mallin oletuksia, epävarmuus ja sovitus sekä jännitehäviön ja saadun tehon yhteys. Korjaus: yksi tällainen tehtävä.
- Testitehtävä 2: oikea vaihtoehto ("Latauspisteellä on oltava vaatimusten mukainen vikavirtasuojaus riippumatta siitä") on kolme kertaa muita pidempi ja säädöskieltä, joten sen tunnistaa muodosta, eikä se kerro, miksi suoja tarvitaan. Korjaus: yhtä pitkät vaihtoehdot ja fysiikan peruste.
- Ennuste 1 ja teorian yhteenveto: "Kaksi latausasemaa ottavat kumpikin virran". Korjaus: "Kaksi latausasemaa ottaa kumpikin".
- Tehtävä 16-21 c: "Säästö pienenee arvoon" ja perässä "eli noin 780 € pienemmäksi" on sekava, ja perustelu "koska sen energiankulutus on pieni" on kehäpäätelmä. Korjaus: "Säästö on noin 780 € pienempi kuin kotilatauksella".
- Epävakiintuneet termit: "lämpenemisteho" (11 kertaa; lämpöteho tai häviöteho), "pitkä suuri virta", "joten kuparia on kaksi kertaa johdon pituus"; virkkeessä "Akkuun mahtuu siis yhtä paljon energiaa" sana siis ei seuraa mistään. Korjaus: vakiintuneet termit.
- Avauskuva: tekstivastineen "saunan piipusta nousee savua" on ristiriidassa luvun 9 kW:n sähkökiukaan kanssa. Korjaus: savu pois.
- Sähkökeskuksen kuva: vain latausryhmällä on vikavirtasuoja (30 mA); keittiön pistorasiaryhmä on piirretty ilman, vaikka pistorasiaryhmät vaativat sen. Opiskelija voi päätellä, että vikavirtasuoja kuuluu vain lataukseen. Korjaus: vikavirtasuoja myös pistorasiaryhmään.
- Latauskuvaaja: kuvan merkinnöissä varaustasoa kutsutaan varaukseksi (varaus 20 %), vaikka teksti puhuu varaustasosta ja varaus on tällä kurssilla suure Q. Korjaus: "varaustaso 20 %". (lainausta ei vahvistettu)

**Makuasiat**
- Vihjeen "9000 W : 690 V": 690 V:n jännitettä ei ole talossa missään; selkeämmin 3 · 230 V.
- Tehtävän 16-19 vastaus 1,6 · 10² % on hankala muoto prosenttiluvulle.
- Merkintä 3 · 25 A; alan merkintä on 3 × 25 A.

### Tarkistuksessa kumoutuneet väitteet

Ei hylättyjä: kaikki lukuarvoja koskevat havainnot pitivät, kun laskut tehtiin uudelleen sivun luvuista.
