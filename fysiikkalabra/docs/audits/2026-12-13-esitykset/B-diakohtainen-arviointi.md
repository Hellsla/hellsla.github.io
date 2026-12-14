# B. Dia-kohtainen arviointi

**Tila: valmis** (kaikki seitsemän esitystä; kielen toimittajien yksityiskohtaiset rivikorjaukset ovat liitteessä `katselmoinnit/kieli.md`, jos se on ehtinyt valmistua; muuten merkitty osassa README).

Lukuohje. Kolumnit: *Dia* = diaNro (kalvot.js-numerointi, joka näkyy osoitteessa `#n`); *Nykyinen tarkoitus*; *Ongelma* (vahvistettu = todettu selaimessa tai lähteestä; muut ovat arvioita); *Ehdotus*; *Tarvitaan*: **S** sisältömuutos · **K** uusi tai uudelleenjärjestetty kuva · **Ä** käännösmuutos (fi/en) · **T** tiedekatselmointi (science-reviewer) · **P** pedagogiikkakatselmointi · **V** visuaalikatselmointi; *Pri*: **1** korjaa ensin (virhe, harhaanjohtava väite, saavutettavuus tai toimintavirhe), **2** selvä parannus, **3** myöhemmin / kosmeettinen.

Tavoite dian tiheydelle: 30–50 sanaa tavallisella dialla, 2–4 reveal-askelta, yksi kuva, ei pitkiä kappaleita (suunnittelustandardi, D-osa). "Sanamäärä" on mitattu nykyisen kielen näkyvästä tekstistä (puhujan muistiinpanot pois lukien jos ei muuta mainita).

Yhteiset huomiot, jotka koskevat jokaista esitystä ja joita ei toisteta riveillä: (a) puhujan muistiinpanot ovat vain yhdessä esityksessä (tekoalyagentit: 18 `<aside class="notes">`-elementtiä, fi+en) ja kehitystyön animaatiossa on 50 kerrontalausetta (`a.say`); muut esitykset eivät sisällä niitä (E-backlog E-sisalto-3). (b) Jokaisen esityksen loppuun lisätään portfolion yhteinen "Lopuksi"-dia: keskeinen viesti, esimerkki, 1–2 liittyvää esitystä, demo-linkki, lisälukemista, URL/QR (E-sisalto-2). (c) Kaikilla kalvot.js-esityksillä mobiilissa (390 px) kaikkien diojen pienin teksti on mitattu: ks. A.4.

---

## B1. Ruukkilabran pedagoginen idea (`ruukkilabran-pedagogiikka.html`, 12 diaa, oma moottori, ei reveal-askeleita; dioissa 5 ja 9 omat Askel-painikkeet)

| Dia | Nykyinen tarkoitus | Ongelma | Ehdotus | Tarvitaan | Pri |
|---|---|---|---|---|---|
| 1 | Otsikko: Tutki. Oivalla. Sovella. | Hyvä. Kuvakaappaus on suomenkielisistä sivuista myös EN-versiossa (kuvatekstissä sanotaan, hyvä). | Säilytä. Lisää yksi esimerkki-kysymys ("Why would the same object weigh more on Jupiter?") eyebrow-riville, jotta polku alkaa yhden oppilaan tilanteesta | S, Ä | 3 |
| 2 | Arviointi ohjaa oppimista | Kaavio "yritä itse → palaute → arvioi → seuraava askel" ok; lähde Virtanen ym. 2015 listalla ilman täysiä tietoja (kasvatustiede.md: Yliopistopedagogiikka 22(1), 3–11 varmistettu hakuna) | Lisää täydet viitetiedot lähdediaan | S, Ä | 3 |
| 3 | Luvun seitsemän vaihetta | Seitsemän riviä ilman kuvaa; vaihenimi "Think about it" on käännösenglantia ("Pohdinta") | Pidä lista, lisää pieni oppilaan polun nuoli; EN: "Think", "Predict", "Investigate" … | Ä, V | 2 |
| 4 | Ennuste ennen näyttöä (näyttökuva) | Kuvassa jo Jupiterin tehtävä; hyvä, mutta sama tehtävä toistuu dialla 5, ja dia 5 paljastaa vastauksen | Yhdistä diat 4+5 yhdeksi poluksi (alla) | S, K | 1 |
| 5 | Ensin ennuste, sitten simulaatio (kaksi askelta) | **Vahvistettu (selainkuvakaappaus):** askeleessa 1 (*Ennusta*) kuva näyttää jo koko pylväskaavion: Kuu 16,2 N, Mars 37,1 N, Maa 98,1 N, Jupiter **248 N**. Ennustuskysymys saa vastauksensa ennen kuin yleisö ehtii ennustaa. Askel 2:n tehtävä viittaa "taulukoihisi" (ei dialla). Kuvateksti kertoo kuvan olevan "Maa, massa 10 kg", mutta kuvassa on kaikki | Järjestä yhden oppilaan poluksi: (1) kysymys ilman kuvaa tai vain Maa-kuvalla ilman pylväitä; (2) ennusteen lukitus (yleisö valitsee); (3) mittaus: Jupiter 10 kg → 248 N; (4) jatkokysymys: entä 5 kg? (≈ 124 N, G/m = 24,8 N/kg); (5) paluu alkuperäiseen väärinkäsitykseen ("massa muuttuu paikan mukana"). Askel 2:n sanamuoto ilman "taulukoidesi" | S, K, Ä, T, P | 1 |
| 6 | Yritä ensin (kaavio) | Teksti 36 sanaa, ok. Englanti "I have done my solution" ei idiomaattinen | EN: "I have written my own solution"; "Hints 1–3 step by step" → "Three hints, step by step" | Ä | 2 |
| 7 | Itsearviointi: tavoite kerrallaan | Viisi tasoa nimin; hyvä. Ei sano, että itsearviointi ei ole objektiivinen osaamistodiste | Lisää yksi lause: "Itsearviointi on opiskelijan oma arvio, ei osaamisen todiste." / "A self-assessment is the student's own view, not proof of skill." | S, Ä, P | 2 |
| 8 | Käyrä ja kartta (esimerkkidata) | Data keksitty ja merkitty; hyvä | Säilytä merkintä näkyvänä | – | 3 |
| 9 | Yhdestä nuoresta koko luokan kartaksi (3 askelta) | Keksitty data ja merkintä ok. 390 px:ssä dian taulukko leikkaantuu: mitattu pienin teksti 10–14 px | Mobiilissa rivit allekkain; Askel-painikkeet ja dian eteneminen eivät saa kilpailla (nuoli askelissa) | V | 2 |
| 10 | Opettajalle: kartta | Kuvakaappaus; ok | – | – | 3 |
| 11 | Tekoäly tukee. Opettaja päättää. | Sama ohje kuin muissa: erottele "sivustolla ei ole tekoälyä, joka vastaa oppilaalle" | Lisää rajaus-lause | S, Ä, P | 2 |
| 12 | Lähteet ("Mihin tämä nojaa") | 125 sanaa lähdedia; ok | Täydet viitteet; "vastaavat tai muistuttavat, eivät johdettu" säilytetään; lisää: "Ruukkilabran vaikuttavuutta ei ole arvioitu empiirisesti." | S, Ä | 2 |

## B2. Kielitietoinen fysiikan opetus (`kielitietoinen-fysiikan-opetus.html`, 18 diaa, 20 reveal-ryhmää)

| Dia | Nykyinen tarkoitus | Ongelma | Ehdotus | Tarvitaan | Pri |
|---|---|---|---|---|---|
| 1 | Otsikko | – | – | – | 3 |
| 2 | Mistä esitys kertoo | 54 sanaa; tausta ja sisältö samalla dialla | Jaa: yksi lause kutakin; loput muistiinpanoihin | S | 3 |
| 3 | LOPS-sitaatti | 17 sanaa, hyvä | – | – | 3 |
| 4 | Fysiikan osaaminen vaatii kielitaitoa (3 osaa) | 44 sanaa, ok | – | – | 3 |
| 5 | Näkyvä tuntirakenne | Oppimispolkukuva ja taulukko; mobiilissa päivämäärät 11,9 px | Mobiilissa 1 rivi kerrallaan | V | 2 |
| 6 | Itsearviointiväittämä | ok | – | – | 3 |
| 7 | Oppimispolku-taulukko (155 sanaa) | **Vahvistettu mobiilissa 390 px:** `div.scroll` (scrollWidth 563 > 315 px) vierittyy vaakasuunnassa, mutta kalvot.js:n `touchend`-käsittelijä tulkitsee pyyhkäisyn dian vaihdoksi. Testi: pyyhkäisy 200 px vasemmalle taulukon päällä siirtyi diaan 8 eikä taulukko vieraillut. Taulukko 155 sanaa ja 21 SVG-elementtiä: liian tiheä projisoitavaksi | Esitystilassa **yksi suurennettu rivi kerrallaan** (3–4 askelta, 22 px+); koko taulukko vain lukutilassa. Moottorikorjaus: vaakavieritettävä alue `touch-action: pan-x`, `touchstart`-tarkistus: jos kohde on vieritettävän alueen sisällä, dia ei vaihdu | S, K, V (+ moottori E-moottori-5) | 1 |
| 8 | Muistiinpanot (3 askelta, jääpuikko) | Jääpuikkoesimerkin "22 m" -tunniste 7–11 px (mitattu); fysiikka kunnossa (√(2·9,81·22) ≈ 20,8 → 21 m/s, science-reviewer) | Suurenna esimerkkikuvan tunniste ≥ 14 px | V | 2 |
| 9 | Käsitteet (3 askelta) | ok | – | – | 3 |
| 10 | Lukeminen (IceCube-kysymykset) | ok | – | – | 3 |
| 11 | Puhuminen (ajastin, kortit) | Dia sisältää ajastimen ja kortin esimerkkeinä; ok | – | – | 3 |
| **12** | **Hyvän vastauksen kirjoittaminen: heiluri** | **Vahvistettu (lähde + tiedekatselmointi):** vastaus 1: välivaiheesta puuttuu neliö (`T/4π² = l/g`, oikein `T²/(4π²)`); tulos "0,9993621… m ≈ 999,36 mm" (oikein **0,993621… m**, ylimääräinen 9); viisi merkitsevää numeroa vaikka T = 2,0 s. Vastaus 2: "(2.0)² s" (s ei neliössä, yksiköt eivät supistu); desimaalipiste ja -pilkku sekaisin; "≈ 1 m" (yksi merkitsevä numero). EN-version opiskelijapapereissa desimaalipilkku. **Onko tarkoituksellinen?** Ei voida päätellä lähteestä: dia on "Erilaisten vastausten vertailu" ja dian 13 oppilastöissä virheet on säilytetty (EN-versioon kirjoitettu tahallisesti kielioppivirhe), mutta dian 12 papereita ei ole merkitty oppilastöiksi eikä virheitä korostettu (toisin kuin dialla 13, jossa `.mk`-korostus ja aria-label). Yleisö lukee vastauksen 1 helposti mallivastauksena | **Päätös opettajalle (P1):** (a) jos oppilastyöt: otsikoi "Opiskelijan vastaus A / B (virheet säilytetty)"; korosta virheet omalla reveal-askeleellaan kuten dialla 13; lisää viimeiseksi askeleeksi **korjattu rivi** `l = gT²/(4π²) = 9,81 m/s² · (2,0 s)² / (4π²) ≈ 0,99 m` (en: pisteellä) ja keskustelukysymys "Kumpi vastaus on oikein, kumpi on perusteltu, miten kumpaakin voisi parantaa?"; (b) jos tahaton: korjaa neliö, tulos 0,993 62… m ≈ 0,99 m ja (2,0 s)². Suositus: (a), koska dia opettaa vastausten vertailua | S, Ä, T, P | **1** |
| 13 | Formatiivinen arviointi (mehupurkit) | Gravitaatiovoima 2,6 nN oikein (2,607·10⁻⁹ N); virheellinen "0,16² m" on merkitty virheeksi. Aikaluvut ("10,01 / 155 h 48 min") selittämättömät | Selitä aikaluvut tai poista; korostus kuten nyt | S, Ä | 2 |
| 14 | Kielellinen tuki | ok | – | – | 3 |
| 15 | Yhteenveto (4 askelta) | ok | – | – | 3 |
| 16 | Sama ajatus Ruukkilabrassa | EN "One learning material, three language forms." käännösenglantia; kolme kielimuotoa (fi, selkeä suomi, en) | EN: "The same physics in three language versions." Lisää: sivustolla ei ole tekoälyä, joka vastaa oppilaalle; oppilastietoja ei tallenneta keskitetysti | S, Ä | 1 |
| 17 | Kiitos | – | Korvaa portfolio-lopetuksella | S | 2 |
| 18 | Lähteet (160 sanaa) | Kuudesta kielitietoisuuslähteestä (Aalto & Tarnanen, Cummins, Gibbons, Lemke, Wellington & Osborne, OPH 2017) yksikään ei esiinny dioissa tekstiviitteenä (kasvatustiede.md) | Linkitä lähteet diojen alaviitteisiin tai poista käyttämättömät | S | 2 |

## B3. FLARE (`flare.html`, 12 diaa, 2 reveal-askelta, vain dia 5)

| Dia | Nykyinen tarkoitus | Ongelma | Ehdotus | Tarvitaan | Pri |
|---|---|---|---|---|---|
| 1 | Otsikko + esittelijä | 390 px: "ASEFClassNet · EmpowerEd 2025–2026" 10,9 px | Kasvata mobiilissa ≥ 14 px | V | 3 |
| 2 | Arviointi ohjaa oppimista | "arviointi ohjaa oppimista **enemmän kuin mikään muu tekijä**" liian vahva (lähde Virtanen ym. 2015 + taustaviitteet; ei varmistettu) | "Arviointi ohjaa vahvasti sitä, mitä ja miten opiskelijat opiskelevat." + viite | S, Ä, P | 2 |
| 3 | Käänteinen oppiminen | "Opiskelijan itseohjautuvuus kasvaa" kausaalinen väite ilman lähdettä; "vuodesta 2016" oma historia | "…voi kasvaa, kun…" ; "omassa opetuksessani vuodesta 2016" | S, Ä, P | 2 |
| 4 | Itsearviointi: supertaito! | Otsikko ylisanainen; **energiaesimerkki on mukana tavoitteina** (energian muodot, siirtymisketjut) | Otsikko "Itsearviointi: taito, jota voi harjoitella". Lisää merkintä: itsearviointi ei ole objektiivinen osaamistodiste. Säilytä esimerkki (kaytetaan dialla 8) | S, Ä, P | 1 |
| 5 | Yhdestä opiskelijasta koko ryhmään (3 askelta: yksi opiskelija / pöytäryhmä / koko ryhmä) | "Pöytäryhmä"-taso on FLAREn luokkahuonekäytäntö; Ruukkilabrassa sitä ei ole (pedagogiikka-esityksen audit). Mobiilissa vaakavieritettävä `div.scroll` (782 > 315 px) ilman swipe-suojaa | Merkitse "luokkahuonekäytäntö, ei Ruukkilabran ominaisuus"; mobiilissa askelpainikkeet ja eteneminen erillään; pyyhkäisysuoja | S, V, (moottori E-moottori-5) | 2 |
| 6 | Kysymys lähti maailmalle | "yli 70 opettajaa · yli 20 maata" ilman lähdettä | Lähde (ASEFClassNet-ilmoitus) tai "arviolta" | S, Ä | 2 |
| 7 | Eri luokkahuoneet (Mongolia, Romania) | Nimetyt esimerkit; ok | – | – | 3 |
| 8 | **AI drafts. The teacher decides.** | Otsikko "Näin käytämme tekoälyä" esittää toteutuneina myös ideat (tuetut kysymykset, kielituki, eritasoiset materiaalit): ei erotella käytössä/kokeiltu/idea. **Energiaesimerkki dialta 4 puuttuu:** AI:n käyttö kuvataan yleisellä tasolla. **Ehdotus:** vedenkeitin-ketju: oppilaan vaikeus → tarve → tekoäly luonnostelee kysymyksen → ihminen arvioi ja parantaa → oppilas yrittää → ymmärrys tarkistetaan uudessa tilanteessa. Esimerkkikysymykset: "Explain energy transfer in an electric kettle." → "Where does the electrical energy go when water is heated? What warms up besides the water?" → "Draw the energy transfer chain and explain why the efficiency is less than 100 per cent." (fi: "Selitä energian siirtyminen sähkökeittimessä." → "Minne sähköenergia menee, kun vettä lämmitetään? Mikä muu kuin vesi lämpenee?" → "Piirrä energiansiirtoketju ja selitä, miksi hyötysuhde on alle 100 prosenttia.") Fysiikka kunnossa: sisäenergia kasvaa, energiaa siirtyy lämpönä ympäristöön, ei "muutu lämmöksi" | Rakenna dia kuuteen reveal-askeleeseen (kuten ehdotus) tai kahdelle diaksi; otsikko "Näin tekoälyä voi käyttää"; lisää "Oppilas ei keskustele tekoälyn kanssa Ruukkilabrassa" | S, K, Ä, T, P | **1** |
| 9 | FLARE2 Padlet | "noin 40 luokkahuonetoteutusta" ilman lähdettä; ulkoinen Padlet | Lähde tai "noin"; offline-varakuva | S, Ä | 2 |
| 10 | Sama periaate rakentaa Ruukkilabraa | EN "One learning material, three language forms."; lisättävä rajaus (ei tekoälyä oppilaalle, ei keskitettyä tallennusta); vaikuttavuutta ei arvioitu | Korjaa EN; lisää rajaus ja "ei empiirisesti arvioitu" | S, Ä | 1 |
| 11 | Hollo-sitaatti + yhteystiedot | LinkedIn-linkki ja sähköposti dialla (esittäjän omat); ok | Säilytä; QR-lopetus (E-sisalto-2) | S | 3 |
| 12 | Lähteet (266 sanaa) | Pitkä; ok lähdedialle | Ryhmittele | – | 3 |

## B4. Reflektoiva opetus tekoälyn aikakaudella (`reflective-education-in-the-ai-era.html`, 28 diaa, 17 reveal-ryhmää; pisin esitys)

Esityksessä on 28 diaa ja 3 kestoreittiä halutaan samoista dioista (ehdotus alla): **15 min** = 1, 2, 5, 7, 9, 13, 18, 19, 22, 23, 25, 26, 27; **30 min** = +3, 4, 6, 8, 10, 12, 14, 15, 16, 17, 20, 21; **60–90 min** = kaikki + liitteet. Reittimerkintä `data-route="15 30 60"` diaan (D-osa).

| Dia | Nykyinen tarkoitus | Ongelma | Ehdotus | Tarvitaan | Pri |
|---|---|---|---|---|---|
| 1 | Otsikko (sauna-kuva) | Otsikon alaotsikko "(Laurin taistelu kognitiivista laiskuutta vastaan)" epämuodollinen konferenssiyleisölle | EN: harkitse "(a teacher’s case against cognitive laziness)"; konkreettinen ongelma jo tässä (ks. dia 2) | S, Ä | 3 |
| **2** | Tekoäly koulussa | **Vahvistettu:** "Muista, että kaikkea tekoälylle annettua voidaan käyttää tekoälyn kouluttamiseen!" liian laaja ja sekoittaa mallin koulutuksen, säilytyksen, ihmisen tekemän tarkistuksen, keskusteluhistorian, ladattujen tiedostojen ja väliaikaisen kontekstin sekä henkilö- ja organisaatiotilit. Tarkistus (anthropic.com luettu; OpenAI, Google, Microsoft vain hakuyhteenvedot, ei luettu virallisia sivuja) | Korvaava teksti (46 sanaa fi / 48 en, tekoaly.md osa A) + puhujan muistiinpano; **tarkista tarjoajaehdot ennen julkaisua** ja päivämäärä näkyviin | S, Ä, P | **1** |
| 3 | Tekoäly suomalaisessa koulussa | "Opetushallitus julkaisi **kesällä 2025**" epätarkka: valtioneuvosto: suositukset 31.3.2025 (haku) | "vuonna 2025"; linkki tarkistettava; fontti 10,2 px mobiilissa | S, Ä | 2 |
| 4 | Esimerkkejä opettajan tekoälyn käytöstä | 6 riviä; ok | – | – | 3 |
| 5 | Arviointi ohjaa oppimista | Sama ylisana kuin FLAREssa ("enemmän kuin mikään muu tekijä") | Pehmennä kuten FLARE dia 2 | S, Ä | 2 |
| 6 | Itsearviointitaitojen tukeminen | Pitkä lainaus (Halinen ym. 2016, mukaillen); lähteen sivunumero varmistamatta | Tiivistä | S | 3 |
| 7 | Ohjattu itsearviointi: valintoja | ok | – | – | 3 |
| 8 | Ohjeita itsearviointiin | 92 sanaa, 7 kohtaa; liian tiheä | Max 4 kohtaa dialla, loput muistiinpanoihin/lukutilaan | S | 2 |
| 9 | Dunning–Kruger | "Tyhmyyden vuori" -käyrä ei ole Kruger & Dunningin (1999) tulos (dia sanoo "suosittu kuvaus", hyvä). Puuttuu kritiikki (tilastollinen artefakti; Gignac & Zajenkowski 2020, *Intelligence* 80, 101449: kiistelty) | Lisää: "Käyrä on suosittu havainnollistus, ei tutkimustulos. Itsearviointi ei ole objektiivinen osaamistodiste." | S, Ä, P | 1 |
| 10 | Tavoiteoppiminen | Käyrä (Bloom 2 sigma) ilman lukuja; ok | Lisää "yksilöopetus + tavoiteoppiminen" selitys | S | 2 |
| 11 | Tavanomainen opetus vs. yksilöopetus | Bloom 1984 -lainaukset 20 % / 80 % **ei varmistettu** sanatarkasti. Dia ei kerro, että tulos perustuu kahteen väitöstutkimukseen ja että tutorointi oli yhdistetty tavoiteoppimiseen; myöhemmissä katsauksissa vaikutus ≈ 0,4 SD (Nickow ym. 2020, kasvatustiede.md) | Tarkista lainaus alkuperäisestä (doi 10.3102/0013189X013006004); lisää rajaus | S, Ä, P | 1 |
| 12 | ZPD | "Vygotsky, 1930" vs lähdeluettelon 1978; scaffolding on Wood, Bruner & Ross (1976), ei Vygotsky; Wood ym. puuttuu luettelosta | Korjaa vuosi ja lisää lähde | S, Ä | 2 |
| **13** | Itsemääräämisteoria | **Vahvistettu:** kolme tarvetta on esitetty hybridinä: "Autonomia · Kyvykkyys (pätevyys) · Merkitys (yhteenkuuluvuus)". Deci & Ryan (2000): autonomy, competence, relatedness. Pink (*Drive*, 2009): autonomy, mastery, purpose. Dia yhdistää "purpose"-sanan "relatednessiin". Pink-lähde on YouTube-video | Poista Pink diasta tai erota selvästi: "Deci & Ryan: autonomia, kyvykkyys, yhteenkuuluvuus. (Pink 2009: autonomia, taituruus, tarkoitus: eri malli.)"; kasvatustiede.md sisältää valmiin fi/en-tekstin | S, Ä, P | **1** |
| 14 | Bloomin taksonomia | Dia käyttää Anderson & Krathwohlin (2001) revisiota; lähde verkkosivu; alkuperäinen Bloom ym. 1956 puuttuu | Lähteet kuntoon | S | 2 |
| 15 | Käytänteitä omilla opintojaksoillani (4 askelta) | 68 sanaa + kuva; ok | Yhdistä dioihin 16–17 käytännön osaksi | – | 3 |
| 16 | Tavoiteoppiminen + itsearviointi | Kuvakaavio ok | – | – | 3 |
| 17 | Itsearvioinnin kehittäminen (taulukko, 5 askelta) | **390 px:** `table.heat` (345 > 315 px) vaakavieritys; mitattu leikkautuminen; pyyhkäisykonflikti | Mobiilissa lukutilaan; pyyhkäisysuoja | V, moottori | 2 |
| **18** | Tekoälymalli ja tekoälyagentti | **Vahvistettu (tekoaly.md osa B):** "Tekoälyagentti: rakennettu 'ydinaivojen' päälle lisäkyvyin: muisti, tavoitteet, työkalut" ei vastaa Anthropicin määritelmää ("systems where LLMs dynamically direct their own processes and tool usage"); kuvassa "ChatGPT / Gemini" agenttipuolella; ei erottele kielimallia, ympäröivää sovellusta (keskusteluhistoria, ladatut tiedostot, muisti), hakua (retrieval) ja agenttiarkkitehtuuria; "GPT-5" vanhenee | Kolme tasoa: **kielimalli** (painot eivät muutu käytössä), **sovellus** (historia, tiedostot, joskus muisti ja haku), **agentti** (malli ohjaa silmukkaa ja työkaluja). Materiaali joko luetaan kokonaan kehotteen osana tai sovellus hakee relevantit kohdat; **ei kouluta mallia**. Päiväys "tilanne 12/2026" tuotenimille | S, K, Ä, T, P | **1** |
| 19–21 | Esimerkkikehote (3 diaa) | Englanninkielinen kehote fi-versiossakin (tarkoituksellinen: kehote on englanniksi); "Syöteparametrit/Parameters" tarkoittaa syötekenttiä, ei mallin parametreja | "Syötekentät" / "Input fields (template variables)" | Ä | 2 |
| 22 | Kehote omana GPT:nä | "GPT" tarkoittaa tässä vain ChatGPT:n custom GPT:tä; hakutulos väittää custom GPT:iden poistuvan Enterprise-työtiloissa 11.12.2026 (ei luettu viralliselta sivulta) → **linkki voi olla kuollut**; kolmas osapuoli, tili vaaditaan, kaupallinen riippuvuus | Tarkista linkki; yleistä "mukautettu avustaja (esim. ChatGPT:n GPT, Gemini Gem, Claude Project)"; varaa Docs-kehote | S, Ä | 1 |
| 23 | Mitä GPT palauttaa (219 sanaa) | Liian tiheä: kolme osaa kahdesta tulosteesta; ei kerro että tuloste vaihtelee ajosta toiseen | **Yksi esimerkki kerrallaan** ja polku: tavoite → tekoälyn luonnos → ihmisen arviointi → parannettu itsearviointilause → näyttö ymmärryksestä → seuraava aktiviteetti (kuusi askelta, yksi lause kullakin). Lisää "esimerkkiajo; uusi ajo antaa eri sanamuodot" | S, K, Ä, P | **1** |
| 24 | Kokeile (Google Forms -linkki, 5 sanaa) | Ulkoinen kolmannen osapuolen lomake; ei offline; tietosuoja: "Google Forms ei ole Ruukkilabran palvelu" | Merkitse; QR ja varalinkki | S | 2 |
| 25 | Osaamistavoitteista itsearviointiväittämiksi (taulukot, 131 sanaa) | Kaksi taulukkoa; "Einstein … sai Nobelin palkinnon vuonna 1921" (tarkemmin: vuoden 1921 palkinto myönnettiin 1922); mobiilissa 398 > 315 px vaakavieritys | "vuoden 1921 fysiikan Nobelin palkinnon"; yksi esimerkki kerrallaan kuten dia 23 | S, Ä, T, V | 1 |
| 26 | Sama periaate rakentaa Ruukkilabraa | EN-laatu; lisättävä "sivustolla ei ole tekoälyä, joka vastaa oppilaalle, eikä oppilastietoja tallenneta" | kuten FLARE dia 10 | S, Ä | 1 |
| 27 | Päätösviesti (kognitiivinen laiskuus) | 24 sanaa tekstiseinä ilman otsikkoa | Portfolio-lopetus | S | 2 |
| 28 | Lähteet (293 sanaa) | Pitkä; lähteitä puuttuu (Wood ym. 1976; Bloom ym. 1956; Deci & Ryan 2000 -linkki); Hollo-sitaatti ja Halinen ym. 2016 varmistamatta | Täydennä | S | 2 |

## B5. Funktio, LLM, agentit ja harness (`tekoalyagentit.html`, 18 diaa, **78 reveal-askelta**)

Mittaus (kalvot.js-moottorin lähteestä ja selaimella): 18 diaa, 78 reveal-ryhmää, eteenpäin-toimintoja 78 + 17 diasiirtymää = **95**; dia 12 vaatii **10** painallusta (1 + 9 askelta: kymmenen osaa).
Tavoite: reveal-askeleita 30–50 % vähemmän (78 → 39–55): ryhmittele toisiinsa kuuluvat askeleet samaan `data-f`-arvoon.

| Dia | Nykyinen tarkoitus | Askelia | Ongelma | Ehdotus (askelta ehd.) | Tarvitaan | Pri |
|---|---|---|---|---|---|---|
| 1 | Otsikko | 4 | Neljä osaa paljastetaan erikseen | 1 (kaikki neljä kerralla) | S | 3 |
| 2 | Kartta | 5 | 5 askelta karttalle | 2 | – | 3 |
| 3 | Taksimittari = funktio | 4 | Säilytä (teacher: taksimittari ja kuitti säilytetään) | 3 | – | 3 |
| 4 | Kuitit: pienimmän neliösumman suora | 4 | Säilytä; pisteet yksi kerrallaan animaatio | 3 | – | 3 |
| 5 | Parametrit | 2 | ok | 2 | – | 3 |
| 6 | Kielimalli = funktio tekstistä tekstiin | 1 | "Funktio tekstistä tekstiin" yleistys: nykymallit usein multimodaalisia; satunnaisuus riippuu otannasta | Lisää "(myös kuvia ja ääntä)" | S, Ä | 2 |
| 7 | Yksi kutsu, yksi vastaus | 4 | 4 → 2 | 2 | – | 3 |
| 8 | Funktiokutsu | 4 | Lähde Toolformer ei ole sama kuin tarjoajien function calling; URL:t puuttuvat | Lisää URL:t | S | 3 |
| 9 | Luonnollinen kieli | 5 | 5 → 3 | 3 | – | 3 |
| 10 | Turingin koneesta agenttiin | 2 | ok | 2 | – | 3 |
| 11 | Työnkulku | 4 | 4 → 3; huomio: Ngin "translation agent" on Anthropicin jaossa työnkulku | 3 + muistiinpano | S | 3 |
| **12** | **Agentti: malli valitsee askeleet** | **10** | **Vahvistettu: 10 painallusta yhdellä dialla; seitsemän vaihetta + 3 lausetta**. Ruukkilabra-esimerkki (kehitystyöstä): tehtävä hyväksyy vastauksen kilogrammoina vaikka odotettiin metrejä → **vaiheet 1–8** (`erottele havainnollinen esimerkki dokumentoidusta tapahtumasta`) | 5 askelta: (1) virheraportti, (2) etsii+lukee, (3) muokkaa+testit epäonnistuvat, (4) korjaa+testit läpi, (5) ihmisen tarkistus. Esimerkin tyyppi merkitään: "havainnollinen" tai "dokumentoitu: PR #…" | S, K, P | **1** |
| 13 | Agentit pystyvät yhä pidempiin tehtäviin (METR) | 4 | **Vanhentunut:** METR 2019–2025 ~7 kk kaksinkertaistuminen oikein kyseiselle jaksolle; uudemmat mittaukset (hakutulos) nopeampia; puuttuu rajaus (50 %:n onnistumisraja, ohjelmointi- ja tutkimustehtävät) | fi/en teksti tekoaly.md osa D; päivitä luvut METR:n sivuilta (ei voitu lukea: verkko estetty) | S, Ä | 1 |
| 14 | Harness | 7 | **Ristiriita diaan 17:** dia 14: työkalut+silmukka harnessissa; dia 17: ne ovat agentin osia. "Malli ehdottaa siirrot. Harness tekee kaiken muun." liian laaja. Termi "harness" ei ole vakiintunut standarditermi (scaffold, runtime) | Yksi määritelmä molempiin: "Agentti: malli, joka päättää askeleet. Harness: kaikki mallin ulkopuolella, myös työkalut ja silmukka, sekä muisti, rajat, tarkistukset ja ihmisen hyväksyntä." 7 → 4 | S, Ä, P | 1 |
| 15 | Kun agentti voi vaikuttaa maailmaan | 5 | ok (keksitty esimerkki merkitty) | 5 → 3 | – | 3 |
| 16 | Simuloitu päätös | 4 | ok | 4 → 3 | – | 3 |
| 17 | Yhtälö | 5 | Katso dia 14 | 5 → 3 | S, Ä | 1 |
| 18 | Pohdittavaa | 4 | 4 → 2 | 2 | – | 3 |

Yhteensä ehdotettu: ≈ 47 askelta (≈ −40 %). Uusi askelmäärä tarkistetaan selaimessa muutoksen jälkeen (E-testaus).

## B6. Kehitystyön organisointi (`kehitystyon-organisointi.html`, oma animaatiomoottori, **10 skeneä**, ei dioja)

Skenejärjestys (kertomajärjestys): 1 Koko kuva · 10 Opettajan työ · 5 Koordinaattori ja työntekijät · 2 Jono ohjaa työtä · 4 Yksi työ: kirjoita, arvioi, paranna · 3 Agentti on kielimalli harnessin sisällä · 7 Opettajan huomautuksesta tulee sääntö · 8 Skillit · 6 Yhdistäminen ja main · 9 Mitä tämä ei ratkaise.

| Skene | Tarkoitus | Ongelma | Ehdotus | Tarvitaan | Pri |
|---|---|---|---|---|---|
| Rakenne yleensä | Zoomattava animaatio | **Vahvistettu 390 px:llä:** `svg#sv` `min-width:680 px`, viewBox 960×540, näkymä 358 px (rullaa vaakasuunnassa; skaala 0,708; pienin teksti 10,6 px). 1280 px:llä skaala 1,09 (pienin 16,3 px). Ei skenekohtaisia osoitteita (`#n` ei vaikuta), kieli ei näy osoitteessa (`?lang` luetaan vain latauksessa, toggle ei päivitä URL:ia), kieli tallennetaan `localStorage 'rl-lang'` ja luetaan selaimen kielestä (poikkeaa kalvot.js:stä, joka ei tallenna mitään). Ei lukutilaa; animaatiota ei voi lukea | Mobiilissa yksinkertaistettu yleisnäkymä + skenelista; staattinen koko arkkitehtuurikaavio; skenelinkit `#scene-n`; kielen säilyminen; sijaintiilmaisin | S, K, V, moottori | 1 |
| 1 Koko kuva | Yleiskuva | Tiheä SVG; mobiilissa pieni | Staattinen yleiskuva + laajennettava | K, V | 2 |
| 5 Koordinaattori ja työntekijät | Rooli | – | Yksi konkreettinen tehtävä läpi järjestelmän: "FY4-oppitunnin luominen" 13 vaihetta (**erottele: toteutettu / havainnollinen / tulevaisuus**) | S, K, Ä, P | 1 |
| 4 Yksi työ | Kirjoita–arvioi–paranna | Esimerkki, jossa arvioija hylkää ehdotuksen, puuttuu | Lisää hylkäysesimerkki (dokumentoitu tai havainnollinen, merkitty) | S, K, P | 1 |
| 6 Yhdistäminen | Main-haara | "merged into main: 0" -laskuri on esimerkkiajo; skene 5:n luvut tarkistamatta (113 lukua, 97 luvun kirjanpito, mediaani 2 kierrosta) | Tarkista dokumentista tai merkitse | S, T | 2 |
| Muut skenet | – | Esimerkki ja todellinen on jo erotettu englanninkielisessä tekstissä ("The run in scene 5 is an example. The queue items … are real"); "ehdotus: ei vielä repossa" merkitty oikein | Säilytä erottelu; lisää sanasto (agentti, harness, skill, PR, CI) | S | 3 |

## B7. Kiviruukin lukion painotus (`kiviruukin-lukion-painotus.html`, 11 diaa, 19 reveal-ryhmää; yksi iframe dialla 11)

| Dia | Nykyinen tarkoitus | Ongelma | Ehdotus | Tarvitaan | Pri |
|---|---|---|---|---|---|
| 1 | Otsikko: Tiede, teknologia ja yrittäjyys | Esitys opinto-ohjaajille 2.10.2026 (päivätty) | Päivämäärä pois tai "esitys opinto-ohjaajille" ilman päivää | S | 3 |
| 2 | Painotus (3 askelta) | ok | – | – | 3 |
| 3 | Kaksi polkua | ok | – | – | 3 |
| 4 | Ideasta käytäntöön | 11 sanaa; hyvä | – | – | 3 |
| 5 | Mitä opiskelija voisi tehdä? (sisäilma) | Sisäilma-esimerkki on vain tässä dialla (3 askelta: tutki, rakenna, esittele) ja 5 kuvaa | **Sisäilma läpi koko esityksen 10 vaiheessa** (vain hyväksytyt aidot kuvat; ei keksittyjä projekteja eikä kumppaneita) | S, K, P | 2 |
| 6 | Ahjo | ok | – | – | 3 |
| 7 | Kivijalka (toteutuneet opintojaksot) | Luettelo; ok | – | – | 3 |
| 8 | Kipinät kohtaavat (tulevia opintojaksoja) | Luettelo *tulevista*; erottelu toteutunut/tuleva on jo | Säilytä erottelu; | – | 3 |
| 9 | Lähialueen innovaatioekosysteemi | **106 sanaa ja SVG:ssä pienin teksti 11,3 px (1280); mobiilissa 884 > 315 px vaakavieritys; kaavio on kokonaan projisoituna lukukelvoton** | Poimi **2–3 organisaatiota** diaan; koko kaavio laajennettavaksi liitteeksi (lukutila, zoomattava kuva) | S, K, V | 1 |
| 10 | Kiviruukin kylä (4 ryhmää: kumppanit, haasteet, esittele, yhteisö) | 10 sanaa + 4 kuvaa; "Kumppanit" luettelee organisaatioita (Cleantech Garden, VTT, Helsingin yliopisto, Aalto) — onko jokainen todellinen kumppanuus vai vain alueen toimija? | Rajaa: "alueen toimijoita", ellei sopimus ole todennettu (ei keksittyjä kumppanuuksia) | S, Ä, P | 1 |
| 11 | Kysymyksiä? (3 askelta, iframe) | iframe: sivulla `data-src`; ei otsikkoa (title)? (tarkista) ja kolmatta osapuolta? (frontend.md) | Tarkista iframe; portfolio-lopetus | S, V | 2 |

---

## B8. Yhteenveto: priorisoidut dia-korjaukset (Pri 1)

1. **Pedagogiikka dia 5**: vastaus paljastuu ennen ennustetta; uusi yhden oppilaan polku.
2. **Kielitietoinen dia 7**: vaakavieritys vie diaa (moottori + sisältö); **dia 12**: heiluri (tahallinen vai ei: päätös); dia 16 EN-kieli.
3. **FLARE dia 4 ja 8**: itsearviointi ei ole todiste; vedenkeitinpolku; toteutettu/idea-erottelu; dia 10 rajaus.
4. **Reflective dia 2, 9, 11, 13, 18, 22, 23, 25, 26**: tietosuojaväite, DK-kritiikki, Bloom-rajaus, SDT vs Pink, malli/sovellus/agentti, linkki, yksi esimerkki kerrallaan, rajaus.
5. **Tekoälyagentit dia 12, 13, 14, 17**: 10 askelta, vanhentunut METR, harness-ristiriita.
6. **Kehitystyö**: mobiili (680 px), skeneosoitteet, FY4-tehtävä, hylkäysesimerkki.
7. **Kiviruukki dia 9, 10**: ekosysteemikaavio liitteeksi; kumppanit ≠ alueen toimijat.
