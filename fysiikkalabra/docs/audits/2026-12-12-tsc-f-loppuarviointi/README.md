# TSC-7 (jonorivi 75.F): riippumainen loppuarviointi, Transatlantic Space Camp

Päivä 2026-12-12 · arvioija: ulkopuolinen istunto, joka ei osallistunut TSC:n toteutukseen · haara `claude/75-f-tsc-loppuarviointi`
· pohja `main` a149c4f2 (75.C5a ja 75.C5 yhdistetty). **Mitään sisältöä ei korjattu**; tämä on vain raportti.

## 1. Menetelmä ja rajaus

- Rakensin sivuston (`python3 scripts/build.py`) ja tutkin julkaistuja sivuja selaimella (Playwright/Chromium): Mission Control (`TSC.html`),
  Flight Plan, Mission Projects, Book Club, Mission Log ja kaikki 16 lessonia. Lisäksi `en/TSC.html` ja `fi-easy/TSC.html` (metatiedot).
- Mittaukset: leveydet 360, 390 ja 1280 px (vaakavuoto, otsikkorakenne, kuvien alt, kosketuskohteet, konsolivirheet, ulkoiset pyynnöt),
  axe-core 4.x (WCAG 2.2 AA + best practice) 10 sivulla 360 px:ssä, suodattimen toiminta (JS päällä ja ilman), Mission Login tulostus (PDF, 17 A4-sivua).
- **Luin ensin sisällön ja mittasin itse, sitten vasta aiemmat katselmoinnit** (luku 7). Aiempien raporttien päätelmät eivät ohjanneet löydöksiä.
- Ei tehty: oikeaa oppilas-, vanhempi- tai ruudunlukijatestiä (ei ihmisiä, ei NVDA/VoiceOveria); värikontrastia ei voitu ratkaista automaattisesti
  (axe: `color-contrast` "incomplete" 4–181 solmua sivua kohti, enimmäkseen KaTeX ja kuvien päällä oleva teksti, joten kontrasti on tarkistamatta);
  NASA-/ESA-lähdelinkkejä ei avattu verkosta; faktat tarkistettu vain muistinvaraisesti ja luvun 5 mukaan (muistiin perustuva tarkistus ei ole lähdetarkistus).
- Kuvakaappaukset (PNG, palettiväri, kukin alle 150 kt): `tsc-360-alku.png`, `projektit-360-suodatin.png`, `mission-log-360-alku.png`, `tsc-1280-alku.png`.

## 2. Pikatarkistukset pyydetyistä kohdista

| Tarkistus | Tulos | Todiste |
|---|---|---|
| Lupaukset rahoituksesta, matkoista, opintopisteistä | **Ei lupauksia, mutta kaksi kohtaa on liian tarkkoja tai ristiriitaisia** (löydökset P1-1, P1-2, P2-3) | `TSC.html`: "The trip and the return visit go ahead only if funding is granted"; sana *opintopiste/ECTS/credit* ei esiinny missään TSC-sivulla; "laajuutta tai arviointia ole vielä vahvistettu" |
| Henkilöiden nimet, logot | Ei oppilaiden, opettajien eikä muiden yksityishenkilöiden nimiä sisällössä. Nimeltä mainitaan kirjailijat (Verne, Lovell & Kluger, Weir), koulu (Pluris Academy), Aalto-yliopiston satelliittilaboratorio ja Astro Pi/CanSat-ohjelmat. Alatunnisteessa "© 2026 Lauri Hellsten" kaikilla sivuilla. Logoja ei ole (NASA/ESA-nimet vain lähdemerkinnöissä). Kuvissa ei tunnistettavia henkilöitä | grep + kuvien alt-tekstit; P1-3, P3-3 |
| Tallennus, seuranta | **Ei tallennusta eikä seurantaa TSC-sivuilla**: ei `localStorage`/`sessionStorage`/evästeitä/`fetch`-kutsuja sivujen koodissa, ei yhtään ulkoista isäntää pyynnöissä (360/390/1280 px, kaikki 21 sivua). Suodatin ja vaihepalkki toteuttavat "Nothing is stored" -lauseensa. Jaettu `offline.js` rekisteröi service workerin (offline-välimuisti, ei seurantaa) | `projektit.js`, `jakso-vaiheet.js` luettu; `invfilter.js` (FY9:n skripti) latautuu `TSC.html`:ssä mutta ei tee mitään TSC:ssä |
| Linkit | Sisäiset linkit ehjiä (kaikki 21 sivua latautuvat, ei rikkinäisiä kuvia). Ulkoiset 29 linkkiä (NASA, ESA, DLR, Terveyskylä, MAFY, astro-pi.org, EngineeringToolbox) **ei avattu verkosta**; ne avautuvat uuteen välilehteen ja merkitty "(opens in a new tab)" | linkkilistaus HTML:stä |
| Avoimet kysymykset opettajalle | Luku 6 | |

## 3. Persoonakohtaiset arviot

Pisteet 0–10 (10 = ei huomautettavaa). Ymm = ymmärrettävyys, Usk = uskottavuus, Käyt = käytettävyys (puhelin 360/390 px ja läppäri),
Saav = saavutettavuus, Ped = pedagoginen eheys, Tekn = tekninen laatu.

| Persoona | Ymm | Usk | Käyt | Saav | Ped | Tekn | Suositus |
|---|---|---|---|---|---|---|---|
| 1. Oppilas (16–19 v, suomalainen lukio, englanti L2, B2) | 8 | 8 | 7 | 8 | 8 | 9 | **julkaise korjausten jälkeen** |
| 2. Opettaja, joka valitsee kurssia | 8 | 7 | 8 | 8 | 8 | 9 | **julkaise korjausten jälkeen** |
| 3. Vanhempi/huoltaja | 7 | 6 | 8 | 8 | 7 | 9 | **julkaise korjausten jälkeen** (P1-1, P1-2, P1-4, P2-3 ensin) |
| 4. Kansainvälinen kumppanikoulun opettaja (Orlando) | 7 | 7 | 7 | 8 | 8 | 8 | **julkaise korjausten jälkeen** |
| 5. Saavutettavuusasiantuntija | 8 | 8 | 8 | 7 | 8 | 8 | **julkaise korjausten jälkeen** (P2-1, P2-2) |

**Kokonaissuositus: julkaise korjausten jälkeen.** P0-löydöksiä ei ole. Neljä P1-löydöstä ovat lyhyitä tekstikorjauksia (jakamattomuus, sama varmuustaso
kaikkialla); sisällön rakenne, saavutettavuus puhelimella ja tekninen laatu ovat valmiita.

### 3.1 Oppilas (16–19 v, B2)

*Hyvää.* Jokaisen lessonin alussa kysymys ("How can space science change life on Earth?"), 5–6 tavoitetta ja ajoitettu rakenne ($25+35+15\,\text{min}$);
avainsanataulukko esimerkkilauseineen ja lausekehykset ("In [year], [what happened]…") tukevat B2-tasoa; lessonin vaihepalkki ("1/6 Start") toimii puhelimella.
Flight Plan näyttää nelivaiheisen rungon yhdellä silmäyksellä; Mission Projects -sivun 12 projektia ovat vertailtavissa suodattimella tai taulukolla; projektikuvitukset ovat
selkeitä ja yhtenäisiä. Ei vaakavierittämistä 360 tai 390 px:ssä missään 21 sivulla; kosketuskohteet 44 px.
*Huolia.* Lessonin 1 sivu on 360 px:ssä noin 16 400 px pitkä (noin 20 näyttöä); Mission Log 16 700 px. Kirjan lukeminen kokonaan kotona (Book Club) on suuri työ
B2-lukijalle (ks. P2-5). Suomen- ja englanninkielinen käyttöliittymä sekoittuvat (P2-2).

### 3.2 Opettaja, joka valitsee kurssia

*Hyvää.* Selvä kokonaisuus: 16 lessonia × 75 min, 12 projektia, valmiit tavoitteet, vaiheet, mallivastaukset ja lähdemerkinnät (NASA-kuvilla lisenssi- ja lähderivi).
Kurssi tunnustaa rajansa ("Planned", "to be confirmed", "Nothing has been arranged yet"). Tekniset lukuarvot ja fysiikka lessonissa 1 ja 3 (kiertorata, $v=\sqrt{GM/r}$,
$R=6371\,\text{km}$) täsmäävät yleisiin arvoihin; lessonien ajoitukset summautuvat 75 minuuttiin.
*Huolia.* Hankala arvioida laajuutta ja arviointia, koska ne on jätetty auki (hyväksyttävä, mutta kurssin valitsija kysyy ensimmäisenä, ks. P1-4);
projektisivujen 12 osaa ("What every project page will include") ovat vielä tulossa; kumppanikoulun vahvistus puuttuu (P1-3).

### 3.3 Vanhempi/huoltaja

*Hyvää.* Selkeä tiivistelmä, rehellinen "(planned)", turvallisuusohje lessonissa 4 ("Do not write your address, phone number…", kuvat vain esineistä lessonissa 12), ei lomakkeita,
ei tilejä.
*Huolia.* Matkan yksityiskohdat (joulukuu 2027, kuusi oppilasta, kaksi opettajaa, noin 10 päivää, valintaperusteet "julkaistaan etukäteen") luovat odotuksen, vaikka rahoitus on ehtona (P1-2).
Kirjat on ostettava tai lainattava ("Your school or you borrow or buy them", P2-3): vanhempi kysyy kuka maksaa. Sivusto kertoo kurssin vaikutuksesta tutkintoon vain
"connects to the school's diploma paths" (P1-4).

### 3.4 Kansainvälinen kumppanikoulun opettaja (Orlando)

*Hyvää.* Kurssi kuvaa kumppanin ja Garage-työpajan kunnioittavasti ja ilman lupauksia; live-sessiot (lessonit 4, 8, 12, 15, 16) varalla (video, jaettu dokumentti); lessonin 4 aikaero-tehtävä
on oikea ($\text{UTC}+3$ ja $\text{UTC}-4$ kesäaikana).
*Huolia.* Ei omaa sivua tai osiota kumppaniopettajalle (mitä odotetaan, kuinka paljon aikaa, tietosuojakäytäntö, kumppanin vastuut) (P2-6). Sivut ovat suomalaisen
sivuston rungossa (suomenkielinen otsikko/navigaatio `TSC.html`:ssä; `en/TSC.html`:ssä ei ole lainkaan tila-ilmoitusta (ei "Suunnitteilla" eikä englanninkielistä vastinetta; vain hero sanoo "planned"); P2-7).
Kumppanin nimi esiintyy tekstissä ennen vahvistusta (P1-3).

### 3.5 Saavutettavuusasiantuntija

Mitattu (axe-core, 360 px; sivut: Mission Control, Flight Plan, Mission Projects, Book Club, Mission Log, lessonit 1, 2, 4, 9, 16, `en/TSC`):
- **Ei virheitä** viidellä pääsivulla eikä `en/TSC`:ssä.
- Lessoneissa 1, 2, 4, 9, 16: `landmark-unique` (kaksi `nav`-aluetta samalla nimellä "Transatlantic Space Camp pages") (P2-1); lessoneissa 2 ja 9: `empty-table-header`, 5 tyhjää `<th scope="row">` taulukossa "Example readings of a bare cup and a wrapped cup" (P2-8).
- `<html lang="fi">`, englanninkielinen sisältö omassa `lang="en"`-lohkossaan (`.kr-en`) ja kielilinkeillä `lang`: oikein. Mutta suomenkieliset käyttöliittymätekstit (*Käyttöohje*, *Mallin oletukset*, *Laskennan selitys*) ovat englanninkielisen lessonin sisällä; ne ovat `lang="en"`-lohkon sisällä (mitattu lessonissa 1), joten ruudunlukija lukee suomea englannin ääntämyksellä (P2-2; ruudunlukijalla ei testattu).
- Suodatin: radiot (44 px), `role="status"` kertoo määrän ("Showing 3 of 12 projects"), toimii ilman JS:ää; taulukossa `caption` ja `scope="col"`; `prefers-reduced-motion` huomioitu; yksi `h1` per sivu, ei hyppyjä otsikkotasoissa; kaikilla kuvilla alt (pitkä, kuvaileva).
- Linkit pienempiä kuin 24 px vain taulukon tekstin sisällä (inline-poikkeus, WCAG 2.5.8 sallii).
- Värikontrasti tarkistamatta (ks. luku 1).

## 4. Löydökset

Tasot: P0 estää julkaisun · P1 korjataan ennen julkaisua · P2 korjataan pian · P3 huomio/valinnainen.

### P0
Ei löydöksiä.

### P1
- **P1-1. Metakuvaus ja og:description väittävät yhteistyön varmaksi.** Kohde: `<meta name="description">` ja `og:description` sivuilla `TSC.html`, `en/TSC.html`, `fi-easy/TSC.html`.
  Todiste: "…all together with students in Florida, USA." Sivun hero sanoo "a planned collaboration… (to be confirmed)". Haku- ja jakoesikatselu ei kerro ehtoa.
  Ehdotus: "…together with students in Florida, USA (planned)" tai poista Floridan maininta kuvauksesta, kunnes kumppani on vahvistettu.
- **P1-2. Orlandon matka on liian konkreettinen ehdolliseksi.** Kohde: `TSC.html`, osio "A trip to Orlando (planned)".
  Todiste: "We plan a trip to Orlando in December 2027: six students and two teachers, about 10 days… chosen on open criteria that are announced in advance. A return visit in spring 2028 is also possible." Ehto ("only if funding is granted") on toisessa kappaleessa ja kuvan jälkeen.
  Ehdotus: yksi kappale: "A trip is possible only if funding is found. Nothing has been decided." Poista päivämäärä, henkilömäärät ja kesto, kunnes ne on päätetty; älä kerro valintaperusteista ennen kuin ne on olemassa.
- **P1-3. Kumppanikoulu mainitaan nimellä ja kerrotaan tosiasiana vaikka vahvistus puuttuu.** Kohde: `TSC.html` ("Pluris Academy is a private school in Orlando… Live sessions with Pluris are planned for lessons 4, 8, 12, 15 and 16"),
  `transatlantic-mission-projects.html` B2 ("Our partner school in Orlando suggested this project") ja hero ("to be confirmed").
  Todiste: sama sivu sanoo sekä "to be confirmed" että kuvaa live-sessiot ja koulun ehdotuksen varmoina. Kolme `Pluris`-mainintaa.
  Ehdotus: yksi varmuustaso: "A private school in Orlando (to be confirmed)"; B2: "suggested by a possible partner school"; nimen julkaisu vain koulun kirjallisella luvalla (jonon 75.C2 jäljellä oleva kohta "koulun nimi partner-sivulla").

- **P1-4. Laajuus, arviointi ja tutkintovaikutus puuttuvat.** Kohde: `TSC.html` ("laajuutta tai arviointia ole vielä vahvistettu") ja "connects to the school's diploma paths". Todiste: Mission Controlilla ei ole tosiasiariviä (kesto/aika, kieli, kuinka arvioidaan, opintopisteet, tarvittavat laitteet); ei opintopistemainintaa; väite "connects to diploma paths" ei kerro mitä. Ehdotus: poista väite tai korvaa "How the course counts is not decided yet." (hyvä, ettei lupausta ole; sävy voisi olla yhtenäinen).

### P2
- **P2-1. Kaksi `nav`-aluetta samalla nimellä.** Kohde: kaikki 16 lessonia: `<nav class="ahjo-nav kr-nav" aria-label="Transatlantic Space Camp pages">` ja `<nav class="jk-stagebar" aria-label="Transatlantic Space Camp pages">`.
  Todiste: axe `landmark-unique`. Ehdotus: vaihepalkille oma nimi ("Lesson stages").
- **P2-2. Suomi/englanti sekaisin lessonin sisällä.** Kohde: `transatlantic-lesson-N.html` (suomenkielinen sivusto): *Käyttöohje*, *Mallin oletukset*, *Laskennan selitys*, "Suunnitteilla"-ilmoitus englanninkielisellä sivulla. Todiste: lesson 1, tekstihaku; `en/`-versiossa tekstit ovat englanniksi.
  Ehdotus: näytä TSC-sivut vain englanninkielisessä osiossa tai anna sim-laatikoille `lang`-attribuutti ja käännä otsikot englanniksi; "Suunnitteilla"-ilmoitus englanniksi `en/`-sivulle.
- **P2-3. Kirjat: kuka maksaa.** Kohde: Book Club, "About the books". Todiste: "Apollo 13 and The Martian are copyrighted. Your school or you borrow or buy them." Ehdotus: kerro että koulu hankkii kirjat ilmaiseksi (jos päätetty), tai että kustannus on auki; vanhempi kysyy tätä.
- **P2-5. Kirjan lukeminen B2-oppilaalle.** Kohde: Book Club ("The whole book is part of the course… about 60 minutes at home before that lesson, and read the rest… between the milestones"). Todiste: koko kirja (esim. *The Martian*) englanniksi kotona, kokonaisaikaa ei arvioida. Ehdotus: kerro kokonaisarvio tunneissa ja tuki (tiivistetty englanti, äänikirja); pedagoginen kysymys Q2 (luku 6).
- **P2-6. Kumppaniopettajalle ei ole omaa kuvausta.** Kohde: sivusto. Ehdotus: yksi englanninkielinen kappale tai sivu: aikataulu (aikaero 6–7 h), vastuut, tietosuoja (vain etunimet, koulun oma kanava), varajärjestelyt, aikataulu ja palautteen muoto.
- **P2-7. Kurssin tila ei näy englanninkielisellä sivulla.** Kohde: `en/TSC.html` ei sisällä tila-ilmoitusta lainkaan (haku "Suunnitteilla" ja "Planned": 0 osumaa), vaikka suomenkielisellä sivulla se on. Ehdotus: sama ilmoitus englanniksi.
- **P2-8. Tyhjät rivinotsikot taulukossa.** Kohde: lessonit 2 ja 9, taulukko "Example readings of a bare cup and a wrapped cup" (5 tyhjää `<th scope="row">`). Todiste: axe `empty-table-header`. Ehdotus: täytä rivinotsikko (esim. aika) tai käytä `<td>`.

### P3
- **P3-1. Sivut ovat pitkiä puhelimella.** Lesson 1: noin 16 400 px, Mission Log noin 16 700 px (360 px). Vaihepalkki auttaa; harkitse Mission Login lyhentämistä (esim. vain kysymykset) tai "Print only" -vinkin korostusta.
- **P3-2. Mission Log toistaa lessonin kysymykset ajoitusmerkintöineen.** Lesson 10: "$8\,\text{min}$: Mission Failure Analysis (the five questions)…" kirjatulla paperilla ajoitus on häiriö.
- **P3-3. Nimet.** "© 2026 Lauri Hellsten" kaikilla sivuilla (koko sivuston alatunniste); kirjailijoiden nimet viitteinä ovat tarpeen. Opettajan tulkinta: koskeeko "ei henkilöiden nimiä" vain oppilaita ja opettajia?
- **P3-4. Kirjan virstanpylväät ja Mission Log.** Book Club sitoo virstanpylväät lessoneihin 4, 7, 10, 13, mutta lessonien 7 ja 10 Mission Log -kysymyksissä ei ole kirjakysymystä (lessonissa 4 on).
- **P3-5. `invfilter.js` latautuu TSC.html:ssä** (FY9:n skripti; ei toimi TSC:ssä). Turha pyyntö.
- **P3-6. Vahvistamattomat yksityiskohdat.** "Transatlantic Voices" (julkaisukanava), Perseverance-selfien päivämäärä ja 61 kuvaa, Orientalen koko "noin 900 km", "Kennedy Space Center is about an hour away": kaikki uskottavia, lähteitä ei avattu tässä katselmoinnissa.

## 5. Faktatarkistus (muistinvarainen, ei lähdetarkistus)

Täsmäsi muistini kanssa: ISS STS-134 (29.5.2011); Apollo 11 (20.7.1969), Apollo 17 (joulukuu 1972, viimeinen laskeutuminen), Apollo 13 ei laskeutunut; seitsemän Apollo-laskeutumisyritystä, kuusi onnistui;
Hubble 24.4.1990; ISS miehitettynä marraskuusta 2000; Meteosat 1977; Ingenuity 19.4.2021; Artemis I 16.11.–11.12.2022 (25 d 10 h 53 min); Verne 1865; Lovell–Kluger *Lost Moon* 1994; Weir 2011; Astro Pi (ESA Education + Raspberry Pi Foundation; Mission Zero ja Mission Space Lab); $R=6371\,\text{km}$; ISS-jakso noin $92\,\text{min}$.
Ei voitu tarkistaa: Perseverance-selfie ja sen päiväys, Pluris Academy, Orientalen koko, Transatlantic Voices.

## 6. Avoimet kysymykset opettajalle

Nämä nousivat omasta tarkastelustani; kirjattujen kysymysten tila luvussa 7. Lisäksi yhä auki: Facts-rivin sisältö, Mission Log -virstanpylväät (C3), Q1–Q3.
1. Onko kumppanikoulu vahvistettu ja saako sen nimen julkaista (P1-3)? Jos ei, mikä sävy kaikilla sivuilla?
2. Onko matkalle päätetty mitään (ajankohta, henkilömäärä, valinta)? Muuten kappale lyhennetään (P1-2).
3. Kuka hankkii kirjat ja milloin laajuus ja arviointi päätetään (P2-3, P1-4)?
4. Koskeeko "ei henkilöiden nimiä" myös kirjailijoita ja alatunnisteen tekijänoikeusmerkintää (P3-3)?
5. Tuleeko kumppaniopettajalle oma sivu (P2-6)?
6. Pedagogiikka: onko koko kirjan lukeminen B2-lukijoille tavoite sellaisenaan vai tuetaanko sitä (P2-5)?

## 7. Vertailu aiempiin katselmointeihin (luettu vasta tämän raportin luonnoksen jälkeen)

Aiemmat raportit: `2026-12-10-tsc-pedagogiikka/` (75.C4), `2026-12-11-tsc-c5-tekninen-auditointi/` (75.C5), `2026-12-11-tsc-s4-mission-log/` (75.S4).

**Samaa mieltä (riippumaton havainto vahvistaa):**
- Ei P0/P1-teknisiä vikoja (C5) → vahvistan: ei ylivuotoa 360/390/1280 px:ssä, ei ulkoisia pyyntöjä, kuvat ja alt kunnossa, kohdekoot kunnossa (C5a korjaus toimii: ei pieniä linkkejä listoissa).
- C4 P1-8 (kurssitosiasiat puuttuvat) on yhä auki: Mission Controlilla ei ole Facts-riviä. Tämä on sama asia kuin oma P1-4 (P1, koska vanhempi ja opettaja kysyvät tätä ensin ja) "laajuutta tai arviointia ole vielä vahvistettu" on ainoa tieto (C4:n ehdotus: kesto, aika, kieli, paikka, lukeminen, kirjoittaminen, matka, opintopisteet "to be confirmed").
- C4 P1-7 / Q2 on yhä auki ja näkyy julkaistulla sivulla: Book Club `#compare` lupaa sekaryhmän virstanpylväissä III ja IV, mutta lessonissa 13 kirjakeskusteluun on 5 min (lesson 13: "Book Club IV: … $5\,\text{min}$"). Oma P3-4 (kirja ja Mission Log) on saman ongelman toinen puoli.
- C4 Q1 (kirjan kotikuorma) = oma P2-5. C4 Q3 (lesson 4 tiivis, Book Club I 15 min) näkyy: lessonin 4 aikatauluun ei ole koskettu.
- C4 P1-9 (Flight Plan -linkit) on korjattu: kaikilla 16 lessonilla on linkki ja tila "Open".

**Uutta tässä katselmoinnissa (aiemmissa ei):** P1-1 (metakuvaus väittää yhteistyön varmaksi), P1-2 (matkan yksityiskohdat), P2-1 (`landmark-unique`), P2-2 (suomenkieliset laatikkootsikot `lang="en"`-lohkossa), P2-3 (kirjojen kustannus), P2-6, P2-7 (`en/`-sivulla ei tila-ilmoitusta), P2-8 (tyhjät rivinotsikot).

**Aiemmissa mainittu, jota en nostanut:** C5 #2 ja #3 (`en/`- ja `fi-easy/`-sivujen jakokuva; `og:description` yli 200 merkkiä) ovat edelleen auki; luin ne vasta nyt, eivät muuta suositusta. C4:n huomio, että lessonien 2, 5, 8 ja 11 Challenge ja Exercises -osiot eivät kerro kuuluvatko ne 75 minuuttiin, jäi minulta tarkistamatta (kuuluu P2).

**Oma virheeni, poistettu:** luonnoksessa merkitsin lessonin 4 aikaeron ($\text{UTC}+3$ ja $\text{UTC}-4$) puutteeksi; lessonin teksti kertoo itse talviajan ja viikon, jolloin ero on kuusi tuntia, joten se oli väärä löydös.

**Kirjatut avoimet kysymykset opettajalle (vahvistus):** *Facts-rivi*: ei vielä sivulla (yllä). *Mission Log -virstanpylväät C3*: sivu on 16 lesson-merkintää, ei yhdeksää osiota; lessoneissa ei ole yhtään "Add this to your Mission Log" -riviä (haku: 0/16), eli Mission Log on yksisuuntainen (loki linkittää lessoneihin, lessonit eivät kehota kirjaamaan); C3 on edelleen jonossa. *Q1–Q3 (pedagogiikka)*: Q1 kotikuorma, Q2 sekaryhmä vs 5 min, Q3 lesson 4:n Book Club 15 min: kaikki yhä auki.

## 8. Suositus tiivistettynä

**Julkaise korjausten jälkeen.** Ennen julkaisua: P1-1, P1-2, P1-3 ja P1-4 (tekstimuutoksia, `jakso.json`; P1-4:ssä tosiasiarivi tai lause "details to be confirmed"). Pian julkaisun jälkeen: P2-1 (jaettu vaihepalkki), P2-2, P2-7, P2-8 ja kirjan kustannus/kuorma. P3:t jonoon.
