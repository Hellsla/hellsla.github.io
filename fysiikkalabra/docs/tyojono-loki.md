# Työjonon loki

Siirretty `tyojono.md`:stä työjonon kohdassa 0b (2026-11-17), sellaisenaan: valmiit kohdat, kurssien "tehty"-rivit, opit
ja avointen kohtien täysi vanha teksti. Tämä on historiaa, ei jonoa: avoimet työt ovat vain `tyojono.md`:ssä, jossa
jokainen kohta viittaa tähän tiedostoon, kun sen täysi vanha teksti on tarpeen (esim. "loki §11 U1"). Tähän lisätään
rivejä, ei muokata vanhoja; kohdan valmistuttua sen PR siirtää kohdan lyhyen yhteenvedon tänne. Lokin kohdat noudattavat
`tyojono.md`:n numerointia.
### [loki] 0b. Ohjetiedostot lyhyiksi
`fysiikkalabra/CLAUDE.md` latautuu jokaiseen istuntoon ja agenttiin, ja suuri osa siitä on päivättyä päätöshistoriaa
(käyttöliittymän vaiheet, Design audit, ääneenluvun toteutus). `tyojono.md` on yli 630 riviä (noin 33 k tokenia), ja
suuri osa on "tehty"-merkintöjä, opittua ja kirjattuja päätöksiä.
- `CLAUDE.md`: jäljelle voimassa olevat säännöt lyhyesti; toteutuksen kuvaus ja historia `docs/`-tiedostoihin
  (esim. `docs/decisions/`), joihin säännöstä viitataan. Yhtään sääntöä ei poisteta eikä muuteta: PR:ssä taulukko
  "sääntö → uusi paikka", jotta opettaja näkee, ettei mitään kadonnut.
- `tyojono.md`: vain avoimet kohdat. Valmiit kohdat, kurssien "tehty"-rivit ja opit `docs/tyojono-loki.md`:hen,
  kirjatut päätökset `docs/decisions/`:iin tai `NOTES.md`:hen. Tavoite alle 200 riviä.
Ajetaan yksin (kaikki ketjut muokkaavat jonoa): koordinaattori sopii hetken, jolloin muut PR:t ovat yhdistetty tai
yhdistävät mainin heti perään.
Tehty: PR #673 (CLAUDE.md 64 kt → 29 kt, historia `docs/decisions/`:iin, `tyojono.md` avoimiin kohtiin, tämä loki).

## [loki] 3. Kaavat taulukkokirjan muotoon: valmis

FY1–FY9 on tehty (#501, #522, #527, #529, #572, #576, #578, #580, #583); FY7:n neljä `\\[Npt]`-kaavaa nimettiin kohdassa 3b (#589; nimet tarkistettu MAFY:n raakadatasta, koordinaattori 15.11: `curl https://mafytaulukot.fi/data/latestversion` antaa sivujen id:t ja versiot, sisältö `https://mafytaulukot.fi/<id>/fi/<versio>/theory.html`). FY10:ssä ja FY14:ssä ei ole nimettäviä
kaavoja (opettaja 14.11: "ei tarvitse"). FY5:ssä F pysyy gravitaatiolaissa (opettaja 14.11). Keskinopeuden tunnus on
kaikkialla $v_\text{k}$, ei $v_\text{ka}$ (opettaja 2026-11-13). Kohta 3 on valmis; FY8:n kuusi `\\[Npt]`-lohkoa ovat Sijoitus-laskuketjuja ja jäävät nimeämättä (koordinaattorin päätös 14.11).

## [loki] 4. FY10:n tutkimusten ja TVT-ohjeiden korjaukset (opettaja 2026-11-13)

Varattu: claude/fy10-minor-sisalto (vain sisältöosa: tutkimusten ja TVT-ohjeiden omat Minor-löydökset ja fy10-induktion kenttäviivat; jaetut komponentit eivät kuulu siihen).

Sisältöosa (PR #645): tekstin ja LaTeXin Minorit korjataan. Kuviin ei kosketa (opettaja 16.11: "älä tee näille kuville mitään, piirrän ne uudelleen ChatGPT:llä"); jokainen kuvalöydös, myös fy10-induktion kenttäviivat, on PR #645:n avoimissa kohdissa opettajan piirtämistä varten.

Ehdotus yhteiseksi kuvasäännöksi (koordinaattori 16.11; opettajan päätettäväksi): toistuvat kuvalöydökset kirjataan yhtenä sääntönä, ei kuva kerrallaan: (1) nimikkeet luettavia 390 px:ssä (vähintään noin 12 px, ei vaaleanharmaata ohutta tekstiä); (2) mallikuvaajan akseleilla suure ja yksikkö, tai kuvaus sanoo, että kuva on kaavio ilman mittakaavaa; (3) kaaviokuvan aria-label tai kuvateksti sanoo sen kaaviokuvaksi ("ei mittakaavassa", "havainnollistava, ei mitattu"); (4) malli- tai luonnoskuvaaja merkitsee itsensä malliksi kuvan sisällä. Jaettu osa (taulukoiden otsakkeet ja tyhjät rivit 390 px:ssä, listojen numerointi, laskurivit listoissa, apulinkit, tyhjät 28×28 px:n kaappaukset) kuuluu erään 1.

Tehty (#549, erät 2–4): fy10-liukukitka, fy10-jousivakio, fy10-induktio (kuva osin, ks. PR), tvt-kuvaaja ja tvt-tyoselostus; fy10-hiuksen-paksuuden löydös ei pitänyt kuvasta (ei muutettu). Jäljellä: erä 1 (jaetut komponentit), Minor-erä ja yhteinen kuvasääntö.

Erä 1, jaetut komponentit (PR #709, 2026-11-18): `investigations.py` siirtää apulinkit kappaleen perään; `build.ol_starts` säilyttää numeroidun listan alkunumeron; `mathlayout.list_chains` näyttää listakohdan pitkän laskuketjun riveinä (poisti 5 tunnettua leikkautuvaa kaavaa: docs/clipped-formulas/tvt.tsv ja FY10.tsv); `.investigation td:empty` (site.css) korkeammat tyhjät rivit; `screenshot.py` ei kaappaa zoom-painikkeen eikä KaTeXin svg:itä kuvina. Auki: taulukkojen otsakkeet 390 px:ssä. Kuviin ei koskettu (ZIP-kuvia ei käytetä, opettaja 2026-11-18).

Auditointi on tehty (#536: 28 PASS, 8 FAIL, ei Critical-löydöksiä, 159 Minor). Korjataan `/quality-audit <id> --fix`
#536:n kuvauksen järjestyksessä: ensin Major-löydökset tvt-epavarmuus, tvt-kuvaaja, tvt-tyoselostus, fy10-jousivakio,
fy10-induktio, fy10-lammonjohtuminen, fy10-liukukitka ja fy10-hiuksen-paksuus. fy10-liukukitkan kallistusvirhe
("0,02 asteen kallistusta kohti", noin 50-kertainen ero) tiedekatselmoinnilla ennen korjausta. Jokainen Major-löydös
tarkistetaan ensin kuvista (fy10-hiuksen-paksuus antoi kahdella ajolla eri tuloksen). Minor-löydökset ja yhteinen
kuvasääntö erillisenä eränä opettajan päätöksellä; jaettujen komponenttien muutokset (`templates/`, `screenshot.py`:n
tyhjät 28×28 px kaappaukset) tehdään yksin. Voi kulkea rinnakkain kohdan 2 kanssa.

## [loki] 5b. Leikkautuva kaava: tarkistus ja rivijako-carry: tehty (PR #594, opettaja 2026-11-15)

Tehty: `check_layout.py` havaitsee leikkautuvan kaavan (360 ja 390 px, avattu ratkaisu, kolme kieltä), `reviews.py` tuntee
kategorian `reflow` (science ja pedagogy none, visual delta), kehittäjäohjeessa on rivi. Mainissa jo olevat leikkautuvat
kaavat ovat `docs/clipped-formulas/<kurssi>.tsv`:ssä (rivejä vain poistetaan). Auki, opettajan päätettävä:
1. lasketaanko vierityslinjalle jäävä inline-kaava leikkautuneeksi (nyt kyllä), ja korjataanko vanha lista jaetulla
   komponentilla vai sivu kerrallaan;
2. tehdäänkö täysi CI-pohjainen lista (koko sivuston ajo, noin 20 ydintuntia): lista on tehty paikallisella Chromiumilla, ja
   CI voi löytää sivuilta uusia rivejä, jotka lisätään CI:n lokista.
Kohdat 6 ja 8l voivat jatkua; #593 (fy8-2) yhdistää mainin ja ajaa `check_layout.py fy8-2 --width 360`.

## [loki] 5c. ElevenLabs-ääneenluku FY1 ja FY2 (opettaja 2026-11-15)

Varattu: claude/elevenlabs-readaloud

Tilanne 2026-11-15 (PR #598 suljettu, jatkuu uudessa PR:ssä haarasta claude/readaloud-recorded): ääneksi valittu Oskari - Finnish;
`flSpeech.blocks()` lukee käsitekortin termin; FY1:n luvut fy1-1…fy1-8 on äänitetty. Opettajan päätös: mp3-tiedostot eivät kuulu
päärepoon vaan repoon Hellsla/ruukkilabra-audio (kuten mallit); päärepossa on vain manifestit. FY2 odottaa opettajan päätöstä.

Suomenkielisten FY1- ja FY2-lukujen Kuuntele-nappi soittaa etukäteen tehdyn ElevenLabs-äänitteen; muut kielet ja kurssit
jatkavat Supertonic-äänellä. Jaettu muutos (scripts/, readaloud.js, CLAUDE.md, testit): ajetaan yksin, 5b:n (#594) jälkeen.
- Äänitteet tehdään skriptillä (`scripts/`), ei koskaan oppilaan selaimesta. API-avain on ympäristön network secret
  osoitteelle api.elevenlabs.io (otsake `xi-api-key`; tallennettu ympäristöön hellsla.github.io 2026-11-15); avainta ei
  kirjoiteta repoon.
- Skripti avaa rakennetun sivun Playwrightilla ja ottaa `readaloud.js`:ltä samat lohkot ja saman puhetekstin kuin
  Kuuntele-nappi lukee (Pohdinta ja Teoria; ei tehtäviä, vihjeitä eikä ratkaisuja). Kaavat sanoiksi `lang/fi.json`
  "speech"-säännöillä, luvut ja yksittäiset tunnukset kirjoitettuna auki.
- Yksi mp3 ja aikaleimat per lohko, sidottuna lohkon puhetekstin tiivisteeseen. Muuttunut lohko luetaan Supertonicilla,
  kunnes se generoidaan uudelleen. Lauseen ja sanan korostus säilyy.
- Ensin ääninäytteet: sama fy1-1:n kappale kolmella suomenkielisellä kirjastoäänellä opettajan valittavaksi. Pysähdys valintaan.
- Sitten pilotti: vain fy1-1. PR:ään lista fy1-1:n kaavoista muodossa "TeX → puheteksti", äänitiedostojen yhteiskoko ja
  käytetty merkkimäärä. Pysähdys opettajan kuunteluun.
- `CLAUDE.md`:n Ääneenluku-kappale ja `test_readaloud.py` päivitetään samassa PR:ssä. Lukujen tekstejä ei muuteta, joten
  katselmoinnit eivät vanhene.

## [loki] 5d. Leikkautuvat kaavat omalle rivilleen ja align-muotoon (opettaja 2026-11-15)

FY5 tehty (PR #638): 332 riviä pois listalta (luvut, tehtävät, Sovella ja Esimerkkikoe kolmella kielellä); 16 jää. Viisi kaavaa kolmella kielellä, joiden sulkeiden, murtoluvun tai kymmenpotenssitulon sisältö on yksinään ruutua leveämpi, eikä riviä katkaista suureen tai sulkeiden sisältä: fy5-1 $\Sigma M = g\,(\ldots)$, fy5-4 $1200\,\text{kg}\cdot\left(\ldots\right)$, fy5-6 $\gamma M = 6{,}674 \cdot 10^{-11} \cdot 5{,}97 \cdot 10^{24}\ldots$, fy5-8 $\tfrac{1}{2}\cdot 150\,\tfrac{\text{N}}{\text{m}}\cdot\left(\ldots\right)$ ja kokeen $F = 6{,}674 \cdot 10^{-11} \cdot \dfrac{\ldots}{\ldots}$ (vain fi). Lisäksi fy5-12:n Tutki-summa $3{,}20\,\text{m} + 2{,}40\,\text{m} = 5{,}60\,\text{m}$: luvun tiedekatselmointi on vanhemmasta versiosta, ja reviews.py luokittelee rivityksen yhdessä välillä tehtyjen muutosten kanssa lukumuutokseksi. Opittua: kertomerkin kohdalta katkaistaan vain kokonaisten suureiden välistä, ja jatkorivin (&− tai &·) jälkeisen relaatiorivin loppuun tulee &, koska mathlayout.join_wide liittäisi sen muuten jatkoriviin leveällä näytöllä (= kesken riviä); jaettu korjaus join_wideen on ehdotettu koordinaattorille.

FY5–FY6:n tähderivit (PR #725, 2026-11-18; FY4 ja FY7 siirretty 8g-työntekijöille): mitattu site/:stä 360 ja 352 px:llä tyhjää listaa vasten. Pois kaksi jo korjattua riviparia (fi ja fi-easy): FY6-sovella `E - R_\text{s} I = …` ja fy6-5 `-3{,}0\,\text{V} - (-9{,}0\,\text{V}) = 6{,}0\,\text{V}` (molemmat jo `aligned`-muodossa, eivät leikkaudu 352 px:llä). Muut FY5:n (16) ja FY6:n (25) rivit leikkautuvat yhä 352 px:llä ja ovat sulkeiden sisällä, yksittäisiä leveitä `\dfrac`/`\sqrt`-kaavoja tai katselmoimattoman tehtävän lukumuutoksia; niiden rivitys vaatisi sisältömuutoksen ja täydet katselmoinnit. Havainto: fy5-7 `x = A \sin(…) = A \sin(2\pi f t)` leikkautuu 12–20 px, eikä ole listalla (CI:ssä tarkistettava).

FY4 tehty (PR #637): 584 riviä pois listalta; 89 jää (17 lyhyttä muuttamatonta kaavaa, jotka leikkautuvat vain CI:n selaimessa 4–6 px (fy4-4, fy4-8, fy4-9, fy4-13, fy4-16; listalta poistetaan vain rivi, jonka kaava ei enää ole tekstin sisällä), liian leveät yksittäiset `\dfrac`- ja `\sqrt`-kaavat (fy4-6, fy4-8, fy4-10, fy4-11, fy4-15), paljaiden kertoimien tulot, joita ei saa katkaista (fy4-15), välilyönnittömät `\cdot`-ketjut, joissa rivi voisi katketa vain kertomerkin jälkeen ja katko sen edellä muuttaisi `chain_view`n (fy4-6, fy4-16; ulkoasukatselmointi hylkäsi kertomerkkiin päättyvän rivin), sulkeissa olevat kaavat (fy4-8, fy4-10:n `p_\text{kok}`), lainattu opiskelijan lasku (fy4-7, fy4-9) sekä fy4-14:n kaksi inquiry-kaavaa: niiden rivitys osui riveille, joita aiemmat siirrot koskivat, ja olisi vaatinut tiede- ja pedagogiikkakatselmoinnin). Rivijako mitattiin selaimessa (KaTeX) ja on kaikilla kielillä sama.

FY6 tehty (PR #627): 565 riviä pois listalta; 29 jää (sulkeiden tai lainausmerkkien sisällä olevat kaavat, liian leveät yksittäiset `\dfrac`- ja `\sqrt`-kaavat ja fy6-2:n taulukon mittarin tarkkuusmerkinnät). Rivi alkaa vain relaatiosta, plus- tai miinusmerkistä tai kokonaisten suureiden välistä.

FY9 tehty (PR #611): 1001 riviä pois listalta; 84 jää (16 liian leveää yksittäistä `\dfrac`- tai `\sqrt`-kaavaa ja 12 sulkeiden, lainausmerkkien tai sijapäätteen sisällä olevaa kaavaa, jotka jäävät tekstin sisään).

FY1 tehty (PR #619): 199 riviä pois listalta; 3 jää (fy1-3:n keskiarvon `\dfrac`, jonka osoittajan summa on yksinään ruutua leveämpi).

FY7 tehty (PR #633, kohdan 19 FY7:n kanssa): luvut 1–16 ja esimerkkikoe kolmella kielellä; 439 riviä pois listalta (tarkistettu site/:stä 352, 360 ja 390 px:llä ja CI:ssä); 56 jää (Sovella-sarjan 18 riviä: sarja palautettiin mainin muotoon, koska sen juurikaava `\sqrt{\dfrac{…}{…}}` ei jakaudu riveiksi ilman sisältömuutosta; fy7-2:n leveä `\dfrac`; fy7-14:n kaksi vihjeen kaavaa, jotka CI:n Chromium leikkaa 360 px:llä mutta paikallinen ei edes 352 px:llä; sekä ne en- ja fi-easy-tehtäväsarjojen rivit, joiden sivulla näkyy yhä vanhempi katselmoitu versio, koska niiden tiedekatselmointi oli vanhentunut jo mainissa: en fy7-4, fy7-6, fy7-10, fy7-12, fy7-16, fi-easy fy7-6, fy7-12). Uudet huomiot: tehtävätekstissä (`p.task`) display-kaavan perässä oleva välimerkki ei siirry kaavaan, joten lainauksen tai sulkeiden sisäinen ketju jaetaan relaation kohdalta peräkkäisiksi tekstin sisäisiksi kaavoiksi (`$a = b$ $= c$`, reflow); jo mainissa `aligned`-muotoisia monen yhtälön lohkoja ei saa yhdistää.

FY2 tehty (PR #610): 399 riviä pois listalta (luvut, Sovella ja Esimerkkikoe kolmella kielellä); 53 jää (47 vanhaa inline-kaavaa, jotka CI löysi 360 px:llä, ja kahden tehtävätekstin opiskelijan laskun 6 riviä, koska tehtävätekstissä välimerkki jäisi display-kaavan jälkeen yksin).

FY3 tehty (PR #628): 876 riviä pois listalta; 23 jää (fy3-10:n vihjeen liian leveä `\dfrac`, fy3-4:n sulkeissa oleva kaava, fy3-5:n ja fy3-12:n lainattu opiskelijan lasku, fy3-5:n kolme inquiry-kaavaa, joiden rivitys olisi vaatinut täyden tiedekatselmoinnin, sekä fy3-15:n kertausvalinnan palautteen kaava: `test_inquiry.py` vertaa palautteen alkua lähteeseen eikä tunnista näyttökaavaan siirtyvää välimerkkiä).

5d-tähteet FY1–FY3 (PR #724, claude/5d-tahderivit-fy1-3): FY1.tsv pois (fy1-3:n keskiarvon osoittaja `\begin{matrix}`-kahdella rivillä, yksikkö säilyy); FY2 53 → 37 riviä (fy2-2 ja fy2-5 korjattu, `$$\begin{aligned}`; muut perutaan); FY3 pysyy 23 rivissä. Opit: (1) `check_lesson.py` käyttää CI:n kuvaa (Docker), jonka Chromium mittaa 4–5 px tiukemmin kuin istunnon oma: mittaa `python scripts/ci_env.py run python scripts/check_layout.py <id> --width 360` ja kirjaa jäännös `--write-known`-komennolla, älä paikallisella 352 px:llä. (2) Lauseen sisään jätetty `$\begin{aligned}…$` renderöityy lohkona ja irrottaa välimerkin tai lainausmerkin (ulkoasu FAIL fy3-4, fy3-5, fy3-12, fy3-15): käytä `$$`-näyttökaavaa tai jätä rivi listalle. (3) Tehtävätekstistä pudotettu piste kaavan jälkeen luokittuu `wording`; build siirtää `$$…$$.`:n pisteen kaavaan, joten jätä piste lähteeseen. (4) Jos `round.py`:n tarkistus epäonnistuu (layout), id ei saa pakettia eikä carry-merkintää: tarkista `checks`-rivit ennen kuin päättelet, ettei katselmoitavaa ole. (5) Matala klooni: `git fetch --unshallow` ennen `reviews.py scope`. (6) 8l-b FY3: "Esimerkkiaineisto:" on FY3:n tehtävien `text`-kentissä (ei `caption`), joten `caption_label_free` ei kata sitä (luokka `wording`).

Kohdan 5b tarkistus löysi mainista noin 4 800 kaavaa, jotka leikkautuvat puhelimella (`docs/clipped-formulas/`).
Esimerkki: fy2-3, Esimerkki 2, jossa tekstin sisällä oleva $E = 1500 \cdot 3{,}0\,\text{kWh} = 4500\,\text{kWh}$
näkyy 360 px:llä muodossa "4500 kW". Opettaja 2026-11-15:
- Tekstin sisällä oleva pitkä kaava nostetaan omaksi kaavarivikseen, ja pitkä ketju jaetaan `aligned`-ympäristöön
  yhtäsuuruusmerkit tasattuina (`E &= 1500 \cdot 3{,}0\,\text{kWh} \\ &= 4500\,\text{kWh}`).
- Pelkkä tällainen muutos (samat luvut, merkit ja yksiköt samassa järjestyksessä) katselmoidaan vain ulkoasun osalta:
  `reflow`-carry (5b) siirtää tiede- ja pedagogiikkakatselmoinnit.
Tehdään kurssi kerrallaan, yksi PR per kurssi, alkaen kursseista, joilla rivejä on eniten (FY8, FY9, FY2); jokainen
korjattu kaava poistaa rivinsä listalta. Ei muita sisältömuutoksia samassa PR:ssä.
Opit FY8:sta (#601, 15.11): (1) inline-`$$` samalla rivillä ilman tyhjiä rivejä pitää tekstin välit ennallaan, jolloin
reviews.py:n rivipohjainen luokitus ei anna `numbers`-luokkaa sekatiedostoissa (esim. inquiry.json). (2) lint_lesson:
lessonin Esimerkki-`$$`-lohkon ensimmäisellä rivillä ei lukuja ja yksiköitä (vasen puoli omalle riville); solutions.md:n
Kaava-rivin ensimmäisellä rivillä `=` (`$$\begin{aligned}` ja ensimmäinen rivi samalla rivillä). (3) check_i18n vaatii
saman kaavarakenteen kaikilla kielillä: rivijako päätetään kielineutraalisti. (4) CI:n Chromium on noin 4 px tiukempi
kuin paikallinen: aja check_layout myös 352 px:llä. (5) Rakenna site/ vasta, kun kaikki katselmoinnit ovat voimassa.

## [loki] 5e. Välimerkki display-kaavan perään (koordinaattori 2026-11-15)

Varattu: claude/display-kaavan-valimerkki

Kohdan 5d PR #601: kun tekstin sisällä oleva kaava nostetaan display-kaavaksi (`$$…$$` tai `aligned`) ja lause jatkuu
välimerkillä ("… $$kaava$$." tai "$$kaava$$, joten …"), välimerkki jää yksin seuraavan rivin alkuun. Sisältöä ei muuteta
(reflow-carry ei muuten kulje). Jaettu muutos (`scripts/`, testit): ajetaan yksin, merkitään ensin.
1. Rakennus (`scripts/build.py`/`scripts/mathlayout.py`, palvelinpuolella): display-kaavan välittömästi seuraava
   välimerkki (. , ; : ! ?) siirretään renderöityyn kaavaan viimeisen rivin loppuun (`\text{.}`; `aligned`: viimeinen rivi).
   Muu teksti jatkuu seuraavassa kappaleessa ilman välimerkkiä.
2. Toimii kaikkialla, missä kaavoja renderöidään (lesson.md, inquiry.json, exercises, solutions, koe, sovella, units),
   kolmella kielellä; ääneenluku ei muutu oudoksi.
3. Testi: `$$a = b$$.` → piste kaavassa; `$$a=b$$, joten c` → pilkku kaavassa, "joten c" jatkuu; inline-kaava ei muutu.
4. `site/` muuttuu vain display-kaava + välimerkki -kohdista; `check_layout.py` SMOKE-sivuille; `reviews.py verify`
   (rakennusmuutos, mikään katselmointi ei vanhene).


## [loki] 5f. Reflow-carry yksiköille, Sovella-sarjoille ja esimerkkikokeille (koordinaattori 2026-11-15)

Varattu: claude/item-reflow-carry

Kohdan 5d FY9-PR #611: FY9:n sisältö on yksiköitä (`content/*/units/fy9-*`), ja `carry-item` siirsi vain opettajan
hyväksymät kuvat, kaavanimet ja MAFY-tunnukset. Pelkkä rivijako vanhensi siis yksikön kaikki kolme katselmointia; sama
koskee FY8:n (#601) Sovella-sarjoja ja esimerkkikoetta. Jaettu muutos (`scripts/reviews.py`, `test_reviews.py`): ajetaan
yksin, 8l:n (#607) jälkeen ja ennen 8m:ää.
1. `carry-item` vertaa tekstejä myös `chain_view`-muodossa (sama kuin luvun `reflow`-luokka): kun ero on pelkkä
   rivijako, tiede ja pedagogiikka siirtyvät luokalla `reflow`, ja ulkoasu tarvitsee delta-katselmoinnin (RULES).
2. `verify` johtaa reflow-rivit uudelleen eikä hyväksy reflow-riviä ulkoasukatselmoinnille.
3. Testi (`test_reviews.py` 8n): yksikön kaava nostettuna `aligned`-muotoon siirtää tieteen ja pedagogiikan, ei ulkoasua;
   muuttunut luku, merkki tai sana ei siirrä mitään.
## [loki] 6. Kuvatehtävät ja taulukkotehtävät FY8 ja FY9 (opettaja 2026-11-13, 2026-11-14 ja 2026-11-15)

Opettaja 2026-11-15: kaksi kuvatehtävää per luku on hyväksytty kustannuksesta huolimatta (noin 300 k per luku);
FY10:een ja FY14:ään ei tehdä kuvatehtäviä eikä taulukkotehtäviä.
Varattu: claude/exercises-fy8-7 (fy8-7)
Havainto (koordinaattori 2026-11-15, fy8-2): kahdessa erässä peräkkäin ulkoasu on hylännyt ratkaisujen kaavaketjut,
jotka eivät katkea 360 px:llä (`check_layout.py` ei havainnut niitä). Seuraavien erien kehittäjän pitää jakaa pitkät
sijoitusketjut (hc omaksi vaiheekseen, energia jouleina ennen eV-muunnosta, yksikkö- ja vertailuketjut omille riveilleen)
jo ensimmäisessä versiossa. Parannusehdotus (koordinaattori, opettajan päätettäväksi): pelkkä kaavaketjun rivijako ilman
lukujen tai merkityksen muutosta voisi kulkea carryna samoin kuin presentation-only, mutta vain jaetulla muutoksella ja
opettajan päätöksellä; nyt se vaatii kolmen roolin uudet katselmoinnit (fy8-2: noin 280 k).

FY8 yksi luku per PR erästä 2 alkaen (koordinaattori 2026-11-15). Erä 1 (#590) valmistui osittain: fy8-1 on tehty ja
katselmoitu (+3 tehtävää: L1-10 MAFY kalsiumin irrotustyö 3,20 eV, L2-08 ja L2-09 kuvatehtävät; tiede, pedagogiikka ja
ulkoasu PASS fi, en, fi-easy). fy8-3:ssa on jo kaksi kuvatehtävää (L2-03, L2-06), ei muutosta. fy8-2 palautettiin mainin
tilaan ja jää erään 2: lisää kaksi kuvatehtävää kuvalla `fy8-2/lamp-spectrum`, esim. L2-09 (sinisen viivan 436 nm
fotonin energia, 2,84 eV) ja L3-06 (405 nm ja 546 nm viivat; tiedekatselmointi hylkäsi version, jossa viivat tulivat
kahdelta ylätasolta samalle alatasolle: kuvan elohopeassa ne tulevat yhdeltä ylätasolta 7³S₁ kahdelle eri alatasolle,
joten b) kysyy alatasojen eroa 5,461 − 4,667 = 0,79 eV ja c) selittää, miksi eroa ei saa laskea yhteen; korjaa tehtävä,
ratkaisu, mallivastaus ja 1570 nm infrapunahuomautus tämän mukaan). Seuraavat: fy8-4, fy8-5, ..., fy8-16 (MAFY-taulukkotehtävä
noin joka kolmanteen: ehdotus fy8-4, 7, 10, 13 ja 16, arvot `docs/mafy-arvot.tsv`:ään lähde-URL:lla).
Kulutus (mitattu, erä 1): noin 300 k per luku katselmointeineen (kehittäjä 90–105 k, täydet delta-katselmoinnit kolmella
kielellä 150–200 k, korjauskierros 35 k + uusintakatselmoinnit 160 k); erän 1 kokonaiskulutus noin 955 k ja koordinaattori
hyväksyi ylityksen jälkikäteen (alkuperäinen katto 350 k, sitten 500 k, 650 k ja 1 000 k). Mitoita erät sen mukaan: yksi
luku per PR, ja ota katselmoijat per rooli yhdellä ajolla kolmelle kielelle (en/fi-easy-tiede ei kulje fi:n PASS:n
mukana, jos käännöksessä on ennestään eroja: `reviews.py` `translation_differs` fy8-1:ssä L3-02 en, L3-01 fi-easy).
Polish-kohdat (ei estä, ei korjattu, jotta fy8-1:n hash ei muutu): `lessons/FY8/fy8-1/answers.py`:n kommentti
"387,6 nm -> 388 nm" pitäisi olla "387,5 nm -> 387 nm"; L2-08:n ratkaisussa 5,56 on tarkempi kuin kuvasta luettava 5,6;
L2-09:n ratkaisun "±1 %" löysä (7,0 ± 0,1 antaa ±1,5 %) ja merkitsevien numeroiden perustelu epäselvä; L2-08 on kevyt
tasolle 2; kuva on pieni tehtäväkortissa (jakoarvot noin 8 px, sama kaikilla kuvatehtävillä).
Tämä kohta jää, kunnes FY8 ja FY9 on tehty.

Sama tahti kuin FY4:stä alkaen: jokaisessa luvussa vähintään kaksi kuvatehtävää ja taulukkotehtävä noin joka
kolmannessa luvussa (#521, #528). Arvot vain `docs/mafy-arvot.tsv`:stä, uudet rivit lähde-URL:n kanssa. Aloitetaan,
kun kohdan 2 katselmoinnit on tehty, jotta katselmoimattomien sarjojen jono ei kasva.

## [loki] 8. Virhekäsitys omana komponenttinaan; virhekäsitys ja tiivistelmä avattaviin laatikoihin (opettaja 2026-11-13)

Toistuva osa Teoria-vaiheeseen: väite yhdellä lauseella, sitten miksi se ei päde
(`docs/audits/2026-11-10-vaiheiden-kayttoliittyma.md` kohta 5.2). Komponentti kerran, sitten sisältötyö luku
kerrallaan: lukujen sisältö muuttuu, joten jokainen luku tarvitsee tiede-, pedagogiikka- ja ulkoasukatselmoinnin.

Opettaja 2026-11-13: "Yleinen virhekäsitys" omassa laatikossaan avattavana (suljettu `<details>`, näppäimistöllä
avattava, kuten Mallin oletukset ja Laskennan selitys). Samoin Tiivistelmä omaan avattavaan laatikkoonsa. Tämä osa
on sivupohjan muutos (build, ei lukujen tekstejä), joten sen voi tehdä ennen virhekäsitysten sisältötyötä; tarkista,
että käsitekorttien alleviivaus ja sirut Tiivistelmän perässä toimivat laatikon sisällä (test_home.py).

## [loki] 8c. Kappalejako esimerkkien ja ratkaisujen vaiheisiin (opettaja 2026-11-13)

FY1 tehty: fy1-1…fy1-8 esimerkit ja ratkaisut kolmella kielellä (#650); Sovella (fi, en, fi-easy), esimerkkikoe ja en
fy1-1:n harjoitusten kolme askelta (claude/fy1-kappalejako-2, 8c-1:n #657 jälkeen). Jäljellä FY1:ssä vain numeroitu lista
Sovellan mallivastauksessa "Mitkä tahansa neljä seuraavista", jonka lint lukee yhdeksi kappaleeksi (lista, ei kappale; ei muutettu).

Opettaja 2026-11-16: laajennetaan myös FY9:ään ja FY10:een. Järjestys FY1 → FY2 → FY4 → FY5 → FY6 → FY7 → FY8 →
FY3 loput → FY9 → FY10.

Pilotti fy3-13 tehty (#643; koordinaattorin välittämänä opettaja hyväksyi 2026-11-16 sekä pilotin, "huomattavasti
parempi luettavuus", että uuden katselmointiluokan `md-paragraphs`: kappalejako ja listamerkit, sanat samat ja samassa
järjestyksessä, tiede ja pedagogiikka carry, visual delta). Sääntö on NOTES.md §3:ssa ("Paragraphs in stages and
steps") ja `lint_lesson.py` varoittaa (2026-11-16: 512 pitkää kappaletta ja 112 kesken kappaleen olevaa kysyttyä
muissa luvuissa). Jatko kurssi kerrallaan (`/quality-audit --fix`), kaikki kielet, fy3-13:n mallin mukaan.

FY4 tehty (claude/fy4-kappalejako, #654): fy4-1…fy4-16 esimerkit ja ratkaisut kolmella kielellä; tiede ja pedagogiikka
carry (`md-paragraphs`), ulkoasu delta PASS jokaiselle osalle omista kaappauksistaan. Lintin 8c-varoituksia jää fi 16, en 34,
fi-easy 18: pitkät **Vastaus:**-askeleet (vastausluku pysyy ensimmäisessä kappaleessa) sekä fy4-7:n ja fy4-11:n kohdat, joissa
järkevää katkoa ei ole (kaksoispisteeseen päättyvä Sijoitus ennen display-kaavaa, pitkät Annettu-rivit). Ulkoasun Polish-huomiot
(vain kirjattu): fi-easy fy4-10 "(2) Heilahdus." / "(2) Törmäys." jäävät edellisen kappaleen loppuun; L2-10:n osat c)–e) fy4-7:ssä
ja fy4-8:ssa ilman kappaleväliä; muutama yhden virkkeen kappale, joka vain päättää edellisen ajatuksen. FY4:n Sovella (fi, en,
fi-easy) ja esimerkkikoe tehty (claude/fy4-lapikaynti, 0f): tiede ja pedagogiikka carry, ulkoasu delta PASS; en- ja
fi-easy-Sovella arvioitiin diffistä fi-kaappausten kanssa (screenshot.py ei kaappaa käännettyä Sovellaa), koe diffistä.

FY6 tehty (claude/fy6-kappalejako): fy6-1…fy6-16 esimerkit ja ratkaisut kolmella kielellä sekä Sovella (fi, en, fi-easy) ja
esimerkkikoe; tiede ja pedagogiikka carry (`md-paragraphs`, Sovellassa ja kokeessa `carry-item`), ulkoasu delta PASS
(kierros 2 niille 24 tehtäväsarjalle, joissa kierros 1 löysi katkoja kesken osien). Sääntö, jonka kierros 1 opetti: kun
askeleessa on osamerkit a), b) … tai (1), (2), katko tulee osamerkin eteen, ei osan keskelle. Yhdeksi kappaleeksi jäivät
askeleet, joiden vastausluvut ovat myöhemmissä osissa (answers_shown), ja muutama virkerajaton kohta. Polish (vain kirjattu):
uusi kappale alkaa joskus pronominilla ("Se …"), jonka viittauskohde on edellisessä kappaleessa (fi-easy fy6-9…fy6-11,
fy6-13, fy6-15; korjaus vaatisi sanamuodon muutoksen); en fy6-16:n kaapelivirtatehtävän Answer päättyy osamerkkiin "a)".

FY5 tehty (claude/fy5-kappalejako): fy5-1…fy5-17 esimerkit ja ratkaisut kolmella kielellä, tiede ja pedagogiikka carry
(`md-paragraphs`), ulkoasu delta PASS. fy5-2:n tehtävissä aiemman reflow'n rivit jäivät jakamatta (jako niissä antaisi
tieteen ja pedagogiikan delta-katselmoinnin). Ratkaisuaskeleet, joiden vastausluku on b)-kohdassa (fy5-2 L2-06,
fy5-3 L3-05, fy5-14 L3-05), ja fy5-2 L2-03:n Kaava-vaihe (check_solutions) jäivät yhdeksi kappaleeksi; FY5:n Sovella ja
esimerkkikoe odottavat samaa reviews.py:n item-carrya kuin FY1 ja FY2.

FY7 PR 2 (claude/fy7-lapikaynti-2): 8j tehty fy7-1, 3–10, 12–14 (muut liittyivät jo; `docs/audits/2026-11-17-8j-FY7.md`), vanhentuneet
tehtäväkatselmoinnit (fy7-4, 5, 6, 10, 12, 16 kolmella kielellä, en fy7-6 ja fy7-16 science full), en fy7-16:n kuvan kuvauksen
käännös ja fy7-6:n L1-06:n Lenzin lain muotoilu ("pyrkii pitämään"). Opit: kierros 1 löysi kaksi lukua, joissa uusi tehtävä oli
väärin (fy7-12:n vanha 41,7° palautteessa, fy7-14:n kalvofysiikka) ja yhden, jossa tehtävä paljasti Ennusta 1:n (fy7-8,
fi-easy pedagogiikka); kuolleen pyöristyksen (19,745° → 19,7°) löysi vasta pedagogiikka. Kertaustehtävän uusi tilanne kannattaa
tarkistaa koko luvun Ennusta-tehtäviä vasten jo kehittäjälle annettavassa paketissa.

FY7 tehty (claude/fy7-lapikaynti, 0f-PR #681): fy7-1…fy7-16 esimerkit ja ratkaisut kolmella kielellä sekä Sovella (fi, en, fi-easy)
ja esimerkkikoe; tiede ja pedagogiikka carry (`md-paragraphs`), ulkoasu delta PASS. Opit: round.py --batch tarkistuksineen kestää
noin 15 min per luku (layout), joten FY7:ssä ajettiin --skip-checks ja layout jätettiin CI:lle; tehtäväsarjojen visual-raportit
leimattiin ensin suomen hashilla en- ja fi-easy-kielelle (verify ERROR), ja ne katselmoitiin uudelleen oman kielen hashilla
(raporttia ei korjata käsin). 8j (FY7) ja vanhentuneet tehtäväkatselmoinnit (fy7-4, 5, 6, 10, 12, 16; en fy7-6 ja fy7-16
science full; en fy7-16 tehtävä 16-17:n kuvan aria-label on suomeksi) jäivät PR 2:een; 8g jäi ottamatta (budjetti).

FY2 tehty (#651): fy2-1…fy2-8 kolmella kielellä, tiede ja pedagogiikka carry, ulkoasu delta PASS. FY2:n Sovella ja
esimerkkikoe jäivät: kohteen siirto (`item_status`, `carry-item`) ei tunne luokkaa `md-paragraphs`, joten niiden
kappalejako vaatisi täydet tiede- ja pedagogiikkakatselmoinnit; ensin jaetun tiedoston muutos `reviews.py`:hin.

Esimerkkien vaiheet (esim. fy3-13, vaihe 1/7 "Tunnetut ja kysytty") ovat yksi tiivis kappale, jossa on luettuja
pisteitä, huomautus ja kysymys peräkkäin: vaikea lukea. Opettaja: "näissä teksteissä saisi kappalejakoa olla …
esim. 'Lämpötila'-alkuinen virke voisi olla jo omalla rivillään." Sääntö: yksi asia per kappale; tunnetut (lista tai
oma kappale), huomautukset omaksi kappaleekseen, kysytty viimeiseksi omaksi rivikseen (CLAUDE.md Readability:
"the question last as its own sentence"). Kirjataan sääntö NOTES.md §3:een ja lintiin varoitukseksi (vaiheen
kappale yli ~60 sanaa tai useita virkkeitä eri asioista), sitten korjataan kurssi kerrallaan (`/quality-audit
--fix`, 116 lukua, joissa "Tunnetut ja kysytty"); sisältömuutos, joten katselmoinnit scope-säännön mukaan
(typografia/kappalejako: odotettavasti visual delta, muut carry). Ensin pilotti yhdellä luvulla (fy3-13) opettajan
nähtäväksi.

FY9 tehty (claude/fy9-8c): 16 kokonaisuutta (content/<kieli>/units/fy9-*) kolmella kielellä, ratkaisujen vaiheet ja mallivastaukset (`sovella/solutions.md`, tehtävien `inquiry.json`-ratkaisut, koe-yksikön esimerkki); sanat samat, vain kappalejako. Tiede ja pedagogiikka carry (`md-paragraphs`), ulkoasu katselmoitu yksikkötasolla jokaiselle kielelle oman kielen hashilla (`units.py hash`); Sovellalla ei ole omaa kaappausta, joten arviot tehtiin yksikön sivun kaappauksista ja diffistä. Opit: yksikön katselmointiraportti kuuluu kansioon `review/`, ei `sovella/review/`; `practice.py packet` -paketin hash ei ole yksikön hash.

### [loki] 8c-1. md-paragraphs myös Sovellaan, kokeisiin, yksiköihin ja tutkimuksiin (jaettu, koordinaattori 2026-11-16)

FY1:n työssä (#650) kaksi aukkoa `reviews.py`:ssä. (1) `carry-item` ei tuntenut luokkaa `md-paragraphs`: Sovellan,
esimerkkikokeen, yksikön, tutkimuksen tai TVT-ohjeen kappalejako kantoi vain väärällä nimellä "reflow" (sen näkymä
yhdistää välilyönnit), ja `- `-listamerkit eivät kantaneet lainkaan. (2) Kun sama rivi oli aiemmin reflow'ttu
(inline-kaava aligned-lohkoksi) ja nyt jaetaan kappaleisiin, `_md_paragraphs` näki kaavan sisällä yhden välilyönnin eron
(`d_\text{A} \approx` / `d_\text{A}\approx`) eikä luokitellut muutosta (en fy1-1:n harjoitukset). Korjaus: `para_view`
(listamerkit pois, välilyönnit yhdeksi) `item_view`n vaihtoehdoksi, `carry-item` ja `verify` tuntevat `md-paragraphs`-
rivit, ja `_md_paragraphs` jättää pois kaavan sisäiset välilyönnit, joita LaTeX ei näe (ei kahden kirjaimen välistä).
Testit `test_reviews.py`:ssä. Säännöt ennallaan: tiede ja pedagogiikka carry, ulkoasu delta. Sen jälkeen FY1:n Sovella,
esimerkkikoe ja en fy1-1:n harjoitusten kolme askelta.

## [loki] 8d. Käsitekorttien pitkät otsikot katkeavat keskeltä sanaa (opettaja 2026-11-13)

Kertaa luvun käsitteet -kortissa "Ominaislämpökapasiteet|ti" katkeaa ilman tavuviivaa (kortin otsikko piirretään
`templates/kortit.js`:ssä, `overflow-wrap` katkaisee mistä vain). Korjaus kerran kaikille korteille: sama
tavutus kuin taulukoissa (build.py:n pehmeät tavuviivat pitkiin yhdyssanoihin, tai `hyphens:auto` + `lang`), ja
tarvittaessa pienempi otsikkokoko pitkälle sanalle, niin että katkos osuu tavurajalle ja näkyy viivana
("Ominaislämpö-kapasiteetti"). Koskee myös kasitteet.html:ää, Kertauspakkaa ja Varmista käsitteet -osiota;
test_home.py:hin tapaus 360 ja 1280 px. Sivupohjan muutos, ei katselmointeja.

## [loki] 8e. Kuvien asettelu: turha pystyväli kuvan vierellä; kuva ja taulukko vierekkäin (opettaja 2026-11-13)

Teoriassa kappale, jonka viereen kuva asettuu (esim. höyrystymisen luvussa faasikaavio kappaleen "Kiehumispiste
riippuu paineesta" vieressä), saa ylä- ja alapuolelleen ison tyhjän välin: rivin korkeus tulee kuvasta ja teksti
keskittyy pystysuunnassa, joten edellinen kappale ja seuraava väliotsikko jäävät kauas. Korjaus kerran
(`build.py fig_rows`, site.css): teksti rivin yläreunaan, ja jos kuva on selvästi kappaletta korkeampi, joko
seuraava kappale virtaa kuvan viereen tai kuva siirtyy kappaleen alle (CLAUDE.md Lesson page 1: vierekkäin vain kun
ovat suunnilleen yhtä korkeita). Tarkista samalla, ettei kuva leikkaudu oikeasta reunasta. check_layoutiin
tarkistus tyhjälle pystyvälille kuvan vierellä 1280 ja 1920 px. Sivupohjan muutos, ei katselmointeja.

Samaan erään (opettaja 2026-11-13, kuvakaappaus FY3:n jään sulamisesta): kun kuvaa seuraa heti pieni taulukko tai
toinen kuva (esim. pylväskuva ja sen alla kolmen rivin arvotaulukko "Suure / Arvo"), ne asettuvat leveällä näytöllä
vierekkäin, toinen oikealle palstalle, eikä päällekkäin pitkäksi pinoksi. Sama `fig_rows`-päätös: vierekkäin, kun
molemmat mahtuvat ja ovat suunnilleen yhtä korkeita; puhelimella allekkain.

Lisäksi (opettaja 2026-11-13, fy3-8 leveällä näytöllä, "asettelu järkevämmäksi"): kaksi pientä taulukkoa (α kiinteille,
γ nesteille) pinoutuu vasempaan palstaan ja oikealle jää tyhjää, kun taas kuvat (tilavuuslaajeneminen, sauvan
pituuden kasvu) osuvat sattumanvaraisten kappaleiden ja taulukoiden viereen eivätkä sen tekstin viereen, jota ne
selittävät. Korjaa: peräkkäiset pienet taulukot vierekkäin samalle riville, kun mahtuvat; kuva aina sen kappaleen
viereen tai alle, jota se selittää (CLAUDE.md Readability: "Figures right after the paragraph, table or list they
explain"); ei tyhjää oikeaa palstaa taulukkopinon vieressä. Testaa fy3-8 1280, 1440 ja 1920 px ja ota ennen/jälkeen
-kuvat PR:ään.

Myös valokuvat (opettaja 2026-11-13, lämpövoimakoneen luku: höyryveturin kuva pitkän kappaleen alla vasemmassa
palstassa, oikea palsta tyhjä, "oikealle kuva"): kuvateksteineen valokuva asettuu leveällä näytöllä selittämänsä
kappaleen viereen oikeaan palstaan samalla säännöllä kuin SVG-kuvat. Kyseinen kappale (~130 sanaa) ylittää myös
120 sanan rajan: kirjataan kohtaan 8c (kappalejako) lukuun liittyväksi löydökseksi.


Ennen/jälkeen-kuviin myös FY1 (opettaja 2026-11-13): fy1-1 "Aine koostuu sisäkkäisistä rakenteista" (väli väliotsikon
ja kappaleen välissä, vieressä rakennekuva) ja "Atomi on ydintään kymmeniätuhansia kertoja suurempi" (väli kappaleen
ylä- ja alapuolella).
Toteutetaan kohdan 11 osana U3 (opettaja 2026-11-14).

## [loki] 8f. Animoitu kuva: hiukkasten värähtely ja lämpölaajeneminen (opettaja 2026-11-13, pilotti fy3-8)

Pilotti fy3-8 tehty (PR #649, yhteinen komponentti figlib `Fig(anim=True)` / `vibrate()`, site.css "Animated figures", lesson.js osa 7b); odottaa opettajan hyväksyntää (`reviews.py approve-figures fy3-8` vasta sen jälkeen). Muut luvut hyväksynnän jälkeen omina kohtinaan.

Opettaja kysyi, sopisiko looppaava animaatio fy3-8:n kuvan "kylmä / lämmin, d₀ / d > d₀" tilalle. Sopii, kun se
näyttää ilmiön, jota still-kuva ei näytä: lämpimässä hiukkaset värähtelevät laajemmin ja niiden keskimääräinen väli
kasvaa (hiukkaset eivät kasva). Toteutus yhteisenä komponenttina, jota muutkin luvut voivat käyttää:
- figures.py piirtää SVG:n kuten nyt; liike CSS/SMIL-animaationa, ei JavaScript-silmukkaa eikä canvasta.
- Animaatio pyörii loopilla vain näkyvissä ollessaan, kuvassa ▶/❚❚-painike (WCAG 2.2.2: yli 5 s liike pysäytettävissä),
  ja `prefers-reduced-motion` näyttää nykyisen still-kuvan. Tulosteessa ja vihkoissa still-kuva.
- Fysiikka: värähtelyn amplitudi kasvaa lämpötilan mukana ja tasapainoväli d > d₀ (epäsymmetrinen potentiaali);
  hiukkasten koko pysyy samana; "välit liioiteltu" -merkintä säilyy.
- Kuva on opettajan hyväksymä (`docs/teacher-figures.tsv`): uusi piirros vaatii uuden hyväksynnän ja tiedekatselmoinnin.
Ensin pilotti fy3-8:ssa opettajan nähtäväksi; muihin lukuihin (esim. kaasun paine, faasimuutokset) vasta sen jälkeen.

## [loki] 8g. Mallivastaukset perusperiaatteesta: kaava johdetaan (opettaja 2026-11-13)

Tehtävien, Sovella itsenäisesti -tehtävien ja esimerkkikokeiden mallivastausten Kaava-vaihe alkaa usein suoraan
yhdistetystä yhtälöstä (esim. "ηPt = rm, josta m = ηPt/r"). Opettaja: "näissäkin pitää lähteä perusperiaatteesta
liikkeelle ja johtaa kaava." Sääntö (NOTES.md §3, kirjataan energiatase-PR:ssä): ensin perusyhtälöt ($\eta =
E_\text{hyöty}/E$, $E = Pt$, $Q = rm$, energiatase), sitten johdettu kaava, sievennys symbolisesti loppuun ja vasta
sitten sijoitus. Korjataan kurssi kerrallaan `/exercises`- ja `/practice`-putkella (sisältömuutos, katselmoinnit
scope-säännön mukaan); järjestys kuten kohta 2. Ei rinnakkain saman kurssin tehtäväkatselmoinnin kanssa: yhdistetään
samaan ketjuun, kun kurssin katselmointi on vielä kesken (FY5, FY6, FY7).

## [loki] 8j. Pohdinnan kertaustehtävä liittyy pohdinnan ilmiöön (opettaja 2026-11-13)

FY4 tehty (#647). Tila 2026-11-17: FY5 tehty (#661) paitsi **fy5-7, fy5-11 ja fy5-17** (avoimia; `docs/audits/2026-11-17-8j-FY5.md`): niiden korjaus
on kirjoitettu, mutta difflib-kohdistus → FULL (muuttumaton `"correct": true` -rivi luokitellaan `experiment`-muutokseksi),
tarvitsee luokittelijan korjauksen tai opettajan budjettiluvan. Muut kurssit (FY1–FY3, FY6–FY8) vielä tekemättä.

fy4-1:n Pohdinnassa ilmiö on pyöräilijän matka kauppaan ja takaisin (matkamittari 4,0 km, siirtymä 0 m) ja kysymys
paikka–aika-kuvaajasta, mutta sen alla oleva "Kertaa yläkoulusta" -monivalinta kysyy juoksijan nopeutta (150 m,
20 s). Opettaja: "tämä ei tunnu loogiselta, tuo monivalinta ei liity tuohon pohdintaan." Sääntö (CLAUDE.md, FY3/FY1
-osio): Pohdinnan kertaustehtävä (`herata`-vaiheen retrieval-`choice`, docs/inquiry.md) kysyy pohjatietoa saman
ilmiön kautta, esim. tässä pyöräilijän keskivauhti tai matkan ja siirtymän ero. Korjaus: ensin fy4-1 (fi, en,
fi-easy), sitten kaikkien lukujen kertaustehtävät tarkistetaan pedagogisesti (`/quality-audit <id> --audit-only`
vain tämän kohdan osalta tai skripti, joka listaa kertaustehtävän ja ilmiön rinnakkain opettajalle) ja korjataan
kurssi kerrallaan. Sisältömuutos: pedagogy-katselmointi delta, science delta (uusi luku/arvo).

Järjestys (opettaja 2026-11-13, "joo hyvä"): Pohdinta-vaihe näytetään järjestyksessä ilmiön kuvaus → kertaustehtävä
samasta tilanteesta → pohdintakysymys (nyt kysymys on ennen kertaustehtävää). Sivupohjan muutos (inquiry.py/js),
kerran kaikkiin lukuihin; tehdään vasta, kun kertaustehtävät on korjattu liittymään ilmiöihinsä, ja kirjataan
CLAUDE.md:hen ja docs/inquiry.md:hen samassa PR:ssä.

## [loki] 8k. Opettajan hyväksymä tekstimuutos ohittaa katselmoinnin (opettaja 2026-11-13)

Nyt vain opettajan hyväksymät kuvat (`teacher-figure`) ja puhtaasti visuaaliset simulaatiomuutokset
(`presentation-only`) voivat siirtää katselmoinnit muutoksen yli. Kun opettaja on itse lukenut ja hyväksynyt
tekstimuutoksen (esim. fy1-1:n suuruusluokka-kappaleen lyhennys 13.11.), julkaisusääntö vaatii silti täyden
tiedekatselmoinnin, jos poistetuissa riveissä on kaavoja tai lukuja (#551). Uusi kategoria `teacher-text`, joka toimii
kuten `teacher-figure`: `reviews.py approve-text <id> [--lang]` kirjaa hyväksytyn muutoksen tarkan diffin tiedostoon
(esim. `docs/teacher-text.tsv`, ei käsin), `scope` antaa sille none/carry, `verify` johtaa sen uudelleen CI:ssä.
Rivi kirjataan vain opettajan nimenomaisesta hyväksynnästä; mikä tahansa muu muutos samassa luvussa katselmoidaan
normaalisti. Jaettuja tiedostoja (`scripts/reviews.py` ja testit): tehdään yksin.

## [loki] 8l-b. "Esimerkkiaineisto" myös ilman sulkeita pois otsikoista (opettaja 2026-11-16)

**Tila 2026-11-17 (#658):** `caption-label` tunnistaa nyt myös muodot "…, esimerkkiaineisto", "Esimerkkiaineisto: …"
(seuraava kirjain isoksi), "(…, esimerkkiaineisto)" ja "(keksitty esimerkkiaineisto[, ei mittaustulos])" sekä en
"example data" vastaavasti (`reviews.caption_label_free`). Merkintä on poistettu FY1-, FY2-, FY6- ja FY7-otsikoista
(fi, fi-easy, en). FY4 (fy4-2) tehty (claude/fy4-lapikaynti, kaikki
katselmoinnit carry). **Jäljellä FY5 ja FY8** (fy5-11, fy5-14, fy8-2, fy8-11; fi, fi-easy, en): niillä oli
kurssi-PR:t kesken samoissa tiedostoissa, joten ne tehdään kurssi kerrallaan, kun luokka on mainissa: otsikot
`caption_label_free`-funktiolla ja `reviews.py carry <id> --exercises [--lang]` (fi ensin, sitten fi-easy ja en).

Opettaja 16.11: "joo poistetaan". Kohta 8l (#607) poisti vain sulkeissa olevan merkinnän; noin 110 otsikkoa on muotoa
"…, esimerkkiaineisto" tai "Esimerkkiaineisto: …" (fi, en "example data", fi-easy). Jaettu: `reviews.py`:n
`caption-label`-luokka laajennetaan tunnistamaan nämäkin muodot (testit `test_reviews.py`:hin), ja merkintä poistetaan
kaikista `exercises.json`-otsikoista. Tehdään kohdan 8m jälkeen, kun kohdan 18/19 kurssi-PR:t eivät ole kesken samoissa
tiedostoissa, tai kurssi kerrallaan niiden mukana, jos luokka on jo mainissa.

## [loki] 8m. Monivalinnan vaihtoehdot verrataan avaimittain katselmoinnin laajuudessa (koordinaattori 2026-11-17)

Varattu: claude/reviews-json-avaimittain (jaettu: scripts/reviews.py, test_reviews.py; yhdistetään yksin)

`reviews.py scope` vertasi exercises.json- ja inquiry.json-tiedostot riveittäin (difflib). Kun monivalinnan
vaihtoehdot kirjoitettiin uudelleen, muuttumaton rivi kuten `"correct": true` kohdistui toiseen kohtaan ja näkyi
poistettuna ja lisättynä, joten muutos sai luokan `experiment` ja tiede- ja pedagogiikkakatselmoinnista tuli FULL
(8j FY5, PR #661: fy5-7, fy5-11 ja fy5-17 palautettiin, koska täydet katselmoinnit olisivat maksaneet noin 1 M tokenia).
Korjaus: JSON verrataan avaimittain (polku id:n tai indeksin mukaan), joten muuttumaton avain–arvo-pari ei ole muutos.
Pelkkä vaihtoehdon tekstin muutos on `wording` tai `numbers` (delta); muuttunut `correct`, alkutila tai vastaus on
edelleen `experiment` (täysi katselmointi), samoin lisätty tai poistettu vaihtoehto, jolla on `correct`.

## [loki] 10. Simulaatioiden käyttöliittymä (opettaja 2026-11-14)

Mittaus, päätökset ja rajaukset: `docs/audits/2026-11-14-simulaatioiden-kayttoliittyma.md`. Matalalla kannettavalla
(1366×650) simulaation kuva kapenee 384 px:iin ja sen tekstit noin 7 px:iin; puhelimella kuva vierii pois säätimiä
käytettäessä. Osat tässä järjestyksessä, kukin oma pull requestinsa. PR 1–PR 5 muuttavat jaettuja tiedostoja
(`templates/`, `scripts/`): ne tehdään yksin, yksi kerrallaan, ja yhdistetään ennen sisältömuutoksia. Pilotit (PR 2,
PR 4) pysähtyvät opettajan hyväksyntään ennen yleistystä. Yksikään osa ei muuta sim.js-tiedostoja, simulaatioiden
lang-tekstejä tai fysiikkaa.

- **PR 1 (tehty, #563)** kuvan todellinen leveys tekstikoon perustaksi (`sim-embed.js`) ja selaintesti 1366×650 (kuvan tekstit
  vähintään 10 px) omina CI-jobeinaan.
- **PR 2 (tehty, #588)** pilotti fy4-1: lukemat kuvan alle, toistorivi yhdelle riville, `.lab-side .sim-canvas`-säännön 25 rem:n
  varaus pienemmäksi, kuvausteksti pois kokeiden vierestä.
- **PR 3 (tehty, #591)** sama asettelu tyypeille A–C (aikaohjatut, jatkuvat, staattiset); tyyppi D, fy1-2, fy1-4 ja poikkeavat
  jäävät nykyiselleen.
- **PR 4 (pilotti tehty, #648; opettaja hyväksyi 2026-11-16 "Hyväksyn" ennen/jälkeen-kuvista 390 px:llä)** tarttuva kuva
  puhelimella, pilotit fy4-1 ja fy2-2 (`inquiry.SIM_STICK_PILOT`, `docs/audits/2026-11-16-sim-pr4-tarttuva-kuvat/`).
- **PR 4b: Varattu: claude/sim-ui-pr4b-tarttuva-kaikki** yleistys: tarttuva kuva kaikkiin simulaatioihin puhelimella;
  korkeusraja 45 % ikkunasta vaihepalkin alla (opettaja 2026-11-17; 390 px:llä 48/96 tarttuu, korkeammat kuten fy7-4
  pysyvät paikallaan; `inquiry.SIM_STICK_SHARE`, `docs/audits/2026-11-16-sim-pr4b-tarttuva-kaikki/`).
- **PR 5 (tehty, #711)** canvasin nimi (kortin otsikko ja luvun nimi, ei uutta tekstiä) ja kuvaus (lukema, `aria-describedby`), valintaruudut 40 px:n kohteiksi, näkyvä kohdistus (`sim-embed.js`, `site.css`; kaappaukset `docs/audits/2026-11-18-sim-pr5-saavutettavuus/`).

Myöhemmin kurssi kerrallaan, kunkin luvun seuraavan sisältömuutoksen yhteydessä katselmointeineen: tyyppi D (fy6-5,
fy6-6, fy6-9, fy6-12, fy6-13, fy6-14), fy1-2:n säätimien ryhmittely, näppäinvaihtoehto raahaukselle, nimien
yhtenäistäminen (Toisto / Tauko / Alusta) ja toistuvien seliterivien poisto.
PR 1:n mittauksesta (1366×650, koordinaattori 14.11): fy3-1 ja fy3-9 kutistavat tekstinsä itse sim.js:ssä (9 px,
fy3-9 jättää nimiöitä pois), ja fy3-6, fy3-8, fy4-5, fy6-11, fy7-14, fy8-10 ja fy8-16 saavat päällekkäisiä nimiöitä
384 px:n kuvassa (PR 1 nostaa tekstit vähintään 10 px:iin muuttamatta asettelua); korjataan sim.js:ssä, jos PR 2–3:n
leveämpi kuva ei riitä.

## [loki] 11. Tehtävänäkymä ja teorian taitto (opettaja 2026-11-14, UI/UX-auditoinnin tulos)

**Yleislinja** (opettaja 2026-11-14; kirjataan `CLAUDE.md`:hen U1:n PR:ssä): käyttöliittymään ei lisätä tekstiä, ja
käyttöliittymätekstejä poistetaan aina kun mahdollista. Uusi otsikko, ohjerivi, laskuri tai selite vaatii opettajan
luvan.

Jokainen osa U1–U4 on oma työntekijäketjunsa, haaransa ja luonnos-PR:nsä; ensimmäinen commit merkitsee osan
`Varattu: <haara>`. Kaikki muuttavat jaettuja tiedostoja (`templates/`, `scripts/`, `site.css`, `lang/`), joten ne
tehdään yksin, yksi kerrallaan, ja yhdistetään ennen sisältö-PR:iä. U4 on tehty (#561), U5 on tehty (#582). Järjestys: U1, U2, U3. U1–U3 aloitetaan vasta, kun kohdan 10 (simulaatioiden
käyttöliittymä) PR 1–PR 5 on yhdistetty, koska ne muuttavat samoja tiedostoja (`site.css`, `lesson.js`). Kohdat 8b, 8h
ja 8 (avattavat Virhekäsitys ja Tiivistelmä) pysyvät ennallaan ja mahtuvat väleihin. Fysiikan sisältöön, vastauksiin,
toleransseihin, tallennusavaimiin ja palautustiedoston muotoon ei kosketa. Mergen jälkeen katsotaan mainin CI-ajo.

### [loki] U1. Ydintehtävät auki Tehtävät-vaiheen alkuun
Nyt vaihe on kolme suljettua tasolaatikkoa, eikä yhtään tehtävää näy. Tason ohje sanoo "Ydintehtävät ensin", mutta ne
eivät ole ensin (FY4 luku 4: 4-4, 4-6, 4-13, 4-16).
- Luvun ydintehtävät näkyvät auki heti otsikon "6 Tehtävät" alla, allekkain, yhdessä kortissa, tehtävänantoineen ja
  vastaustoimintoineen. Tasoa ei tarvitse avata.
- Ei uutta otsikkoa, laskuria ("Ydintehtävät 2/4 tehty" ei palaa; opettaja poisti sen 13.11. ja vahvisti 14.11.),
  ohjeriviä eikä väliotsikkoa. Ydintehtävän tunnistaa nykyisestä Ydintehtävä-merkistä.
- Ydintehtävät ovat eri tasoisia: tasoilta 1 ja 2, kuten nyt (`build.py core_ids`: oletuksena kahden tason kaksi
  ensimmäistä tai `"core": true`; 14.11. 112/113 luvussa molemmilta tasoilta, yhdessä vain tasolta 1, tasolta 3 ei
  missään). Taso 3 ei tule ydintehtäviin (opettaja 14.11: "Riittää tasot 1 ja 2"). Järjestys: tason 1 ydintehtävät
  ensin, sitten tason 2. Luku, jonka ydintehtävät ovat yhdeltä tasolta, raportoidaan PR:ssä (sisältöpäätös, ei
  korjata tässä).
- Ydintehtävän merkin vieressä näkyy sen taso, **Perus** tai **Soveltava** (opettaja 14.11: "Voisi näkyä perus /
  soveltava"; tämä on hyväksytty käyttöliittymäteksti, lang-avaimet fi, en ja fi-easy, tasojen nykyisistä nimistä).
- Niiden alla nykyiset kolme tasoa suljettuina; tasossa näkyvät vain sen muut tehtävät. Tasojen otsikot ja
  "N/M tehty" toimivat kuten nyt, omilla määrillään.
- Lause "Ydintehtävät ensin, loput lisäharjoitusta." poistetaan (lang `level_lead_1` ja `level_lead_2`, kaikki kielet).
- Tallenna työ tiedostoon, Palauta ja Avaa tehtävät teorian viereen siirtyvät tasojen alle.
- Ehdottomat ehdot:
  - Tehtävä on DOM:ssa vain kerran (ei kopiota). Tunniste (`id`), numero (`data-num`), tarkistus, toleranssit,
    vihjeet, ratkaisut ja Yritä ensin -lukitus eivät muutu. Tallennetut vastaukset ja tehty-tiedot säilyvät.
  - `scripts/palautus_tasks.py` päättelee tehtävän tason ympäröivästä `details.level`-laatikosta (rivi ~131), joten
    ydintehtävä menettäisi tasonsa opettajan arviointinäkymässä: `<li>` saa oman tasotiedon (esim. `data-level`), ja
    se luetaan sieltä.
  - `templates/lesson.js`: tasokohtainen tehty-laskuri (~rivi 69), pakollisten vastausten sääntö (~240), tehtävät
    teorian vieressä (~845–875) ja koko näytön tila (~996) olettavat tehtävien olevan tasolaatikoissa; ne
    päivitetään. Rivinumerot ovat 14.11. tilanteesta.
  - Annetut tehtävät (`annetut.json`), Syventävä-merkki, tulostus ja vihkot toimivat.
  - Toimii ilman JavaScriptiä: rakenne tulee `build.py`:stä, ei skriptin siirtämänä.
  - fi, en ja fi-easy; FY1–FY8, FY9 ja FY14.
- Tiedostot: `scripts/build.py` (tehtäväosion kokoaminen), `templates/lesson.js`, `scripts/palautus_tasks.py`,
  `site.css`, `lang/*.json`.
- Testit: `test_progress`, `test_palautus`, `test_tehty`, `test_writepad`, `test_koko`, `check_layout` (kaikki
  leveydet, avoimet tilat), `palautus_tasks.py --check`, `check_a11y`. Jaettu muutos: selaintestit koko sivustolle
  käsin ennen yhdistämistä.
- Samassa PR:ssä `CLAUDE.md`: "Tehtävät last" korjataan (sivulla Tehtävät on vaihe 6 ja Testaa ja arvioi vaihe 7),
  uusi rakenne kuvataan, ja yleislinja kirjataan.
- Ei julkaistua pilottia: ennen/jälkeen-kuvat PR:ään (FY4 luku 4, 390 ja 1280 px, suljettuna ja yksi tehtävä
  tarkistettuna), ja työ pysähtyy opettajan hyväksyntään.

Opettaja 2026-11-18: ei valitsinta ydintehtävät/tasoittain; U1 sellaisenaan.

### [loki] U2. Tehtäväkortin ohjainten järjestys (U1:n jälkeen)
Nyt Vastaus ja Näytä ratkaisu ovat otsikkorivillä ennen tehtävänantoa; täytetty päänappi on Kirjoita ratkaisu ja
Tarkista on ääriviivanappi; puhelimella otsikkorivi rivittyy kahdelle riville ja lukko jää irralleen. Järjestys
kortissa:
1. numero, merkit (Ydintehtävä, Annettu, Syventävä) ja Avaa isoksi;
2. tilanne ja kysymys;
3. kuva tai taulukko;
4. Kirjoita ratkaisu (ääriviivanappi), sitten vastauskenttä, yksikkö ja Tarkista (täytetty päänappi, viimeisenä; opettaja
   2026-11-18: ratkaisu kirjoitetaan ensin, sitten tarkistetaan; monivalinnassa Kirjoita ratkaisu → Vastaa);
5. palaute heti kentän alla;
6. erotinviivan alla Vihjeet, Vastaus, Näytä ratkaisu ja lukko.

Ei uusia tekstejä (lukon selite pysyy nykyisenä title- ja ruudunlukijatekstinä). Sama järjestys monivalinta- ja
kirjoitustehtävissä. Lukituksen aria-kytkennät säilyvät. Kaikki, mitä skripti lisää korttiin, kirjataan
`palautus_tasks.py`:n siivouslistaan. Tiedostot: `templates/lesson.js` (otsikkorivin kokoaminen, ~rivi 338),
`site.css`. Testit: samat kuin U1 ja `check_a11y`. Ennen/jälkeen-kuvat 390 ja 1280 px.

### [loki] U3. Teorian taitto: vaihtoehto B (korvaa entisen kohdan 7)
Nykyinen 38 rem:n palsta säilyy, ja asettelu korjataan kohdan 8e mukaan:
- teksti kuvarivin yläreunaan, ei tyhjää väliä kappaleen ylä- ja alapuolella;
- valokuva kuvateksteineen selittämänsä kappaleen viereen oikealle;
- kaksi pientä taulukkoa vierekkäin, kun mahtuvat;
- jos kuva on selvästi kappaletta korkeampi, seuraava kappale sen viereen tai kuva alle.

Tiedostot: `build.py` `fig_rows`, `site.css`, `check_layout.py` (tarkistus tyhjälle pystyvälille). Ennen/jälkeen-kuvat:
fy3-8 ja fy4-3 leveyksillä 1280, 1440 ja 1920 px sekä fy1-1. Luonnoksessa Teoria-vaihe lyheni noin 8 % (fy3-8:
4082 → 3775 px, fy4-3: 3703 → 3380 px leveydellä 1280 px).

**U3 ja 8e tehty (PR #862, 2026-11-25; opettajan hyväksyntä "I approve the layout" suoraan työntekijäsessiossa, kuvat `docs/audits/u3-taitto/`).**
`build.py fig_rows`: teksti rivin yläreunaan (`align-items:start`); kuvaa lyhyempi teksti ottaa seuraavat kappaleet, luettelot ja
väliotsikot (enintään neljä) kuvan viereen (`.fig-more`, lähteessä kuvan jälkeen: puhelimella järjestys teksti, kuva, loput);
valokuva kuvateksteineen oikealle palstalle (`fig_height` lukee koon `photos.json`ista); kaksi pientä taulukkoa (enintään 9 riviä ja
3 saraketta) `.tbl-pair`-pariksi vierekkäin ja niiden kuva viereen; laatikossa ja työstetyn esimerkin vaiheissa yksikkö aina
tekstin alla. Rajat: teksti/kuva 0,55–1,3 (valokuva 0,5–1,3), mitattu 1280 ja 1920 px:llä. `check_layout.py figgap`: teksti alkaa
rivin yläreunasta eikä toinen palsta pääty yli 190 px (valokuva 230 px) toisen yläpuolelle; laiska valokuva ladataan ennen mittausta;
yleinen `gap` ohittaa `.fig-row.side`n. `test_fig_row.py` tarkistaa yläreunan, oikean palstan ja taulukkoparin. Teoria-vaiheen korkeus
1280 px: fy3-8 3567 → 3728, fy4-3 3030 → 3217, fy1-1 6259 → 6125 (valokuvarivin korkeus on kuvan korkeus). Tiedossa: fy3-8:n
ensimmäisen valokuvarivin jälkeen jää noin 100 px tyhjää, koska seuraava kappale kuuluu kuvalliseen yksikköön. check_layout läpi
FY1–FY8:n 338 sivulla (fi, en, fi-easy) 1280 ja 1920 px:llä.

### [loki] Ei tehdä (opettaja 2026-11-14)
- Ei Aloita-riviä moduulisivulle; Jatka-rivi pysyy ennallaan.
- Ei "Näytä kaikki tehtävät" -toimintoa.
- Ei etusivun uusia ryhmäotsikoita.
- Ei marginaalipalstaa eikä keskitettyä lukupalstaa.
- Ei yhden luvun julkaistua pilottia: esikatselukuvat riittävät.

## [loki] 11b. FY9: adaptiivinen YO-valmentaja (opettaja 2026-11-14)


Suunnitelma: `docs/FY9_ADAPTIVE_PLAN.md` (#566). Opettaja hyväksyi 14.11 suunnitelman ja kaikki sen suositukset
P1–P12: osaamisalueet ovat kuusi osaamista (`competencies.json`); tilojen sanat hyväksytään PR 4:ssä; oma
valmentajasivu; FY9-sivulle rivi "Tänään: 3 tehtävää" Jatka-rivin tilalle; jokainen uusi käyttöliittymäteksti
hyväksytään PR kerrallaan; näyttöloki vain varmuuskopioon, ei palautukseen; minikoekoosteet agentti ehdottaa ja
opettaja hyväksyy; mitoitus 3 min/piste; laajennus muiden moduulien Sovella-tehtäviin myöhemmin; Abitti 2 omana
TVT-ohjeena; paikallinen kielimalli vain selvityksenä myöhemmin. Ei palvelinta, ei tekoälyrajapintaa, ei kustannuksia
opiskelijalle.

Järjestys (suunnitelman kohdat 8–9, hyväksymiskriteerit ja testit siellä): PR 1 YTL/Abitti-tietojen tarkistus
(sisältö, delta) voi alkaa heti; PR 2–8 (tehtäväindeksi, näytön kirjaus, osaamisnäkymä ja suositukset, vaikea vaihe,
koetila ja minikokeet, kertauspolku, kielten tarkistus) muuttavat jaettuja tiedostoja, joten ne tehdään yksin, yksi
kerrallaan, kohdan 10 PR 1–PR 5:n ja kohdan 11 U1:n jälkeen; PR 9 Abitti 2 -ohje (sisältö); PR 10 kielimallin
selvitys (dokumentti). Arvio noin 2,5–3,5 M tokenia.

## [loki] 17. Kehitys ilman kirjautumista (opettaja 2026-11-15)

Ohjeet, nykytila, testit ja päätökset K1–K9: `docs/audits/2026-11-15-kehitys-ilman-kirjautumista.md`.
Jokainen osa on oma ketjunsa, haaransa ja luonnos-PR:nsä; lähes kaikki muuttavat jaettuja tiedostoja, joten ne
tehdään yksin, yksi kerrallaan. Uusien käyttöliittymätekstien sanamuodot luetellaan PR:n kuvauksessa, ja opettaja
hyväksyy ne yhdistämällä. Tallennusavaimia, tiedostomuotoja ja korttien id:itä ei muuteta.

- **17a Verkoton käyttö ja asennus:** PR 1 service worker (käydyt sivut toimivat verkotta), PR 2 manifesti ja
  pysyvä tallennus, PR 3 moduuli laitteelle (pilotti FY3, pysähtyy hyväksyntään).
- **17b Koko työ yhteen tiedostoon:** PR 1 varmuuskopio `ruukkilabra-kaikki` v1 (myös korttipakka), PR 2 jakovalikko
  puhelimessa.
- **17c Yleisvirheiden tunnistus:** PR 1 yleinen tunnistus (etumerkki, kertaluokka, aika, kelvin) `lesson.js`:ään,
  kohdan 10 PR 2–PR 5:n ja kohdan 11 U1–U3:n jälkeen; PR 2 tehtäväkohtaiset virheet kurssi kerrallaan
  sisältömuutosten yhteydessä.
- **17d Ajoitettu kertaus:** PR 1 kortit palaavat pakkaan 5, 10 ja 20 vrk:n päästä; PR 2 sekoitettu kertaus
  FY1–FY8:lle FY9-valmentajan laajennuksena, kohdan 11b PR 4:n jälkeen.
- **17e Luokan yhteenveto arviointisivulle:** tehtävittäin ja tavoitteittain, ilman nimiä; 17c PR 1:n jälkeen.
- **17f Hakemistot ja haku:** PR 1 kaavahakemisto, PR 2 simulaatiogalleria, PR 3 koko sivuston haku.

Järjestys: 17a PR 1–2, 17b PR 1, 17f PR 1–2, 17c PR 1, 17e, 17d PR 1, sitten 17f PR 3, 17a PR 3, 17b PR 2.

## [loki] 18. Oikoluvun korjaukset FY1–FY9 (opettaja 2026-11-15)

Tehty: FY6 (PR #615). FY3 tehty: claude/oikoluku-fy3 (PR #613). FY7 tehty (PR #617, claude/fy7-oikoluku). P6 (fy7-8:n kaavanimi) ja fy7-8:n simulaation selite (lang/fi.json, lang/fi-easy.json "lämmöksi") tehdään kohdassa 8m.

Ohjeet ja päätökset P1–P9: `docs/audits/2026-11-15-oikoluku.md` kohdat 4–11 ja 13. Kaikki luvut, kurssi kerrallaan,
ilman pilottipysähdystä (opettaja: "kaikki luvut vaan, ei ongelma jos tokeneita menee"); kulutus raportoidaan, mutta
budjetti ei pysäytä työtä. Katselmointi on delta-katselmointi vain muuttuneista kohdista; jos `reviews.py scope` vaatii
täyden katselmoinnin, työntekijä kertoo koordinaattorille ennen ajoa. Kurssin kaikki korjaukset (väitteet,
merkitsevät numerot, termit, "lämmöksi", likiarvorivit, kieli) samalla kierroksella (P2), myös tehtävänannot,
inquiry.json, kuvien tekstit ja käännökset. Kurssi aloitetaan, kun kohta 8m on yhdistetty ja kurssin kohdan 5d
leikkautuvat kaavat ovat mainissa (FY8 odottaa #601:tä). Avoin kohta 12 ratkesi päätöksellä P9: pieniä arvoeroja ei
muuteta. Yksi kurssi = yksi haara ja yksi PR; rinnakkaisuus kuten jonon alussa (kiireellä ei ylärajaa).
Päätös (opettaja 2026-11-15): raja-arvotehtävien tarkistus hyväksyy jatkossakin poikkeaman molempiin suuntiin
(esim. fy6-16 L2-05: 10,4 ja 10,5 kW), eikä yksipuolista tarkistusta tehdä. P7c koskee vain mallivastauksen pyöristystä.
FY1 tehty: claude/fy1-oikoluku (PR #614).
FY5 tehty: claude/fy5-oikoluku-aineisto (PR #624); samassa PR:ssä kohdan 19 aineistotehtävät FY5-A1…A5.
FY8 tehty: claude/fy8-oikoluku (PR #621); samalla kokeen ja Sovellan leikkautuvat kaavat (5d).
Kohta 8m (#618) lisäsi `physics_phrases.py`:hen säännöt heat-into (P1) ja liikekitka: kurssin "lämmöksi"-virkkeet ovat
`docs/physics-phrases-known/<kurssi>.tsv`:ssä (vain fi; samat virkkeet fi-easy- ja en-versioissa korjataan samalla), ja korjaus poistaa
kurssin rivit. FY9:n lepokitkan nimitykset ("suurin lepokitka") yhtenäistetään 9c:ssä (#602).
Kitkan ja energian konseptikatselmoinnin löydökset (8m:ää vanhempia): `docs/audits/2026-11-15-kitka-konseptikatselmointi.md`.
FY9 tehty: claude/fy9-oikoluku-aineisto (PR #626); samassa PR:ssä kohdan 19 aineistotehtävät FY9-A1…A5 (fy9-ympyraliike-s7, fy9-magnetismi-valo-s7, fy9-moderni-s7, fy9-energia-s7, fy9-kaasut-s7).
FY4 tehty: claude/fy4-oikoluku-aineisto (PR #625); samassa PR:ssä kohdan 19 aineistotehtävät FY4-A1…A5. Lähteestä tarkistamatta: fy4-5 les:316 (YTL) ja fy4-11 les:290 (OTI).
FY2 tehty: claude/fy2-oikoluku-aineisto (PR #632); samassa PR:ssä kohdan 19 aineistotehtävät FY2-A1…A5. Kaikki kurssit tehty; jäljellä vain `docs/physics-phrases-known/`:n rivit (FY5, FY6, FY9).

FY9-yksiköiden viimeinen rivi (`units.tsv`, fy9-lampo) korjattu ja poistettu (claude/fy9-vanhat-loydokset, 2026-11-23): `docs/physics-phrases-known/` on tyhjä, kohta 18 valmis.

## [loki] 19. 45 soveltavaa aineistotehtävää FY1–FY9 (opettaja 2026-11-16)

Toimeksianto sanatarkasti: `docs/audits/2026-11-16-aineistotehtavat.md` (viisi tehtävää per kurssi, tunnisteet FY1-A1 …
FY9-A5, lähdelinkit tarkistetaan, malliratkaisut, kolme kieltä). Tehtävät lisätään nykyiseen tehtävärakenteeseen sopivan
luvun soveltaviksi (taso 2–3, `kind` aineisto), FY9:ssä kertauskokonaisuuteen tai yksiköihin. Lähteiden palvelimet ovat
ympäristön sallituissa (16.11).
FY8 tehty: FY8-A1…A5 (PR #635, oma PR): fy8-3-L2-09, fy8-13-L2-09, fy8-12-L2-08, fy8-9-L2-08, fy8-1-L2-10. PhET Photoelectric (A5) toimii selaimessa CheerpJ:llä; sen arvot luettiin simulaation omasta ohjelmasta (photoelectric_all.jar), koska CheerpJ:n palvelin ei ole ympäristön sallituissa.
PR:ien yhdistäminen (opettaja 2026-11-16: "jos saat yhdisteltyä PR niin tee, jos vaarana että homma sotkeutuu älä tee"):
kohta 19 tehdään samassa PR:ssä saman kurssin vielä aloittamattoman työn kanssa (FY4, FY5, FY9 ja FY2: kohta 18; FY3, FY6
ja FY7: kohta 5d), ei koskaan jo katselmoitavana olevaan PR:ään; FY1 ja FY8 omana PR:nään kurssin nykyisen PR:n jälkeen.
FY5 tehty: FY5-A1…A5 (PR #624, kohdan 18 FY5:n kanssa): fy5-6-L2-09, fy5-12-L2-10, fy5-14-L2-09, fy5-17-L2-10, fy5-16-L2-10.
FY9 tehty: FY9-A1…A5 (PR #626, kohdan 18 FY9:n kanssa).
FY6 tehty: FY6-A1…A5 (PR #627, kohdan 5d FY6:n kanssa): fy6-3-L2-08, fy6-7-L2-09, fy6-15-L2-09, fy6-9-L2-09, fy6-13-L2-09. Opettaja avaa Tukesin kaksi linkkiä (A3, A4) selaimessa ennen yhdistämistä: sivusto ei vastaa automaattisiin hakuihin.
FY4 tehty: FY4-A1…A5 (PR #625, kohdan 18 FY4:n kanssa): fy4-11-L2-10, fy4-7-L2-10, fy4-9-L2-09, fy4-10-L2-10, fy4-8-L2-10.
FY2 tehty: FY2-A1…A5 (PR #632, kohdan 18 FY2:n kanssa): fy2-8-L2-10 (A1), fy2-7-L2-10 (A2), fy2-8-L3-06 (A3), fy2-3-L2-09 (A4), fy2-8-L2-11 (A5). Electricity Maps korvattu OWID:lla ja Fingridillä (`docs/audits/2026-11-16-fy2-aineistot.md`).
FY3 tehty: FY3-A1…A5 (PR #628, kohdan 5d FY3:n kanssa): fy3-9-L2-10, fy3-8-L2-10, fy3-11-L2-10, fy3-6-L2-10, fy3-7-L2-10.
FY1 tehty: FY1-A1…A5 (PR #634, oma PR): fy1-7-L2-09, fy1-4-L2-09, fy1-3-L2-09, fy1-2-L2-08, fy1-7-L2-10. A2:n Ilmatieteen laitoksen avoin rajapinta (opendata.fmi.fi) ei ole ympäristön sallituissa: tehtävä ohjaa hakemaan oman aineiston, ja varalla on merkitty keksitty esimerkkitaulukko.
FY7 tehty: FY7-A1…A5 (PR #633, kohdan 5d FY7:n kanssa): fy7-8-L2-10 (A1), fy7-9-L2-10 (A2), fy7-9-L2-11 (A3), fy7-7-L2-08 (A4), fy7-2-L2-10 (A5). Lähteet tarkistettu 16.11.; A5:n avaruussäädiagrammi piirretään JavaScriptillä eikä sen arvoja voinut lukea, joten tehtävässä on merkitty esimerkkitaulukko; A1:n aineisto ei kerro, miksi jännitteet ovat korkeita, joten a) kysyy vain sen, mitä sivulla on.

## [loki] 13. Englanninkieliset käsitekortit FY6 ja FY8 (opettaja 2026-11-13: tehdään myöhemmin)

`kortit/en/` ei sisällä tiedostoja `fy6.json` ja `fy8.json`, joten englanninkielisillä FY6- ja FY8-sivuilla ei ole
käsitekortteja eikä alleviivauksia.
Järjestys (opettaja 2026-11-15): kohdan 18 jälkeen ja ennen lopputarkistusta (15), jotta tarkistus kattaa myös kortit.

Tehty: FY6 (PR #702: `kortit/en/fy6.json`, 47 korttia, 48 alleviivausta, raportti `docs/audits/2026-11-18-en-kortit-fy6-science.md`) ja FY8 (PR #707: `kortit/en/fy8.json`, 147 korttia, 127 korttia alleviivattu englanninkielisillä FY8-sivuilla, 23 korttia ilman lukua näkyy vain kokoelmassa, raportti `docs/audits/2026-11-18-en-kortit-fy8-science.md`, 13 korjausta tehty). Auki opettajalle: suomenkorttien `fy8-annihilaatio` (sama virhe kuin en-kortissa) ja `fy8-kosminen-inflaatio` (ei FY8-luvun tekstissä; lisää lauseen fy8-16:een tai `luku` nulliksi molempiin tiedostoihin). Kohta 13 poistettu jonosta.

## [loki] 15. Kustannustoimituksellinen lopputarkistus FY1–FY8 (opettaja 2026-11-14) (kevennetty, opettaja 2026-11-16)

Tavoite: FY1–FY8-oppimateriaali kaupallisen kustantajan julkaisuvalmiutta vastaavalle laatutasolle. Tarkistaja toimii
kokeneena lukion fysiikan kustannustoimittajana, fysiikan didaktiikan asiantuntijana ja ohjelmistojen
laadunvarmistajana. Pedagoginen perusrakenne on jo toimiva, eikä sitä uudisteta ilman todettua tarvetta: tämä on
tarkistus- ja viimeistelyprojekti, ei uudelleensuunnitteluprojekti. **Ensin pelkkä raportti; korjaukset vasta, kun
raportti on valmis ja opettaja on lukenut sen.**

Tarkistetaan jokaisesta oppitunnista:
1. fysiikan teorian, käsitteiden ja kaavojen oikeellisuus;
2. esimerkkilaskujen, tehtävien ja malliratkaisujen oikeellisuus;
3. simulaatioiden fysikaaliset mallit, laskenta, parametrit ja tehtävänannot;
4. kuvitusten fysikaalinen oikeellisuus, visuaalinen selkeys ja yhdenmukaisuus;
5. tehtävien pedagoginen monipuolisuus suhteessa oppitunnin tavoitteisiin;
6. oppimistavoitteiden ja itsearvioinnin vastaavuus;
7. suomen kielen täsmällisyys, käsitteiden yhdenmukaisuus ja kielitietoisuus;
8. käyttöliittymän, saavutettavuuden ja tallennustoimintojen toimivuus.

Työskentelytapa:
- Kevennetty (opettaja 2026-11-16, 'ota se kevyt 15'): kohdat 1–8 on jo katettu jokaisen luvun kolmella katselmoinnilla, oikoluvulla (18) ja CI:n tarkistuksilla. (1) Automaattiset läpikäynnit kaikista kursseista: concepts.py (käsitteiden, merkintöjen ja selitysten yhdenmukaisuus kurssien välillä), coverage.py --all, physics_phrases, check_a11y; yksi raportti. (2) Otos: täysi kustannustoimituksellinen tarkistus yhdelle luvulle per kurssi (8 lukua), raportti opettajalle ensin. (3) Laajennus vain, jos otos löytää kriittisiä virheitä, ja silloin vain sille kurssille.
- LOPS 2019 (`docs/lops2019/`) on opetussuunnitelmallinen vertailuperusta.
- Julkaistuja oppikirjoja ei käytetä eikä mainita vertailuaineistona (opettaja 2026-11-14).
- Virheitä ei oleteta. Muutosta ei ehdoteta vain siksi, että asian voisi ilmaista toisin.
- Tehtävien tunnisteita, oikeita vastausarvoja tai opiskelijan tallennusmuotoja ei muuteta ilman todettua virhettä.
- Uusia tehtäviä tai simulaatioita ei lisätä ilman perusteltua pedagogista puutetta.
- Lähdekoodia ei muokata tässä vaiheessa.

Raportti (`docs/audits/`, kurssi kerrallaan) ilmoittaa jokaisesta todetusta ongelmasta: moduuli ja oppitunti,
tiedosto ja yksilöitävä kohta, nykyinen toteutus, todettu ongelma ja sen perustelu, täsmällinen korjausehdotus,
prioriteetti (kriittinen, merkittävä tai pieni) ja tarvittava tarkistus korjauksen jälkeen. Raportti erottaa
varmennetut virheet, mahdolliset ongelmat ja vapaaehtoiset parannusehdotukset. Oppitunti, jolla ei ole korjattavaa,
merkitään hyväksytyksi.

**Toiseksi viimeinen kohta** (opettaja 2026-11-14): aloitetaan vasta, kun kaikki muut jonon kohdat paitsi vihkot
(kohta 16) on tehty. Työ on laaja
(113 lukua), joten se tehdään kurssi kerrallaan omissa ketjuissaan (`/quality-audit <id> --audit-only`, budjetit
`.claude/commands/lesson.md`).
Järjestys (opettaja 2026-11-15): kohtien 17, 18 ja 13 jälkeen; sen jälkeen 14 ja viimeisenä 16.

## [loki] 14. Ahjo ja LUMA-tutor yhteiseen jaksopohjaan (opettaja 2026-11-13; järjestys 2026-11-14)

Kilparobotiikka on kirjoitettu jaksopohjan lohkoina (#516–#517, `scripts/jaksot.py`); Ahjo ja LUMA-tutor piirtyvät
vielä osin omilla moduuleillaan (`ahjo.py`, `lumatutor.py`). Siirretään ne samaan pohjaan niin, että sivut pysyvät
tavulleen samoina kuten Kilparobotiikassa, ja puuttuvat lohkot lisätään yhteiseen lohkokirjastoon. Jaettuja
tiedostoja: tehdään yksin.
Järjestys (opettaja 2026-11-15): juuri ennen vihkoja (16).

## [loki] 16. Vihkot FY1–FY8 nykyisellä tiiviillä asettelulla (opettaja 2026-11-13; jonon viimeinen 2026-11-14 ja 2026-11-15)

Tulostettavat A5-vihkot (`python scripts/print_book.py <C> --lang fi|en --publish`, README "Printed A5 book") kaikille
kursseille FY1–FY8 sivuja säästävällä tiiviillä asettelulla (#393). FY1–FY4:llä vihko on (7.11.), mutta sisältö on
muuttunut sen jälkeen (kaavat taulukkokirjan muotoon, käsitteet, korjaukset), joten ne tehdään uudelleen; FY5–FY8 ovat uusia. Kurssin
vihko tehdään vasta, kun sen kohdan 3 kaavat taulukkokirjan muodossa on yhdistetty, ettei sitä tarvitse tehdä kahdesti. Rakenna sivusto
vihkojen jälkeen (Vihkot-sivu).
Opettaja 2026-11-15: vihkot vasta kohtien 17 ja 18 jälkeen, koska oikolukua ei kannata tehdä vihkon jälkeen.

## [loki] Kirjattu päätös: teorian taitto, vaihtoehto B (opettaja 2026-11-14)

## [loki] 0c. Yksi yleinen esitystapaluokka `reviews.py`:hin (2026-11-17, #677)
`format_view`/`format_categories` (`reviews.py`): yksi normalisoitu vertailu (laskuketjut yhteen muotoon, kappalejako ja
`- `-merkit pois, esimerkkiaineisto-merkintä pois alkuperäisestä), joka antaa luokkien reflow, md-paragraphs/paragraphs ja
caption-label mielivaltaisen yhdistelmän myös samalla rivillä (ennen: lukumuutos, FY5 fy5-12, fy5-2; FY4 fy4-14; FY3 fy3-5).
`changes` käyttää sitä kaikille .md- ja .json-tiedostoille (luku, tehtäväsarja, yksikkö, Sovella, koe, tutkimus, TVT-ohje);
`item_view` järjestää merkit ensin, ketjut sitten. Säännöt (RULES) ennallaan: tiede ja pedagogiikka carry, ulkoasu delta.
`translation_differs`: kaavat monijoukkona (kaavan paikka lauseessa ei ole tiedettä; en L3-05, fi-easy L2-01), luvut ja
kaavat yhä tiukasti. Uusi `report_problems` / `reviews.py check-report <id> [--lang] [--exercises]` (myös `verify`): vapaamuotoinen
SCOPE-rivi ja kielen raportissa suomenkielisen lähteen hash hylätään ennen hyväksymistä. Testit `test_reviews.py` "0c".

## [loki] 0e. Ulkoasun delta vain suomeksi, kun muutos on kielineutraali (2026-11-17, draft-PR, sääntöteksti odottaa opettajan hyväksyntää)
`reviews.py`: luokka `fi-layout` (ei RULES-luokka, kuten `translation-of-passed`). Kielineutraali = muutos on vain esitystapaluokkaa
(`LAYOUT_CATS`: reflow, md-paragraphs/paragraphs, caption-label, mikä tahansa yhdistelmä) JA käännöksen `layout_skeleton` (rivi kerrallaan:
listakohta vai ei, kaavojen määrä, `$$`- ja aligned-lohkojen määrä, jokaisessa tekstitiedostossa) on sama kuin suomenkielisen tekstin
(`source_layout_differs`). Silloin käännöksen ulkoasukatselmoija on `none` (carry-rivi, `from` = käännöksen oma läpäisty hash), kun suomenkielisellä
osalla on aito ulkoasun PASS nykyiselle hashille (`source_visual_ok`; baseline-rivi ei kelpaa). `status` laskee carryn vain niin kauan kuin suomalainen PASS
on voimassa; `verify` johtaa ehdot uudelleen. Ei kielineutraalia: sana, luku, merkki, yksikkö, kaava, kuva, otsikko-/label-teksti muuttuu; kappale
jaettu eri kohdasta kuin suomeksi; käännöksen oma ulkoasun FAIL. Varoitusehto (koordinaattori välitti 2026-11-17 klo 21.05 opettajan hyväksynnän "approve 0e" ja lisäehdon): jos `check_layout.py` antaa en- tai fi-easy-sivulla varoituksen (sen ainoa hyväksytty huomautus on tunnettu leikkautuva kaava, `docs/clipped-formulas/`), kielellä tehdään oma ulkoasukatselmointi, ei carrya (`layout_warnings`). Säästö pienenee: `docs/clipped-formulas/`-listassa on 155 en- ja 125 fi-easy-riviä, ja niiden sivut jäävät carryn ulkopuolelle (oma ulkoasukatselmointi), joten edellä oleva säästöarvio on yläraja. Opettaja hyväksyi 0e:n koordinaattorille suoraan 2026-11-17 klo 21.05 ("approve 0e"), koordinaattori vahvisti sen erikseen. Ei kata kohteita (`carry-item`). Testit `test_reviews.py` "0e".
Säästöarvio (FY6 #662, 24 ulkoasusarjaa, kolme kieltä): ennen 72 ulkoasukatselmointia (fi, en, fi-easy), nyt 24 suomeksi + 48 carryä. Mitattu keskiarvo
(`usage.tsv`, 94 ulkoasun delta-katselmointia): 538 k tokenia ja 0,30 $ per katselmointi, joten 48 katselmointia ≈ 26 M tokenia ≈ 14 $ ja 48 vuoroa. Ylärajaa:
säästö toteutuu vain käännöksille, joiden kappalejako vastaa suomea; muut katselmoidaan kuten ennen.

## 8p. `reviews.py`: kaavan sanat ja uusi tehtävä (2026-11-17, PR #684)
(a) `_tr_text`: kaavan kaikki `\text{}`/`\mathrm{}`-sanat (yli 3 merkkiä) normalisoidaan paikanpitäjäksi (`FORMULA_WORD`); enintään 3 merkin sanat
(N, kg, min, MeV, vrk) pysyvät tiukkoina, jotta yksikön muutos (vrk → s) näkyy yhä; luvut, operaattorit ja symbolit tiukkoina. (b) Uuden tehtävän oma `"id"`/`"level"`-rivi
ei ole tason tai id:n muutos (`_only_added_ids`): jos kaikki vanhat tehtävät ovat samoilla id:illä, tasoilla ja järjestyksessä, `levels`-luokka poistuu.
Olemassa olevan tehtävän tason tai id:n muutos antaa yhä FULL:n. Testit `test_reviews.py` "8p"; `reviews.py verify` koko historialle ilman virheitä.

## §6 fy8-11 (PR #682, 2026-11-17)
Kuvatehtävät fy8-11-L2-09 (`fy8-11/sidosenergia-luku`) ja fy8-11-L3-06 (`fy8-9/aktiivisuus`), fi/en/fi-easy; ei taulukkotehtävää (FY8:ssa luvuissa 1, 4, 7, 10, 13, 16); 8l-b: `caption`-kentissä ei merkintää. Opit: en-tiede ei kulkenut carryllä, koska
`translation_differs` vertaa alaindeksin ulkopuolista `\text{}`-sanaa (`\text{lämpöarvo}` / `\text{heating value}`, L3-05) ja `added-exercise` antoi pedagogiikalle full-katselmoinnin joka kielellä; molemmat siirrettiin erilliseen jaettuun korjaukseen (8p).
Kulutus: agenttien kontekstien summa noin 480 k (katto 250 k ylittyi, koordinaattori salli jatkon).

## §6 fy8-12 (PR #685, 2026-11-17)
Kuvatehtävät fy8-12-L2-09 (lue d½ ja nettopulssitaajuus, 30 mm) ja fy8-12-L3-07 (paksuus, jolla taajuus on 1/50 alkuarvosta), molemmat kuvalla `fy8-12/tuntematon`, fi/en/fi-easy; ei taulukkotehtävää (FY8:ssa luvuissa 1, 4, 7, 10, 13, 16); 8l-b: ei merkintöjä.
Opit: pedagogiikka hylkäsi L3-07:n rajan 1/20 (sama lasku kuin luvun esimerkissä) → 1/50; `unit` on kielineutraali kenttä (`check_i18n.py`), joten L2-09:n yksikkö on `1/min` kaikilla kielillä, ei käännetty `pulses/min`; 360 px:n leikkautumiset korjattiin jakamalla sijoitusketju riveiksi.

## §6 fy8-13 (PR #688, 2026-11-17)
Kuvatehtävät fy8-13-L2-10 ja fy8-13-L3-06 (molemmat `fy8-13/vaimennus`), fi/en/fi-easy. Taulukkotehtävä (luku 13 kuuluu lukuihin 4/7/10/13/16) jäi pois: `docs/mafy-arvot.tsv`:ssä ei ole luvulle VERIFIED-riviä, eikä säteilyannoksen taulukkoa löytynyt mafytaulukot.fi:stä; lisää rivi, kun taulukon URL on tiedossa. Opit: (1) en- ja fi-easy-tiede ei siirry carryllä, koska `translation_differs` löytää vanhoista tehtävistä eron (en fy8-13-L2-03: alaindeksi `ka`/`avg`; fi-easy L2-09: ylimääräinen `$\text{mSv}$`-kaava tekstissä). (2) Järkevyys-rivin kuperuusperustelu meni väärin kahdesti (kupera käyrä on jänteen alapuolella); kirjoita "suora interpolointi antaa X, kupera käyrä on sen alapuolella". (3) Tiedekatselmoinnin Polish: L2-10:n d½ 5,0 cm vs. luvun noin 4 cm (Cs-137); fi-easy: "suora interpolointi", "kupera", "janan" vaikeita. Kulutus ylitti katon (konteksteja yht. noin 795 k, 168 % vertailusta; kolme kierrosta).

## §6 fy8-14 (PR #692, 2026-11-17)
Kuvatehtävät fy8-14-L2-08 (`fy8-14/kontrasti-points`, vastaavan luukerroksen paksuus) ja fy8-14-L2-09 (`fy8-14/fdg`, FDG-ruiskun aktiivisuus), fi/en/fi-easy. Taulukkotehtävä jäi pois: `docs/mafy-arvot.tsv`:ssä ei ole FY8-riviä. Opit: (1) en-tiede ei siirtynyt carryllä: `translation_differs` löytää eron vanhasta valintatehtävästä fy8-14-L1-06 (`answer` on kielikohtainen vastausteksti); tarkista tarkistuksen käsittely, sitten carry. (2) Polish, ei korjattu: L2-08:n toleranssi 0,06 ja L2-09:n 0,04 liian tiukat luvun lukutarkkuuteen nähden (ehdotus 0,08–0,09 ja 0,05–0,06); L2-08:n lause "luun voi korvata pehmytkudoskerroksella" kääntää osan c suunnan; L2-09:n merkitsevät numerot ja halkeamisreitti 480→240→120→60 ratkaisuun; `(esimerkkiaineisto)` vain L2-09:ssä; kuvissa tiheämpi akselien merkintä, luu-merkintä ja y-akselin 0.

## §6 fy8-2, fy8-4…fy8-6 (2026-11-18)
Ei sisältömuutoksia: kaikissa neljässä luvussa oli jo vähintään kaksi kuvatehtävää mainissa (fy8-2 L2-09 ja L3-06 `fy8-2/lamp-spectrum`; fy8-4 L1-09 ja L2-09, PR #646; fy8-5 L2-06, L2-08, L2-09, PR #656; fy8-6 L2-09 ja L2-10, PR #659), tehtäväsarjat `reviewed` (tiede, pedagogiikka, ulkoasu PASS). fy8-2 L3-06:n elohopean tasojen löydös oli jo korjattu kaikilla kielillä: violetti (405 nm) ja vihreä (546 nm) viiva lähtevät samalta ylätasolta kahdelle alatasolle, b) kysyy alatasojen eroa 0,79 eV, c) selittää, miksi summa on väärin; Järkevyys käyttää arvoja 5,461 − 4,667 eV ja 1570 nm:n infrapunahuomautusta. Taulukkotehtävä: fy8-4 L1 (MAFY, elektronin lepoenergia, VERIFIED-rivi) on jo mainissa. FY8:n tila: 376 tehtävää, ei yhtään alle 20:n luvun. `main`:n CI oli vihreä (ajo 3393).
Opit: tarkista `exercise_bank.py`-tila ja mainin tehtävät ennen kuin varaat luvun; jono oli jäljessä (PR:ien #646, #656, #659 ja fy8-2:n korjaus eivät olleet kirjattuina).

## §5h mathlayout: join_wide ja with_punct (PR #691, 2026-11-17)
`join_wide` ei liittänyt relaatiorivejä jatkoriviin jo mainissa (5g); jäljellä oli `&/`- ja `&\div`-rivi, jota ei tunnistettu jatkoriviksi (fy3-10: `/ (…) ≈ 0,083` liitettiin leveällä näytöllä). `CONT_OP` sai `/` ja `\div`. `with_punct` jättää loppu-`&`:n ja `\\`:n viimeiseksi, välimerkki viimeisen lausekkeen perään. Testit `test_mathlayout.py` (5h). `site/`: vain fy3-10 fi/en/fi-easy muuttui; check_layout 1280 ja 360 px ok; `reviews.py verify` ok, yksikään raportti ei vanhentunut (renderöinti ei kuulu hashiin).

## §20 Näin opiskelet -sivu (PR #697, 2026-11-17)
Sivun `nain-opiskelet.html` (fi, en, fi-easy) uudistus: kuusivaiheinen opiskelupolku yhtenä kaaviona (`build.py study_guide`, `.study-path` ja `.path-loop` `site.css`:ssä), kahdeksan opiskeluvinkkiä ja avun pyytäminen, palautteen hyödyntäminen ja itsearvio. Vanha "Jäikö tehtävä jumiin?" -kartta ja vaiheen chipit poistuivat (kaavio korvaa chipit). Kaavion numerot ovat luvun vaihepalkin numerot (1–4, 5–6, 7): luvussa on seitsemän vaihetta, joten askel 5 kattaa Esimerkit ja Tehtävät ja askel 6 on "Testaa ja arvioi" (ei "Itsearvio"). Kaappaukset: `docs/audits/2026-11-17-nain-opiskelet/` (fi 390 ja 1280 px). Ehdotus: nimeä luvun vaihe "Testaa ja arvioi" uudelleen "Itsearvioksi" ja harkitse Tehtävät-vaiheen yhdistämistä Esimerkkeihin (ei tehty; luvun rakenne ei kuulunut tehtävään).

## §0i Kirjavinkit: kuusi uutta kirjaa (opettaja 2026-11-17)
`content/fi/lukuvinkit.json` 14 → 20 kirjaa (Ehrlich, Press, Krauss, Ferguson, McEvoy–Zarate, Ruelle); järjestys helpoimmasta vaativimpaan; uusi `content/fi-easy/lukuvinkit.json` (selkoversio); en päivitetty. Tieteenhistoriallinen merkintä kirjan tekstissä (Tompkins, Ajan lyhyt historia, Thirty Years), ei uutta avainta. Lainamerkinnät ennallaan, uudet `false`. Uusien kirjojen linkit ovat Finnan hakulinkkejä (`Search/Results?lookfor=…&type=Title`), koska Finnan tietuetunnuksia ei voitu tarkistaa (pilviympäristön verkko esti `finna.fi`); opettaja korvaa ne tietuelinkeillä tarkistettuaan.

## §4b Kuuntele ja katso fysiikkaa / Listen & Watch Physics (PR #696, opettaja 2026-11-17)
`podcastit.html` fi/en/fi-easy (lähde `content/<lang>/podcastit.json`, `scripts/media_tips.py`, `templates/mediafilter.js`, `scripts/test_media.py`): moduuli-, tyyppi- ja lyhyt-suodatus, kieliversioiden väliset vinkit, linkki yläpalkissa ja valikossa. 24 suomenkielistä ja 23 englanninkielistä sisältöä; vain avatut ja nimeltä tarkistetut linkit; estetyn isännän ehdokkaat ja sisällöltään heikot jätettiin pois. "100 miljoonaa astetta" -ohjelmaa ei löytynyt (Tiedeykkönen-fuusiojakso kattaa aiheen). Opit: (1) yläpalkin valikkoraja nostettu 58 → 72 rem, koska englanninkielinen yläpalkki ei mahtunut yhdelle riville 1024 px:ssä CI:n fonteilla; (2) `site/` on rakennettava uudelleen jokaisen `site.css`-muutoksen jälkeen (tyylitiedoston versiotunniste); (3) matala (shallow) klooni pudottaa tehtävät sivuilta, joiden katselmointi tarvitsee historiaa (en fy7-6, fy7-16): rakenna täydellä historialla tai palauta sivu mainista.

## 4c. Kuuntele ja katso + Kirjavinkit: korjaukset ja kuvitus (2026-11-18)
Tavutusvirhe (`lang="en"` suomenkielisen laatikon ympärillä) korjattu, kolme kieltä; kielentarkistus (3 muutosta); kuvitus FY1–FY8 ja yläkuvat
(`scripts/page_art.py`, opettaja hyväksyy); kaappaukset `docs/audits/2026-11-18-kuuntele-ja-katso/`.

## §0i (toinen) Pysähdy ja mieti -pilotti (PR #699, 2026-11-18)
Opettaja hyväksyi pilotin 2026-11-18 (koordinaattorin välityksellä, kielikorjausten jälkeen). Merkintä ```pysahdy (kysymys, rivi `---`, vastaus; `scripts/stopthink.py`, `test_stopthink.py`), render `<aside class="stop-think">` + `<details>` "Vastaus", tyyli `templates/site.css`, tekstit `lang/*.json` `lesson.stop_think`. Sisältö: fy4-3 (3 kysymystä), fy4-4 (3), fy4-6 (4), fi/en/fi-easy. Laajennus muihin lukuihin vasta opettajan erillisellä päätöksellä.

### §6 FY9 B (2026-11-18, PR #715)
fy9-lampo (s7 `fy3-6/heating-line`, s8 `fy3-7/melting-curve`), fy9-kaasut (s8 `fy3-10/pt-suorat`, s9 `fy3-11/pv-isobaari`), fy9-aallot (s7 `fy5-12/ruudukko-tehtava`, s8 `fy5-13/kuvio-tehtava`), fy9-tasavirta (s7 `fy6-3/lamp-curve`, s8 `fy6-4/siirto-mixed`); fi / en / fi-easy, vain olemassa olevia kuvia, ei taulukkotehtävää, ei jaettuja muutoksia.
Kierros 1: tiede FAIL (4 kokonaisuutta, 4 estävää: s8 a:n alkulämpötila vain kuvan kuvauksessa; s9:n "kevyt mäntä" ja tarkkuus; merkitsevien numeroiden perustelut; sisäisen resistanssin laiminlyönti), ulkoasu FAIL lampo fi/fi-easy (desimaalipisteet), pedagogiikka FAIL kaasut (johdannon "viimeinen tehtävä"). Korjattu; kierros 2: tiede, pedagogiikka, ulkoasu PASS fi/en/fi-easy kaikissa neljässä.
Polish (ei uutta kierrosta): kuvien pienet asteikkotekstit 360 px:ssä; tasavirta s8 a ja s7 a–b limittyvät FY6-4:n siirtotehtävän ja lamp-curve-tehtävän kanssa (sama kuva); aallot s7 c:n mallivastaus ("ei täysin hiljainen") vs. oletus "ei huomioida voimakkuuseroa"; kaasut s9 c 1170 K epärealistinen koulun sylinterille; lampo fi-easy-ratkaisut vain osin yksinkertaistettu.
Opit: kehittäjä ajoi `git checkout content/` jaetussa työpuussa ja pyyhki toisen kehittäjän muutokset (kaasut tehtiin kahdesti): rinnakkaiset kehittäjät eri unit-kansioihin vaativat kiellon ajaa checkout/reset/stash. Playwright (`pip install -r requirements-ci.txt`) puuttui; layout-tarkistus unitille vaatii `build.py fy9-<id>` (preview) eikä lue muuten uusia tehtäviä.

## §8t Pienet korjaukset (koordinaattori 2026-11-18)
(a) Epädeterministinen build: ei toistunut. `build.py --all && build.py` kahdesti (eri `PYTHONHASHSEED`, `TZ`, `LC_ALL`, ajo juuresta ja kansiosta) tuotti identtiset `site/fy9-tasavirta*.html`; mainilla `git status` puhdas. Koodista ei löytynyt satunnaisuutta (`inquiry.choice_order` käyttää hash-siementä). Todennäköinen syy: `site.css?v=<sha8>` (ja muiden SHARED-tiedostojen versiotunnisteet) vaihtuvat jaettujen muutosten jälkeen, jos `site/` on rakennettu ennen niitä. Ei korjausta; jos toistuu, tallenna yksi diff. (b) Käsitekortti Coulombin laki (fi): kaavaan itseisarvo; en oli jo oikein; fi-easy käyttää fi-kortteja. (c) FY6:n kolme `physics-phrases-known`-riviä korjattu fi, en ja fi-easy; `FY6.tsv` poistettu; fy6-10:n tehtävät ja FY6 Sovella katselmoitu fi:ssä.

## §6 (FY9) Kuvatehtävien malli fy9-liike (PR #708, 2026-11-18)
Opettaja hyväksyi FY9-mallin 2026-11-18 klo 12.20 (koordinaattorin välityksellä; koordinaattorin ilmoitus, ei tässä PR:ssä todennettu). Malli: kaksi kuvatehtävää (s7, s8) unitin `sovella/tasks.json`:iin, olemassa olevat FY4-kuvat, ei jaettua muutosta. Avoimet: `round.py` ei tunne unit-tunnuksia (kierros käsin: `practice.py packet units/<id>`, `units.py hash`); uusi unit-kuva vaatisi `figcat.owners()`-muutoksen. Polish-löydökset PR:n kuvauksessa.

## §6 (FY9 C) Kuvatehtävät: sähkökenttä, magnetismi-valo, moderni, mittaaminen, kokeellisuus (PR #717, 2026-11-18)
Mallina #708; kaksi kuvatehtävää per kokonaisuus, fi / en / fi-easy, vain olemassa olevat figcat-kuvat (ei jaettua muutosta, ei opettajan kuvahyväksyntää). Tehtävät: fy9-sahkokentta s7 Alfahiukkanen levyjen välissä (`fy6-12/ex-vgraph`, 15 p), s8 Vihreä merkkivalo (`fy6-14/ex-led`, 15 p); fy9-magnetismi-valo s8 Laserkoe akryylilevyllä (`fy7-10/fit`, 15 p), s9 Käämin vuo ja induktiovirta (`fy7-5/flux-task-2`, 12 p); fy9-moderni s8 Betoniseinä (`fy8-13/vaimennus`, 13 p), s9 Galaksien etääntyminen (`fy8-16/hubble-t`, 13 p); fy9-mittaaminen s7 Jousen kalibrointi (`fy5-8/mittaus`, 13 p), s8 Pudotettu teräskuula (`fy4-2/fall-points`, 14 p; uusi mallikuvaaja s8-kuvaaja unitin figures.py:ssä); fy9-kokeellisuus s7 Liukukitkan mittaus (`fy4-6/mittaus`, 14 p), s8 Käämin magneettikenttä ja virhelähteet (`fy7-3/coil-fit`, 14 p). Taulukkotehtäviä ei (ei VERIFIED-rivejä `mafy-arvot.tsv`:ssä näille).
Katselmoinnit (delta, kolme kieltä, katselmoija kirjoitti jokaisen raportin itse): kierros 1: sähkökenttä PASS×3; magnetismi-valo tiede ja ulkoasu FAIL (s9:n "tuhannesosa" väärin päin; s9 b:n rivi leikkautui), pedagogiikka PASS; moderni PASS×3; mittaaminen tiede FAIL (s8 c aikavälin suunta väärin päin; s8 a "ei merkitsevä"), muut PASS; kokeellisuus pedagogiikka FAIL (s7 c paljasti vastauksen) ja tiede FAIL (s8 b:n lämpenemisperuste väärä), ulkoasu PASS. Kierros 2: magnetismi-valo, moderni, kokeellisuus PASS×3; mittaaminen tiede ja ulkoasu FAIL (s8 a:n kriteeri; s7 c:n kaavan kirjaimellinen `\n`), kierros 3 PASS×3.
Opit: (1) kehittäjät kirjoittivat unit-tehtävien kaavariveihin kirjaimellisen `\n`:n (JSON-merkkijonossa `\\n`); `check_layout` ei huomaa sitä, vain renderöity KaTeX-virhe paljastaa; tarkista latauksella (`json.load`, merkkijonot joissa `\n`). (2) Lukujen kuvaa käytettäessä kahden kohdan luku (s8 a, s9 a) toistaa helposti luvun omaa tehtävää: kysy eri suure. (3) Työntekijöiden jaettu scratchpad: samannimiset skriptit kirjoittivat toistensa tiedostoja (magnetismi-valon skripti typisti fi `solutions.md`:n, moderni sai magnetismi-lohkoja); käytä yksikkökohtaisia skriptinimiä tai ei skriptejä. (4) 360 px:n `check_layout` ajettiin jokaisen yksikön jälkeen; leikkautuvat laskuketjut jaettiin aligned-riveiksi. (5) `screenshot.py fy9-<yksikkö> --lang <kieli>` toimii `ci_env.py run`:illa; Sovella-tehtävät ovat yksikkösivun harjoitusvaiheessa.
Avoimet (polish, kirjattu, ei uutta kierrosta): fy9-moderni s8 a:n "Yleisiä virheitä" -rivi laskee vielä vanhoilla arvoilla ("μ = 16 / 20 cm = 0,80"; nykyisillä pisteillä 4 / 10 cm = 0,40 1/cm) kaikilla kielillä; fy9-mittaaminen s7 c:n rubriikissa 1,2/30,0 ≈ 4,1 % (1,22 antaisi 4,07 %); fy9-magnetismi-valo s8 a ja s9 a toistavat lukujen fy7-10-L2-09:n ja fy7-5-L2-08:n lähtökohdan (eri kysymykset b–d); fy7-5/flux-task-2:n fi-alt-teksti ("käämin läpi") on kuvan omistajan tiedostossa; jaetut kuvat pieniä 390 px:ssä; en-yksiköissä `### Yleisiä virheitä` ja `### Hyväksytään myös` -otsikot suomeksi (jäsentimen avaimet). `round.py`:n unit-tuki puuttuu edelleen (kierros käsin).

## §8t-jatko FY6 Sovella-hionta (PR #730, 2026-11-18)
Opettajan rajaus: (a) alakohdat eivät paljasta seuraavan alakohdan vastausta: s2 b ("todellisuudessa" pois), s3 b ("kun ilmanvastusta ei oteta huomioon" → "Kerro oletuksesi", oletus rubriikissa ja ratkaisussa), s3 c ("paljon pienempi" → "poikkeaa"), s4 b ("miksi osuus on suurempi" → "Vertaa osuutta jännitteen suhteelliseen pienenemiseen ja selitä ero"); (b) s1: ajautuma määritellään tehtävätekstissä, ratkaisu kertoo ajautumisnopeuden (0,03 V / 6 min ≈ 0,005 V/min) ja missä malli on idealisoitu ($E$ ja $R_\text{s}$ vakioina), sama rubriikin `error_sources`-kohdassa. Ei uusia tehtävätyyppejä, kuvia tai käyttöliittymätekstejä. fy6-5 `lesson.md:291` "sisäenergiakseen" → "sisäenergiaksi" (fi, fi-easy). Katselmoinnit: Sovella fi, en, fi-easy ja fy6-5 fi, fi-easy delta, tiede/pedagogiikka/ulkoasu PASS; en:n ja fi-easyn Sovellasta ei oteta kaappauksia (`screenshot.py` kuvaa Sovellan vain suomeksi), ulkoasuraportti perustuu diffiin ja suomenkielisiin kaappauksiin.
Avoimet (polish): `answers.py` ei laske ajautumisnopeutta (0,03 / 6); s3 c:n ratkaisun "Kysytty"-rivi sanoo vielä "paljon pienempi" (ratkaisun takana).

## [loki] 8g FY7. Mallivastaukset perusperiaatteesta (PR #726, claude/8g-fy7, 2026-11-18)

Tehty: luvut fy7-1…fy7-16 (kaikki kolme kieltä), Sovella (fi, en, fi-easy) ja esimerkkikoe (fi; en- ja fi-easy-koetta ei ole). Kaava-vaihe on `aligned`-lohko: perussäännöt, johdettu kaava, symbolinen sievennys loppuun; Sijoitus, vastaukset, toleranssit, tunnisteet ja luvut ennallaan. Jätetty ennalleen kohta, jossa Kaava on jo yksi peruslaki tai määritelmä, sekä sanalliset tehtävät. Kaavojen matematiikka on kaikilla kielillä sama (vain alaindeksien sanat ja desimaalimerkki eroavat).
Työtapa: yksi developer (Sonnet medium) per luku, 11–23 ratkaisua per luku, noin 75 k kontekstia per luku; tarkistukset `check_solutions`, `check_i18n`, `lint_lesson`; sitten `round.py`, katselmoinnit kielittäin ja rooleittain 5 luvun erissä. Science carry en/fi-easy:lle toimi vain, kun kaavat olivat samat (en: desimaalipiste ja englanninkieliset alaindeksit eivät vertaudu).
Katselmointilöydökset korjattu: fy7-2 L2-04 (ei oleteta ΣF = 0, vaan F_m = G), fy7-5 L1-03 (varaus |q|), fy7-13 L2-03 (rivi d = kλ/sinθ), fy7-16 L3-01 (nimetty määrä, ei uutta symbolia N), fy7-7 L2-06 (poikkeaman vasen puoli), en fy7-6 ja fy7-10 (suomenkieliset alaindeksit), fy7-11 L1-05 (rivin jako, 352 px:llä 7 px liian leveä).
Opit: (1) `check_layout.py` 352 px:llä löytää sen, minkä CI:n Chromium leikkaa 360 px:llä; aja se aina uusille pitkille Kaava-riveille. (2) Kehotteessa "lyhyt vastaus" ei saa tarkoittaa, ettei katselmoija kirjoita raporttitiedostoa. (3) Valmis `round.py` ei tee kaappauksia 360/390 px:n tehtäväsarjoista: ulkoasukatselmoija näkee vain 1280 px:n kaappaukset, puhelimen leveys jää `check_layout.py`:n varaan. (4) Rakenna site/ vasta, kun kaikki katselmoinnit ovat voimassa.
5d FY7: 26 tähderiviä pois (rivit, joiden kaava ei enää ole missään tekstissä tai JSON-merkkijonossa; ensimmäinen yritys poisti 29 ja löysi kolme liikaa, koska `exercises.json`:n kaavojen kenoviivat ovat JSON:ssa kahdennettuina: CI leikkasi fy7-14:n vihjeen kaavan); 30 jää (Sovella-sarjan 18 riviä, joiden juurikaava ei jakaudu riveiksi, ja yksittäiset kaavat fy7-2, fy7-12, fy7-14, fy7-4).
Avoimet huomiot (Polish, ei uusia kierroksia): koe k3-c, k4-c, k6-a, k6-c: sievennys ei aivan loppuun (Kaava päättyy useaan tuntemattomaan, koska Sijoitus laskee ne jonossa); koe k4-b käyttää derivaattaa; fy7-8 L3-04 ja L2-09; fy7-10:n näennäissyvyystehtävän Kaava on yhä yksi ketju; fy7-14 L1-05 ensimmäinen rivi on ehto, ei laki. fy7-14:n lessonin Tiivistelmä-luettelon 3 px:n ylitys 1280 px:llä (`fig-text`; kapeassa sarakkeessa sana "Heijastuksenestopinnoitteessa") korjattu sanamuodolla "Heijastuksen estävässä pinnoitteessa" (fi, fi-easy; lessonin delta-katselmoinnit läpi; koordinaattori pyysi korjauksen tähän PR:ään); löydös oli olemassa jo mainissa mutta tulee esiin vain, kun PR koskee sivua; en- ja fi-easy-Sovellalle ja koekatselmoinneille ei ole omia kaappauksia, vaan suomenkieliset.

## [loki] 15 FY7 8g-polish (PR #840, claude/15-fy7-polish, 2026-11-24)

Tehty (opettaja 2026-11-24 "I agree on 1-4"): Kaava sievennetty symbolisesti loppuun koe k3-c, k4-c, k6-a, k6-c (fi); koe k4-b ilman derivaattariviä (e₀ = NBA·2πf kuten luvussa fy7-7; Periaatteeseen kerroin N); fy7-8 L3-04 ja L2-09 sekä fy7-10:n näennäissyvyys (α₁ = arctan(h′ tan α₂ / d), oma rivi) kolmella kielellä. Luvut, vastaukset, toleranssit ja tunnisteet ennallaan; ei kuvamuutoksia, ei uusia UI-tekstejä, ei jaettuja tiedostoja. Koe on vain suomeksi.
Katselmoinnit: tehtäväsarjat fy7-8 ja fy7-10 delta, fi/en/fi-easy, kierros 1, kaikki PASS. Koe full, kierros 1: tiede ja pedagogia PASS, visuaalinen FAIL (k4-b Sijoitus irtonainen tulosrivi; k6-c Muunnokset/Sijoitus alkoivat "= …"); korjattu, kierros 2 kaikki PASS (hash addb9d598021ee63). 360 px:n leikkaus (fy7-10 Kaava, koe k6-c) löytyi `check_layout.py`:llä ja korjattiin ennen katselmointeja.
Opit: (1) `round.py` vaatii `pip install -r requirements-ci.txt` ja kestää yli 10 min per luku; aja taustalla. (2) Katselmoijan on kirjoitettava raporttitiedosto itse ja SCOPE-rivin on oltava muotoa `SCOPE: delta <luokat> from <hash> base <commit>`; `reviews.py verify` löytää puutteet. (3) en- ja fi-easy-tehtäväsarjojen pakettien base voi olla vanhempi kuin suomenkielisen, jolloin katselmoija näkee myös aiemmin mainissa olleet muutokset (fy7-10 L1-09, L2-09); ne tulivat katselmoiduiksi samalla.
Avoimet huomiot (Polish, ei uusia kierroksia): Sijoitus ei sijoita viimeiseen symboliseen muotoon (koe k3-c, k4-c, k6-a, k6-c; fy7-8 L3-04; fy7-10 näennäissyvyys), koska osat kysyvät välisuureet; fy7-8 L3-04:n Kaavasta puuttuu R = 0,040 Ω/km · s; koe k6-a:n osuus P_h/P ei ole Kaavassa; koe k4-b:n Kaava ei avaudu |e| = NΔΦ/Δt; koe k3-d "vastus saisi lämpöä" (P1); fy7-10 L2-09:n lukema 0,30/0,90 vs. sovitus 0,294/0,890 ja answers.py:n kommentti 1,49 vs. koodin 1,50; fy7-14 L1-05 ensimmäinen rivi on ehto (aiempi huomio).

0i Jaettu (PR #782, opettaja 2026-11-21): `stopthink.as_html`-vastaus ajetaan `mathlayout.display_chains()`:n läpi (FY7 #779), `figimage.code_of` tunnistaa `<moduuli>-koe` ja `<moduuli>-sovella` (FY4 #780); testit `test_stopthink.py` ja `test_figimage.py`; 73 sivua muuttui, del=0. Käsin jaettuja ketjuja FY3/5/6:n Pysähdy-vastauksissa ei yhdistetty: yhdistys poistaisi sanoja ("joten", "Se on"), joten se ei ole `reflow`-luokkaa vaan sisältömuutos täysine katselmointeineen (fy3-4, fy5-3, fy5-9, fy6-4, fy6-6…fy6-8, fy6-11…fy6-16; fy5-16 ei ole jaettu ketju). Koordinaattori kirjaa mahdollisen myöhemmän sisältötyön jonoon.

22 Tehtävän pieni taulukko ja kuva vierekkäin leveällä näytöllä (opettaja 2026-11-19, malli fy8-3): tehty PR #751 (build.py / site.css, check_layout-tarkistus; kuvat hyväksytty opettaja 2026-11-19 klo 12.4x).

## [loki] 8g FY1. Mallivastaukset perusperiaatteesta (PR #813, claude/8g-fy1, 2026-11-23)
- Laajuus: kaikkien kahdeksan luvun tehtävien (fi, en, fi-easy), Sovellan (fi, en, fi-easy) ja kokeen (fi) mallivastausten Kaava-vaihe alkaa perusyhtälöistä ja johdetaan symbolisesti; vain `**Kaava:**`-rivit muuttuivat (yhteensä noin 520 riviä), vastaukset, toleranssit ja tehtävät ennallaan. fy1-1 ja fy1-8 kohdan 8j ohitus ei vaikuttanut tähän (8j:n kysymys koskee vain pohdinnan kertaustehtävää). Ei mekaanisia 0f-tähteitä FY1:lle muuta kuin mitä katselmointi vaati.
- Katselmoinnit: kierros 1 löysi kaksi tiedettä koskevaa virhettä, jotka korjattiin: fy1-5-L1-09 (kaava väärinpäin) ja fy1-6-L2-04, L3-01, L3-02 (Kaava-rivit siirtyneet väärän tehtävän alle), sekä fy1-8-L3-02 ja L3-05 (jäähtymisnopeus $r = -\Delta T/\Delta t$, etumerkki). Kierros 2 PASS kaikille kolmelle kielelle. Sovella ja koe: kaikki PASS kierroksella 1.
- Jäi (polish, ei estä): fy1-3 L2-rako ja fy1-7 tiheystehtävä ovat jo perusmääritelmiä yhdellä rivillä; fy1-3 rivi 143 viimeinen rivi toistaa suhteen; fy1-6-L3-02:n Kaava päättyy $t_2 = v_2/g$:hen; koe k5 c: arvauskaavion rubriikki 7,1–8,3 vs. 8,35 (ehdotus 7,1–8,4); k5 c: ΔV = 2·0,5 ml sisältää luvun symbolisessa vaiheessa; k7 d "tarkka arvo" → "oletetaan tarkaksi"; Sovella s1 b: Annettu mainitsee t = 0,4–2,0 s, sovitus t ≥ 0,6 s. Koe k6 ja k7 ovat molemmat mittausaineistotehtäviä.
- Huomio: `check_lesson.py fy1-2` epäonnistuu `check_choices.py`-tarkistukseen (oikean vaihtoehdon paikka 3: 46 % > 45 %, FY1:n 24 valintatehtävää); virhe ei johdu tästä PR:stä (inquiry.json ja exit-ticket ennallaan), joten fy1-2:n paketit tehtiin `--skip-checks`-valinnalla. Korjaus kuuluu erilliseen kohtaan.
- Reviewerien vapaamuotoiset `SCOPE:`-rivit poistettiin raporteista (`reviews.py verify` hylkää muun kuin added-exercise-deltan SCOPE-rivin).
- Opetus: pakettien diff näyttää `aligned`-lohkojen `\\`-rivinvaihdot poistettuina; reviewer arvioi tiedoston, ei diffiä. Kaava-rivien rinnakkaisessa kirjoituksessa (viisi kehittäjää) kolme riviä siirtyi väärän tehtävän alle: ohjeeseen "pidä rivi omassa tehtävässään, tarkista `git diff` tehtävän otsikoita vasten".

8 Virhekäsitys ja tiivistelmä avattaviin laatikoihin (opettaja 2026-11-13): sivupohja #713; "Yleinen virhekäsitys" -osa kaikissa FY1–FY8:n luvuissa (tarkistettu 2026-11-23, tekijät FY4 ja FY7 sekä grep). Kohta poistettu jonosta.

8f Animoitu kuva (opettaja 2026-11-13): pilotti fy3-8 #649; FY3 fy3-9, fy3-3 #757; FY4 fy4-10 #761 (opettaja 2026-11-19 "ok"). Kohta poistettu jonosta.

## [loki] 8g FY8 ja 15 fy8-9 (PR #823, claude/fy8-8g-15, 2026-11-23)

Tehty: 8g FY8: luvut fy8-1…fy8-16 (kaikki kolme kieltä; Kaava-vaihe perusperiaatteesta, `aligned`-lohko), Sovella (fi, en, fi-easy) ja esimerkkikoe (fi). Sijoitus, vastaukset, toleranssit, tunnisteet ja luvut ennallaan; jätetty ennalleen kohdat, joissa Kaava on jo yksi peruslaki tai määritelmä, sekä sanalliset tehtävät. 15 fy8-9: "säteilykvanteista" → "ionisoivista hiukkasista ja fotoneista", esimerkin 97,65 → 97,6 MBq, Geiger-kuvatekstiin "taustan vähentämisen jälkeen" (fi, en, fi-easy).
Työtapa: yksi developer (Sonnet medium) per luku, Sovella ja koe erikseen; `round.py` luvuittain; katselmoinnit rooleittain ja kielittäin 5–6 luvun erissä (science Opus medium, pedagogy ja visual Sonnet medium), uusintakierros fy8-6:lle, fy8-16:lle ja Sovellalle.
Katselmointilöydökset korjattu: fy8-6 L2-06 (h₀:n 10⁻³⁴ pudonnut), fy8-6 L1-05 ja L3-04 (sovitettu suora ei kulje origon kautta: U_k ≈ (h/e)f + b), fy8-16 (\frac → \dfrac Kaava-riveillä), Sovella fy8-s3 d (36 cm:ssä lähde on vielä ≈ 3σ taustan yläpuolella; vastaus ja kriteeri: kauempana sen peittää pian taustan satunnainen vaihtelu).
Opit: (1) Developer pudotti kerran potenssin (10⁻³⁴) Kaava-rivistä kaikilla kolmella kielellä; pedagogiakatselmointi löysi sen: pyydä kehittäjää tarkistamaan jokainen vakio ja yksikkö Kaava-riveiltä. (2) Lint vaatii ensimmäiselle Kaava-riville `=`; ensimmäinen yhtälö on siksi samalla rivillä kuin `**Kaava:**`. (3) `reviews.py verify` johtaa raportin SCOPE-rivin itse (`SCOPE: delta <luokat> from <hash> base <commit>`, hash ja commit mainin edellisestä PASS-raportista, luokat `changes()`:sta); paketin viimeisen raportin lainauksesta ei saa kopioida SCOPE-riviä. (4) Rinnakkaiskatselmoijia saa olla 20 kerrallaan.
Avoimet huomiot (Polish, ei uusia kierroksia): fy8-6 L3-04 Kaava alkaa yhä `eU_k = hf` (olisi ≈), fy8-6 L3-01 `k = h/e`; fy8-11 11-11 tehtävätekstissä ylimääräinen piste reaktion jälkeen; fy8-9 `lesson-answers.py`:n kommentti 97,62 (oikea 97,65); fy8-10 L1-03 Kaava kehämäinen; useiden lukujen Kaava-rivit ovat luettelo, ei ketju (fy8-8 L2-05, L2-07, L3-03, fy8-11 L3-05); fy8-13 L2-10 puoliarvopaksuus eroaa luvun arvosta; fy8-14 L2-08 toleranssi.

## [loki] 15 FY4-polish fy4-4 (claude/fy4-15-polish, 2026-11-23)

Tehty (fi, en, fi-easy): koe 2 vaatii kolme mittausta (`min: 3` kokeessa ja ennusteen 2 paljastuksessa; simulaation massavalikossa on kolme arvoa); esimerkin kaava- ja sijoitusvaiheen `aligned`-rivit tasattu yhtäsuuruusmerkkien kohdalle (`\phantom` pois). Ennallaan: `valitse_d`-kuva (piirretään myöhemmin, opettaja 2026-11-23), tunnisteet, vastaukset ja UI-tekstit.
Katselmoinnit: 9 (science Opus medium, pedagogy ja visual Sonnet medium, kolme kieltä), kaikki PASS, ei Blocking-löydöksiä. Avoimet Polish-huomiot (ei uutta kierrosta): "mittaukset" vs. "mallin arvot" simulaatiolukemista; esimerkin Järkevyys-vaihe sisältää toisen ajatuksen; "Valitse oikea voimakuvio" -otsikko; en: "the element" → "the slab", "ten percent" LaTeXiksi; fi-easy: "verrannollinen" selittämättä, check-3:n kysymys ei viimeisenä.

## [loki] 8g FY5. Mallivastaukset perusperiaatteesta (PR #814, claude/8g-fy5, 2026-11-23)
- Laajuus: luvut fy5-1…fy5-17 (fi, en, fi-easy), Sovella (fi, en, fi-easy) ja esimerkkikoe (fi). Vain `**Kaava:**`-vaiheet muuttuivat: `aligned`-lohko, perussäännöt ensin, sitten johdettu kaava, symbolinen sievennys loppuun; Sijoitus, vastaukset, toleranssit ja tunnisteet ennallaan. Yhden lain tai sanalliset tehtävät jätettiin ennalleen. Kaavat ovat samat kaikilla kielillä (vain `\text{…}`-alaindeksit ja desimaalimerkki eroavat). Muut muutokset: kappalejakoja ja kuusi leveää riviä jaettu 352/360 px:n mukaan (fy5-1 L2-06, fy5-2 L2-02 ja L3-01).
- Työ: Sonnet-kehittäjät luku kerrallaan, katselmoinnit rooleittain ja kielittäin 5–10 luvun erissä (science Opus medium, pedagogy ja visual Sonnet medium); en- ja fi-easy-tehtävien science-katselmointi kulki suomen PASSista, kun luvut olivat samat.
- Katselmointilöydökset korjattu (kierros 1): fy5-2 L2-07 (M tarkoitti sekä momenttisummaa että massaa: alku `m g r_1 = M g r_2`), fy5-4 L3-05 (vaakasuoran/pystysuoran voiman rivit, ΣF_y = mg), fy5-7 7-19 (`k` pois `\text`-tilasta), fy5-8 L3-02 (`E_alku = E_loppu`, sitten `½kx² = mgh`), fy5-1 L2-07 (d ja e nimetty Kaava-vaiheessa). Kierros 2 PASS kaikille korjatuille.
- Ei 0f-tähteitä: 5d FY5.tsv:n 16 riviä ja fy5-7 `x = A\sin(…)` ovat yhä tekstissä (ei poistettavia rivejä), 8l-b:llä ei FY5:n jäännöstä.
- Kulutus: koko 8g-sessio kirjattu kerran (`fy5-1/review/usage.tsv`), ei luvuittain.
- Avoimet huomiot (Polish, ei uusia kierroksia): fy5-2 L2-02, L2-05, L3-02, L3-04 käsin jaetut `\quad`-rivit ja L3-01 päättyy `x - x_2 = …`; fy5-4 L3-01 ja L3-03 pyöristävät rajan väärälle puolelle (vastauksen muutos, oma kohtansa), L3-05:n jakorivi puuttuu; fy5-6 L3-02 ei yhdistä Δv:tä; fy5-10 L3-rajaus ja fy5-11 L1-02, L1-03, L2-06, L3-05 Kaava yhä luettelo; fy5-12 L3-05 rivi Δs = ½λ; fy5-13 L3-05 f_n-suhteet; fy5-16 `I = 2^n I_v` olisi ≈; Sovella s3 d (rivi ½m_eff v² = ½kA²) ja s4 c, d; koe k3 a ja k5 b yksirivinen Kaava, k6 c T celsius-lämpötilana.

## [loki] 8g FY6. Mallivastaukset perusperiaatteesta (PR #815, claude/8g-fy6, 2026-11-23)

Tehty: luvut fy6-1…fy6-16 (kaikki kolme kieltä), Sovella (fi, en, fi-easy) ja esimerkkikoe (fi). Kaava-vaihe on `aligned`-lohko: perussäännöt, johdettu kaava, sievennys; Sijoitus, vastaukset, toleranssit ja tunnisteet ennallaan (poikkeus: Sovella s4 a–b:n merkitsevät numerot 14,9 J, 6,86 J, 46,2 % ja rubriikin selitys, fy6-5 L3-04:n Sijoitus lyhennetty johdon siirryttyä Kaavaan). Kohta 20: Sovellan vastauksen paljastavat alakohdat (s1 a/b/d, s2 d, s3 a, s4 d) sanottu uudelleen; pariston jännitteen hidas muutos on "ryömintä" ja varauksenkuljettajien ajautumisnopeus (alle millimetri sekunnissa) on eri asia. Kohta 15: "sisäenergiakseen" ei esiinny enää missään fy6-5:n tiedostossa.
Työtapa: yksi developer (Sonnet) per luku, sitten `round.py` ja katselmoinnit kielittäin ja rooleittain 3 luvun erissä; Opus tiede, Sonnet pedagogiikka ja ulkoasu.
Katselmointien löydökset korjattu: fy6-7 L3-04 (väärä rivi S = aE), fy6-5 L3-04 (I_2:n johto puuttui), Kirchhoffin merkintä (ΣΔV = 0 siellä missä luku sen opettaa, fy6-2 ja fy6-4 ilman Σ-etuliitettä), 360 px:n leveys (fy6-4, fy6-5 L3-04, fy6-16 L2-07, koe k3), fy6-14 en `\text{osuus}`, Sovella (ajautumisnopeuden suuruus, massa/paino, merkitsevät numerot), koe k1 b:n palaute, fy6-2 ja fy6-4:n rivien kohdistus.
Opit: (1) `round.py` ja `check_lesson.py` tarvitsevat isäntäkoneella `pip install -r requirements-ci.txt` (node on valmiina), `ci_env.py run` ei kelpaa roundiin (ei Nodea). (2) Taustalle käynnistetty `round.py` kuolee, kun kontti nukkuu; aja se etualalla luku kerrallaan. (3) Katselmoijan SCOPE-rivi on muotoa `SCOPE: delta <luokat> from <hash> base <commit>`; `reviews.py check-report <id> --lang <l> --exercises` tarkistaa sen. (4) Kaava-lohkon `\Sigma I &= 0 \Rightarrow …` ‑muoto ei kohdistu ja Kirchhoffin lait kirjoitetaan luvun omalla merkinnällä; pitkä rivi (>~30 merkkiä vasen + oikea) ylittää 360 px:n, jaa `\\ &\quad`. (5) Sovella ja koe: `screenshot.py` kaappaa vain fi-sivun.
Avoimet huomiot (Polish): katselmointien Polish-muistiinpanot ovat kunkin luvun `review/*.md`-tiedostoissa (mm. fy6-2 symboli s kolmessa merkityksessä, fy6-9 U_s = R_s I, fy6-15 en alaindeksit R_k, I_j, koe k7 c/e menetelmän nimeäminen, Sovella s4:n vähäinen itsenäisyys).

## [loki] FY9 tasavirta s7/s8 → 15 p (PR #841, claude/fy9-tasavirta-15p, 2026-11-24)
Opettaja 2026-11-24 kohta 4. s7 (16 p) ja s8 (18 p) ylioppilaskokeen 15 pisteeseen: `units_precision`-kriteeri pois s7 a:sta ja s8 a–c:stä, osien pisteet −1 (s7: 3, 3, 5, 4; s8: 4, 4, 3, 4). Tehtävätekstit, vastaukset ja mallivastaukset ennallaan; fi, en, fi-easy. `teacher.md`: yhteensä 125 p (20 + 7×15). Valmentajan indeksi ei muuttunut. Katselmoinnit (tiede, pedagogiikka, ulkoasu; delta) PASS, yksi kierros.

## [loki] 8g FY3. Mallivastaukset perusperiaatteesta (PR #849, claude/8g-fy3, 2026-11-24)
- Laajuus: luvut fy3-1…fy3-16 (fi, en, fi-easy), Sovella (fi, en, fi-easy) ja esimerkkikoe (fi). Kaava-vaihe alkaa perusyhtälöistä, sitten johdettu kaava, symbolinen sievennys; Sijoitus, vastaukset, toleranssit ja tunnisteet ennallaan (muutama pitkä Kaava-rivi jaettu 360/390 px:n mukaan: `&\quad`-jatkorivit ja nimetyt apusuureet K, N, E_yht).
- Katselmointilöydökset (kierros 1–3) korjattu: fy3-1 L3-04 "jousen vakio" -> (c = x/F); fy3-10 en symbolit b; fy3-14 ja fy3-16 Kaava-rivit ilman `array`-osoittajia, rivit `X &= Y`; fy3-15 L3-04 loppurivi ΔP_o ja Annettu 0,560 P_o,CHP (vanha virhe, fi/en/fi-easy); fy3-8 L3-04 Vastaus a): "käytännössä 13 mm" (vanha virhe, alaraja alas) -> koordinaattorin luvalla "käytännössä vähintään 14 mm", poistettu kierroksella 3 koska tallennettu vastaus 13,2 (tol 0,03) hylkäsi 14:n; Sovella s3 c Kaava säiliön kahdesta tilasta, litra `\textsf{l}` (vanha virhe, `\text{l}` näytti numerolta 1).
- fy3-8 L3-04 Vastaus a): fi-easy-science FAIL kierroksella 3 ("kahteen numeroon pyöristettyinä" antoi 13 mm, alaraja alas, P7). 4. kierros: opettajan lupa 24.11 klo 17.25 (koordinaattorin kautta, "go with your recommendations"): lause "g_min = 13,2 mm (alaraja pyöristetään ylöspäin: vähintään 14 mm)" fi, en ja fi-easy, tallennettu vastaus 13,2 ja toleranssi 0,03 ennallaan; kaikki yhdeksän delta-katselmointia PASS. Polish: vastaustarkistus (tol 0,03) hylkää 14 mm, koska vastaus ja toleranssi pidettiin ennallaan (oma kohta, jos halutaan).
- Opit: (1) pakettien diff litistää `aligned`-lohkot yhdelle riville, katselmoijan on luettava tiedosto; (2) vapaamuotoinen `SCOPE:`-rivi raportissa kaataa `reviews.py verify`:n: pakettiin ei pyydetä SCOPE-riviä delta-katselmoinneissa, kehota katselmoijaa jättämään se pois; (3) käsin tehty `array`-osoittaja tai `&\quad`-rivi ilman `&`:ää rikkoo yhtäläisyysmerkkien tasauksen; käytä nimettyjä apusuureita; (4) `\text{l}` litrana näyttää numerolta 1: aina `\textsf{l}` (lint ei huomannut Sovellan tiedostoja).

## 17f PR 1: kaavahakemisto (PR #873, opettaja hyväksyi tekstit ja kuvat 2026-11-26)
`scripts/kaavahakemisto.py` + `build.py`: `kaavat.html` joka kielelle `docs/*/kaavanimet.tsv`-listoista (vain MAFY-nimelliset kaavat, `=`-rivit saman kaavan muotoina, `+`-rivit pois; vain kielessä julkaistut luvut ja yksiköt). Linkit Käsitteet- ja Näin opiskelet -sivuilta (K9), ei valikon kohtaa. Tekstit `lang/*.json` `kaavat`. Kuvat `docs/audits/17f-pr1/`. Huom.: `docs/fy1/kaavanimet.tsv` rivit 69–70 ovat rikki (`\rho` on tallentunut rivinvaihdoksi); hakemisto ohittaa ne, taulukkoa ei korjattu.

## 17f PR 2: simulaatiogalleria (PR #878, opettaja hyväksyi tekstit ja kuvat 2026-11-26 tässä sessiossa)
`scripts/simulaatiogalleria.py` + `build.py`: `simulaatiot.html` joka kielelle; jokainen julkaistu luku, jonka `meta.json` sanoo `"sim": true` (96 lukua FY1–FY8), omana laattanaan moduuleittain (`cardgrid.py`, ilman kuvaa), linkki `<id>.html#tutki`. Simulaatiolla ei ole omaa nimeä, joten laatassa on luvun numero ja nimi. Linkit Käsitteet- ja Näin opiskelet -sivuilta (K9), ei valikon kohtaa. Tekstit `lang/*.json` `simulaatiot`. Kuvat `docs/audits/17f-pr2/` (ennen-kuvat: sama sivu ilman uutta linkkiä).

## 17c PR 1: yleisvirheiden tunnistus (PR #881, tekstit ja kuvat opettajalle tekijäsessiossa)
`templates/virhe.js` → `window.flMistake(arvo, vastaus, toleranssi, yksikkö, askel)`: puhdas funktio, palauttaa `sign` (arvo ≈ −vastaus), `magnitude` (suhde 10^±1…±9), `time` (suhde 3,6, 60, 3600 tai käänteisluku; vain yksiköille, joissa on aika: s, min, h, a, /s, W, Hz, A, Bq; katselmoinnin löydös: voiman tai pituuden tehtävää ei neuvota tarkistamaan aikaa) tai `kelvin` (ero ≈ 273,15, vain yksiköille K ja °C; tarkistetaan heti etumerkin jälkeen ennen kertaluokkaa), muuten `null`; ei koskaan kun vastaus tai arvo on 0; sama toleranssi kuin tarkistuksessa. `lesson.js` osa 1 kutsuu sitä, kun tulos on `no`; tehtävän oma `mistakes` (inquiry.js) ajaa sen ohi. `fl:attempt`-tapahtuman `detail.mistake` on yleiselle merkkijono, omalle indeksi (`FY9_ADAPTIVE_PLAN.md` kohta 4). Lomakkeille uusi `data-unit` (build.py, inquiry.py). Tekstit `lang/*.json` `js.check_mistake_*`; vanha `check_magnitude` jää varalle (suhde yli 900, ei tasan kymmenen potenssi). Ei uutta tallennusta, ei tehtävien muutosta, katselmoinnit eivät vanhene. Testit: `scripts/test_virhe.py` (CI checks-2), `test_inquiry.py` (oma voittaa yleisen). Kuvat `docs/audits/17c-pr1/`.

## 17e: luokan yhteenveto (PR #882, opettaja hyväksyi tekstit ja kuvat 2026-11-26 tässä sessiossa)
`Code.gs` `rlClass_` (tulee `rlOverview`-kutsun mukana, `cls`): luvuittain tehtävittäin palauttaneet, vastanneet, pisteiden jakauma ja keskiarvo; tavoitteittain itsearvion tasojen lukumäärät; laskutehtävittäin oikein/lähellä/väärin ja yleisvirheet (17c). Ei nimiä. Luvun arvio sivun omalla säännöllä: `flParse` ja `flJudge` siirretty `virhe.js`:ään (`lesson.js` käyttää niitä), `Virhe.gs` generoidaan `palautus_tasks.py`:llä. Taulukkoon uusi sarake *Numerovastaukset* (JSON, tehtävät joilla yksi tarkistuslomake; `Tehtavat.gs` `checks`); vanhat rivit täydennetään seuraavassa tuonnissa. Tekstit `Review.html` ja `kieli-en.js`. Testit `test_luokka.py`, `test_palautus.py`. Kuvat `docs/audits/17e/`. Ei tehty: valintojen jakauma; pienen ryhmän piilotus (opettaja: ei tarvita).

## 29.2: fy2-6 aineistotehtävä karkausvuoden tunneilla (PR #888)
`data-fi` (fi, fi-easy, en) ja `lesson-answers.py`: 20 200 GWh : 8 784 h = 2,30 GW (oli 8 760 h, 2,31 GW), sama kuin L2-08. Opettaja hyväksyi muutokset sellaisinaan tässä sessiossa 2026-11-27 (`approve-text`, `docs/teacher-text.tsv`, myös uudet fraasit "karkausvuosi"); science- ja pedagogy-delta PASS kolmella kielellä, visual carry; luvun muut 8 760 h -kohdat eivät koske vuotta 2024. Polish: tiivistelmän "vuoden tuntimäärä 8760 h" voisi olla "tavallisen vuoden".

## 17e PR 2: valintojen jakauma luokan yhteenvetoon (PR #886)
`Tehtavat.gs` saa tehtäville, joilla on tasan yksi valintakohta, `choice` (vaihtoehdot sivun järjestyksessä, oikea, kysymys; `palautus_tasks.py`). Taulukkoon uusi sarake *Valinnat* (JSON `{tehtävä: vaihtoehdon numero}`, olemassa olevasta v3-vastauksesta; tiedostomuoto ennallaan, vanhat rivit täydennetään tuonnissa kuten numerot). `rlClass_` laskee `pick`, `Review.html` näyttää osion *Valinnat* (heikoimmat ensin). Löydös: viidellä englanninkielisellä sivulla (fy3-11, fy3-16, fy5-2, fy7-10, fy8-1) `virhe`-tehtävän vaihtoehdot ovat eri järjestyksessä kuin suomeksi (englannin "no mistake" ei osu `inquiry.no_error`-sääntöön), joten niiden englanninkielisiä valintoja ei lasketa (`skip_en`); itse syytä (sääntö tai teksti) ei muutettu tässä, koska se vanhentaisi katselmoituja sivuja. Testit `test_luokka.py`, `test_palautus.py`. Kuvat `docs/audits/17e-pr2/`.

## 29.3: fy3-13 teorian loppu ja L3-03 viimeinen kysymys (PR #889, opettaja hyväksyi tekstit 2026-11-27 tässä sessiossa)
Teorian loppu opettajan sanamuodolla (fi, fi-easy, en), L3-03:n viimeinen kysymys "Ehdota yhtä mahdollista syytä…" ja malliratkaisu (nollapistevirhe + testi) kolmella kielellä; vastaus 1,86 ja kuvat ennallaan. Hyväksyntä `docs/teacher-text.tsv` (approve-text), katselmoinnit none.
- 29.4 (2026-11-27, opettajan muutoslista kohta 4): fy7-5 teorian alku puhuu vuon muutoksesta (opettajan sanamuoto), induktiojännitteen suuruus "positiivinen tai nolla"; fi, fi-easy, en; opettaja hyväksyi sanamuodot sessiossa (approve-text), ei uusia katselmointeja.

- 29.7 (2026-11-27, opettajan muutoslista kohta 7, PR #894): fy5-12:n teoriaan solmuviivan määritelmän viereen vertailu: amplitudit 3 mm ja 3 mm → yhteisamplitudi 0 mm (solmu), 3 mm ja 2 mm → 1 mm (värähtelee edelleen); fi, fi-easy, en. Opettaja hyväksyi tekstit tässä sessiossa ("Hyväksyn"); `approve-text` (pohja 705e1b3, koska aiemmat kuvat jo teacher-figure) ja `carry`, katselmoinnit none. Kuvat ennallaan.
- 29.5 (2026-11-27, opettajan muutoslista kohta 5): fy1-3-L2-08 pyytää vertaamaan keskiarvojen eroa sarjojen sisäiseen hajontaan (laadullinen vertailu, lukiotasolle sopivampi kuin erotuksen epävarmuuden arvio); kysymys aineiston riittävyydestä ja vastausarvo ennallaan; fi, fi-easy, en; opettaja hyväksyi sanamuodot sessiossa (approve-text), reviews.py carry fy1-3 (teksti ja --exercises) kaikille kielille.
- 29.6 (2026-11-27, opettajan muutoslista kohta 6): fy4-3 teoria, alaotsikko *Kaksi tapaa rajata systeemi*, lyhyt teksti ja uusi kuva `systeemit` (yksi luistelija systeeminä; A ja B yhdessä, parin voimat sisäisiä, summa nolla); fi, fi-easy, en; opettaja hyväksyi kuvan ja sanamuodot sessiossa (approve-figures, approve-text), kolme katselmointia kullekin kielelle (fi kierros 2, en ja fi-easy kierros 2; visual-en carry), ei site-removals-riviä.

## 29.8 FY6 fy6-8-L2-05 → FY10 paristotyö (PR #895, 2026-11-27)
FY6:n tehtävän lopussa linkki "Mittaa oman pariston kuormituskäyrä" (fi, fi-easy; en "Measure the load curve of your own battery", HTML-linkkinä, koska tehtäväteksti ei renderöi Markdownia); opettaja hyväksyi tekstit tekijäsessiossa (`docs/teacher-text.tsv`, carry kaikilla kielillä). `fy10-paristo`: esitieto "Lähdejännite ja sisäinen resistanssi" linkittyy lukuun fy6-8 (`target`). Tutkimuksilla ei ole teacher-text-carrya, joten tutkimuksen kolme delta-katselmointia ajettiin (visual kolmella kierroksella: kuvat piti ottaa `build.py --all` -buildista + `screenshot.py --no-build`, muuten fy6-8 näkyi "luku tulossa").

- 29.10 (2026-11-27, opettajan muutoslista kohta 10, PR #897): fy8-8-L2-05 (Na-22) sai vapaaehtoisen jatkokysymyksen c) "Mitä pitäisi lisäksi havaita, jotta voisit päätellä juuri tämän hajoamisen olleen β⁺-hajoaminen?" ja mallivastauksen (positronin havaitseminen; myös elektronisieppaus antaa saman tytärytimen); fi, fi-easy, en. Nykyinen tehtävä ja malliratkaisu eivät väittäneet β⁺:aa ainoaksi. Vastausarvo (3) ja `"exact": true` ennallaan; kuvat ennallaan. Opettaja hyväksyi tekstit tässä sessiossa ("Hyväksyn"); `approve-text --exercises` kaikille kielille ja `carry`, katselmoinnit none. Huom: `tyojono-loki.md` sisälsi mainissa konfliktimerkit (29.5/29.7), poistettu, molemmat rivit säilyivät.

## 27 FY6 fy6-15/luokat (PR #900, 2026-11-27)
Suojausluokan III vinoneliöön lisätty nimiö `III` (`figures.py` `luokat`, nimiö 9; `ASETTELU.tsv` siirto `{"9": [-8, 7]}`; WebP ennallaan; en ja fi-easy `figures.json` "III": "III"). Alt-teksti jo mainitsi numeron, ei muutosta. Kuva **opettaja 2026-11-27 tässä sessiossa ("Hyväksyn")**, kirjattu `teacher-figures.tsv`, carry fi, en ja fi-easy. Kuvat `docs/audits/fy6-15-luokat-360.png` ja `-1280.png`.

## §31 Esitykset-sivu (#896, opettaja 2026-11-27 sessiossa: "add this ruukkilabra.fi/esitykset page")
Itsenäinen sivu `assets/shared/esitykset/` → ruukkilab.fi/esitykset, samalla mallilla kuin /prosessi (§23): `noindex`, ei linkkiä muilta sivuilta, fontit sivuston omasta `vendor/fonts`-kansiosta, ei pyyntöjä kolmansille osapuolille. `index.html` listaa esitykset; ensimmäinen on `kehitystyon-organisointi.html` (zoomattava animaatio suomeksi ja englanniksi, askel kerrallaan tai "Toista kaikki"). Yhteisiin tiedostoihin yksi rivi kuhunkin: `build.py` kopioi kansion, `deploy_site.py` ja `test_offline.py` eivät pidä sitä kieliversiona. Esityksen luvut (113 lukua, kirjanpidon mediaanit) ovat 27.11.2026 tilanteesta eivätkä päivity itsestään; kohtauksen "Ohjeet" neljä taitoa ovat ehdotus, eivät repositoriossa.

## §36 Itsearvion väittämät teoiksi, FY4 ja FY6 (PR #907, 2026-11-28)
`itsearvio/fi.json` ja `en.json`: 29 väittämää (FY4 12, FY6 17), jotka alkoivat "Ymmärrän" tai "Tiedän", nimeävät nyt havaittavan teon ("Osaan selittää omin sanoin, miksi …", "Osaan ennustaa …", "Osaan päätellä …", "Osaan perustella …", "Osaan kuvata …"). Fysiikan sisältö, asteikko, käyttöliittymä ja tunnisteet `tavoite-N` (järjestysnumero luvun listassa, rivien järjestys ennallaan) eivät muuttuneet, joten vanhat tallennukset (`ruukkilabra:itsearvio:<luku>`) toimivat; palautustiedosto tallentaa väittämän tekstin (versio 3), joten muuttunut sana antaa uuden palautuksen kuten tiedostomuoto kuvaa. fi-easy käyttää `fi.json`:ia. Suomenkieliset sanamuodot: **opettaja 2026-11-28 koordinaattorin chatissa ("Hyväksyn 1–30"), `Koottu hyväksyntä B 2026-11-28 1–29, docs/hyvaksynnat.md`**; en A1. `itsearvio/` ei kuulu katselmointien hajautusarvoon, joten yksikään katselmointi ei vanhentunut eikä carry-kirjausta tarvittu. Ehdotustaulukko `docs/itsearvio-36-ehdotus.md` poistettu (taulukko on `hyvaksynnat.md`:ssä).

Jatko (kohta 36, 76 väittämää: FY1 3, FY2 6, FY3 12, FY5 15, FY7 17, FY8 19, FY9 4): `itsearvio/fi.json` ja `en.json`, sama muoto ja samat tunnisteet kuin yllä. Suomenkieliset sanamuodot: **opettaja 2026-12-02 koordinaattorin chatissa sanatarkasti "36 I approve"**, luonnos `docs/audits/2026-11-30-itsearvio-teoiksi-luonnos.md`, `Koottu hyväksyntä B 2026-12-02 56–131, docs/hyvaksynnat.md` (PR #1015; luonnoksen rivi n = B 55+n); merkki merkiltä uusi-sarakkeen mukaan; en A1. Rivin 45 (fy7-10): hyväksytyn tekstin ylimääräinen pilkku poistettiin, `Koottu hyväksyntä B 2026-12-02 132, docs/hyvaksynnat.md` (opettaja hyväksyi korjauksen).

## §40.1 Vihjeet ja lukitut rivit symboleiksi (PR #921, 2026-11-29)
Jaettu (`templates/lesson.js`, `site.css`, `scripts/practice.py`, `lang/`). Tehtävän vihjeet ovat yhden hehkulamppupainikkeen takana (piste per vihje, painallus avaa seuraavan; avattu vihje pitää otsikkorivinsä, josta sen voi sulkea). Tämä korvaa päätöksen "jokainen vihje näkyvissä" (opettaja 2026-11-04). `details.hint` säilyy, joten valmentajan loki, koetila ja tuloste toimivat ennallaan, ja ilman JavaScriptiä rivit ovat entiset. "Kirjoita ratkaisu" on kynäpainike; painikkeiden nimet ruudunlukijalle ovat entiset tekstit (vihjepainikkeella sen vihjeen otsikko, jonka se avaa), uusia käyttöliittymätekstejä ei tullut. "Näytä ratkaisu" → "Ratkaisu", "Näytä mallivastaus ja pisteytys" → "Mallivastaus" (en "Solution", "Model answer"; fi-easy kuten fi); pitkän tehtävän riviltä pois "Avaa vasta, kun oma ratkaisusi on valmis." ja "15 pistettä" → "15 p". Lukon syy näkyy 5 s lukittua riviä tai lukkoa napautettaessa (puhelimella ei ole hoveria). fy9-liike 390 px:llä: näkyviä painikkeita ja rivejä 177 → 105, sivun pituus 34 987 → 32 024 px. Testit `test_inquiry.py` ja `test_writepad.py` päivitetty. Kuvat `docs/audits/40-1-symbolit/`. Hyväksyntä: opettaja 2026-11-29 tekijäsessiossa: "Do these" (lista ja symbolit), "Approve" (kuvat ja en-tekstit).

## §40.2 Pitkät tehtävät suljettuina riveinä (PR #926, 2026-11-30)
Jaettu (`templates/lesson.js`, `site.css`, `scripts/check_layout.py`). Kertausyksikön Tehtävät-vaiheen pitkät tehtävät (`#exercises div.practice-task`, vähintään kaksi sivulla) näkyvät suljettuina riveinä: nuoli, numero, otsikko, pisteet. Otsikkorivin painallus avaa tehtävän ja sulkee muut; linkki tehtävään tai sen sisään avaa sen. Merkintä ei muutu: ilman JavaScriptiä, tulosteessa, `?ratkaisut=1`-näkymässä ja koetilasivuilla (harjoituskoe, minikokeet) kaikki tehtävät ovat auki kuten ennen. Ei uutta tekstiä eikä "Näytä kaikki tehtävät" -toimintoa (kohdan 11 "Ei tehdä" tarkistettu). `check_layout.py` avaa tehtävät avoimissa tiloissaan (`window.flOpenTasks`). fy9-liike: Tehtävät-vaihe 390 px:llä 12 907 → 905 px ja 1280 px:llä 9 774 → 842 px; koko sivu 390 px:llä 32 089 → 20 087 px. Testit, jotka käyttivät suljetun tehtävän sisältöä, avaavat nyt tehtävän ensin: `test_palautus.py`, `test_valmentaja_log.py`, `test_itsearviointi.py` (viimeisin löytyi vasta CI:ssä: aja jaetun muutoksen jälkeen koko checks-2-työn testilista, ei vain oletettuja). Tiedossa: selaimen sivuhaku ei löydä suljetun tehtävän tekstiä; mikään ei muista, mikä tehtävä oli auki. Kuvat `docs/audits/40-2-suljetut-rivit/`. Hyväksyntä: opettaja 2026-11-29 tekijäsessiossa "Do these" (lista), 2026-11-30 "Approve images" (kuvat).

## §40.3 FY9-kurssisivun järjestys ja minikoelista (PR #948, 2026-11-30; luonnos, odottaa opettajan hyväksyntää kuville)
Jaettu (`scripts/build.py`, `scripts/local_courses.py`, `templates/valmentaja.js`, `templates/site.css`). Vain FY9-kurssisivu (`"coach": true`) ja Valmentaja-sivu; FY1–FY8:n moduulisivut eivät muutu. Valmentaja-laatta on YO-sekoittimen otsikon alta sivun alussa, "Tänään"-rivin ja pikapainikkeiden alla. Edistyminen (Oma eteneminen, Oma itsearvio) näkyy avoimena ilman "Näytä edistyminen" -painiketta (`progress_view(always=True)`; skriptit vain paljastavat sen). Pois: kaksi kappaletta otsikon "Luvut ja oppitunnit" alta ja rivi "Työversio: …" otsikon "Opintojaksolla opit" alta. Valmentajan minikoelista: aika ja pisteet samalla rivillä otsikon kanssa; ryhmät 30 min, 60 min ja harjoituskoe, ryhmäotsikot olemassa olevasta tekstistä `coach.path_mins` ("{n} min") ja harjoituskokeen oma rivi "Kuuden tunnin harjoituskoe"; ryhmän sisäinen järjestys tavoitteen mukaan kuten ennen. Ei uutta tekstiä. "Valitse yo-tyylinen tehtävä" → "Yo-tehtävä" EI tehty (kysytään opettajalta erikseen). Kuvat `docs/audits/40-3/` (ennen-/jalkeen-, fi 390 ja 1280, en ja fi-easy 390, Valmentaja 390 ja 1280). Hyväksyntä: opettaja 2026-11-30 koordinaattorin chatissa "Build 40.3 as a draft"; ei yhdistetä ennen kuvien hyväksyntää.

## Organisointiesityksen päivitys (PR #1078, 2026-12-04; B 211)
Jaettu tiedosto `assets/shared/esitykset/kehitystyon-organisointi.html` (fi + en): hyväksynnät `hyvaksynnat.md`:hen (A/B), luvut (113 lukua · 16 FY9-yksikköä · 27 FY10-tutkimusta; kirjanpito 97 lukua, 77 tarvitsi yli yhden kierroksen), enintään viisi tekijää, jäljessä oleva kurssin oma PR (B 194), CI:n generoimat tiedostot (#1068). Kuvat `docs/audits/esitys-organisointi/`; opettaja hyväksyi kuvat 2026-12-04 ("Hyväksyn kuvat", tekijäsessiossa).

## 56 Opettajan esitykset Esitykset-sivulle (PR #1113, 2026-12-05; luonnos, kuvat opettajalle ennen yhdistämistä)
Opettaja 2026-12-05 tekijäsessiossa: neljä slides.com-esitystä sivulle ruukkilab.fi/esitykset suoraan HTML-sivuina, "paranna samalla esityksiä ja niiden visuaalisuutta" ja "korvaa huonot kuvat uusilla piirroksilla". Vain `assets/shared/esitykset/`: yhteinen kalvopohja `kalvot.css` + `kalvot.js` (16:9-näyttämö, nuolinäppäimet, pyyhkäisy, vaiheittain näkyvät kohdat, koko näyttö, puhelimella kortit, tumma tila, tulostus kalvo per sivu, ilman JavaScriptiä kalvot allekkain) ja neljä esitystä: `kielitietoinen-fysiikan-opetus.html` (fi, 16 kalvoa), `kiviruukin-lukion-painotus.html` (fi, 11 kalvoa, koulun oma värimaailma, lopussa `kiviruukki/meilla-taotaan.html`), `flare.html` (en, 8 kalvoa) ja `reflective-education-in-the-ai-era.html` (en, 26 kalvoa). `index.html`: neljä uutta riviä. Kuvakaappaukset, kyljellään olleet vihkokuvat ja lainatut kaaviot on piirretty uudelleen HTML:nä ja SVG:nä (oppimispolun taulukko, aikataulu, kalvot, opiskelijavastaukset, palaute, tehtävien seuranta, ajastin, käsitekortti, visa, LUMA-ilmoitus, Padlet-taulu, GPT-näkymä, kurssinäkymä, Dunning–Kruger, mastery learning, ZPD, Bloom, Green Line -kartta; `kuvat/vihko.svg`, `kuvat/sauna.svg`); valokuvia jäi viisi (`kuvat/*.webp`), ei tunnistettavia opiskelijoita. Opiskelijoiden nimet taulukoissa ovat Student 1–4, sähköpostiosoitteet muodossa (at), puhujan muistiinpanoja ei tuotu. Ei kolmannen osapuolen pyyntöjä (fontit `../vendor/fonts/`), sivut `noindex`. Opettajalle tarkistettavaksi: Ahjon esimerkeistä poistettu "laserleikkaus" (talon sääntö), lakiviite "17 §" jätetty alkuperäisen mukaiseksi (nykyisessä lukiolaissa 714/2018 arviointi on 37 §), englanninkielisen esityksen suomenkielinen alakalvo käännetty, visan vastausvaihtoehdot ja vaiheittainen jääpuikkoesimerkki ovat tämän työn lisäämiä.

Jatko samassa PR:ssä 2026-12-05, opettajan sanat tekijäsessiossa: "take these into consideration as well for the flare" (kaksi PowerPoint-versiota 25.11. ja 28.11.2026), "take this as well into consideration when talking about ruukkilab" (Tietoa-sivu), "piirrä paremmat kuvat aina jos tarpeen", "esitykset sivulla voisi olla lyhyt otsikko ja sitten lyhyt kuvaus", "esitykset tulee olla fi ja en" ja "jos löydät hyviä lähteitä, lisää ne". Tehty: (1) `flare.html` kirjoitettu uudelleen uudemman PowerPointin mukaan (12 kalvoa); lämpökartta on piirretty SVG:nä alkuperäisen kuvan ruuduista (30 tavoitetta × 52 opiskelijaa, ei nimiä), EmpowerEd-kuvitus, Padlet-kuvakaappaus ja sumennettu luokkakuva on korvattu omilla piirroksilla; pidemmän version kalvo "Same idea. Different classrooms." on mukana tekijöiden nimillä kuten opettajan omassa esityksessä. (2) Kaksikielisyys: kalvopohja vaihtaa kielen painikkeesta tai osoitteesta `?lang=fi|en` (`<l-t lang>`-parit, SVG:ssä `<tspan class="L" lang>`, attribuutit `data-fi-*`/`data-en-*`; mitään ei tallenneta); kaikki neljä esitystä, `ruukkilabran-pedagogiikka.html` ja `index.html` ovat nyt suomeksi ja englanniksi, ja `kehitystyon-organisointi.html` lukee kielen myös osoitteesta. Kehote ja GPT:n tuloste ovat tekoälyesityksessä molemmissa kielissä englanniksi, samoin Padlet-piirroksen tekstit ja Green Line -kartta. (3) `index.html`: lyhyt otsikko ja yhden virkkeen kuvaus jokaisesta esityksestä. (4) Ruukkilabra-kalvo Tietoa-sivun sanoin (`content/fi/tietoa.md`, `content/en/tietoa.md`) FLARE-, kielitietoisuus- ja tekoälyesityksessä; ei Kiviruukin lukion esityksessä, jolla on toinenkin esittäjä. (5) Lähdekalvo samoissa kolmessa esityksessä; viitetiedot tarkistettu verkosta 2026-12-05. Samalla korjattu lakiviite: lainaus on voimassa olevan lukiolain 714/2018 37 §:stä (Finlexistä luettu sanamuoto; vanha 17 § oli laissa 629/1998), ja Virtasen ym. (2015) virke on suomenkielisessä versiossa artikkelin sanoin. Opettajalle tarkistettavaksi ennen yhdistämistä: käännökset (erityisesti opiskelijoiden vastausten käännökset ja LOPS-lainausten omat englanninnokset), kahden opettajan nimet FLARE-kalvolla, Ruukkilabra-kalvot (oma lisäys), tekoälyesityksen "summer of 2025" (OPH:n sivun mukaan suositukset julkaistiin 31.3.2025), J. A. Hollon lause (toissijaisten lähteiden mukaan teoksesta Kasvatuksen teoria; alkuperäistä ei luettu) ja pedagogiikkaesityksen kuvakaappaukset, jotka ovat englanninkielisessäkin versiossa suomenkielisiltä sivuilta.

## §66.1a Bento-etusivu: kaikki kurssit laattoina (PR #1145, 2026-12-06; B 287)
Restyle "Bento 3", vaihe 1a (`docs/audits/2026-12-06-restyle-vaihe0.md`). Etusivu on laattaruudukko: otsikko ja yksi rivi, ison laatan paikka staattisena ("FY1 · Luku 1" ja luvun otsikko, linkki lukuun; painike, "Olet tässä" ja edistyminen vaiheessa 1b), FY1–FY8 ja koulun logon alla FY9, FY10, FY14, LUMA-tutor, Kilparobotiikka, Ahjo 1, Ahjo 2 ja Dronelabra (fi 16 laattaa, en ja fi-easy 15). Yksi palsta alle 560 px, kaksi 560 px:stä, neljä 1000 px:stä; sivu saa vierittyä (K1). Laatassa ikoni (32 px, sivun sisäinen SVG ilman kermaneliötä, `module_icons.inline`) koodin edessä samalla rivillä, otsikko ja Miksi-kysymys alla koko leveydellä (opettajan valinta A koordinaattorin chatissa 2026-12-06: "tykkään tuosta A eniten"). Laattojen tausta on 60 % peittävä, jotta taustan vihreä muoto näkyy läpi (opettaja 2026-12-06: "the cards could be transparent so that the 'blob' in the background is visible", taso 0,60 "suosituksen mukaan"; kontrasti vähintään 7,3:1). Pois: Tulossa-lista, suunnitteilla olevien harmaat rivit, Työn alla -merkki, avaimet `site.upcoming`, `site.planned_courses`, `site.home_wip`, `site.home_wip_title` ja `curriculum.json` `_front_page`. Ei uusia tekstejä. Ikonitiedostoja ei muutettu (moduuli- ja Ahjo-sivujen ikonit ennallaan vaiheeseen 2 asti). Kumotut säännöt korjattu: `docs/decisions/oppituntisivun-osat.md`, `kurssit-ja-jaksot.md`, `PORTAL_ARCHITECTURE.md`, `CLAUDE.md`; `test_home.py` ja `test_ahjo.py` uuden päätöksen mukaisiksi. Kuvat `docs/audits/2026-12-06-restyle-1a/`.

## 62 Tarjousapuri osoitteeseen ruukkilab.fi/tarjoukset/ (PR #1139, 2026-12-06; opettaja tekijäsessiossa)
Opettajan oma sivu, ei oppimateriaalia: ei valikoissa eikä sivukartassa, `noindex`. Lähteet `fysiikkalabra/tarjoukset/` (`hae.py`, `sivu.html`, `toivelista.json`, `test_hae.py`, `README.md`); työnkulku `.github/workflows/tarjoukset.yml` hakee kerran päivässä ja vie sivun ja hintahistorian suoraan julkaisurepon kansioon `tarjoukset/`, ja `scripts/deploy_site.py` jättää kansion paikalleen (jaettu muutos: `KEPT`). Sivu ei kulje `build.py`:n, `site/`:n eikä katselmointien kautta. Opettajan pyynnöt samassa sessiossa: toivelista ja aihepiirit (Lego, lautapelit, sisustus), haku koko EU:sta (hakukenttä avaa hintavertailujen oman haun; muun valuutan hinnat euroiksi EKP:n kurssilla) ja vinkit tarjousfoorumeilta (RSS: TechBBS, mydealz, Preisjäger, Dealabs, Pepper PL ja NL). Koehaun tulos 2026-12-06: kauppojen tarjous- ja kategoriasivuilla (Verkkokauppa.com, Fantasiapelit, BR-lelut, Lekmer, Jollyroom) ei ole tuotteita rakenteisena datana, joten aihepiirien `lahteet` ovat tyhjiä ja aihepiirien tarjoukset tulevat syötteistä; yksittäisen tuotesivun hinta luettiin (Jollyroom). Puolenkuun Pelit ja Lego.com torjuivat haun (403). Toivelista on tyhjä, kunnes opettaja antaa tuotesivut.

## §66.1b Etusivun edistyminen (PR #1149, 2026-12-06; B 287)
Restyle "Bento 3", vaihe 1b (`docs/audits/2026-12-06-restyle-vaihe0.md`). Etusivun iso laatta ei ole enää linkki vaan sisältää yhden linkin, painikkeen (venytetty koko laatan päälle): staattisessa sivussa "FY1 · Luku 1", luvun otsikko ja Aloita; kun selaimessa on tietue, `templates/jatka.js` vaihtaa sisällön: "Olet tässä:", kurssi ja luku, otsikko, vaihepalkki ja "vaihe 4/7 Teoria", Jatka ja Tyhjennä (Tyhjennä toimii kuten moduulisivulla). Valinta: viimeksi avattu luku, jos se on kesken; muuten sitä seuraava tekemätön luku laattojen järjestyksessä, muuten ensimmäinen tekemätön; jos kaikki on tehty, viimeisin luku. Jokainen kurssilaatta kantaa julkaistut lukunsa `data-chapters`-attribuutissa (tiedosto, numero, otsikko; ei erillistä hakua, toimii offline); kun vähintään yksi luku on tehty (`done` = `of`, K6), laatan viimeisellä rivillä on kuparinvärinen palkki ja "n/n lukua" (ei koskaan "0/n", K4), ja kun kaikki julkaistut luvut on tehty, ruksi ja "Tehty" (K2), kunnes uusi luku julkaistaan (päätös 3). Koulun kursseista edistyminen näkyy FY9:llä ja FY14:llä (vaiheistetut yksiköt tällä kielellä); FY10 ja jaksot ilman palkkia. Etusivu ei kirjoita mitään; staattisessa HTML:ssä ei ole lukumääriä, palkkia eikä ruksia; ilman JavaScriptiä tai tallennustilaa sivu on staattinen ja toimiva. Etusivun Jatka-rivi poistui (iso laatta korvaa sen); moduulisivun rivi ja "3/7 vaihetta" ennallaan. Uudet avaimet vain `site.home_here`, `home_start`, `home_chapters` (one/other), `home_done` (fi, en, fi-easy; B 287). Painike valkoinen `--copper-ink`-pohjalla (mitattu 5,9:1), palkki `--copper`; ei uutta väritunnistetta. Kumotut säännöt korjattu: `docs/decisions/oppituntisivun-osat.md` ("They never show a student's progress"), `docs/decisions/design-audit-suunta-b.md` (Jatka yksi rivi etusivulla; merkki ei väitä tavoitetta saavutetuksi: poikkeus "Tehty"), `CLAUDE.md`. Testit: `test_home.py` (täsmälleen yksi painike, laatan luvut `site/`sta, staattisessa sivussa ei edistymistä), `test_jatka.py` (tyhjä, kesken, luku 7/7, moduuli valmis, yksi luku tekemättä → ruksi pois, tietue ilman `of`ia, Tyhjennä, estetty tallennustila, toinen kieli, 360 px, laatan korkeus sama, kontrasti). Kuvat `docs/audits/2026-12-06-restyle-1b/`. Vaihepalkki isossa laatassa on B 287:n päätöksen 1 sanamuodosta ("luvun kuva, vaihepalkki, Jatka"); luvun kuva tulee vaiheessa 2 (K7).

## §68.1 Yöajon layout-virheet 2026-12-07 (PR #1156)
Ajastettu ajo 47726569135 (01:04 UTC) epäonnistui layout-jobeissa: 11 sivun rasterikuvan laatikko (`svg-image`) ja viiden sivun kuvan etiketti (`svg-text`). Syy: `site.css`:n sääntö `article svg:has(> image){padding:0;overflow:hidden}` (b9f55765, 2026-12-04) poisti 0,4 rem:n täytteen, joka oli peittänyt lähteiden kuvan pienen ylityksen (x/leveys 3–10 yksikköä yli 600) ja reunan lähellä olevat etiketit; `clip-path` koko svg:llä (55f5c2e9, 2026-12-05) leikkasi lisäksi etiketin (fy3-15 "= 100 MW"). Ei #1140/#1151. Korjaus: leikkaus kuvan omalle elementille (`>image{clip-path}`), svg `overflow:visible`; `check_layout.py` mittaa kuvan leikatun osan ja sallii etiketin 0,4 rem ylityksen. Löydökset: `docs/audits/2026-12-07-yoajo-layout-virheet.md`.

## 65.1 Vihkojen kansikuvitus, vaihe 1 (2026-12-07)
`print_book.py`: osan etukanteen `assets/shared/vihkokuvitus/<kurssi>-osa<k>.svg` vain jos tiedosto on (ei koskaan toisen osan kuvaa); sisältölohko 55 px (rule-marginaali 30 → 15,45 mm). Kansilla 8 hyväksyttyä osan 1 kuvaa. 21 uutta kuvaa vain `docs/audits/2026-12-07-kansikuvitus-uudet/` (odottavat B-kirjausta).

## §72.1 Virtapiirilabra: simulaatio (PR #1223, 2026-12-09; opettaja tekijäsessiossa)
Vapaa tasavirtapiirien rakentelusimulaatio kansiossa `docs/virtapiirilabra/` (ei sivustolla; sijoitus on kohta 72.2). Ruudukkotyöpöytä, jolle vedetään paristoja, vastuksia, lamppuja, kytkimiä, virta- ja jännitemittareita ja piirretään johtimia; painike näyttää saman kytkennän kytkentäkaaviona. Opettajan vaatimukset: pariston sisäinen resistanssi säädettävissä ($0$–$10\,\Omega$), lampulla valinta ideaalinen tai todellinen (luvun fy6-3 malli), mittareilla oma resistanssi (virtamittari $0{,}001$–$1\,\Omega$, jännitemittari $10\,\text{k}\Omega$–$10\,\text{M}\Omega$), joten väärin kytketty virtamittari oikosulkee. Laskentamalli `model.js` ratkaisee piirin ilman keinotekoisia pieniä resistansseja (resistanssittomat osat yhdistetään ryhmiksi) ja tunnistaa ideaalisen pariston oikosulun; `tests/models/virtapiirilabra.test.js` (6972 tarkistusta, CI:ssä), selaintesti `ui.test.js` (leveydet 1280, 768 ja 360; ajetaan käsin). Toinen kierros samassa PR:ssä (opettaja: "tee nuo"): jännitemittari on ruudussa ja sen kaksi mittapäätä vedetään mihin tahansa pisteisiin; neljän johtimen risteys muuttuu napautuksella sillaksi (johtimet risteävät yhdistymättä); puhelimella tyhjästä kohdasta alkava veto vierittää sivua; valikko Valmiit kytkennät (kuusi piiriä); säätövastus ($0\,\Omega$ … $10\,\Omega$, $100\,\Omega$ tai $1\,\text{k}\Omega$); pariston ja vastuksen voi muuttaa tuntemattomaksi (arvot arvotaan ja piilotetaan); Tallenna mittaus kirjaa mittarien lukemat taulukkoon, kahdesta sarakkeesta piirtyy kuvaaja ja pienimmän neliösumman suora yhtälöineen. Selaintestissä 275 tarkistusta. Opit: käyttämätön kansio `assets/sims/`-puussa käynnistäisi koko sivuston CI-ajon (`ci_scope.py`), siksi `docs/`; ensimmäisen animaatioruudun aika-askel voi olla negatiivinen (`performance.now()` on myöhäisempi kuin ruudun aikaleima), joten se rajataan nollaan.
Oppi toiselta kierrokselta: jos `pointerdown` piirtää SVG:n uudelleen, sormen alla ollut elementti katoaa ennen kuin sen `touchstart` lähetetään, tapahtuma ei koskaan tule työpöydälle eikä vieritystä voi estää; piirto siirretään ajastimella tapahtuman jälkeen.
