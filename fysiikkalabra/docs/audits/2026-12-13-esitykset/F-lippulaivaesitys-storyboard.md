# F. Lippulaivaesityksen storyboard

**Tila: valmis (suunnitelma, ei toteutusta).** Esitys: *Building a Complete Physics Learning Environment with AI* / *Fysiikan digitaalisen oppimisympäristön rakentaminen tekoälyn avulla*.

## F.0 Periaatteet

- **Yleisö:** kansainvälinen konferenssiyleisö (opettajat, opettajankouluttajat, oppimisympäristöjen kehittäjät). Kieli: en ensisijainen, fi rinnakkain samassa tiedostossa (`?lang=`).
- **Kolme kysymystä (portfolio):** (1) Miten opiskelijat oppivat? (2) Miten digitaaliset ympäristöt tukevat oppimista? (3) Miten tekoäly voi auttaa rakentamaan oppimisympäristöjä vastuullisesti? Dia 2 esittelee ne, dia 15 palaa niihin.
- **Mitä saa väittää:** vain *osoitettua toiminnallisuutta* (sivusto tekee X; testi Y tarkistaa sen) ja *dokumentoitua prosessia* (repossa on D). **Ei** väitetä oppimistuloksia, oppilasmääriä, aikasäästöjä, kustannuksia, tarkkuuksia, suosituksia eikä yhteistyökumppaneita. Ruukkilabran vaikuttavuutta ei ole arvioitu empiirisesti; dia 14 sanoo sen suoraan.
- **Mitä ei saa väittää:** että sivusto tallentaa oppilastietoja keskitetysti (se ei tallenna: edistyminen on selaimen omassa muistissa ja siirtyy tiedostolla tai QR:llä käyttäjän omasta toimesta) tai että siinä on live-tekoälytutor (ei ole; *tekoäly ei vastaa sivulla*).
- **Luvut:** ainoastaan generoituna buildissa tai laskettuna repon tiedostoista esityspäivänä (`scripts/esitys_luvut.py`, E-backlog E-sisalto-1). Auditointipäivän (2026-12-13) tarkistetut luvut, **jotka pitää laskea uudelleen ennen esitystä**: `curriculum.json`: FY1–FY8 yhteensä 114 lukupaikkaa (8+8+16+17+17+16+16+16; *paikka ≠ julkaistu luku*, julkaistujen määrä tulee `reviews.py`-tilasta); 89 `sim.js`-tiedostoa hakemistossa `assets/sims`; 93 `scripts/test_*.py`-tiedostoa; kolme kielimuotoa (fi, fi-easy, en). Esityksessä ei käytetä lukua, jota ei voi osoittaa tiedostosta.
- **Reveal:** 2–4 askelta dialla, 30–50 sanaa, yksi kuva. Puhujan muistiinpanot jokaisella dialla fi+en.
- **Kesto:** *15 min* = diat 1–15 yhden minuutin tahtiin, kevennetyt reveal-askeleet; *30 min* = samat diat + syventävät liitediat (L1–L8) ja demo.

## F.1 Dia kerrallaan

Merkinnät: **K** = kesto (15 / 30 min), **A** = animaatiojärjestys, **U** = uudelleenkäytettävä asset (polku `assets/shared/esitykset/…` ellei toisin), **N** = uusi asset, **L** = lähteet.

### 1. Miksi (Why)
- *en* **Physics should not be hidden behind a language barrier or a login.** · *fi* **Fysiikan ei pitäisi olla kielen tai kirjautumisen takana.**
- Pääviesti: lähtökohta on opiskelija, jolle fysiikka tulee vieraalla tai heikommalla kielellä; materiaali on avoin ja toimii ilman tiliä.
- Visuaali: yksi kuva (Ruukkilabran etusivu, `ruukkilab.fi`) + kolme kielimuotoa pikkukorttina.
- A: otsikko → kuva → kolmen kielimuodon kortit (2 askelta).
- Muistiinpano (en): "Why this project exists: the English-language upper secondary line opening in 2027 needed material; the language should not become an unnecessary barrier to understanding physics." (fi: Kiviruukin lukion englanninkielinen lukiolinja avautuu 2027; kieli ei saisi olla tarpeeton este.) *Lähde: nykyisen esityksen dia 10, opettajan oma kuvaus.*
- K: 1 / 1,5 min. U: `kielitietoinen-…`-esityksen kuva. N: Ruukkilabran etusivun kuvakaappaus (tyhjä selain).
- L: Ruukkilabra, `tietoa.html`.

### 2. Ongelma ja kolme kysymystä (The problem)
- *en* **Three questions guide the work.** · *fi* **Kolme kysymystä ohjaa työtä.**
- Pääviesti: (1) Miten opiskelijat oppivat? (2) Miten digitaaliset ympäristöt tukevat oppimista? (3) Miten tekoäly voi auttaa rakentamaan oppimisympäristöjä vastuullisesti?
- Visuaali: kolme numeroitua korttia (ikonit esitysten ikonisarjasta).
- A: kortit 1 → 2 → 3 (3 askelta).
- K: 1 / 1,5 min. U: `esitykset-ikonit` (docs/audits/2026-12-06-esitykset-ikonit). N: ei.
- Muistiinpano: kerro, että loput esityksestä kulkee näiden kysymysten läpi ja dia 15 palaa niihin.

### 3. Periaatteet (Principles)
- *en* **Think first, then get support.** · *fi* **Ajattele ensin, saa tukea sen jälkeen.**
- Pääviesti: kolme periaatetta, jotka löytyvät repon säännöistä: ennuste ennen näyttöä; yritä ensin, vihje ei valmista ratkaisua; tekoäly tukee ajattelua, ei korvaa sitä (`fysiikkalabra/CLAUDE.md` kohta "Pedagogical frame").
- Visuaali: kolme riviä ikoneilla. A: 3 askelta.
- K: 1 / 1,5 min. U: `ruukkilabran-pedagogiikka`-esityksen dia 3 ja 6 -kuviot. N: ei.
- L: `docs/pedagogiikka.md` §13–20; Wood, Bruner & Ross 1976; Slamecka & Graf 1978 (tarkistetut lähteet). Väite on "periaate", ei "tutkimus osoittaa".

### 4. Yhden oppilaan kokemus (One student's path)
- *en* **Predict. Measure. Explain.** · *fi* **Ennusta. Mittaa. Selitä.**
- Pääviesti: yksi oppilas, FY3 luku 1: ennuste *ennen* mittausta (10 kg Maassa ja Jupiterilla), simulaatio, 10 kg → 248 N Jupiterilla, jatkokysymys 5 kg (≈ 124 N), paluu alkuperäiseen väärinkäsitykseen ("massa muuttuu paikasta toiseen mentäessä?").
- Visuaali: sama simulaatiokuvakaappaus **vasta askeleessa 3** (kts. B, Ruukkilabran pedagogiikka dia 5: nykyinen kuva paljastaa vastauksen ennen ennustetta).
- A: (1) kysymys + ennustusvalinta; (2) oma ennuste lukitaan (esityksessä: yleisö äänestää kädennostolla); (3) mittaus: 248 N; (4) jatkokysymys 5 kg; (5) paluu alkuperäiseen väärinkäsitykseen. Tämä on eniten askeleita (5): 15 min -versiossa 3.
- K: 1,5 / 2,5 min. U: `pedagogiikka/simulaatio-maa.webp`, `simulaatio-jupiter.webp` (järjestys korjattava). N: 5 kg:n kuvakaappaus Jupiterista (tyhjä selain, luvun oma simulaatio).
- L: FY3 luku 1, `inquiry.json` pred-2; `lessons/FY3/fy3-1/sim.js` (g Jupiterilla 24,8 m/s²). Fysiikka tarkistettu (science-reviewer 2026-12-13): 24,8/9,81 ≈ 2,5.

### 5. Simulaatiot (Simulations)
- *en* **Simulations are there for what they teach.** · *fi* **Simulaatio on mukana sen vuoksi, mitä se opettaa.**
- Pääviesti: simulaatio vain, kun sen muuttaminen paljastaa jotakin; nopeuden säätö, vain arvot kankaalla, selitykset suljetuissa laatikoissa.
- Visuaali: yksi simulaatio (valitaan luvusta, jossa liike näyttää ilmiön). A: kuva → 2 korostusta.
- K: 1 / 2 min (30 min: live-demo 3 min). U: `pics/<kurssi>/`-simulaatiokuvakaappaukset. N: yksi uusi kuvakaappaus, valitaan C-vaiheessa.
- L: `fysiikkalabra/CLAUDE.md` "Lesson form" 3; `docs/inquiry-spec.md`.

### 6. Kaksikielisyys ja saavutettavuus (Bilingual and accessible)
- *en* **The same physics in three language versions.** · *fi* **Sama fysiikka kolmena kielimuotona.**
- Pääviesti: suomi, selkeä suomi (S2), englanti; yksi sisältö; näppäimistö, ruudunlukija, kontrasti, liikkeen vähennys. (Ei: "yksi oppimateriaali, kolme kielimuotoa" -käännösenglantia.)
- Visuaali: sama lause kolmella kielellä rinnakkain. A: kieli kerrallaan (3 askelta).
- K: 1 / 1,5 min. N: ei; teksti ja lause kolmella kielellä luvun omasta sisällöstä.
- L: `docs/` i18n- ja saavutettavuusasiakirjat; `check_a11y.py`-ajot (mainitaan vain ajettuina).

### 7. Tekoälyn rooli kehityksessä (The role of AI in development)
- *en* **AI drafts. People decide.** · *fi* **Tekoäly luonnostelee. Ihminen päättää.**
- Pääviesti: agentit kirjoittavat raakaversioita, käännöksiä, kuvia, simulaatioita ja koodia; pedagogiset ratkaisut ja vastuu sisällöstä ovat opettajalla (nykyisen esityksen oma muotoilu).
- Visuaali: kolmiaskelinen nuoli: luonnos → tarkistus → päätös. A: 3 askelta.
- K: 1 / 1,5 min. U: `flare`-esityksen dia 8 -kaavio (korjattuna: erottele toteutettu / kokeiltu / idea).
- **Erottelu:** merkitään jokainen väite *toteutettu* (repossa osoitettavissa) / *havainnollinen esimerkki* / *tulevaisuus*.
- L: `.claude/commands/lesson.md`, `fysiikkalabra/CLAUDE.md` "Pipeline".

### 8. Kehitysprosessin arkkitehtuuri (The development process)
- *en* **One task through the whole system.** · *fi* **Yksi tehtävä läpi koko järjestelmän.**
- Pääviesti: koordinaattori, työjono, työntekijä, kolme riippumatonta arvioijaa, CI, opettajan hyväksyntä; esimerkkitehtävä "FY4-oppitunnin luominen" 13 vaiheessa.
- Visuaali: yksinkertaistettu yleiskaavio kehitystyön animaatiosta (staattinen). A: 4 korostusta. Syventävä: linkki animaation skeneen `kehitystyon-organisointi.html?lang=en#3`.
- K: 1 / 3 min (30 min: skeneanimaatio 2 min). U: `kehitystyon-organisointi`-SVG:t. N: staattinen yleiskaavio.
- L: `CLAUDE.md` (juuri), `.claude/commands/lesson.md`.

### 9. Laadunvarmistus (Quality assurance)
- *en* **Nothing is published until three reviewers and the checks agree.** · *fi* **Mitään ei julkaista, ennen kuin kolme arvioijaa ja tarkistukset ovat samaa mieltä.**
- Pääviesti: tiede-, pedagogiikka- ja ulkoasuarvioija erikseen; deterministiset tarkistukset (asettelu, saavutettavuus, merkintä, simulaatiot); julkaisu on opettajan päätös.
- Visuaali: kolme sinettiä + CI-rivi. A: 3 askelta.
- K: 1 / 1,5 min. N: ei.
- L: `docs/decisions/katselmointi-ja-ci.md`. Luvut (testitiedostot) vain generoituna.

### 10. Kehityksessä kiinni jäänyt virhe (A bug that was caught)
- *en* **The task accepted kilograms when metres were expected.** · *fi* **Tehtävä hyväksyi vastauksen kilogrammoina, vaikka odotettiin metrejä.**
- Pääviesti: *havainnollinen* tarina 8 vaiheessa (vaihe 1 tehtävä hyväksyy väärän yksikön; … vaihe 8 testi estää toiston). **Ennen esitystä tarkistetaan, onko tämä dokumentoitu tapahtuma vai havainnollinen esimerkki; merkintä dialle: "dokumentoitu: PR #…" tai "havainnollinen esimerkki".** Jos dokumentoitua tapausta ei löydy, esitetään vain havainnollisena.
- Visuaali: 8-vaiheinen aikajana (taksimittari-esityksen reveal-tyyli, mutta ≤ 4 reveal: ryhmitä 2+2+2+2). A: 4 askelta.
- K: 1 / 2 min.
- L: PR-historia (`gh api repos/hellsla/hellsla.github.io/pulls`), `scripts/test_*.py` jos testi on olemassa.

### 11. Yksityisyys ilman tilejä (Privacy without accounts)
- *en* **No accounts. No analytics. Progress stays in your browser.** · *fi* **Ei tilejä. Ei analytiikkaa. Edistyminen pysyy omassa selaimessa.**
- Pääviesti: toiminnallisuus: edistyminen tallentuu selaimen localStorageen, siirto tiedostolla tai QR:llä käyttäjän omasta toimesta; mitään ei lähetetä. (Tämä on *toteutettu*; ei väitetä, ettei muita riskejä ole.)
- Visuaali: laite → tiedosto/QR → toinen laite. A: 3 askelta.
- K: 1 / 1,5 min. N: kaavio (SVG).
- L: `docs/` edistymisen vienti/QR-siirto (työjono 80.x; todenna toteutustila ennen esitystä).

### 12. Mitä tekoäly mahdollistaa (What AI makes possible)
- *en* **A single teacher can draft, translate and test more material.** · *fi* **Yksi opettaja voi luonnostella, kääntää ja testata enemmän materiaalia.**
- **Varoitus:** älä lisää aikasäästö- tai tuottavuuslukua; väite on laadullinen ja merkitään "kehittäjän kokemus, ei mitattu".
- Visuaali: neljä pientä kuvakaappausta (luonnos, käännös, kuva, simulaatio). A: 4 askelta → 15 min: 2.
- K: 1 / 1,5 min.

### 13. Mitä vaaditaan ihmisen arviointia (What still needs human judgement)
- *en* **Humans judge the physics, the pedagogy and the picture.** · *fi* **Ihminen arvioi fysiikan, pedagogiikan ja kuvan.**
- Pääviesti: konkreettisesti: esimerkki, jossa arvioija hylkää ehdotuksen (dokumentoitu tapaus tai havainnollinen); itsearviointi ei ole objektiivinen osaamistodiste; tekoälyn tuotos tarkistetaan lähteitä vasten.
- Visuaali: ehdotus ↔ hylkäys -pari. A: 3 askelta.
- K: 1 / 1,5 min.

### 14. Haasteet ja rajoitukset (Challenges and limits)
- *en* **What we have not shown.** · *fi* **Mitä emme ole osoittaneet.**
- Pääviesti: vaikuttavuutta ei ole arvioitu empiirisesti; rakentamisen aikaa ja kustannusta ei ole mitattu (siksi ei lukuja); agentit tekevät virheitä; riippuvuus yksittäisistä työkaluista; ylläpitokuorma; kieliversioiden laatu vaatii ihmislukijan.
- Visuaali: lista viidestä rajoituksesta. A: 3 ryhmää (2+2+1).
- K: 1 / 1,5 min.
- L: A-osa tämä auditointi (haastettavat ehdotukset).

### 15. Vapaasti saatavilla olevien oppimateriaalien tulevaisuus (Future of open learning materials)
- *en* **Open materials, built with AI, owned by teachers.** · *fi* **Avoimet materiaalit, tekoälyn avulla rakennettu, opettajien omistama.**
- Pääviesti: palaa kolmeen kysymykseen; keskeinen viesti; esimerkki; 1–2 liittyvää esitystä; demo-linkki; lisälukemista; jaettava URL / QR (`ruukkilab.fi`).
- Visuaali: kolme kysymystä + QR. A: 3 askelta. K: 1 / 1,5 min. N: QR (generoidaan buildissa SVG:nä, ei ulkoista palvelua).
- Lopun portfoliorakenne (jokaisessa esityksessä sama): keskeinen viesti · esimerkki · liittyvät esitykset · demo-linkki · lisälukemista · URL/QR.

## F.2 Kestoyhteenveto

| Versio | Diat | Reveal-askelia yhteensä | Aika-arvio | Huomio |
|---|---|---|---|---|
| 15 min | 1–15, kevennetyt reveal-askeleet (≈ 2 per dia) | ≈ 30 | 15 × 1 min | **paikanpitäjä, ei mitattu**; mitataan harjoituksessa |
| 30 min | 1–15 + liitediat L1–L8 + demo | ≈ 55 | 30 | liitteet: ks. alla |

Liitediat (30 min -versio, valinnaiset): L1 kaksikielisyyden tekninen toteutus, L2 asettelutarkistus (320–1920 px), L3 saavutettavuustarkistukset, L4 kehitysanimaatio livenä, L5 tehtävän yritä-ensin-lukko, L6 itsearviointi ja opettajan kartta, L7 edistymisen siirto (QR), L8 kysymykset.

## F.3 Uudet assetit (yhteenveto)
Ruukkilabran etusivun kuvakaappaus; 5 kg Jupiterilla -kuvakaappaus; staattinen kehitysprosessin yleiskaavio; yksityisyyskaavio (laite → tiedosto/QR → laite); 8-vaiheinen virheen aikajana; QR-koodi; kolmen kielimuodon vertailukuva. Kaikki generoidaan itse (ei kolmansien osapuolten kuvia, ei oikeita ihmisiä).

## F.4 Avoimet kysymykset opettajalle
1. Onko dian 10 virhe (kilogrammat/metrit) dokumentoitu tapahtuma vai havainnollinen esimerkki? 2. Mikä on dian 1 ja 15 virallinen esitysurl/QR? 3. Käytetäänkö yhdellä esityksellä sekä 15 että 30 min -polkua samoista dioista (suositus: kyllä; ks. D, reitit)?
