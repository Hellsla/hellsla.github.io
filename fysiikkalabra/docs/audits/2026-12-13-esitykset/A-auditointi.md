# A. Auditointi

**Tila: valmis.** Menetelmä: lähdekoodin luku (kalvot.js, kalvot.css, kolme moottoria), selainmittaus Playwrightilla (Chromium; 6 kalvot-esitystä ja pedagogiikkaesitys × fi/en × 1280×720, 1920×1080, 390×844; jokainen dia ja reveal-tila; kehitystyön animaatio erikseen), viisi riippumatonta katselmointia (`katselmoinnit/`: tiede, tekoäly, kasvatustiede, kieli, front-end) ja diojen tekstien läpilukeminen. Kontaktilehdet: `kontaktilehdet/`. Rajaukset: ei laitetestiä (iOS, Android, ruudunlukija); ei aitoa julkaistua `ruukkilab.fi`-versiota, vaan repon lähteet tarjoiltuna rakennetun sivuston rakenteella (`esitykset/`, `vendor/`, `brand/`); verkkoyhteys rajoitti viralliset tarjoajadokumentit (ks. A.9).

## A.1 Vahvuudet

- **Staattinen, offline-ystävällinen, ei seurantaa.** Viisi esitystä jakaa yhden pienen moottorin (`kalvot.js` 8,4 kB, ei riippuvuuksia, ei tallennusta); pyyntöjä ei lähde mihinkään (selainmittaus: 0 virheellistä pyyntöä 12 sivulla fi/en).
- **Kaksikielisyys on rakenteessa:** `<l-t lang>`-parit, kielen vaihto säilyttää dian ja reveal-tilan (vahvistettu, A.3), linkit kantavat kielen mukanaan.
- **Visuaalinen identiteetti yhtenäinen** (Fraunces + Plus Jakarta Sans, kerma, vihreä/oranssi, väripalkki), 16:9-näyttämö skaalautuu leveyden mukaan, mobiilissa kortit, tulostus yksi dia per sivu (kalvot.css:326).
- **Lähdemerkinnät, erottelu keksityn ja todellisen välillä** ovat parhaimmillaan hyviä: tekoalyagentit-esitys merkitsee jokaisen esimerkin ("keksittyjä", "havainnollinen"), lähteet alaviitteissä; kehitystyö erottaa esimerkkiajon todellisista jonon rivestä ja sanoo avoimesti jaetut sokeat pisteet.
- **Ei hävinneitä resursseja:** kaikki paikalliset `src`/`href` olemassa (tarkistettu), ei ulkoisia ladattavia resursseja.
- **Piilotetun sisällön fokusongelma ei ole nyt toteutunut:** yhdessäkään esityksessä ei ole painiketta, kenttää tai linkkiä reveal-elementin sisällä (selainmittaus: 0 `hiddenFocus`-osumaa kaikissa mitatuissa dia- ja reveal-tiloissa). Rakenne on silti latentti (A.6).
- **Esitykset tekevät rehellisiä rajauksia:** kehitystyö: "No AI answering on the page", "No logins, no tracking"; pedagogiikka: "mitään ei tallenneta Ruukkilabraan", lähteet merkitty "vastaavat tai muistuttavat, eivät johdettu".

## A.2 Heikkoudet (tiivistys)

1. **Kolme eri moottoria** (kalvot.js; pedagogiikka inline-skripti; kehitystyön animaatiomoottori) toistavat samaa logiikkaa kolmella tavalla ja käyttäytyvät eri tavoin (näppäimet, kieli, hash, tulostus, mobiilirajat 760 / 820 / 700 px).
2. **Mobiilin pyyhkäisykonflikti** viidellä dialla neljässä esityksessä.
3. **Ei lukutilaa, ei dia-yleiskatsausta, ei puhujan näkymää** (muistiinpanoja vain yhdessä esityksessä).
4. **Tiheät diat ja liian monta reveal-askelta** (tekoalyagentit: 78; useita yli 50 sanan diaa).
5. **Ei testejä, ei CI-katettavuutta** (`ci_scope.py` luokittelee esitykset "jaetuksi kaikille sivuille" mutta ei testaa yhtään esitystä).
6. **Käsin pidetty katalogi** ilman diamäärää, esikatselua, kestoa, kieliä tai päivitysaikaa.
7. **Sisällölliset vanhentumat ja liian laajat väitteet** (A.5).
8. **Englanti on osin käännösenglantia** ja amerikkalais-/brittikirjoitus sekaisin (A.7).

## A.3 Vahvistetut tekniset ongelmat ja tarkistetut havainnot (toimeksiannon kohdat 1–10)

| # | Väite | Tulos | Todiste |
|---|---|---|---|
| 1 | Paluu englanninkielisestä esityksestä avaa suomenkielisen katalogin | **Ei toistunut** tavallisella reitillä: kun esitys avataan osoitteella `?lang=en` (katalogin linkit tekevät niin), jokaisen seitsemän esityksen "Esitykset"-linkki on `index.html?lang=en` ja avaa englanninkielisen katalogin (selaintesti, 7/7). **Mutta:** (a) esitys, joka avataan ilman `?lang`-parametria (suora linkki, hakukone, jaettu URL), on suomeksi, vaikka selaimen kieli olisi englanti, paitsi kehitystyö, joka lukee `localStorage 'rl-lang'`-arvon ja selaimen kielen. Käyttäytyminen on epäjohdonmukainen. (b) kehitystyön kielenvaihto ei päivitä osoitetta (`?lang` pysyy latausarvossa), joten jaettu tai uudelleenladattu URL palauttaa väärän kielen; (c) pedagogiikkaesityksen kielenvaihto lataa sivun uudelleen (reveal-tila nollautuu); (d) esitysten "Ruukkilabra"-etusivulinkit (`../index.html`, `../tietoa.html`) ovat kielen mukaan `../en/…` vain osassa. **Johtopäätös:** vaaditun havainnon alkuperäinen muoto ei toistu; kielen jatkuvuus on silti korjattava yhdellä tavalla kaikkiin (E-moottori-3) | `lang.js`-ajo, `katselmoinnit/frontend.md` luku 1 |
| 2 | Kielen ja dian säilyminen kielenvaihdossa; deep linkit `?lang=en#5` | **kalvot.js: säilyy** (dia, reveal-askeleet, URL päivittyy `?lang=…#n`). `?lang=en#5` avaa englanniksi diaan 5 kaikissa kalvot-esityksissä. **Pedagogiikka:** dia säilyy hashissa mutta alivaiheet nollautuvat (sivu latautuu uudelleen). **Kehitystyö:** ei skene-osoitteita (`#5` ei tee mitään), kielenvaihto aloittaa nykyisen skenen alusta, kieltä ei kirjata osoitteeseen | selaintesti; frontend.md luku 1 |
| 3 | Kielitietoinen dia 7: vaakavieritettävä taulukko vie esitystä eteenpäin mobiilissa | **Vahvistettu mitaten.** 390 px, kosketuseleet: `div.scroll` (scrollWidth 563 > 315 px, `touch-action: auto`); 200 px pyyhkäisy vasemmalle taulukon päällä vaihtoi diaan 8, taulukko ei ehtinyt vieriä. Sama mekanismi (87.1:n testillä mitattu, `test_esitykset.py`): kiviruukin dia 9, reflective dia 17 ja 25, flare dia 5 (kielitietoisen dia 5:n taulukko ei vierittynyt 390 px:llä; 5 diaa, 4 esitystä); flaren ja reflectiven dialla pyyhkäisy näytti reveal-askeleen ennen kuin vaihtoi diaa. Syy: `kalvot.js:110–115` tarkistaa vain `touchstart/touchend`, ei kohteen vierityskontekstia | `swipe.js` (CDP `Input.dispatchTouchEvent`), kuva `kuvat/kielitietoinen-dia7-390.jpg` |
| 4 | Kehitystyö: ~680 px leveä grafiikka 356 px:n näkymässä 390 px:llä | **Vahvistettu, luku tarkennettu.** Kuvan `viewBox` on 960×540; **680 px on CSS:n `min-width`** (rivi 45). Mobiilissa SVG on 680 × 382 px, näkymä 358 px, näkyy ≈ 52 %, skaala 0,708, pienin teksti 10,6 px; oikean reunan 36 px on maskattu; nuolinäppäimet on varattu eteen/taakse eikä stagea voi vierittää näppäimillä (frontend.md 2b). 1280 px: skaala 1,09, pienin teksti 16,3 px | `k390.js`, `kuvat/kehitystyo-390.jpg` |
| 5 | Funktio/LLM/agentit/harness: 18 diaa, 78 reveal-askelta, 95 eteenpäin-toimintoa, dia 12 vaatii kymmenen | **Vahvistettu täsmälleen** (selain + lähdekoodi, riippumattomasti): 18 diaa; 78 reveal-ryhmää (86 `.f`-elementtiä); 78 + 17 = 95; dia 12: 10. Askelia/dia: 4,5,4,4,2,1,4,4,5,2,4,**10**,4,7,5,4,5,4 | `struct.js`; frontend.md 2c |
| 6 | Pedagoginen idea dia 5: kuvakaappaus näyttää Jupiterin 248 N ennen ennustusta | **Vahvistettu kuvakaappauksella:** askeleen 1 (*Ennusta*) kuvassa on pylväskaavio, jossa Jupiter 248 N näkyy ennen kuin kukaan on ennustanut; kuvateksti sanoo kuvan olevan "Maa, massa 10 kg". Luvut yhtenevät `lessons/FY3/fy3-1/sim.js`:n kanssa (g Jupiterilla 24,8 m/s²) | `kuvat/pedagogiikka-dia5-askel1-1280.jpg` |
| 7 | Kielitietoinen dia 12 (heiluri) | **Vahvistettu laskentavirhe** vastauksessa 1 ja yksikkövirhe vastauksessa 2 (A.4). **Tarkoituksellisuutta ei voi päätellä lähteistä**: dia on "erilaisten vastausten vertailu", dian 13 oppilastöissä virheet on säilytetty ja korostettu, mutta dian 12 papereita ei ole merkitty oppilastöiksi eikä korostettu. Päätös opettajalle (README, päätös 1); suositus: merkitse oppilastöiksi ja lisää korjattu rivi ja keskustelukysymys | `katselmoinnit/tiede.md` |
| 8 | Reflective dia 2, 13, 18 | **Vahvistettu kaikki kolme** (A.5) | `katselmoinnit/tekoaly.md`, `kasvatustiede.md` |
| 9 | FLARE: dian 4 energiansiirtoesimerkki palaa dialla 8 | **Vahvistettu puute:** dia 4 sisältää energiatavoitteet ("Tunnistaa energian siirtymisketjuja…") mutta dia 8 kuvaa tekoälyn käytön yleisellä tasolla ilman esimerkkiä; "itsearviointi ei ole objektiivinen osaamistodiste" -lause puuttuu kaikista kuudesta esityksestä. Valmis kuuden askeleen vedenkeitinpolku fi/en on `katselmoinnit/kasvatustiede.md` kohdassa 3 ja B3-taulukossa | – |
| 10 | Englannin laatu ("One learning material, three language forms.") | **Vahvistettu:** lause on kolmessa esityksessä (flare 10, kielitietoinen 16, reflective 26); lisäksi useita muita Major- ja Minor-löydöksiä (A.7) | `katselmoinnit/kieli.md` |

## A.4 Tieteelliset ja matemaattiset korjaukset

Riippumaton tiedekatselmointi (laski kaikki luvut itse Pythonilla): **vain kielitietoisen dia 12 vaatii korjauksen**, kaikki muut luvut ovat oikein.

- **Dia 12, vastaus 1:** välivaiheesta puuttuu neliö (`T/4π² = l/g`, oikein `T²/(4π²) = l/g`); tulos "0,9993621… m ≈ 999,36 mm", oikein **l = gT²/(4π²) = 9,806 65 m/s² · (2,0 s)² / (4π²) = 0,993 621… m ≈ 0,99 m** (kaksi merkitsevää numeroa, koska T = 2,0 s). Arvolla g = 9,81 m/s² tulos 0,993 98 m, sekin ≈ 0,99 m.
- **Vastaus 2:** "(2.0)² s" (yksikkö s ei neliössä, yksiköt eivät supistu metreiksi); desimaalipiste ja -pilkku sekaisin; "T = 2 s" ja "≈ 1 m" liian vähän merkitseviä numeroita; lopputulos 0,993621… m on oikein.
- **En-versio:** oppilaspapereissa desimaalipilkku, muu en-teksti pisteellä.
- **Muita korjauksia:** reflective dia 25 "Einstein … sai Nobelin palkinnon vuonna 1921" → "sai vuoden 1921 Nobelin fysiikanpalkinnon" (palkinto myönnettiin 1922); reflective en dia 25 "work done in the photoelectric effect" → *work function* (suomi oikein: irrotustyö).
- **Oikein (ei korjattavaa):** jääpuikko √(2·9,81·22) ≈ 20,8 → 21 m/s; mehupurkit 2,6 nN; Jupiter 10 kg → 248 N (24,8/9,81 ≈ 2,5); taksimittari 2·5 + 5 = 15 €; todennäköisyydet 38+20+12+30 = 100 %; äänestys 11+2+3 = 16. Sanaa "lämmöksi" ei esiinny; FY2-taulukon "lämpöenergia" on sallittu MAOL-termi.
- **Tiedekatselmointi korjauksen jälkeen:** tarvitaan dialle 12 (fi+en) ja FLAREn uudelle vedenkeitinpolulle; muille ei.

## A.5 Sisällölliset korjaukset (tekoäly, kasvatustiede)

(Täydet taulukot ja ehdotetut tekstit: `katselmoinnit/tekoaly.md`, `kasvatustiede.md`.)

- **Reflective dia 2** (tietosuoja): "kaikkea tekoälylle annettua voidaan käyttää kouluttamiseen" liian laaja; erottele **mallin koulutus**, **säilytys**, **ihmisen tekemä tarkistus**, **keskusteluhistoria**, **ladattujen tiedostojen säilytys**, **väliaikainen konteksti** ja **henkilötilit vs. organisaatio-/koulutustilit/API**. Anthropicin kuluttajaehtojen ilmoitus luettu suoraan; OpenAI, Google ja Microsoft **vain hakuyhteenvedoista (sivuja ei voitu avata)**: varmistettava ennen julkaisua; ehdotettu korvaava teksti 46 / 48 sanaa. Ehdot muuttuvat; diaan päiväys.
- **Reflective dia 13** (SDT vs Pink): Deci & Ryanin (2000) itsemääräämisteorian tarpeet ovat autonomy, competence, relatedness; Pinkin *Drive* (2009) on autonomy, mastery, purpose. Dia yhdistää ne ("Mastery (competence)", "Purpose (relatedness)"); lähteenä YouTube-video.
- **Reflective dia 18** (malli/sovellus/agentti): agentti ei ole "malli + muisti + työkalut" vaan järjestelmä, jossa malli ohjaa itse prosessinsa ja työkalunkäyttönsä (Anthropic, *Building effective agents*, luettu); muisti, haku (retrieval) ja ladatut dokumentit kuuluvat **sovellukseen** kielimallin ympärillä; materiaali joko luetaan kokonaan kehotteen osana tai haetaan osina; ei kouluta mallia. "GPT-5" ja "ChatGPT/Gemini" vanhenevia nimiä: päiväys.
- **Reflective dia 9, 11, 12, 14**: Dunning–Kruger -käyrä ei ole alkuperäinen tulos ja kritiikki puuttuu; Bloomin 20 %/80 %-lainauksia ei voitu varmistaa; scaffolding on Wood, Bruner & Ross 1976, ei Vygotsky; Bloomin taksonomian revisio Anderson & Krathwohl 2001, alkuperäinen 1956 puuttuu.
- **Tekoalyagentit dia 13** (METR): oikein vuosille 2019–2025 mutta vanhentunut; rajaukset (50 %:n onnistumisraja, ohjelmointi- ja tutkimustehtävät) puuttuvat; uudemmat luvut vain hakuyhteenvedoista; **dia 14 vs 17**: harnessin ja agentin osat ristiriidassa; "malli ehdottaa siirrot, harness tekee kaiken muun" liian laaja; harness ei ole vakiintunut standarditermi.
- **FLARE**: "arviointi ohjaa oppimista enemmän kuin mikään muu tekijä" (myös reflective dia 5) liian vahva; "itseohjautuvuus kasvaa", "supertaito!" ylisanoja; luvut "yli 70 opettajaa", "yli 20 maata", "noin 40 toteutusta" ja "vuodesta 2016" ilman lähdettä; dia 8 sekoittaa toteutetun ja idean.
- **Rajaukset, jotka puuttuvat:** (a) *itsearviointi ei ole objektiivinen osaamistodiste*; (b) *Ruukkilabran vaikuttavuutta ei ole arvioitu empiirisesti* (mitään tulosta ei väitetä; sanotaan vain tämä); (c) *sivustolla ei ole tekoälyä, joka vastaa oppilaalle, eikä oppilastietoja tallenneta keskitetysti*. Mitään näistä vastaisia väitteitä ei löytynyt (tekoäly-katselmointi e), mutta FLAREn dia 8 voi lukea väärin.
- **Ruukkilabran omat ei-väitteet:** ei tilastoja, tuloksia, oppilasmääriä, kustannuksia, aikasäästöjä, tarkkuuksia, suosituksia eikä keksittyjä kumppanuuksia löytynyt Ruukkilabran omista väitteistä; Kiviruukki dia 10 "Kumppanit" vaatii rajauksen ("alueen toimijoita"), ellei kumppanuutta ole todennettu.

## A.6 Saavutettavuus (WCAG 2.2 AA)

Täysi taulukko: `katselmoinnit/frontend.md` luku 3. Keskeiset (KORKEA = estää käytön tai selvä AA-rikko):

| Kriteeri | Löydös | Vakavuus |
|---|---|---|
| 2.1.1 Näppäimistö, 1.4.4, 1.4.10 | Alle 760 px (myös 200 % zoom 1280 px:llä) Space, PageDown ja ↑/↓ on varattu dioille (`kalvot.js:102`), joten korkeaa korttia ei voi vierittää näppäimistöllä; kehitystyössä nuolet varattu | korkea |
| 2.1.1 / käytettävyys | Pyyhkäisy vaakavieritettävän alueen päällä vaihtaa dian; vieritettävä alue ei ole fokusoitavissa (`tabindex`, nimi puuttuvat); `table.t` display:block poistaa taulukkosemantiikan | korkea |
| 1.4.3 Kontrasti | `--hot` pieni teksti `--front`-taustalla 4,09:1; `.flow li::before` 4,28:1; valkoinen teksti `.lb`-taustalla 3,33:1 | keskitaso |
| 1.4.4 / luettavuus | Mitattu pieni teksti mobiilissa 390 px: 10–14 px (esim. tekoalyagentit 57 tilaa < 14 px; reflective 24; kielitietoinen 20); 1280 px:llä kielitietoisen dia 8 "22 m" 7 px | keskitaso |
| 2.2.2 Tauko, pysäytys, piilotus | tekoalyagentit: päättymättömät animaatiot ilman taukoa (>5 s); kehitystyö pulssi | keskitaso |
| 2.4.3 Fokus | Disabled-napiksi vaihtuva fokusoitu nappi menettää fokuksen; kehitystyö `blur()` koko näytön napissa; fokusta ei siirretä uuteen diaan | pieni |
| 4.1.2 / 1.3.1 | `aria-label` dian numerolaskurilla; dian nimi "Dia N" otsikon sijaan; pedagogiikassa koko dekki `aria-live` | pieni–keskitaso |
| 3.1.2 Kieli | kehitystyön SVG `aria-label` staattisesti suomeksi | pieni |
| 1.4.1 Väri | pedagogiikan heatmap: legenda ja title ok; ei taulukkovastinetta | pieni |
| Piilotettu sisältö ennen paljastusta | Nyt ei interaktiivisia elementtejä `.f`-sisällä (mitattu), mutta `.f` piilotetaan vain `opacity:0` (ei `visibility`/`inert`): latentti fokusloukku; **vaatimus** testissä: piilotettu sisältö ei saa saada fokusta | latentti |
| Reduced motion | Siirtymät pois kalvot.css:323; tekoalyagentit rajaa animaatiot `no-preference`-lohkoon; KT lukee asetuksen kerran | ok |
| Tulostus | kalvot: yksi dia / sivu; puuttuu `print-color-adjust`; pedagogiikka ja KT: ei tulostusta | pieni–keskitaso |

Ruudunlukijaa, kuvasuuntaa (orientation) ja koko näytön toimintaa laitteilla ei testattu; testisuunnitelmassa (D.7).

## A.7 Kieli ja kerronta

- **Englanti** (8 000 sanan katselmointi): brittiläinen oikeinkirjoitus on valittava (`lang/en.json` asettaa `en_GB`; sisällössä *colour, centre, practise*); reflective on amerikkalainen (*recognize, summarizing, modeling*). Kymmenen tärkeintä korjausta (esim. "One learning material, three language forms." → "The same physics in three language versions."; *supported Finnish* → *Plain Finnish (Selkeä suomi)*; *work done* → *work function*; reflective dia 27 päätösvirke sekava; *study unit* → *course*; reflective dia 1 *Generating self-assessment guidelines* → *Writing self-assessment statements with AI*) ovat `katselmoinnit/kieli.md` luvussa 11. Suomi: *DEADLINE* → *määräaika*, *Mitä jos* → *Entä jos*, *todiste* → *näyttö*.
- **Kerronta:** ruukkilabran, tekoalyagentit- ja flare-esitysten otsikot ovat viestejä; reflective ja kiviruukki lähes aiheotsikoita; ei yhtään esitystä, joka alkaisi konkreettisella ongelmalla tai yhden oppilaan tilanteesta (pedagogiikkaesityksen dia 5 on lähimpänä).
- **Tiheys:** yli 50 sanan diat (reveal mukaan): tekoalyagentit 17, reflective 3, 5, 8, 15, 19–21, kielitietoinen 2, 4, 10, 11, 16, pedagogiikka 5, 7, 9, 11, kiviruukki 2, 3, flare 10 (kielikatselmointi luku 9).
- **Yleisö:** esitykset on kirjoitettu eri yleisöille (opinto-ohjaajat, opettajat, kehittäjät, konferenssi); ei yhteistä "kenelle tämä on" -merkintää katalogissa.

## A.8 Yhteiset toiminnot: nykytila

| Toiminto | kalvot.js | pedagogiikka | kehitystyö |
|---|---|---|---|
| ← → PageUp/Down Space Home End F | kyllä | kyllä | → Space ←, F |
| ↓ ↑ (ylös/alas = eteen/taakse) | kyllä | ei | ei |
| Shift+nuolet, A, O, R, L, ?, Esc | ei | ei | ei |
| Modifier-suodatus (Ctrl/Alt/Meta) | kyllä (Shift ei) | **ei** (Ctrl+F, Alt+← sekoittuvat) | ei (Alt+← estetty) |
| Kosketus | pyyhkäisy | napit | napit |
| Koko näyttö | kyllä | kyllä | kyllä |
| Hash / deep link | `#N` | `#N` vain latauksessa | ei |
| Kieli | `?lang`, säilyy | `?lang`, lataa uudelleen | `?lang`, `localStorage`, selaimen kieli |
| Ajastin, näytä koko dia, yleiskatsaus, lukutila, muistiinpanonäkymä | ei | ei | ei |
| Tulostus | kyllä | ei | ei |

## A.9 Rajaukset ja varmistamatta jääneet asiat

- **Verkko:** vain anthropic.com-sivut luettiin suoraan. OpenAI, Google, Microsoft, METR, arXiv ja `web.mit.edu` olivat estettyjä; niiden osalta tulokset ovat hakuyhteenvetoja (merkitty "haku"). **Ei voitu varmistaa:** Bloomin (1984) sanatarkat lainaukset; METR:n uudemmat luvut; OpenAIn custom GPT -poistumisaikataulu; Googlen ja Microsoftin tämänhetkiset ehdot; arXiv-numerot (SkillsBench, Greshake ym.); Halinen ym. 2016, Brown & Harris 2014, Entwistle ym.; ASEF-verkoston luvut (70/20/40); LOPS-sivunumerot; Kiviruukki- ja kehitystyöluvut (113 lukua, 97 luvun kirjanpito) — vaaditaan tarkistus ennen julkaisua.
- **Laitteet:** kosketus mitattu emuloidulla kosketuksella (CDP); oikeaa Android/iOS-laitetta ja ruudunlukijaa ei käytetty.
- **Sivusto:** tarkistus tehtiin lähteistä rakennetun sivuston rakenteella; linkit `../tietoa.html`, `../en/…` viittaavat muuhun sivustoon eikä niitä tässä voitu avata.
- Auditointi **ei muuttanut yhtään esitystä** eikä julkaissut mitään.

## A.10 Lisähavainnot 87.1:n testistä (2026-12-14)

`scripts/test_esitykset.py` löysi kaksi asiaa, joita auditointi ei ollut mitannut: (1) **Ruukkilabran pedagogisen idean dia 1:n kansikuvakaappaus leikkautuu dian alareunasta 1280×720:ssa** (kuva ylittää dian ≈ 200 px; todettu myös kuvakaappauksesta); en-versiossa dian 7 kuvateksti ylittää 2 px; (2) pienin renderöity teksti on alle 10 px useilla dioilla (flare 9,4 px, kielitietoinen 7,0 px 1280:ssa ja 6,3 px 390:ssä, kiviruukki 9,5, reflective 4,6, pedagogiikka 7,4, tekoalyagentit 8,4 — kaikki 390 px:llä paitsi kielitietoisen 1280). Molemmat ovat testissä tunnettuina vikoina (`KNOWN`) ja kuuluvat riveille 87.2 (pieni teksti) ja 87.7 (pedagogiikan kansi).
