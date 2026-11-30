# Opettajalle-sivun pedagogiikkateksti: luonnos (työjono 37, vaihe 1)

Tila: **suomenkielinen teksti hyväksytty** (opettaja 2026-11-30 tekijäsessiossa: "Hyväksyn kaikki"); **ei toteutettu sivulle.** Toteutus on jaettu muutos ja tehdään omalla kaistallaan.
Rajaukset (opettaja 2026-11-28): ei lähdeviitteitä, viitekehysten termejä ei otsikoissa, tutkijoita ei mainita. Teksti kuvaa vain sitä,
mikä sivuilla on nyt. Englanti ja selkeä suomi ovat käännöksiä hyväksytystä suomesta (A1).

## 1. Suomi (ehdotus, noin 160 sanaa)

**Näin materiaali ohjaa opiskelua**

Ruukkilabra ei anna vastausta heti. Opiskelija yrittää ensin itse, ja tuki tulee vasta sen jälkeen.

- **Ennuste ennen näyttöä.** Opiskelija valitsee ennusteen ja perustelee sen ennen kokeilua. Palaute näkyy vasta, kun hän on tehnyt mittaukset tai lukenut teorian. Sen jälkeen hän voi palata ennusteeseensa.
- **Vihjeet ennen ratkaisua.** Tehtävän vihjeet avautuvat yksi kerrallaan: ensin ohjaava kysymys, sitten yhteys ja lopuksi välivaihe.
- **Mallivastaus vasta oman yrityksen jälkeen.** Ratkaisu ja mallivastaus avautuvat, kun opiskelija on tarkistanut vastauksensa tai kirjoittanut oman ratkaisunsa. Selitystehtävässä hän kirjoittaa ensin omin sanoin ja vertaa sitten mallivastaukseen ja kriteereihin. Opettaja avaa kaiken lisäämällä sivun osoitteeseen `?ratkaisut=1`.
- **Itsearvio tarkistusten jälkeen.** Luvun lopussa opiskelija merkitsee omaksi tasokseen Harjoittelen vielä, Osaan osittain tai Osaan vasta tehtyään tarkistukset. Merkintä kertoo, mitä kertaa seuraavaksi.
- **Tekoäly.** Näin opiskelet -sivu neuvoo: yritä ensin itse, pyydä vihje eikä valmista ratkaisua ja tarkista vastaus fysiikan tiedoilla.
- **FY9.** Valmentaja ehdottaa enintään kolme tehtävää ja kertoo syyn. Tiedot pysyvät opiskelijan omalla laitteella.

## 2. Selkeä suomi (ehdotus)

**Näin materiaali auttaa opiskelemaan**

Ruukkilabra ei kerro vastausta heti. Opiskelija yrittää ensin itse. Apu tulee vasta sen jälkeen.

- **Ennuste ennen tulosta.** Opiskelija valitsee ennusteen ja kertoo, miksi. Hän näkee palautteen vasta, kun hän on tehnyt mittaukset tai lukenut teorian. Sen jälkeen hän voi miettiä ennustettaan uudestaan.
- **Vihjeet ennen ratkaisua.** Vihjeet aukeavat yksi kerrallaan. Ensin tulee kysymys, sitten yhteys ja lopuksi välivaihe.
- **Mallivastaus oman yrityksen jälkeen.** Ratkaisu ja mallivastaus aukeavat, kun opiskelija on tarkistanut vastauksensa tai kirjoittanut oman ratkaisunsa. Selitystehtävässä hän kirjoittaa ensin omin sanoin. Sitten hän vertaa vastaustaan mallivastaukseen ja kriteereihin. Opettaja avaa kaiken lisäämällä sivun osoitteeseen `?ratkaisut=1`.
- **Itsearvio tarkistusten jälkeen.** Luvun lopussa opiskelija valitsee tasonsa: Harjoittelen vielä, Osaan osittain tai Osaan. Hän tekee sen vasta tarkistusten jälkeen. Valinta kertoo, mitä kannattaa kerrata.
- **Tekoäly.** Näin opiskelet -sivu neuvoo: yritä ensin itse, pyydä vihje eikä valmista ratkaisua ja tarkista vastaus fysiikan tiedoilla.
- **FY9.** Valmentaja ehdottaa enintään kolme tehtävää ja kertoo syyn. Tiedot pysyvät opiskelijan omalla laitteella.

## 3. English (proposal)

**How the material guides study**

Ruukkilabra does not give the answer straight away. The student makes an attempt first, and support comes after it.

- **Prediction before the result.** The student chooses a prediction and gives a reason before the experiment. Feedback shows only after the measurements are made or the theory is read. The student can then return to the prediction.
- **Hints before the solution.** A task's hints open one at a time: first a guiding question, then the connection, then the intermediate step.
- **Model answer only after an own attempt.** The solution and the model answer open once the student has checked an answer or written their own solution. In an explanation task they write in their own words first, then compare with the model answer and the criteria. A teacher opens everything by adding `?ratkaisut=1` to the page address.
- **Self-assessment after the checks.** At the end of a chapter the student marks Harjoittelen vielä, Osaan osittain or Osaan only after doing the checks. The mark tells them what to revise next.
- **AI.** The page "Näin opiskelet" advises: try it yourself first, ask for a hint and not a finished solution, and check the answer with your physics.
- **FY9.** The coach suggests at most three tasks and gives a reason. The data stays on the student's own device.

(English UI names of the self-assessment levels must be copied from `lang/en.json` at implementation, not from this draft.)

## 4. Mitä tarkistettiin sivuilta (jokainen väite)

| Väite | Todiste |
|---|---|
| Ennuste ennen näyttöä, palaute vasta mittausten tai teorian jälkeen | `templates/inquiry.js` `commit()`: valinta lukitaan, palaute vasta kun `measured[reveal] >= min`; muuten `inquiry.pending` / `pending_theory` ("Ennusteesi on tallessa. Palaute näkyy, kun olet tehnyt mittaukset." / "…lukenut teoriaosan."); `inquiry.revise` "Muuttaisitko ennustettasi?" |
| Vihjeet yksi kerrallaan, kolme porrasta | `templates/lesson.js` (40.1: vihjepainike avaa seuraavan vihjeen järjestyksessä); `lang/fi.json` `inquiry.hint_1–3`: ohjaava kysymys, mikä yhteys, välivaihe |
| Ratkaisu ja mallivastaus vasta yrityksen jälkeen | `templates/lesson.js` osa 8 "Try first" (Vastaa, Näytä ratkaisu ja mallivastaus avautuvat yhden Tarkista-yrityksen tai editorissa kirjoitetun ratkaisun jälkeen); `inquiry.js` selitystehtävä: `ready()` vaaditaan ennen `model.hidden = false`; `?ratkaisut=1` avaa lukot |
| Itsearvio tarkistusten jälkeen, kolme tasoa | `lang/fi.json` `guide.sa_text`: "vastaat ensin omin sanoin ja avaat vasta sitten mallivastauksen. Sen jälkeen merkitset … Harjoittelen vielä, Osaan osittain tai Osaan"; Testaa ja arvioi on sivun viimeinen vaihe |
| Tekoälyohje (kohta 35) | `lang/fi.json` `guide.ai` (5 kohtaa; kolme käytetty tekstissä); sivu "Näin opiskelet" |
| FY9: enintään kolme tehtävää, syy, tiedot vain laitteella | `CLAUDE.md` "FY9 coach" (`recommend`: "at most three tasks with one reason from a fixed list", ei verkkoa); `lang/fi.json` `coach.why_*` |

**Jätetty pois, koska ei pidä kaikkialla:** itsearvion tekoväittämät (kohta 36). Ne on muotoiltu havaittavaksi teoksi vain FY4:ssä ja
FY6:ssa (29 väittämää, PR #907); `itsearvio/fi.json`:ssa on yhä 76 riviä, jotka alkavat sanoilla "Ymmärrän", "Tiedän" tai "Hahmotan"
(muut kurssit). Tekstissä ei siksi väitetä, että väittämät kuvaisivat tekoja. Sivulla ei myöskään sanota, että opiskelijan vastauksia
tallennettaisiin palvelimelle: ne säilyvät selaimessa (`CLAUDE.md` "Never").

Ei mainita (opettajan rajaukset ja "vain nykyinen"): tutkimussykli, toimijuus, ajattelun näkyväksi tekeminen, ohjattu/ohjaamaton
tutkiminen ja muut `docs/pedagogiikka.md`:n termit, luokkakeskustelu (sivu ei pyydä sitä), tutkijat ja lähteet. Teksti toteuttaa
kohtien 13–20 ajatukset vain kuvaamalla toimintaa: yritys ennen tukea (14), ennuste ja perustelu näkyvissä (16), opiskelija päättää
kertauksesta itsearvion pohjalta (15), tekoäly ei korvaa ajattelua (18).

## 5. Mihin kohtaan sivulla teksti tulee

**Sivu syntyy näin.** "Opettajalle" on valikon nimi (`site.teacher_nav`, `lang/*.json`); sivu on `tyokalut.html` (`TEACHER_PAGE`,
`scripts/build.py` rivi 662). `build.py` kirjoittaa sen kerran kielimuotoa kohti (fi, fi-easy, en; rivi 1769–1770) funktiolla
`teacher_page_body()` (rivi 262). Sivun tekstit ovat `lang/<kieli>.json`-tiedostojen `teacher`-lohkossa (23 avainta, sama joukko
kolmessa kielessä). `palautus/` ei ole sivun lähde: se on arviointityökalu (`arviointi-2026-27-p1.html`, Apps Script, ohjeet), jonka
tiedoston sivu vain tarjoaa latauksena (`tyokalut/`). `palautus/` ei muutu.

Nykyinen järjestys: otsikko ja ingressi → esittelyvideo → Luokkanäyttö → Arviointityökalu → Näin arvioit (5 askelta) → Esimerkkejä.

**Ehdotus:** uusi osio `<section class="teacher-pedagogy">` **ingressin ja esittelyvideon jälkeen, ennen Luokkanäyttöä**: toinen
opettaja lukee ensin, mitä materiaali tekee, ja vasta sitten työkalut. Vaihtoehto: Näin arvioit -osion ja Esimerkkejä-osion väliin,
jos opettaja haluaa työkalut ensimmäisiksi. Osio on `<h2>` + lyhyt ingressi + lista; ei uusia kuvia eikä painikkeita.

**Toteutus on jaettu muutos** (juuren `CLAUDE.md` sääntö 3): muuttuvat `scripts/build.py` (uusi osio funktioon
`teacher_page_body`), `lang/fi.json`, `lang/fi-easy.json`, `lang/en.json` (uudet `teacher.pedagogy_*`-avaimet, esim. `pedagogy_h`,
`pedagogy_lead`, `pedagogy_1…6`) ja tyyli vain jos `templates/site.css` ei jo kata osiota (`teacher-tool`-tyyli riittää todennäköisesti).
Se ajetaan yksin ja yhdistetään ennen sisältöä. Tarkistettavaa: `scripts/check_i18n.py` (kolmen kielen avainjoukko),
`test_unit_i18n.py`, `editorial_check.py`, ja että `?ratkaisut=1` kirjoitetaan koodina eikä käännetä. Yleinen käyttöliittymälinja
(`CLAUDE.md`: uusi otsikko tai ohjerivi vaatii opettajan luvan) täyttyy, kun opettaja hyväksyy tämän tekstin (B).
Hyväksyntä tarvitaan vain suomelle; fi-easy ja en ovat A1.

Huomio: `docs/pedagogiikka.md`:n kohdat 13–20 ovat tekijöille; sivu ei viittaa niihin.
