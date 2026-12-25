<!-- Opettajan 25.12.2026 antama lista sanasta sanaan. Tilat: docs/AUDIT_PROGRESS.md -->

Ruukkilab.fi — FY1–FY8: korjauslista Claude Codelle
Auditoinnin päivämäärä: 25.12.2026
Kohde: https://ruukkilab.fi, valtakunnalliset moduulit FY1–FY8 (LOPS2019, käytössä vuodesta 2021).
Laajuus: 114 oppituntia, 178 lukukohtaista havaintoa sekä yhteiset pedagogiset, tekniset ja toimitukselliset tarkistukset.
Tavoite: korjaa fysikaaliset ja matemaattiset virheet, yhtenäistä oppimateriaali ja paranna opiskelijan oppimista. Älä kasvata sisältöä tarpeettomasti.
0. Toimeksianto Claude Codelle
Tämä on aiemman ulkopuolisen auditoinnin työlista, ei lista ehdoitta toteutettavista muutoksista. Toimi lukion fysiikan oppikirjan huolellisena toimittajana ja ohjelmiston ylläpitäjänä. Käytä repositorion nykyistä sisältöä ensisijaisena totuutena siitä, mitä sivustolla nyt on. Auditointi perustuu julkaistun sivuston tekstiaineistoon. Tarkista jokainen havainto lähdekoodista ennen korjaamista: osa rajauksista on jo teoriassa, osa huomioista koskee vain tiivistelmää ja osa voi olla sittemmin korjattu.
Työskentelysäännöt
Selvitä ensin projektin nykyinen rakenne, sisältötiedostot, komponentit, tehtäväpankki, testit ja projektin omat ohjeet (esim. CLAUDE.md). Tarkista git-tila. Älä ylikirjoita käyttäjän olemassa olevia muutoksia, äläkä tee julkaisuja tai pushia ilman erillistä pyyntöä.
Käytä tämän listan tunnuksia muutosten ja havaintojen jäljitettävyyteen. Pidä esimerkiksi AUDIT_PROGRESS.md-tiedostossa jokaiselle tunnukselle tila: korjattu, jo kunnossa, ei aihetta muutokseen, vaatii testausta, vaatii päätöksen tai kesken. Merkitse tiedostopolku, lyhyt perustelu ja mahdollinen testi.
Prioriteetit: P0 = auditoinnissa virheeksi merkitty väite tai perustelu; P1 = käsitteellinen epätarkkuus tai rajaus; P2 = pedagoginen kehitysehdotus; P3 = kieli, esitystapa tai viimeistely. P0-merkintäkin tarkistetaan asiayhteydestä: kaikkia ideaalimalleja ei pidä muuttaa virheiksi tai korjata lisäämällä yliopistotason poikkeuksia. Esimerkiksi isotrooppisuus, sateenkaaren havaintogeometria ja äänen polarisaatio ovat olennaisia vain siltä osin kuin tekstin sanamuoto on aidosti liian yleinen.
Korjaa ensin todelliset virheet. Sen jälkeen tee lyhyet, paikalliset täsmennykset kaavoihin, määritelmiin ja tiivistelmiin. Jos oletus on jo selkeästi määritelty luvussa, sen toistaminen kaikkialla ei välttämättä ole tarpeen. Vältä turhaa toistoa, jargonia ja sisältöjen vaikeuttamista.
Säilytä nykyinen pedagoginen POE-rakenne (Pohdinta, Ennusta, Tutki, Teoria, Esimerkit, Tehtävät, Testaa ja arvioi), toimivat ydintehtävät, ulkoasu ja navigaatio. Muuta yhteisiä komponentteja vain silloin, kun korjaus aidosti hyödyttää kaikkia moduuleja. Käytä nykyisiä tyylejä, komponentteja ja oppimateriaalin suomenkielistä merkintätapaa.
Älä riko pysyviä URL-osoitteita, tehtävätunnuksia, tallennettua opiskelijan edistymistä, varmuuskopioita, hakua tai kurssien sisäisiä linkkejä. Jos tiedonsiirtomuotoa muutetaan, tee taaksepäin yhteensopiva migraatio ja testaa palautus. FY4:n URL-numero ei aina vastaa näkyvää lukunumeroa, joten kohdista muutos otsikon ja URL:n avulla.
Kun korjaat fysikaalisen väitteen, tarkista myös samaa käsitettä käyttävät ennusteet, simulaatiot, kaavalaatikot, esimerkit, tehtävänannot, malliratkaisut, tiivistelmät, muistikortit ja kokeet. Jos sivustolla on eri kieliversioita, korjaa vastaavat virheet myös niissä; älä oleta niiden olemassaoloa tai sisältöä.
Pidä laskut lukion tasoisina. Käytä tarvittaessa symbolista ratkaisua, yksiköllisiä sijoituksia ja perusteltua pyöristystä. Älä muuta oikeita vastauksia vain muodon vuoksi. Tehtävänanto ja ratkaisun oletukset eivät saa olla ristiriidassa.
Lähteistä erityisesti muuttuvat tilastot, turvallisuusohjeet ja määräykset viranomaislähteisiin. Älä keksi lukuja, lähteitä, tutkimuksia, mittausaineistoa tai lähteiden tarkistuspäiviä. Merkitse malliaineistot malliaineistoiksi. Tarkista tarvittaessa OPH:n LOPS2019, YTL:n fysiikan hyvän vastauksen piirteet, Tukes, STUK, Tilastokeskus ja muut kyseiseen väitteeseen sopivat lähteet.
Suorita korjausten jälkeen projektin omat testit, build, lint ja mahdolliset tyyppitarkistukset. Testaa sisältö ja toiminnallisuus myös selaimessa, jos käytettävissä. Älä merkitse testaamattomia toimintoja testatuiksi. Jos työ jakautuu useaan istuntoon, jatka ylläpidettävästä tilalistasta ilman jo tehtyjen muutosten toistamista.
Ensimmäisen kierroksen käsiteltävät kohdat
FY2-02, FY3-11, FY4-03, FY4-14, FY4-15, FY4-23, FY6-07, FY7-17, FY7-22, FY8-01 ja FY8-19. Tarkista alkuperäinen asiayhteys ja luokitus ennen muutoksia. Erityisesti jännitteen ja intensiteetin määritelmät sekä virheelliset tehtäväperustelut korjataan, jos ne yhä esiintyvät.
1. FY1 – Fysiikka luonnontieteenä (8 oppituntia)
Moduuli: https://ruukkilab.fi/FY1
[ ]
FY1-01 [P1] Suureet ja yksiköt: Tee kokonaislukujen loppunollien merkitsevyyttä koskeva materiaalin oma sopimus näkyväksi. Käytä epäselvissä tapauksissa kymmenpotenssimuotoa. Älä esitä sopimusta yleispätevänä sääntönä; FY1-2:ssa se on jo määritelty, joten säilytä perusteltu nykyinen linja.
[ ]
FY1-02 [P1] Mittaaminen: Systemaattinen virhe ei aina ole samansuuruinen tai samanmerkkinen kaikilla mittausalueen lukemilla. Lisää tarvittaessa suhteellisen kalibrointivirheen esimerkki.
[ ]
FY1-03 [P1] Mittaaminen: Vaihteluvälin puolikas on karkea kurssilla käytettävä hajonta-/epävarmuusarvio, ei yleinen keskiarvon epävarmuuden kaava.
[ ]
FY1-04 [P1] Mittaaminen: Epävarmuusvälien päällekkäisyys on yksinkertainen yhteensopivuustarkastelu eikä yleinen tilastollisen merkitsevyyden testi. Vältä ehdottomia päätelmiä.
[ ]
FY1-05 [P1] Suoran sovittaminen: Suoran hyvyyttä ei ratkaise vain pisteiden määrä sen kummallakin puolella. Havainnollista myös poikkeamien suuruus; pienimmän neliösumman periaate riittää laadullisesti.
[ ]
FY1-06 [P1] Graafinen esitys: Mittauspisteiden yhdistämistä koskeva kielto rajataan fysikaalisen mallin sovittamiseen; erota havaintojen esittäminen, mallin sovittaminen ja paloittainen interpolointi.
[ ]
FY1-07 [P1] Tasainen liike: Yhtenäistä paikan x, siirtymän Δx ja matkan s merkintätapa FY4:n kanssa tai selitä tarkoituksellinen ero. Tarkista kaavat, kuvaajat ja tehtävät samalla.
[ ]
FY1-08 [P1] Tasainen liike, Voyager 2: Tarkista tulevaa etäisyyttä koskevan aloituskysymyksen rajaus. Jos se antaa ymmärtää mallin pätevän rajattomasti, täsmennä tarkasteluväli ja vakionopeusoletus. Teoria jo käsittelee mallin rajoja.
[ ]
FY1-09 [P1] Putoamiskiihtyvyys: Eri massojen ilmanvastuksen vertailussa tarvitaan sama muoto, koko ja vertailukelpoiset virtausolosuhteet sekä sama nopeus ilman suhteen.
[ ]
FY1-10 [P2] Maailmankaikkeuden mittasuhteet: Erota ydinosaamiseen kuuluvat kokoluokat ja rakenteet kiinnostavasta syventävästä tiedosta.
[ ]
FY1-11 [P2] Tiheys: Nosta harjoituksiin aineen tiheyteen perustuvan tunnistamisen epävarmuus ja moniselitteisyys. Teoriassa tämä jo mainitaan.
[ ]
FY1-12 [P2] Oma kokeellinen tutkimus: Tarkista, onko opiskelijalle annettu konkreettinen tutkimusraporttitehtävä ja etukäteen ymmärrettävät arviointikriteerit; täydennä vain tarvittaessa.
2. FY2 – Fysiikka, ympäristö ja yhteiskunta (8 oppituntia)
Moduuli: https://ruukkilab.fi/FY2
[ ]
FY2-01 [P1] Energialajit: Yhtenäistä lämpöenergian, sisäenergian ja lämmön käsitteet FY3:n kanssa. Lämpö on lämpötilaeron vuoksi siirtyvää energiaa.
[ ]
FY2-02 [P0] Energian muuntuminen, tiivistelmä: Väite lämpöenergiaksi muuntumisesta jokaisessa energiaketjun vaiheessa on liian ehdoton. Käytä esimerkiksi: ”Monissa todellisissa energianmuunnoksissa osa energiasta muuttuu sisäenergiaksi ja voi siirtyä lämpönä ympäristöön.” Älä anna ymmärtää, että energia häviää.
[ ]
FY2-03 [P1] Teho: Energia × yksikköhinta on muuttuva energiakustannus, ei koko sähkölasku. Tarvittaessa huomioi siirto, verot, perusmaksut ja mahdollinen tehomaksu. Yhtenäistä FY6-7:n kanssa.
[ ]
FY2-04 [P2] Hyötysuhde: Erota säteilyteho ja valovirta (lm) sekä lampun hyödyllisen energian määrittely. Saman valovirran tuottaminen ei tarkoita samaa säteilyenergiaa. Älä lisää laajaa fotometriaa ydinpolulle.
[ ]
FY2-05 [P2] Polttoaineet ja lämpöarvo: Säilytä tehollinen lämpöarvo ja polttoaineen kosteuden vaikutus taulukkoarvojen käyttämisen yhteydessä.
[ ]
FY2-06 [P2] Energiantuotantotavat: Erota nimellisteho, keskiteho, vuosienergia ja kapasiteettikerroin. Nimellistehovertailu ei yksin kerro vuosienergiasta.
[ ]
FY2-07 [P1] Energiantuotantotavat: Sähköjärjestelmän tasapainoon vaikuttavat myös nettotuonti, varastointi ja häviöt. Taajuuden merkitys voidaan selittää lyhyesti.
[ ]
FY2-08 [P1] Energian siirtäminen: Siirtohäviöprosentin nimittäjä on määriteltävä täsmällisesti. Erota verkkoon syötetty energia ja käyttäjille toimitettu energia. Tarkista tilastolähteen oma laskutapa.
[ ]
FY2-09 [P1] Energiantuotanto ja ympäristö: Vedyn täydellisen palamisen reaktiotuote hapen kanssa on vesi. Ilmassa korkeassa lämpötilassa tapahtuvassa palamisessa voi muodostua myös typen oksideja. Täsmennä, jos tekstissä väitetään päästöjen olevan yksinomaan vettä.
[ ]
FY2-10 [P2] Elinkaaripäästöt: Tarkista lähteet, aineiston vuosi ja laskennan rajaukset, etenkin biomassan, hiilivarastojen ja CO₂-ekvivalenttien käsittely.
[ ]
FY2-11 [P2] Luvut 6–8: Nosta näkyviin tai lisää avoin aineistotehtävä, jossa vertaillaan energiantuotantotapoja usean osittain ristiriitaisen kriteerin avulla. Painota yleissivistystä, ei pelkkää YO-laskurutiinia.
3. FY3 – Energia ja lämpö (16 oppituntia)
Moduuli: https://ruukkilab.fi/FY3
[ ]
FY3-01 [P1] Voima ja paino: Jousen venymän suora verrannollisuus voimaan pätee Hooken lain alueella.
[ ]
FY3-02 [P1] Työ ja energia: Huomioi työn etumerkki. Muuttuvan voiman työ on siirtymän suuntaisen voimakomponentin kuvaajan etumerkillinen pinta-ala.
[ ]
FY3-03 [P1] Työ ja energia: P=Fv pätee samansuuntaiselle voimalle ja nopeudelle; yleisemmin käytetään nopeuden suuntaista voimakomponenttia.
[ ]
FY3-04 [P1] Termodynaaminen systeemi: Lämpötilan yhteys keskimääräiseen liike-energiaan rajataan kaasun hiukkasten lämpöliikkeeseen, ideaalikaasussa etenemisliikkeen energiaan.
[ ]
FY3-05 [P1] Paine: p=F/A tarkoittaa kohtisuoraa voimakomponenttia pinta-alaa kohti. Epätasaisesti jakautuneelle voimalle saadaan keskimääräinen paine.
[ ]
FY3-06 [P1] Hydrostaattinen paine: ρgh riippuu myös g:stä. Kaavan oletuksena on käytännössä vakioinen nesteen tiheys ja g.
[ ]
FY3-07 [P1] Sisäenergia: ΔU=Q+W koskee esitettyä suljetun systeemin mallia, jossa makroskooppinen liike- ja potentiaalienergia eivät muutu. Säilytä teoriassa jo oleva rajaus olennaisissa yhteyksissä.
[ ]
FY3-08 [P1] Aineen lämpeneminen: Q=cmΔT edellyttää, että olomuoto ei muutu ja ominaislämpökapasiteettia voidaan pitää vakiona. Huomioi tehtävissä mahdollinen työ ja muut energian muutokset.
[ ]
FY3-09 [P1] Olomuodon muutokset: Nesteen ja höyryn tasapaino suljetussa astiassa edellyttää molempien faasien olemassaoloa ja tasapainon saavuttamista.
[ ]
FY3-10 [P1] Höyrystymislämmön määritys: r=Pt/Δm on likimääräinen mittausmalli. Huomioi lämpöhäviöt ja mahdollinen astian ja ympäristön lämpeneminen. Δm tarkoittaa höyrystyneen massan positiivista suuruutta.
[ ]
FY3-11 [P0] Lämpölaajeneminen: Kaikki kappaleet eivät laajene samassa suhteessa kaikkiin suuntiin. Rajaa väite tasaisesti lämpenevään, vapaasti laajenevaan isotrooppiseen kappaleeseen. Riittää lyhyt rajaus, ei materiaalifysiikan lisälukua.
[ ]
FY3-12 [P1] Lämpölaajeneminen: γ≈3α isotrooppiselle aineelle ja pienille suhteellisille lämpölaajentumille.
[ ]
FY3-13 [P1] Boylen laki: p₁V₁=p₂V₂ edellyttää vakioista ainemäärää ja lämpötilaa sekä ideaalikaasumallin soveltuvuutta.
[ ]
FY3-14 [P1] Ideaalikaasun tilanyhtälö: Sama p, V ja T antavat saman ainemäärän ideaalikaasumallissa, eivät tarkasti kaikille todellisille kaasuille.
[ ]
FY3-15 [P1] Kaasun työ ja lämpövoimakone: Erota kaasun tekemä työ ja kaasuun tehty työ selkeällä etumerkkisopimuksella. Käytä tarvittaessa alaindeksejä; säilytä nykyinen ΔU=Q+W, jossa W on systeemiin tehty työ.
[ ]
FY3-16 [P1] Lämmön siirtyminen: Erota Maan efektiivinen säteilylämpötila (noin −18 °C yksinkertaisessa mallissa) ja maanpinnan keskilämpötila (noin +15 °C). Yhtenäistä FY2-8:n kanssa.
[ ]
FY3-17 [P1] Absoluuttinen nollapiste: Ääriviivojen vaihteluvälin puolikas on ilmoitetun arvon symmetrinen epävarmuus vain, jos arvo sijaitsee vaihteluvälin keskellä. Muuten käytä epäsymmetristä väliä tai suurempaa poikkeamaa ja perustele menetelmä.
[ ]
FY3-18 [P2] Lämpötasapaino olomuodon muuttuessa: Havainnollista olemassa olevat neljä lopputilaa ratkaisupolkuna: kaikki jää sulaa, osa jäästä sulaa, osa vedestä jäätyy, kaikki vesi jäätyy. Huomioi rajatapaukset ja normaalipaine.
[ ]
FY3-19 [P1] Voimalaitosten hyötysuhde: Ketjun hyötysuhde on enintään heikoimman vaiheen hyötysuhde, ei aina sitä pienempi, jos muu vaihe on ideaalinen.
[ ]
FY3-20 [P1] Soveltavat lämpöilmiöt: Lämpötilan vakiona pysyminen olomuodon muutoksen aikana rajataan puhtaaseen aineeseen, vakiopaineeseen ja tasapainotilanteeseen.
4. FY4 – Voima ja liike (17 oppituntia)
Moduuli: https://ruukkilab.fi/FY4. Huomaa, että näkyvät lukunumerot ja URL-osoitteiden numerot eivät aina vastaa toisiaan.
[ ]
FY4-01 [P1] Paikka ja nopeus: Δx/Δt on yleisesti keskinopeuden komponentti. Tasaisessa liikkeessä se vastaa hetkellistä nopeutta.
[ ]
FY4-02 [P3] Paikka ja nopeus, robotin mittausaineisto: Korjaa loppupaikalla jakamista koskeva epäselvä sanamuoto: virhe syntyy, jos siirtymän sijasta jaetaan loppupaikka kuluneella ajalla.
[ ]
FY4-03 [P0] Kiihtyvyys, tehtävä 2-22: Puolisuunnikasmenetelmällä saadaan annetuista pisteistä noin 128,3 m. Pelkistä mittauspisteistä ei voida päätellä varmasti, että todellinen matka on suurempi. Tämä vaatisi esimerkiksi oletuksen nopeuskäyrän koveruudesta alaspäin kullakin välillä. Korjaa perustelu, älä oikeaa laskutulosta.
[ ]
FY4-04 [P1] Vuorovaikutus ja Newtonin lait: Rajaa Newtonin lait inertiaalikoordinaatistoon tarvittaessa lyhyellä, lukioon sopivalla maininnalla.
[ ]
FY4-05 [P1] Newtonin toinen laki: Tarkista aloituksen moottori-/kuorma-autovertailu. Sama moottori ei yksin takaa samaa vetävää voimaa. Eri massojen kiihtyvyyksiä verrattaessa oletetaan sama kokonaisvoima tai määritellään olosuhteet. Tämä aiemman auditoinnin havainto vaatii alkuperäisen tehtävän tarkistamisen.
[ ]
FY4-06 [P2] Voimakuvio: Nopeus ja kiihtyvyys erotetaan voimista myös tunnuksilla, sijoittelulla tai viivatyyleillä, ei pelkällä värillä.
[ ]
FY4-07 [P1] Paino ja kitka: Piirrä paino painopisteeseen, ei yleisesti geometriseen keskipisteeseen. Yhtenäistä FY5-2:n kanssa.
[ ]
FY4-08 [P1] Paino ja kitka: Liukukitkan malli Fμ=μN on likimääräinen kokeellinen malli; älä esitä sitä kaikkia materiaaleja ja olosuhteita koskevana täsmällisenä lakina.
[ ]
FY4-09 [P1] Mekaaninen energia: Ep=mgh pätee likimain vakioisessa gravitaatiokentässä. Yhdistä tämä FY5:n gravitaatioon.
[ ]
FY4-10 [P1] Energiaperiaate: Tukivoima ei tee työtä, kun liike on paikallaan olevan pinnan suuntaista. Liikkuvan alustan tukivoima voi tehdä työtä, kuten FY4-16:ssa jo oikein esitetään.
[ ]
FY4-11 [P1] Energiaperiaate: Mekaanisen energian muutos on niiden voimien tekemä työ, joiden potentiaalienergiaa ei ole sisällytetty tarkasteltavaan mekaaniseen energiaan (tarkastelumallin ehdoilla). Jos mukana on jousen potentiaalienergia, jousivoiman työtä ei lasketa toistamiseen. Rajaa nykyinen painoa koskeva esitys käsiteltyyn malliin.
[ ]
FY4-12 [P1] Liikemäärä ja impulssi: Samalla impulssilla pidempi pysähtymisaika pienentää keskimääräisen kokonaisvoiman itseisarvoa, mutta ei yksin takaa pienempää huippuvoimaa.
[ ]
FY4-13 [P2] Törmäykset: Havainnollista, miksi liikemäärän säilymislaki ei yksin määrää kahden kappaleen kaikkia loppunopeuksia ja milloin tarvitaan toinen ehto.
[ ]
FY4-14 [P0] Liikenneturvallisuus: Vaakasuoran tien yksinkertaisessa kitkarajoitteisessa mallissa suurin hidastuvuus on a_max=μ₀g, ei yleisesti auton toteutuva hidastuvuus. Mallissa a≤μ₀g, kun muut vaakasuuntaiset voimat jätetään huomiotta. Tarkista jarrutustehtävien oletukset ja käytä a:ta hidastuvuuden positiivisena suuruutena.
[ ]
FY4-15 [P0] Kahden kappaleen liikkeet: Kaikki positiiviset juuret eivät automaattisesti vastaa fysikaalista kohtaamista. Tarkista myös t=0 tarvittaessa sekä liikeyhtälöiden pätevyysvälit, pysähtyminen ja muut liikkeen vaiheet.
[ ]
FY4-16 [P1] Kytketyt kappaleet: Yhteinen kiihtyvyyden suuruus pätee käsiteltyyn kireän, venymättömän langan ja kiinteän väkipyörän kytkentään, ei kaikkiin taljoihin. Säilytä teoriassa jo mainitut oletukset.
[ ]
FY4-17 [P1] Ilmanvastus: Ilmanvastus vastustaa liikettä ilman suhteen, ei välttämättä maan suhteen. Teoria sisältää jo rajauksen; tarkista tiivistelmä.
[ ]
FY4-18 [P1] Rajanopeus: Fv=G pätee, kun noste ja muut voimat jätetään huomiotta. Yhdistä nosteen käsittelyyn FY4-17:ssa.
[ ]
FY4-19 [P1] Vesi- ja tuulivoima: Putouskorkeuden kaksinkertaistuminen kaksinkertaistaa vesivoimalan tehon, jos virtaama ja hyötysuhde pysyvät samoina.
[ ]
FY4-20 [P1] Soveltava tunti: Wμ=−μmgx ja x=h/μ pätevät annetussa mallissa, jossa rata muodostuu soveltuvista suorista osuuksista, kitkakerroin on sama ja muut työtä tekevät voimat sekä mahdolliset rataosuuksien siirtymähäviöt jätetään huomiotta. Teorian käyttöehdot jo osittain olemassa.
[ ]
FY4-21 [P1] Noste: Noste on kokonaan upoksissa syvyydestä riippumaton, jos nesteen tiheys, syrjäytetty tilavuus ja g pysyvät vakioina.
[ ]
FY4-22 [P1] Noste: Erota pinnalla osittain kelluva kappale ja neutraalisti nosteinen kappale, jonka keskitiheys on sama kuin nesteen tiheys. Noste ja paino määräävät kiihtyvyyden suunnan yksinkertaisessa mallissa, eivät aina hetkellistä liikesuuntaa.
[ ]
FY4-23 [P0] Esimerkkikoe, 1c: Autojen vaurioiden suuruutta ei voi päätellä pelkistä massoista ja törmäysvoimista. Newtonin kolmannen lain mukaan vuorovaikutusvoimat ovat yhtä suuret ja vastakkaiset, ja pienemmän massan kiihtyvyyden itseisarvo on suurempi, kun tarkasteltava voima on sama ja muut voimat sivuutetaan. Samalla impulssilla nopeuden muutoksen itseisarvo on suurempi. Vauriot riippuvat lisäksi rakenteista, muodonmuutoksista jne. Korjaa tehtävänanto ja pisteytys tarvittaessa.
[ ]
FY4-24 [P3] Esimerkkikokeen johdanto: Poista järkevyyden arviointia koskeva tarpeeton toisto, jos se on edelleen sivulla.
5. FY5 – Jaksollinen liike ja aallot (17 oppituntia)
Moduuli: https://ruukkilab.fi/FY5
[ ]
FY5-01 [P1] Momentti: Vastapäivään positiivinen kiertosuunta on valittu merkkisopimus, ei luonnon määräämä ominaisuus.
[ ]
FY5-02 [P1] Kappaleen tasapaino: Painopisteen ja tukipinnan avulla tehtävä kaatumistarkastelu edellyttää, ettei kappaleeseen kohdistu muita olennaisia kaatavia voimia tai momentteja.
[ ]
FY5-03 [P1] Kappaleen tasapaino: Erota staattinen tasapaino ja liikkeessä oleva tasapainotila. Nollakokonaisvoima ei yksin tarkoita lepoa; nollamomentti ei automaattisesti tarkoita pyörimättömyyttä.
[ ]
FY5-04 [P2] Ympyrärata: Varmista ratanopeuden ja pyörimistaajuuden erottaminen vertailemalla esimerkiksi samalla pyörivällä alustalla eri säteillä olevia kappaleita. Tarkista nykyiset tehtävät ennen uuden lisäämistä.
[ ]
FY5-05 [P1] Normaalikiihtyvyys: Kokonaisvoima on kokonaan normaalin suuntainen tasaisessa ympyräliikkeessä. Epätasaisessa liikkeessä voi olla tangentin suuntainen komponentti.
[ ]
FY5-06 [P1] Normaalikiihtyvyys: Tavallisella yksipuolisella tukipinnalla N≥0; N=0 on nyppylällä kosketuksen irtoamisen rajatilanne. Negatiivinen laskennallinen N osoittaa oletetun kosketuksen mahdottomaksi.
[ ]
FY5-07 [P1] Gravitaatiovoima: Keskipisteiden etäisyyttä käyttävä gravitaatiolaki pätee pistemassoille ja soveltuvissa tilanteissa pallosymmetrisille erillisille kappaleille.
[ ]
FY5-08 [P2] Satelliitit: Pidä ympyräratamallin oletukset kaavojen yhteydessä: lähes ympyrärata, keskuskappale paljon massiivisempi ja muut voimat vähäisiä. Tiivistelmässä rajaus jo on.
[ ]
FY5-09 [P1] Värähtelyn suureet: Amplitudi on poikkeaman suurin itseisarvo käsitellyssä värähtelymallissa. Ääriasemien väli 2A edellyttää symmetristä värähtelyä tasapainoaseman ympärillä.
[ ]
FY5-10 [P2] Värähtelyn suureet: Havainnollista myös ääriasemasta alkavaa kosinimallia tai eri alkuvaiheita, jos nykyinen ydinteoria/tehtävät eivät tee sitä.
[ ]
FY5-11 [P1] Jousivoima: Erota venymä jousen lepopituudesta ja poikkeama värähtelijän tasapainoasemasta, etenkin pystysuorassa jousessa. Jousivoima ja kokonaispalauttava voima eivät silloin ole sama voima.
[ ]
FY5-12 [P1] Jousivärähtelijä ja heiluri: Amplitudista riippumaton jaksonaika koskee ideaalista harmonista värähtelijää. Heilurin pienikulmaisuus on jo mainittu; säilytä se.
[ ]
FY5-13 [P1] Aaltojen synty: Aallonpituus on jaksollisessa etenevässä aallossa lähimpien samassa vaiheessa olevien kohtien etäisyys etenemissuunnassa, esimerkiksi harjasta harjaan tai tihentymästä tihentymään.
[ ]
FY5-14 [P1] Aaltojen synty: Etenemisnopeus voi dispersiivisessä väliaineessa riippua myös taajuudesta. Yhtenäistä FY7:n dispersion kanssa.
[ ]
FY5-15 [P1] Aalto kohtaa esteen: Säteen ja aaltorintaman kohtisuoruus on käytetyn isotrooppisen väliaineen mallin ominaisuus. Vältä tarpeetonta lisäteoriaa.
[ ]
FY5-16 [P1] Interferenssi: Superpositio ja aaltojen eteneminen toistensa läpi muuttumattomina edellyttävät lineaarista mallia.
[ ]
FY5-17 [P1] Interferenssi: Täydellinen kumoutuminen edellyttää vastakkaista vaihetta ja yhtä suuria amplitudeja. Matkaeroehdot koskevat samassa vaiheessa olevia koherentteja lähteitä, kuten nykyinen teksti jo osittain määrittelee.
[ ]
FY5-18 [P1] Seisova aalto: Putken avoimen pään kupu ja suljetun pään solmu koskevat hiukkasten siirtymää. Painevärähtelyllä solmut ja kuvut ovat päinvastoin. Merkitse kuvaajiin, mitä suuretta ne kuvaavat.
[ ]
FY5-19 [P1] Seisova aalto: Putken ominaistaajuuskaavat ovat ideaalimalleja. Mainitse avoimen pään päätykorjaus tarvittaessa kokeellisen poikkeaman selityksenä.
[ ]
FY5-20 [P1] Ääni aaltona: Ääni ilmassa ja nesteissä on pitkittäinen aalto. Kiinteissä aineissa voi edetä myös poikittaisia elastisia aaltoja. Yhtenäistä FY7-15:n kanssa.
[ ]
FY5-21 [P1] Sointiväri: Kaikkien soittimien osasävelet eivät ole tarkasti harmonisia. Esimerkiksi lyömäsoittimissa on epäharmonisia osasäveliä.
[ ]
FY5-22 [P1] Intensiteetti: I=P/(4πr²) edellyttää pistemäistä, tasaisesti kaikkiin suuntiin säteilevää lähdettä, vapaata etenemistä ja vähäistä vaimenemista. Teoria sisältää rajauksia; tarkista tiivistelmä.
[ ]
FY5-23 [P1] Melu ja akustiikka: Vastamelun kumoutuminen on paikasta, vaiheesta ja taajuudesta riippuva ilmiö, ei koko tilan täydellinen kumoutuminen.
[ ]
FY5-24 [P1] Ultraääni ja maanjäristysaallot: P- ja S-aallon aikaeron etäisyyskaava edellyttää käytettyä vakiokeskinopeuksien ja yhteisen reittipituuden mallia. Todellisessa Maassa nopeudet riippuvat rakenteesta.
[ ]
FY5-25 [P1] Tsunami: v=√(gh) koskee matalan veden pitkää aaltoa, jossa h on pieni verrattuna aallonpituuteen. Tsunamille ehto voi toteutua syvälläkin merellä.
6. FY6 – Sähkö (16 oppituntia)
Moduuli: https://ruukkilab.fi/FY6
[ ]
FY6-01 [P1] Virtapiiri: I=Q/t kuvaa keskimääräistä virtaa, ellei virta ole vakio. Q tarkoittaa tarkasteluaikavälillä poikkipinnan läpi kulkenutta nettovarausta sovitulla merkillä tai suuruudella.
[ ]
FY6-02 [P1] Virtapiiri: Eristeessä varaukset eivät liiku vapaasti pitkiä matkoja, mutta voivat siirtyä paikallisesti ja polarisoitua. Yhtenäistä FY6-10:n kanssa.
[ ]
FY6-03 [P1] Mittaukset virtapiirissä: Sarjaan kytketty todellinen jännitemittari ei täsmälleen pysäytä virtaa, vaan pienentää sen suuren resistanssinsa vuoksi yleensä hyvin pieneksi.
[ ]
FY6-04 [P1] Mittaukset virtapiirissä: Väärin kytketty virtamittari voi aiheuttaa käytännössä oikosulun. Erota ihannemallin nollaresistanssi todellisesta pienestä resistanssista. Säilytä selkeä turvallisuusvaroitus.
[ ]
FY6-05 [P1] Resistanssi ja Ohmin laki: Erota R=U/I toimintapisteessä ja ohminen komponentti, jolla suhde on vakio. Differentiaalinen resistanssi dU/dI vain, jos sillä on pedagogista merkitystä, esimerkiksi epälineaarisen ominaiskäyrän tulkinnassa; ei pakolliseksi sisällöksi.
[ ]
FY6-06 [P2] Resistanssi: Tarkista simulaation ominaisuudet ja nykyiset tehtävät. Lisää tarvittaessa avoin tutkimus, jossa opiskelija määrittää itse poikkipinta-alan vaikutuksen resistanssiin.
[ ]
FY6-07 [P0] Sarjaankytkentä: Korjaa väite, jonka mukaan jännite kertoo kunkin varauksen luovuttaman energian. Jännite ilmaisee siirtyvän energian varausta kohti. Esim. ”Vastuksen jännite kertoo, kuinka paljon sähköenergiaa muuttuu vastuksessa sisäenergiaksi kulkenutta varausyksikköä kohti.” Passiivisen vastuksen positiivisilla suuruuksilla E=UQ. Yhtenäistä FY6-1, FY6-5, FY6-6 ja FY6-12.
[ ]
FY6-08 [P1] Vastusten kytkennät, tehtävä 4-13: Epävarmuutta on sekä mitatussa että erillisistä resistansseista lasketussa kokonaisresistanssissa. Jos käytetään samaa mittaria, systemaattiset epävarmuudet voivat korreloida. Älä esitä liian vahvaa tilastollista johtopäätöstä.
[ ]
FY6-09 [P1] Sekakytkennät: Rinnankytkentää ei aina voi ratkaista ensin. Tunnista kulloinkin yksinkertaistettavissa oleva sarja- tai rinnankytkentä. Kaikki piirit eivät yksinkertaistu näillä säännöillä.
[ ]
FY6-10 [P1] Kirchhoffin lait: Potentiaali on sama ihanteellisen resistanssittoman johtimen eri kohdissa käytetyssä tasavirtamallissa.
[ ]
FY6-11 [P1] Kirchhoffin lait: Jännitelain esitys sidotaan käytettyyn tasavirtapiirimalliin. Muuttuvan silmukan läpi kulkevan magneettivuon tapauksessa induktio huomioidaan asianmukaisesti FY7:n yhteydessä.
[ ]
FY6-12 [P1] Sähköteho: E=Pt edellyttää vakiotehoa tai aikavälin keskitehoa.
[ ]
FY6-13 [P1] Sähköteho: Tehotaseessa huomioi lähteen sisäisessä resistanssissa ja johtimissa tapahtuvat energiamuunnokset, ellei niitä sivuuteta määritellyssä ideaalipiirissä.
[ ]
FY6-14 [P1] Sähköenergia kotona: Nimellisteho ei välttämättä ole hetkellinen verkosta otettu teho; tarkista, että esimerkit käyttävät oikeaa nimellissuuretta.
[ ]
FY6-15 [P1] Lähdejännite: Ik=E/Rs on vakioresistanssisen lähdemallin teoreettinen oikosulkuvirta. Todellisen akun sisäinen resistanssi voi riippua lämpötilasta, varaustilasta ja kuormituksesta. Älä ohjaa oikosulkukokeisiin.
[ ]
FY6-16 [P1] Lähdejännite: Sarjalähteiden lähdejännitteet summataan napaisuuksien mukaisin etumerkein. Rinnankytkentämalli koskee yhteensopivia samanlaisia lähteitä; huomioi turvallisuus ja valmistajan ohjeet.
[ ]
FY6-17 [P1] Akut: W≈U_nim Q on akun energian likiarvo, sillä jännite vaihtelee purkauksen aikana. Käytä tarvittaessa valmistajan ilmoittamaa Wh-arvoa.
[ ]
FY6-18 [P1] Coulombin laki: Samanlaiset metallipallot jakavat varauksen tasan symmetrisessä tilanteessa ilman jakaumaa muuttavia muita varauksia tai kenttiä.
[ ]
FY6-19 [P1] Homogeeninen sähkökenttä: Kenttäviivat voivat alkaa/päättyä myös tarkastelualueen ulkopuolella tai äärettömyydessä. Tarkista yleisen määritelmän sanamuoto.
[ ]
FY6-20 [P1] Potentiaalienergia: Sähköisen voiman konservatiivisuus tässä luvussa koskee sähköstaattista kenttää, ei yleisesti indusoitua sähkökenttää.
[ ]
FY6-21 [P1] Potentiaalienergia: Erota etumerkillinen U_AB=V_A−V_B ja positiivinen kiihdyttävän jännitteen suuruus. Kentän työ W_AB=qU_AB; ΔEp=−W_AB. Levosta lähteneelle hiukkaselle Ek=|q|U, kun U on kiihdyttävän potentiaalieron suuruus ja muut työt sivuutetaan. Klassinen mv²/2 pätee epärelativistisesti.
[ ]
FY6-22 [P1] Kondensaattori: Homogeeninen kenttä ja levykondensaattorin C=ε₀εr A/d ovat ideaalimalleja, joissa reunavaikutukset jätetään huomiotta.
[ ]
FY6-23 [P1] Kondensaattorin lataus: Latausvirran pieneneminen nollaan koskee käytettyä vastuksen ja vakiojännitelähteen RC-piiriä, ei kaikkia latausmenetelmiä.
[ ]
FY6-24 [P1] Puolijohteet ja diodi: Diodin virta kasvaa jatkuvasti; kynnysjännite on likimääräisen mallin suure eikä fysikaalisesti äkillinen johtavuuden raja. Yhtenäistä FY8-6:n kanssa.
[ ]
FY6-25 [P1] Diodi, tiivistelmä: Estosuunnan virta on tavallisesti hyvin pieni, ei tarkalleen nolla. Säilytä teoriassa mainittu läpilyöntijännitteen rajaus.
[ ]
FY6-26 [P1] Sähköturvallisuus: I=P/U koskee resistiivistä kuormaa tai likimain ykkösen tehokerrointa. Turvallisuuden kannalta virran arviointi pelkän pätötehon perusteella ei aina riitä. Yhtenäistä FY7-7 ja FY7-8:n kanssa.
[ ]
FY6-27 [P2] Sähköturvallisuus: Tarkista turvallisuusohjeet ja säädökset Tukesin sekä tarvittaessa muiden viranomaisten ajantasaisista lähteistä. Merkitse todellinen tarkistuspäivä.
[ ]
FY6-28 [P1] Sähköauto: Kolmivaihetehon P=3UI yhteydessä U on vaihejännitteen tehollisarvo; kaava pätee symmetriselle kuormalle tehokerroin ≈1. Vaihtoehtoinen pääjännitteellä ilmaistu pätötehokaava P=√3 U_pää I cosφ (sinimuotoinen tasapainoinen kuorma).
[ ]
FY6-29 [P1] Sähköauto: Kolminkertainen latausnopeus edellyttää samaa vaihevirtaa, samaa hyötysuhdetta ja auton kykyä vastaanottaa kolminkertainen teho. Latauksen tehon rajoitukset ja muutokset huomioidaan mallia sovellettaessa.
7. FY7 – Sähkömagnetismi ja valo (16 oppituntia)
Moduuli: https://ruukkilab.fi/FY7
[ ]
FY7-01 [P2] Magneetit: Erota Maan magneettinen pohjoisnapa, maantieteellinen pohjoisnapa ja sauvamagneettimallin navat johdonmukaisesti. Nykyisessä materiaalissa erottelu jo mainitaan; varmista kuvat ja tehtävät.
[ ]
FY7-02 [P1] Varattu hiukkanen kentässä: Levossa olevaan pistemäiseen sähkövaraukseen ei kohdistu magneettista Lorentzin voimaa. Älä yleistä väitettä koskemaan kaikkia magneettisia vuorovaikutuksia; magneettinen momentti voi vuorovaikuttaa kentän kanssa. Ei tarvetta laajalle lisäteorialle.
[ ]
FY7-03 [P1] Varattu hiukkanen kentässä: Käytä ympyräradan säteessä johdonmukaisesti r=mv/(|q|B). Oppitunnin palautekysymyksessä itseisarvo puuttuu. Kaava edellyttää kenttää vastaan kohtisuoraa nopeutta ja epärelativistista mallia; yleisessä kierukkaliikkeessä käytetään kohtisuoraa nopeuskomponenttia.
[ ]
FY7-04 [P1] Virtajohtimen magneettikenttä: Pitkän suoran johtimen ja pitkän ilmasydämisen käämin kenttäkaavat ovat ideaalimalleja. Pidä geometriset oletukset kaavojen yhteydessä.
[ ]
FY7-05 [P1] Voima virtajohtimeen: F=BIl sinα edellyttää suoraa johdinosuutta ja sillä likimain homogeenista kenttää. Tarkista kulman määritelmä ja vektorisuunnat.
[ ]
FY7-06 [P2] Sähkömagneettinen induktio: Havainnollista magneettivuon Φ ja magneettivuon tiheyden B ero. Vuo voi muuttua kentän voimakkuuden, silmukan pinta-alan tai kentän ja pinnan normaalin välisen kulman muuttuessa. Yhtenäistä FY7-7:n kanssa.
[ ]
FY7-07 [P1] Lenzin laki: Q=mgh−mv²/2 pätee tarkastellussa mallissa, kun magneetti lähtee levosta ja muut energian muutokset sekä häviömekanismit voidaan jättää huomiotta.
[ ]
FY7-08 [P1] Lenzin laki: Jarrutuksessa muuntuva positiivinen teho P=Fv on vastakkaissuuntaisen jarrutusvoiman mekaanisen tehon itseisarvo.
[ ]
FY7-09 [P1] Generaattori: Sähköinen taajuus on pyörimistaajuus yhden napaparin generaattorissa. Moninapaisessa koneessa f_sähkö=p f_pyöriminen, missä p on napaparien lukumäärä.
[ ]
FY7-10 [P2] Generaattori: U=U₀/√2 ja I=I₀/√2 koskevat sinimuotoista vaihtosähköä. Nykyisessä tiivistelmässä tämä jo on; tarkista harjoitukset ja kaavakortit.
[ ]
FY7-11 [P1] Muuntaja: Vakioinen tasavirta ei synnytä jatkuvaa toisiojännitettä. Virran kytkentä- ja katkaisuhetkellä vuo voi muuttua ja indusoida hetkellisen jännitteen.
[ ]
FY7-12 [P2] Sähköenergian siirto: Yhtenäistä kaksijohtiminen ideaalilaskumalli ja todellisen kolmivaiheverkon pää-/vaihejännitteet ja pätöteho FY6-16:n kanssa. Älä muuta ydinlaskuja monimutkaisiksi.
[ ]
FY7-13 [P1] Sähkömagneettinen säteily: E- ja B-kentän kohtisuoruus, samavaiheisuus ja kohtisuoruus etenemissuuntaan koskevat esitettyä vapaasti etenevää tasoaaltomallia. Rajaa väite tarpeen mukaan.
[ ]
FY7-14 [P1] Sähkömagneettinen säteily: Röntgen- ja gammasäteilyn energia-alueet voivat olla päällekkäisiä; nimityksissä käytetään myös syntytapaa. Korjaa väite, jonka mukaan spektrialueet eroavat vain aallonpituudeltaan.
[ ]
FY7-15 [P1] Mustan kappaleen spektri: Wienin λ_max T=b koskee aallonpituuskohtaista spektritiheyttä. Taajuuskohtaisen spektrin huippu ei muunnu samaksi huippuaallonpituudeksi kaavalla c/f_max. Varmista kuvaajien suureet ja FY8-16:n yhdenmukaisuus.
[ ]
FY7-16 [P1] Valon taittuminen: n=c/v käyttää vaihenopeutta. Tavallisen läpinäkyvän aineen mallissa nopeus on pienempi kuin tyhjiössä. Erota tarvittaessa pulssin etenemisnopeus FY7-12:n yhteydessä.
[ ]
FY7-17 [P0] Dispersio ja sateenkaari: Tiivistelmän alle 42 asteen ehto koskee tasaisen maan läheltä horisontin yläpuolelle havaittavaa pääsateenkaarta. Korkealta katsottaessa kaari voi näkyä horisontin alapuolella. Teoriassa rajaus jo suurelta osin on; korjaa vain liian ehdoton tiivistelmä.
[ ]
FY7-18 [P1] Kokonaisheijastuminen ja valokuitu: t=ns/c on yksinkertainen kulkuaikamalli, jossa käytetään sopivaa etenemismatkaa ja efektiivistä ryhmänopeutta voidaan arvioida c/n:llä. Todelliseen pulssin kulkuaikaan vaikuttavat ryhmänopeus, dispersio ja etenemismuodot. Riittää lyhyt huomautus.
[ ]
FY7-19 [P1] Interferenssi ja diffraktio: Hilayhtälö d sinθ=kλ koskee kohtisuoraan hilalle tulevaa valoa. Tarkista kulmien määritelmät.
[ ]
FY7-20 [P1] Hilavakio: Jos N tarkoittaa viivojen lukumäärää millimetrillä (pelkkä lukuarvo), d=1 mm/N. Jos N on viivatiheys yksiköineen, d=1/N. Varmista yksiköt sijoituksissa.
[ ]
FY7-21 [P1] Ohuen kalvon interferenssi: Neljännesaaltopinnoite voi heikentää heijastusta. Täydellinen kumoutuminen edellyttää myös sopivia heijastuneiden aaltojen amplitudeja. Tarkista vaiheenkäännökset rajapinnoilla ja käytetty tyhjiöaallonpituus.
[ ]
FY7-22 [P0] Polarisaatio: Rajaa väite äänen polarisoimattomuudesta ilmassa etenevään pitkittäiseen ääniaaltoon. Kiinteissä aineissa etenevät poikittaiset elastiset aallot voivat olla polarisoituneita. Yhden sanan tai virkkeen täsmennys riittää.
[ ]
FY7-23 [P1] Polarisaatio: Brewsterin kulmassa heijastuneen valon täydellisen lineaarisen polarisaation malli koskee sopivaa läpinäkyvien aineiden rajapintaa (ja esimerkiksi polarisoimatonta tulevaa valoa). Säilytä syventävän osan rajaus.
[ ]
FY7-24 [P1] Induktioliesi: Alumiinin ja kuparin heikko soveltuvuus tavalliselle induktioliedelle ei tarkoita, etteivätkö ne voisi lämmetä tehokkaasti toisenlaisella induktiokuumennusjärjestelmällä. Rajaa käytännön väite kyseiseen laitteeseen.
[ ]
FY7-25 [P1] Langaton lataus: Ilmasydämisen muuntajan malli on hyödyllinen. Todelliset langattomat laturit voivat käyttää ferriittimateriaaleja magneettivuon ohjaamiseen. Täsmennä mallin ja todellisen laitteen ero.
8. FY8 – Aine, säteily ja kvantittuminen (16 oppituntia)
Moduuli: https://ruukkilab.fi/FY8
[ ]
FY8-01 [P0] Valosähköinen ilmiö, aaltomalli: Intensiteetin määritelmästä puuttuu pinta-ala. Käytä I=P/A, yksikkö W/m². Esimerkiksi: ”Intensiteetti kertoo, kuinka paljon säteilyenergiaa kulkee sekunnissa etenemissuuntaa vastaan kohtisuoran pinta-alayksikön läpi.” Yhtenäistä FY5-15:n kanssa.
[ ]
FY8-02 [P1] Valosähköinen ilmiö: Rajaa ”millään intensiteetillä” ja muut ehdottomat väitteet yksifotoniseen valosähköiseen ilmiöön. Hyvin suurilla intensiteeteillä voi tapahtua monifotoniabsorptiota. Ei tarvetta laajalle lisäteorialle.
[ ]
FY8-03 [P1] Valosähköinen ilmiö: Intensiteetin kasvattaminen suurentaa irtoamisnopeutta, kun esimerkiksi taajuus, valaistu pinta-ala ja muut olosuhteet ovat samat ja yksifotonimalli pätee. Erota määrä ja määrä aikayksikössä.
[ ]
FY8-04 [P2] Valosähköinen ilmiö: Palauta elektronivoltin määritelmä mieleen ensimmäisellä käyttökerralla tai linkitä FY6-12:een. Älä määrittele yksikköä vasta sen käytön jälkeen, jos opiskelijan on tulkittava lukuarvoja jo aiemmin.
[ ]
FY8-05 [P1] Spektrit: Kuuman harvan atomikaasun viivaspektri erotetaan molekyylikaasun mahdollisesta kaistaspektristä. Pidä lukion tason pääsääntö selkeänä.
[ ]
FY8-06 [P1] Fluoresenssi: Emittoituvan valon aallonpituus on yleensä absorboituneen valon aallonpituutta suurempi; vältä ehdotonta yleistystä.
[ ]
FY8-07 [P1] Vetyatomi: Energiatasojen erotuksen mukainen fotonin energia ei yksin takaa siirtymää. Riittää ilmaisu ”fotonin energia vastaa mahdollisen siirtymän energiaeroa”. Älä vaadi valintasääntöjen yksityiskohtia.
[ ]
FY8-08 [P1] Aalto-hiukkasdualismi: Erota elektronin aaltofunktion itseisarvon neliö |ψ|² (todennäköisyystiheys) sähkömagneettisen aallon intensiteetistä. Älä anna ymmärtää, että aaltofunktio itsessään on todennäköisyys.
[ ]
FY8-09 [P1] Comptonin ilmiö: hf=hf′+Ek on energiatase, kun elektroni mallinnetaan aluksi levossa olevaksi vapaaksi elektroniksi. Tarkista energia- ja liikemääräperustelut.
[ ]
FY8-10 [P1] Fotonien lukumäärä: N/t=P/(hf) edellyttää samaa taajuutta (tai kapeaa spektriä likiarvona) ja soveltuvaa keskimääräisen tehon määrittelyä.
[ ]
FY8-11 [P1] Aaltomekaaninen atomimalli: Vetyatomin energia riippuu käytetyssä mallissa pääkvanttiluvusta n. Jos solmujen lukumäärällä perustellaan energiaa, tarkoitetaan radiaalisten ja kulmasolmujen kokonaismäärää n−1. Pelkät solmutasot eivät riitä. Lukion tekstissä voi yksinkertaisesti käyttää pääkvanttilukua ilman lisämatematiikkaa.
[ ]
FY8-12 [P1] LED ja Planckin vakio: Kynnysjännite ei ole tarkka äkillinen johtavuuden tai valon emission raja. Yhtenäistä FY6-14:n kanssa.
[ ]
FY8-13 [P2] Planckin vakion mittaaminen: Korosta eU_k≈hf -menetelmän likimääräisyyttä ja mahdollisia systemaattisia poikkeamia. Älä pakota sovitusta origoon, ellei käytetty malli sitä perustele. Nykyinen teoria jo käsittelee osan näistä.
[ ]
FY8-14 [P1] Laser: Stimuloitu emissio vahvistaa samaa säteilymoodia. Nykyiseen energian, suunnan ja vaiheen kuvaukseen voi lisätä polarisaation; vältä yksittäisen fotonin klassisen vaiheen ylitulkintaa.
[ ]
FY8-15 [P1] Populaatioinversio: N₂>N₁ on yksinkertaisen, sopivasti samadegeneroituneiden tasojen lasermallin ehto. Älä lisää degeneraatioiden yksityiskohtia ydinpolulle, vaan rajaa malli tarvittaessa.
[ ]
FY8-16 [P2] Atomiydin: Varmista, että beetasäteilyn jatkuva energiaspektri ja gammasäteilyn viivaspektri perustellaan energian jakautumisella hajoamistuotteille ja ytimen kvantittuneilla energiatiloilla.
[ ]
FY8-17 [P1] Hajoamislaki: Puoliintumisajassa puolet ytimistä hajoaa keskimäärin (odotusarvona); yksittäisen ytimen hajoamistodennäköisyys tällä aikavälillä on 1/2. Pienen näytteen toteutunut osuus vaihtelee. Nykyinen teoria korostaa satunnaisuutta, joten täsmennä etenkin määritelmää.
[ ]
FY8-18 [P1] Hajoamislaki: Hajoamisvakio λ ei ole tarkalleen yhden sekunnin hajoamistodennäköisyys. Aikavälillä Δt todennäköisyys on 1−exp(−λΔt), joka lyhyellä aikavälillä on likimain λΔt. Käytä λ:sta nimitystä hajoamisnopeuden vakio tai hajoamistodennäköisyys aikayksikköä kohti sopivalla selityksellä.
[ ]
FY8-19 [P0] Hajoamislaki, tehtävä 9-25: Riippumattomien biologisten ja fysikaalisten poistumistapahtumien äärellisen aikavälin todennäköisyyksiä ei yleensä summata suoraan. Jäljellä oleva osuus on exp(−λ_f t) exp(−λ_b t)=exp(−(λ_f+λ_b)t). Siten λ_eff=λ_f+λ_b ja 1/T_eff=1/T_f+1/T_b. Numeerinen vastaus oli oikein; korjaa perustelu.
[ ]
FY8-20 [P1] Hajoamislaki, tehtävä 9-16: Keskihajonta on epänegatiivinen. Poisson-mallissa σ=√μ ja havaittujen lukumäärien avulla arvioituna σ≈√N. Käytä ±-merkkiä ilmoitetussa epävarmuusvälissä, ei keskihajonnan määritelmässä. Tarkista myös yksiköt laskentanopeuteen siirryttäessä.
[ ]
FY8-21 [P1] Massavaje ja sidosenergia: Atomimassoihin perustuva lasku on lukiossa toimiva likiarvo, jossa elektronien sidosenergioiden erot jätetään huomiotta. Erota atomimassat ja ydinmassat ja käytä kummankin laskutavan oikeita massoja. Älä muuta oikeaa atomimassakaavaa.
[ ]
FY8-22 [P1] Fissio ja fuusio: Rauta-56 on sidosenergia/nukleoni-kuvaajan huipun lähellä, ei tarkalleen maksimi. Nikkeli-62:lla on suurin sidosenergia nukleonia kohti. FY8-16 sanoo tämän jo oikein; yhtenäistä tekstit ja kuvaaja.
[ ]
FY8-23 [P1] Ionisoiva säteily: Näkyvän valon ionisoimattomuus tässä mallissa perustuu yksittäisen fotonin energiaan ja tarkasteltavaan aineeseen. Vältä erittäin suuria intensiteettejä koskevia ehdottomia väitteitä; tavallisen valon turvallisuudesta ei tule päätellä kaikkien näkyvän valon lähteiden olevan vaarattomia.
[ ]
FY8-24 [P1] Vaimenemislaki: I=I₀exp(−μd) kuvaa käytettyä kapean säteilykeilan mallia vakioisella vaimennuskertoimella ja ilman merkittävää sironneen säteilyn osuutta ilmaisimessa. Puoliintumispaksuus riippuu aineesta ja fotonien energiasta.
[ ]
FY8-25 [P1] Säteilyannos: Äkillinen noin yhden grayn koko kehon annos voi aiheuttaa säteilysairauden oireita; älä väitä, että oireita syntyy varmasti kaikille. Tarkista sanamuoto luotettavasta säteilyturvallisuuslähteestä.
[ ]
FY8-26 [P1] Säteilyannos: Annosnopeuden 1/r²-riippuvuus edellyttää pistemäistä lähdettä, sopivaa geometriaa ja vähäistä vaimenemista/sirontaa.
[ ]
FY8-27 [P1] Säteily lääketieteessä, PET: Koinsidenssihavainnosta saadaan havaintolinja. PET-kuva rekonstruoidaan lukuisista havaintolinjoista laskennallisesti, ei yleisesti yksittäisten suorien tarkkojen leikkauspisteiden avulla. Yksinkertaista geometrinen havainnollistus ja todellinen menetelmä erottaen.
[ ]
FY8-28 [P1] Säteily lääketieteessä: Potilaiden oikeutettuun lääketieteelliseen altistukseen ei sovelleta työntekijöiden annosrajoja. Säilytä teoriassa jo oikein esitetty erottelu myös tiivistelmässä; oikeutus, optimointi ja soveltuvat vertailutasot.
[ ]
FY8-29 [P1] Standardimalli: Protonin uud ja neutronin udd tarkoittavat niiden valenssikvarkkeja. Todelliseen rakenteeseen kuuluvat myös gluonit ja merikvarkit; yksi täsmennys riittää.
[ ]
FY8-30 [P1] Standardimalli: Erota gravitaatio standardimallin kuvaamista kolmesta vuorovaikutuksesta. Gravitoni on hypoteettinen, ei havaittu standardimallin välittäjähiukkanen. Tarkista hiukkastaulukko ja kuvitus.
[ ]
FY8-31 [P1] Maailmankaikkeuden kehitys: Alkuräjähdyksen nukleosynteesin noin 25 prosentin heliumosuus tarkoittaa baryonisen aineen massaa, ei kaikkea maailmankaikkeuden massaa tai energiaa.
[ ]
FY8-32 [P1] Kosminen taustasäteily: Jos ilmoitetaan aallonpituusspektrin huippu Wienin siirtymälain avulla, noin 2,725 K:lle se on noin 1,06 mm. Erota se tarvittaessa taajuusspektrin huipusta. Jos nykyinen teksti puhuu vain tyypillisestä aallonpituudesta eikä sisällä ristiriitaa, säilytä se.
9. Koko sivuston pedagogiset korjaukset
Toteuta tarpeen mukaan nykyisiä rakenteita kehittämällä. Älä lisää päällekkäisiä ominaisuuksia. Tarkista ensin, mitkä näistä ovat jo olemassa.
[ ]
PED-01: Jokaiselle oppitunnille 2–4 konkreettista, opiskelijalle ymmärrettävää oppimistavoitetta, jotka voidaan todentaa tehtävillä.
[ ]
PED-02: Liitä ydintehtävät vähintään yhteen oppimistavoitteeseen. Tee kytkentä ylläpidettävästi ilman turhaa käsityötä.
[ ]
PED-03: Arvioi ydinpolun työmäärä. Opiskelijan ja opettajan on voitava valita esimerkiksi 75 minuutin oppitunnille realistinen kokonaisuus ilman kaikkien osioiden suorittamista. Aikamäärä on esimerkkirajaus, ei kaikille kouluille määrätty kesto.
[ ]
PED-04: Erota syventävät osiot ydinteoriasta ja ydintehtävistä johdonmukaisesti. Säilytä hyvä eriyttävä materiaali.
[ ]
PED-05: Täydennä numeerisesti painottuvia ydintehtäväpolkuja tarkoituksenmukaisilla käsitteellisillä perustelutehtävillä.
[ ]
PED-06: Kohdenna Ennusta-osio tunnettuja virhekäsityksiä ja tutkimuskysymyksiä käsitteleviin tilanteisiin. Älä tee kaikista vaiheista automaattisesti pakollisia.
[ ]
PED-07: Ennusteen jälkeen opiskelija voi selittää, mikä havainto muutti tai vahvisti alkuperäistä käsitystä ja miksi.
[ ]
PED-08: Oppitunnin lopun Testaa ja arvioi -osion kysymykset vastaavat alun oppimistavoitteita.
[ ]
PED-09: Anna tarvittaessa tavoitekohtainen tehtäväsuositus opiskelijalle, joka tarvitsee vielä harjoitusta.
[ ]
PED-10: Opettajalle näkyvä ydinpolku, valinnaiset harjoitukset ja realistinen työmääräarvio.
[ ]
PED-11: Erota tehtävä avattu, vastaus tarkistettu, oma ratkaisu tehty ja numeerisesti oikein. Pelkkä vastauspainike ei osoita osaamista. Säilytä nykyinen etenemisseuranta ja olemassa oleva tallennettu data.
[ ]
PED-12: Älä päättele kokonaisen oppimistavoitteen hallintaa yhdestä oikeasta lukuarvosta. Nimeä seuranta oikein: harjoittelu/edistyminen vs. varmennettu osaaminen. Itsearviointi säilytetään erillisenä.
[ ]
PED-13: Valikoituihin vaativiin tehtäviin kriteeriperustainen itsearviointi: periaate, yhtälö, perustelu, yksiköt, tulos ja tarvittaessa kuvaaja/epävarmuus. Hyödynnä nykyisiä kokeiden pisteytyskomponentteja, jos järkevää.
[ ]
PED-14: Monivalintojen väärien vaihtoehtojen palaute selittää virhekäsityksen eikä pelkästään ilmoita väärää vastausta.
[ ]
PED-15: Asteittain tarkentuvat vihjeet valikoituihin laskutehtäviin: periaate, lähtöyhtälö, tarvittaessa välivaihe. Anna opiskelijalle tilaa yrittää itse.
[ ]
PED-16: Älä paljasta lopullista vastausta automaattisesti liian aikaisin. Malliratkaisun ja vastauksen avaaminen on opiskelijan hallinnassa.
[ ]
PED-17: Hyväksy perustellut vaihtoehtoiset numeeriset tulokset aineisto- ja kuvaajatehtävissä. Käytä tarkoituksenmukaisia toleransseja ja yksikkömuunnoksia, älä vain yhtä merkkijonoa.
[ ]
PED-18: Ohjaa vertaamaan omaa ratkaisuprosessia malliratkaisuun, ei vain lopputulosta. Lyhyissä rutiinitehtävissä pidä ratkaisu riittävän lyhyenä, vaativissa näytä päättely.
Etenemisen seurannan tavoite
Säilytä tehtävämäärän laskuri (esimerkiksi tavoite 90 tehtävää) harjoittelun mittarina, mutta tarkista näkyvyys siitä, mitä laskuri oikeasti laskee. Tarjoa rinnalle tarvittaessa oppimistavoitteittain ryhmitelty ydinpolun edistyminen, ei näennäistä osaamistasoa. Älä rankaise opiskelijaa valinnaisten syventävien tehtävien jättämisestä tekemättä. Säilytä opiskelijan omien ratkaisujen yksityisyys ja paikallisen tallennuksen toimintaperiaatteet, ellei käyttäjä erikseen päätä niiden muutoksesta.
10. Simulaatiot ja kokeellisuus
Seuraavat ovat osittain vielä suorittamattomia tarkistuksia, eivät todennettuja toimintahäiriöitä.
[ ]
SIM-01: Tarkista kunkin simulaation fysikaalinen laskentamalli, suureet, yksiköt, etumerkit ja vertailutulos.
[ ]
SIM-02: Kerro mallin olennaiset oletukset opiskelijalle, jos ne vaikuttavat tulkintaan.
[ ]
SIM-03: Erota oikea mittausaineisto, muokattu mittausaineisto, simuloitu aineisto ja havainnollistava esimerkkiaineisto. Älä nimeä simuloitua aineistoa mittaukseksi ilman selitystä.
[ ]
SIM-04: Valikoituihin simulaatioihin avoin tutkimus, jossa opiskelija muuttaa itse muuttujia, valitsee mittauspisteet ja muodostaa johtopäätöksen. Tarkista nykyiset tehtävät ennen lisäämistä.
[ ]
SIM-05: Mahdollista tarkoituksenmukainen aineiston kopiointi/lataaminen CSV- tai taulukkomuodossa, jos se tukee kuvaajien tekemistä ja mallintamista.
[ ]
SIM-06: Varmista, ettei simulaatiotehtävä jää lukuarvojen kopioimiseksi. Opiskelija tulkitsee tuloksen ja suhteuttaa sen ennusteeseen tai teoriaan.
[ ]
SIM-07: Nosta näkyviin todellisia kokeellisia tutkimuksia simulaatioiden rinnalla. Simulaatio ei automaattisesti korvaa oikeaa tutkimusta tai mittaustaitojen harjoittelua.
[ ]
SIM-08: Testaa simulaatioiden ääriarvot, nollatilanteet, rajatilat, reset, yksiköt, mahdolliset nollalla jaot, NaN-arvot, epäfysikaaliset tulokset ja satunnaisuuden toiminta.
[ ]
SIM-09: Testaa kosketusnäyttö ja näppäimistö. Jos hiiren raahaus on ainoa tapa toimia, lisää saavutettava vaihtoehto tarpeen mukaan.
[ ]
SIM-10: Testaa, että kuvaajat, asteikot, suureet, yksiköt ja tulokset pysyvät johdonmukaisina muuttujien vaihtuessa. Tarkista erityisesti skaalaukset, energiataseet ja tallennettu tila.
11. Ylioppilaskokeeseen valmistava osaaminen
Vertaa olemassa olevien tehtävien ja malliratkaisujen sisältöjä YTL:n julkaistuihin fysiikan tehtäviin ja hyvän vastauksen piirteisiin. Älä muuta jokaista tehtävää YO-tehtäväksi; säilytä rutiinien harjoittelu, aloittelijoiden tuki ja pakollisten moduulien yleissivistävä luonne.
[ ]
YO-01: Symbolinen ratkaiseminen, kun se on tarkoituksenmukaista; ratkaise kysytty suure ennen sijoittamista.
[ ]
YO-02: Yksikölliset sijoitukset, näkyvät yksikkömuunnokset, oikeat lopputuloksen yksiköt ja perusteltu pyöristys. Ei tarpeetonta välivaiheiden toistoa.
[ ]
YO-03: Opiskelija tuottaa itse kuvaajan annetusta aineistosta, käyttää akseleilla suureita yksikköineen ja valitsee sopivan asteikon.
[ ]
YO-04: Malli ja sovitustapa perustellaan fysikaalisesti, ei pelkän sovituksen hyvyyden perusteella. Kulmakertoimen ja vakiotermin merkitys tulkitaan.
[ ]
YO-05: Voimakuvio tuotetaan itsenäisesti; tarkista kohdekappale, voimien aiheuttajat, suunnat, tunnukset ja komponentit.
[ ]
YO-06: Johtopäätös perustellaan fysiikan lailla, mallilla tai aineistolla, ei vain laskutuloksella.
[ ]
YO-07: Mittausepävarmuus ja tuloksen luotettavuus arvioidaan suhteessa menetelmään.
[ ]
YO-08: Monivaiheiset tehtävät, joissa opiskelija valitsee ratkaisuperiaatteen ilman valmiiksi annettua kaavaa.
[ ]
YO-09: Yhdistäviä tehtäviä (esimerkiksi mekaniikka, sähkö ja energia) valikoidusti erityisesti kertaukseen.
[ ]
YO-10: Tehtäviä, joissa arvioidaan mallia, oletuksia, väitteitä, mittauksia ja johtopäätöksiä kriittisesti.
Kaikkien esimerkkikokeiden tarkistus
Edellisessä auditoinnissa tarkasteltiin tarkemmin FY4:n esimerkkikoetta. Muiden moduulien kokeita ei ole tällä listalla vielä varmennettu.
[ ]
KOE-01: Tee jokaisen olemassa olevan esimerkkikokeen tehtävä- ja tavoitekohtainen kattavuustarkastus suhteessa moduulin keskeisiin LOPS-tavoitteisiin.
[ ]
KOE-02: Ratkaise kaikki kokeiden laskut riippumattomasti. Vertaa tulokset tehtäväpankin odotettuihin vastauksiin ja malliratkaisuihin.
[ ]
KOE-03: Tehtävänanto, maksimipisteet, valintarakenne, malliratkaisu ja osapisteytys vastaavat toisiaan. Laske kokeen mahdollinen kokonaispistemäärä.
[ ]
KOE-04: Hyväksy vaihtoehtoiset oikeat ratkaisumenetelmät ja perustellut kuvaajatulkinnat.
[ ]
KOE-05: Tarkista kuvat, kuvaajat, aineistot ja yksiköt fysikaalisesti ja visuaalisesti.
[ ]
KOE-06: Älä vaadi piileviä tai epäselviä oletuksia; kerro tarvittavat lähtötiedot.
[ ]
KOE-07: Arvioi työmäärä suhteessa kokeen suoritusaikaan. Älä väitä tehtävien vastaavan suoraan YTL:n pisteytystä, jos kyseessä on oma harjoituskoe.
[ ]
KOE-08: Mukana on laskujen lisäksi laadullista fysikaalista päättelyä, kokeellisuutta ja aineiston tulkintaa moduulin mukaan.
[ ]
KOE-09: Vältä perusteetonta saman virheen moninkertaista rankaisemista; huomioi johdonmukainen jatkovirhe soveltuvissa kohdissa.
[ ]
KOE-10: Kokeen palaute auttaa opiskelijaa tunnistamaan, mitä hänen kannattaa kerrata.
12. LOPS2019-vastaavuus
Otsikkotason auditoinnissa ei löytynyt selvää kokonaisen aihealueen puutetta. Kaikkien tavoitteiden toteutumista ei kuitenkaan varmennettu tehtäväkohtaisesti. Tee nykyisten sisältöjen ja virallisten LOPS2019-tavoitteiden välinen matriisi. Tarkista myös voimassa olevat paikalliset ja valtakunnalliset muutokset tarvittaessa; älä oleta niitä.
[ ]
LOPS-01 / FY1: Oman kokeellisen tutkimuksen suunnittelu, toteutus, tulosten tulkinta ja raportointi.
[ ]
LOPS-02 / FY2: Energiantuotannon yhteiskunnallisten ja ympäristövaikutusten perusteltu arviointi.
[ ]
LOPS-03 / FY3: Lämpöilmiöiden kokeellinen tutkiminen ja termodynaamisten mallien käyttö.
[ ]
LOPS-04 / FY4: Liikkeen ja voimien kokeellinen tutkiminen ja säilymislakien soveltaminen.
[ ]
LOPS-05 / FY5: Jaksolliset ilmiöt, värähtely ja resonanssi sekä kokeellisuus.
[ ]
LOPS-06 / FY6: Todellisten virtapiirien rakentaminen, mittaaminen ja turvallinen työskentely.
[ ]
LOPS-07 / FY7: Induktion, magnetismin ja valon kokeellinen tutkiminen.
[ ]
LOPS-08 / FY8: Modernin fysiikan mallit, säteilyturvallisuus ja teknologiset sovellukset.
Merkitse jokaiselle virallisesti tarkistetulle tavoitteelle, missä oppitunnissa ja tehtävässä sitä harjoitellaan. Nosta mahdolliset aidot puutteet erillisiksi korjausehdotuksiksi. Älä lisää sisältöä vain siksi, ettei jokin yksittäinen auditoinnin esimerkki esiinny sanasta sanaan.
13. Yhteinen fysiikan toimitus- ja merkintäohje
Laadi tai täydennä olemassa olevaa toimitusohjetta (esimerkiksi PHYSICS_STYLE_GUIDE.md). Tarkista seuraavat käsitteet ja merkinnät kaikissa niitä käyttävissä sisällöissä. Eri suureilla voi perustellusti olla eri yhteyksissä sama tunnus; tarkoitus ei ole pakottaa yhtä maailmanlaajuista tunnusta, vaan määritellä tunnus selvästi ja johdonmukaisesti. Noudata tarvittaessa projektin sovittuja MAOL-/YTL-käytäntöjä.
[ ]
STYLE-01: Paikka x, siirtymä Δx ja kuljettu matka s; etenkin FY1, FY3, FY4, FY5.
[ ]
STYLE-02: Nopeus v, vauhti eli nopeuden suuruus, keskinopeus ja hetkellinen nopeus; FY1, FY4, FY5.
[ ]
STYLE-03: Paino, massa, painopiste, tukivoima ja gravitaatio; FY3, FY4, FY5.
[ ]
STYLE-04: Työn, tehon, energian muutoksen ja lämpömäärän etumerkit; FY2, FY3, FY4, FY6, FY7.
[ ]
STYLE-05: Lämpö (energian siirtymistapa), lämpöenergia ja sisäenergia; FY2, FY3, FY4, FY6.
[ ]
STYLE-06: Mittausepävarmuus, merkitsevät numerot, tarkat luvut, laskutarkkuus ja pyöristyssääntö; FY1–FY8.
[ ]
STYLE-07: Vektorimerkinnät, voimakuviot, komponentit ja etumerkkisopimukset; FY4–FY7.
[ ]
STYLE-08: Intensiteetti, säteilyteho, energia, valovirta ja mahdolliset desibelisuureet; FY5, FY7, FY8.
[ ]
STYLE-09: Aallonpituus, vaihe, taajuus, amplitudi ja etenemisnopeus; FY5, FY7, FY8.
[ ]
STYLE-10: Jännite, potentiaali, potentiaaliero, varaus ja potentiaalienergia; FY6, FY7, FY8.
[ ]
STYLE-11: Elektronivoltti ja sen muunnos jouleiksi; FY6, FY7, FY8.
[ ]
STYLE-12: Hajoamisvakio, hajoamistodennäköisyys, puoliintumisaika, aktiivisuus ja lukumäärä; FY8.
[ ]
STYLE-13: Ideaalimallien olennaiset pätevyysalueet, myös tiivistelmissä ja kaavakorteissa; FY1–FY8.
Kaavat ja mallien käyttöehdot
Älä muuta kaavalaatikoita pitkiksi teorialuvuiksi. Lisää vain keskeinen käyttöehto, jos sen puuttuminen voi johtaa väärään soveltamiseen. Esimerkiksi:
Kaava
Olennainen käyttöehto
P = UI
Tasavirtapiiri tai resistiivinen vaihtovirtakuorma tehollisilla arvoilla (keskiteho).
E = Pt
P on vakioteho tai tarkasteluaikavälin keskiteho.
a_max = μ₀g
Yksinkertaistettu kitkarajoitteinen jarrutus vaakasuoralla tiellä, muut vaakavoimat sivuutettu.
Q = cmΔT
Ei olomuodon muutosta, c likimain vakio käytetyssä lämpötasemallissa.
[ ]
STYLE-14: Tarkista, että teoria, kaavalaatikko, tiivistelmä, esimerkki, muistikortti ja tehtävän malliratkaisu eivät ole keskenään ristiriidassa.
[ ]
STYLE-15: Käytä suuretunnuksia ja yksiköitä johdonmukaisesti. Tarkista alaindeksit, vektorimerkinnät, desimaalipilkut, kertomerkit, yksikköjen välit, prosentit, kulmat ja laskujen yhtäsuuruusketjut. Huomioi sivuston jo käytössä oleva LaTeX-tyyli.
[ ]
STYLE-16: Säilytä asiallinen, selkeä suomen kieli. Korjaa kirjoitusvirheet ja epäselvät viittaukset. Älä käytä tarpeettoman abstraktia yliopistotason sanastoa. Vältä saman määritelmän toistamista, jos lyhyt viittaus riittää.
[ ]
STYLE-17: Tarkista muistikorttien, monivalintojen, automaattisten vastauksien, toleranssien ja ratkaisujen päivitystarve aina, kun teoriaan tai tehtävään tehdään sisällöllinen muutos.
14. Kuvat, ulkoasu, navigaatio ja saavutettavuus
Auditoinnissa ei testattu sivustoa aidossa mobiili- tai työpöytäselaimessa. Alla ovat siksi tarkistettavat hyväksymiskriteerit, eivät todettuja vikoja. Käytä mahdollisuuksien mukaan projektissa jo olevaa selaintestikehystä (Playwright tms.). Tarkista esimerkiksi 360, 390, 768 ja 1440 pikselin näkymät; testaa myös 200 % zoomaus ja näppäimistökäyttö.
[ ]
UX-01: Pitkät kaavat eivät aiheuta koko sivun hallitsematonta vaakavieritystä puhelimella. Tarvittaessa kaavalla on oma saavutettava vieritysalue tai järkevä rivijako.
[ ]
UX-02: Kuvaajien akselien tunnukset, yksiköt, asteikot, pisteet ja selitteet ovat luettavissa myös puhelimella; kuvaajan tieto ei katoa skaalattaessa.
[ ]
UX-03: Voimakuviot ja muut fysikaaliset kuvat ovat ymmärrettäviä ilman pelkkää värikoodausta. Tarkista tunnukset, suunnat, mittasuhteet ja selitteet.
[ ]
UX-04: Kaavojen ja leipätekstin fonttikoot muodostavat yhtenäisen kokonaisuuden. Vältä ylisuuria tai liian pieniä LaTeX-tekstejä.
[ ]
UX-05: Taulukot toimivat pienillä näytöillä ilman tietojen leikkautumista. Käytä tarvittaessa hallittua vaakavieritystä ja saavutettavia otsikoita.
[ ]
UX-06: Tarkista WCAG 2.2 AA:n soveltuvat kontrasti- ja muut saavutettavuusvaatimukset. Älä väitä koko sivuston täyttävän niitä pelkän automaattisen tarkistimen perusteella.
[ ]
UX-07: Keskeiset toiminnot toimivat näppäimistöllä ilman hiirtä; esimerkiksi tehtävät, välilehdet, haitarit, valikot, linkit ja simulaatiot.
[ ]
UX-08: Näppäimistökohdistus näkyy selvästi ja kohdistusjärjestys on looginen. Ei näppäimistöansoja. Tarkista dialogien fokus.
[ ]
UX-09: Sisällöllisillä kuvilla, kuvaajilla ja kaavioilla on tarkoituksenmukainen tekstivastine tai muu saavutettava kuvaus; koristekuvia ei tarvitse lukea ääneen. Tarkista myös interaktiivisten elementtien saavutettavat nimet.
[ ]
UX-10: Opiskelija ymmärtää, mitä tallentuu paikallisesti, mitä varmuuskopio sisältää ja mitä siirretään esimerkiksi QR-siirrossa. Kerro, jos kirjoitetut omat ratkaisut eivät kuulu varmuuskopioon.
[ ]
UX-11: Testaa tallennuksen, viennin, tuonnin, palautuksen ja mahdollisen versiopäivityksen toimivuus. Älä lupaa palauttaa tietoja, joita ei koskaan viety. Säilytä vanha data migraatiossa ja käsittele virheellinen varmuuskopio turvallisesti.
[ ]
UX-12: Navigaatio toimii etusivulta moduuliin, oppitunnille, seuraavaan/edelliseen tuntiin ja takaisin moduuliin. Tarkista vanhat osoitteet, ankkuroidut linkit ja moduulien väliset linkit. Säilytä pysyvät URL:t.
[ ]
UX-13: Haku löytää olennaisia käsitteitä, vaikka opiskelija ei tiedä oppitunnin otsikkoa. Tarkista myös tavalliset synonyymit ja kirjoitusasut. Älä lisää raskasta hakujärjestelmää, jos nykyinen riittää.
[ ]
UX-14: Tarkista latausnopeus ja suorituskyky etenkin mobiilissa: raskaat kuvat, simulaatiot, tarpeettomat skriptit, kuvan koon varaaminen ja tarkoituksenmukainen viivästetty lataus. Mittaa ennen ja jälkeen tarvittaessa.
[ ]
UX-15: Keskeiset tavoitteet, ydinpolku, tiivistelmät, kaavat ja kertausmateriaalit löytyvät helposti ilman pitkää selaamista. Hyödynnä nykyistä navigaatiota.
15. Laskutehtävien laajempi laadunvarmistus
Aiemmissa kahdessa auditointikierroksessa tarkistettiin 22 numeerista tehtävää eri moduuleista. Tarkistetut numeeriset vastaukset vastasivat sivuston vastauksia pyöristyksen sallimissa rajoissa. Otos ei todista koko tehtäväpankkia virheettömäksi. Käytä seuraavaa otosta regressiotarkistuksen lähtökohtana, ei kaikkien tehtävien korvikkeena.
Moduuli / URL
Tehtävä
Aiemman auditoinnin vertailutulos (likimääräinen)
FY1-3
3-20
2 µm
FY1-3
3-21
0,06 cm
FY2-4
4-20
2,1 × 10³ s
FY2-4
4-22
3,1
FY3-14
9-19
234 g
FY3-14
9-21
−3,5 °C
FY4-1
1-14
0,61 m/s
FY4-2
2-9
1,27 m/s
FY4-2
2-22
noin 130 m, paloittain lineaarisella mallilla
FY5-9
9-21
1,3 s
FY5-9
9-22
22 s
FY6-3
3-4
0,17 Ω
FY6-3
3-14
8,0 (tarkista yksikkö lähdetehtävästä)
FY6-4
4-8
60 Ω
FY6-4
4-13
noin 102 Ω
FY6-4
4-20
150 Ω
FY7-14
14-20
70 %
FY7-14
14-21
592 nm
FY8-1
1-4
4,88 eV
FY8-1
1-22
noin 6,45 × 10⁵ m/s
FY8-9
9-22
5,05 min
FY8-9
9-25
4,96 d
Vertailutulokset ovat aiemman auditoinnin muistiinpanoja. Tarkista aina alkuperäinen tehtävänanto ja yksiköt; älä koodaa vastauksia mekaanisesti tämän taulukon perusteella. Jos tehtävää on muutettu auditoinnin jälkeen, ratkaise uusi versio.
[ ]
QA-01: Luo luettelo kaikista oppitunneista, tehtävistä, esimerkeistä, kokeista, muistikorteista ja simulaatioista, sekä niiden pysyvistä tunnuksista.
[ ]
QA-02: Tarkista automaattisesti mahdollisuuksien mukaan numeeriset vastaukset, yksiköt, toleranssit, tehtäväpisteet, tyhjät kentät, rikkinäiset linkit, puuttuvat kuvat, LaTeX-syntaksi ja epäjohdonmukaiset viittaukset. Automaatio ei yksin korvaa sisällön tarkistusta.
[ ]
QA-03: Ratkaise tehtävät riippumattomasti moduuli kerrallaan. Tarkista myös graafiset ja sanalliset ratkaisut, oletukset, etumerkit, fysikaalinen mielekkyys ja pyöristys. Kirjaa tarkistetut tehtävät ja todellinen kattavuus.
[ ]
QA-04: Tarkista kuvat ja kuvaajat silmämääräisesti. Vertaile kuvaa tehtävänantoon, kuvatekstiin, taulukkoon ja malliratkaisuun. Tarkista kuvalähteet ja käyttöoikeudet.
[ ]
QA-05: Tarkista kaikkien numeeristen vastauskenttien toiminta ja mahdollisten hyväksyttävien vastausten rajat. Kuvaajatehtävissä hyväksyttävän vaihtelun pitää perustua aineistoon ja sovitusmenetelmään.
[ ]
QA-06: Jos sama kaava tai määritelmä esiintyy useassa moduulissa, tarkista myös mahdolliset käännökset ja regressiotestaa kaikki muutetut kohdat.
16. Toteutusjärjestys ja lopullinen hyväksyntä
Varmennetut asiavirheet ja virheelliset tehtäväperustelut (P0 ensin; tarkista asiayhteys).
Käsitteelliset ristiriidat ja olennaiset kaavojen käyttöehdot (P1).
Mittausepävarmuus, kuvaajat, matemaattiset merkinnät ja yhteinen toimitusohje.
Ydintehtävät, oppimistavoitteet, etenemisen seuranta ja itsearviointi.
Malliratkaisujen ja esimerkkikokeiden järjestelmällinen tarkistus.
Simulaatiot ja kokeelliset tutkimukset.
Kielenhuolto ja visuaalinen yhdenmukaisuus.
Mobiilikäyttö, saavutettavuus, build ja regressiotestit.
Raportoi käyttäjälle työn lopuksi
Mitkä listan tunnukset korjattiin, mitkä olivat jo kunnossa, mitkä hylättiin perustellusti ja mitkä jäivät avoimiksi.
Jokaisen toteutetun muutoksen lyhyt kuvaus ja muuttuneet tiedostot.
Mahdolliset uudet löydetyt asiavirheet omilla tunnuksillaan.
Suoritetut testit ja niiden tulokset; kerro erikseen, mitä ei voitu testata.
Todellinen tarkastuskattavuus moduuleittain (oppitunnit, malliratkaisut, kokeet, simulaatiot), ei perusteettomia väitteitä täydellisestä virheettömyydestä.
Mahdolliset laajat UI-/arkkitehtuurimuutokset, jotka edellyttävät käyttäjän päätöstä. Älä toteuta niitä vain varmuuden vuoksi.
Alkuperäisen auditoinnin rajaukset
Auditoinnissa avattiin kaikkien 114 oppitunnin tekstiaineisto ja tarkastettiin teoriaosuuksien ydinkohtia sekä tiivistelmiä. Kaikkia tuhansia tehtäviä tai malliratkaisuja ei luettu eikä laskettu uudelleen. Tarkempi esimerkkikoeauditointi koski FY4:ää. Simulaatioita, kuvia, mobiilinäkymiä, saavutettavuutta ja mahdollista englanninkielistä versiota ei testattu käytännössä. Osa tämän tiedoston kohdista on tarkistus- tai kehitysehdotuksia eikä todettuja vikoja. Tämä toimeksianto ei ole vielä muuttanut repositoriota tai sivustoa.
Periaate: Korjausten pitää tehdä Ruukkilabrasta täsmällisempi, johdonmukaisempi ja helpompi käyttää. Älä tee lukion fysiikan oppimateriaalista vaikeampaa vain lisätäksesi kaikki mahdolliset tieteelliset poikkeustapaukset.
