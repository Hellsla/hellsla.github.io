# Opettajan hyväksynnät koordinaattorin kautta (opettaja 2026-11-28: "Hyväksyn A ja B")

This file holds the two ways, besides the teacher's own words in a worker session, that an approval of a text or a figure
counts (root `CLAUDE.md` rule 5). Only an entry on `main` counts: a worker reads it with
`git show origin/main:fysiikkalabra/docs/hyvaksynnat.md`, never from a message, a branch or a pull request.
The coordinator alone writes this file, and only the teacher's words go into it.

## A. Standing approval (pysyvä hyväksyntä)

These count as approved without a separate word from the teacher, once every check of the change passes:

- **A1 Translations of approved Finnish.** The `en` and `fi-easy` versions of a Finnish text the teacher has approved
  (in `docs/teacher-text.tsv`, in a worker session or under B), when `check_i18n.py` passes and the translation says what
  the Finnish says: no claim, number, formula, example or instruction that the Finnish does not have.
- **A2 Figure fixed for a check.** A figure redrawn only to fix a finding of an automatic check (`lint_lesson.py`,
  `check_layout.py`, the 11 px label rule, `test_sim_text.py`), when the drawn physics, the labels and their wording do not
  change. The pull request description still shows the figure before and after.
- **A3 Bookkeeping.** `docs/tyojono.md`, `docs/tyojono-loki.md`, `docs/audits/` and regenerated files
  (`figures/catalog.json`, `palautus_tasks`) need no approval.

The source written with `reviews.py approve-text --source` or in `docs/teacher-figures.tsv` is
`Pysyvä hyväksyntä A1|A2, docs/hyvaksynnat.md (opettaja 2026-11-28)`.

A does **not** cover: a new or changed Finnish text, a new figure or a figure whose content or labels change, physics,
a removed page, a house rule, or anything in the "Never" list of `fysiikkalabra/CLAUDE.md`. Those need the teacher's
word, in the worker session or under B. When a worker is unsure whether A applies, it asks.

## B. Batch approval (koottu hyväksyntä)

The coordinator gathers what waits for approval into one view (pictures before and after, the texts in every language,
each item numbered and named by pull request, lesson and figure or text). The teacher answers in the coordinator chat
(for example "hyväksyn 1–5, 6 ei"). The coordinator copies the list and the teacher's answer below word for word, with
the date and time, and merges the entry to `main` before telling the workers. A worker then records the approval
for exactly the items named, with the source `Koottu hyväksyntä B <date> <item numbers>, docs/hyvaksynnat.md`. A worker
checks that the content hash of what it records equals the one listed; a text or figure changed after the list was made
needs a new approval.

## Kirjaukset

### B 2026-11-28 klo 05.0x (Suomen aikaa), koordinaattorin chat

Lista, jonka koordinaattori näytti (PR #907 kohta 36: vanha → uusi; PR #903 kohta 33.1):

| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 1 | fy4-2 | tavoite-1 | Ymmärrän, mitä kiihtyvyyden etumerkki kertoo. | Osaan selittää omin sanoin, mitä kiihtyvyyden etumerkki kertoo. |
| 2 | fy4-3 | tavoite-1 | Ymmärrän, miksi liike jatkuu ilman eteenpäin vievää voimaa. | Osaan selittää Newtonin ensimmäisellä lailla, miksi liike jatkuu ilman eteenpäin vievää voimaa. |
| 3 | fy4-4 | tavoite-1 | Ymmärrän, miten kiihtyvyys riippuu kokonaisvoimasta ja massasta. | Osaan ennustaa, miten kiihtyvyys muuttuu, kun kokonaisvoima tai massa muuttuu. |
| 4 | fy4-7 | tavoite-2 | Ymmärrän, miksi liike-energia kasvaa nopeuden neliössä. | Osaan selittää omin sanoin, miksi liike-energia kasvaa nopeuden neliössä. |
| 5 | fy4-8 | tavoite-1 | Ymmärrän, milloin mekaaninen energia säilyy ja mihin se muuttuu. | Osaan päätellä tilanteesta, milloin mekaaninen energia säilyy ja mihin se muuttuu. |
| 6 | fy4-9 | tavoite-3 | Ymmärrän, miksi pidempi pysähtymisaika pienentää voimaa. | Osaan selittää omin sanoin, miksi pidempi pysähtymisaika pienentää voimaa. |
| 7 | fy4-10 | tavoite-1 | Ymmärrän, miksi kokonaisliikemäärä säilyy törmäyksessä. | Osaan selittää omin sanoin, miksi kokonaisliikemäärä säilyy törmäyksessä. |
| 8 | fy4-11 | tavoite-3 | Ymmärrän, miksi turvavyö ja turvatyyny suojaavat. | Osaan selittää omin sanoin, miksi turvavyö ja turvatyyny suojaavat. |
| 9 | fy4-12 | tavoite-3 | Ymmärrän, miten nopeudet vaikuttavat kohtaamiseen. | Osaan ennustaa, miten nopeudet vaikuttavat kohtaamiseen. |
| 10 | fy4-13 | tavoite-3 | Ymmärrän, miksi jännitysvoima ei ole riippuvan kappaleen paino. | Osaan selittää omin sanoin, miksi jännitysvoima ei ole riippuvan kappaleen paino. |
| 11 | fy4-14 | tavoite-1 | Ymmärrän, miksi putoava kappale saavuttaa rajanopeuden. | Osaan selittää omin sanoin, miksi putoava kappale saavuttaa rajanopeuden. |
| 12 | fy4-15 | tavoite-1 | Ymmärrän, miten vesi- ja tuulivoimala tuottavat sähköä. | Osaan selittää omin sanoin, miten vesi- ja tuulivoimala tuottavat sähköä. |
| 13 | fy6-1 | tavoite-1 | Ymmärrän, miksi sähkövirta ei kulu lampussa. | Osaan selittää omin sanoin, miksi sähkövirta ei kulu lampussa. |
| 14 | fy6-2 | tavoite-3 | Ymmärrän, miten väärä kytkentä muuttaa piiriä. | Osaan ennustaa, miten väärä kytkentä muuttaa piiriä. |
| 15 | fy6-3 | tavoite-3 | Ymmärrän, miten johtimen mitat vaikuttavat sen resistanssiin. | Osaan ennustaa, miten johtimen mitat vaikuttavat sen resistanssiin. |
| 16 | fy6-4 | tavoite-1 | Ymmärrän, miten virta ja jännite jakautuvat sarja- ja rinnankytkennässä. | Osaan ennustaa, miten virta ja jännite jakautuvat, kun kytkentää muutetaan. |
| 17 | fy6-5 | tavoite-3 | Ymmärrän, miksi lähteen jännite jakautuu silmukan vastuksille. | Osaan selittää omin sanoin, miksi lähteen jännite jakautuu silmukan vastuksille. |
| 18 | fy6-6 | tavoite-3 | Ymmärrän, miksi vastuksen lämpötila tasaantuu. | Osaan selittää omin sanoin, miksi vastuksen lämpötila tasaantuu. |
| 19 | fy6-7 | tavoite-3 | Ymmärrän, miksi kulutuksen ratkaisee energia eikä teho. | Osaan selittää omin sanoin, miksi kulutuksen ratkaisee energia eikä teho. |
| 20 | fy6-8 | tavoite-1 | Ymmärrän, miksi pariston napajännite pienenee virran kasvaessa. | Osaan selittää omin sanoin, miksi pariston napajännite pienenee virran kasvaessa. |
| 21 | fy6-8 | tavoite-3 | Tiedän, miksi oikosulku on vaarallinen. | Osaan perustella, miksi oikosulku on vaarallinen. |
| 22 | fy6-9 | tavoite-3 | Ymmärrän, miksi latausvirta pienenee akun täyttyessä. | Osaan selittää omin sanoin, miksi latausvirta pienenee akun täyttyessä. |
| 23 | fy6-10 | tavoite-1 | Ymmärrän varautumisen ja influenssin varauksen siirtymisenä. | Osaan kuvata varautumisen ja influenssin varauksen siirtymisenä. |
| 24 | fy6-11 | tavoite-2 | Ymmärrän, miksi levyjen välinen kenttä on homogeeninen. | Osaan selittää omin sanoin, miksi levyjen välinen kenttä on homogeeninen. |
| 25 | fy6-12 | tavoite-2 | Ymmärrän, miksi positiivinen ja negatiivinen varaus liikkuvat kentässä eri suuntiin. | Osaan selittää omin sanoin, miksi positiivinen ja negatiivinen varaus liikkuvat kentässä eri suuntiin. |
| 26 | fy6-13 | tavoite-2 | Ymmärrän, miten eriste muuttaa kondensaattorin ominaisuuksia. | Osaan ennustaa, miten eriste muuttaa kondensaattorin ominaisuuksia. |
| 27 | fy6-14 | tavoite-1 | Ymmärrän diodin päästö- ja estosuunnan. | Osaan päätellä, mihin suuntaan diodi päästää virran ja mihin se estää sen. |
| 28 | fy6-15 | tavoite-3 | Tiedän, miten maadoitus ja vikavirtasuoja suojaavat. | Osaan selittää omin sanoin, miten maadoitus ja vikavirtasuoja suojaavat. |
| 29 | fy6-16 | tavoite-3 | Ymmärrän, miksi löystynyt liitos kuumenee. | Osaan selittää omin sanoin, miksi löystynyt liitos kuumenee. |
| 30 | FY9 | koevalinta | Harjoituskoe | Kuuden tunnin harjoituskoe (en "Six-hour practice exam") |

Opettajan vastaus sanatarkasti (kysymykseen, mitä "Vahvistan" koskee): "Hyväksyn 1–30".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-11-28 1–30, docs/hyvaksynnat.md`. Kohdat 1–29: PR #907; kohta 30: PR #903. Tarkistus: kirjattava suomenkielinen teksti on merkki merkiltä taulukon uusi-sarakkeen mukainen (näissä teksteissä ei sisältötiivistettä).

### B 2026-11-28 klo 08.3x (Suomen aikaa), koordinaattorin chat

Lista, jonka koordinaattori näytti (PR #910, kohta 33.2 lähtötasotesti):

| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 31 | FY9 | lähtötasotestin moduuliyhteenvedon otsikko | (uusi) | Kertaa nämä (en "Revise these") |

Opettajan vastaus sanatarkasti: "Hyväksyn 31".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-11-28 31, docs/hyvaksynnat.md`. Kohta 31: PR #910. Tarkistus: kirjattava suomenkielinen teksti on merkki merkiltä "Kertaa nämä".

### B 2026-11-28 klo 15.0x (Suomen aikaa), koordinaattorin chat

Lista, jonka koordinaattori näytti (PR #904, kohta 33.5; kuvat ennen ja jälkeen tekijäsessiossa session_018S3zFvgUJzojjHKRAQ53k9):

| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 32 | fy5-1 | kuva `fy51-ovi` (kaikki kielet) | rasterikuva `assets/pics/fy5/fy5-1-ovi.webp`, jossa F₃-nuoli on lyhyempi | vektoripiirros `lessons/FY5/fy5-1/figures.py`: F₁, F₂ ja F₃ yhtä pitkiä, F₃:n vaikutussuora saranan kautta; rasterikuva ja sen ASETTELU-rivi pois; kuvan aria-kuvaus vastaa piirrosta |

Opettajan vastaus sanatarkasti (kysymykseen, mitä "I approve" koskee): valinta "FY5 door figure #904" (kuvaus: "Approve the redrawn figure and vector replacing the raster image. Note: you haven't seen the pictures here; recorded as B.").
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-11-28 32, docs/hyvaksynnat.md`. Hyväksytty versio: PR #904:n kärki `5a09d8c4042a64b754c45fe221f3396f6b380466`; tekijä laskee `reviews.figure_hash(fy5-1)` tästä commitista ja kirjaa vain, jos piirros ei ole muuttunut sen jälkeen.

### B 2026-11-28 klo 17.3x (Suomen aikaa), koordinaattorin chat

Lista, jonka koordinaattori näytti (PR #917, kohta 35, Näin opiskelet -sivu; kuvakaappaus 390 px chatissa):

| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 33 | Näin opiskelet | otsikko (h3) | (uusi) | Jos käytät tekoälyä |
| 34 | Näin opiskelet | kohta 1 | (uusi) | **Yritä ensin itse** – Aloita tehtävästä itse, vaikka et pääsisi loppuun. Kun tiedät, mihin jäit, osaat kysyä tarkasti. |
| 35 | Näin opiskelet | kohta 2 | (uusi) | **Pyydä vihje, älä valmista ratkaisua** – Kysy seuraavaa askelta tai selitystä käsitteestä. Valmis ratkaisu vie sinulta juuri sen ajattelun, jota harjoittelet. |
| 36 | Näin opiskelet | kohta 3 | (uusi) | **Arvioi vastaus fysiikan tiedoilla** – Tekoäly voi erehtyä ja kuulostaa silti varmalta. Tarkista yksiköt, suuruusluokka ja suunta sekä se, sopiiko vastaus kuvaan ja teoriaan. |
| 37 | Näin opiskelet | kohta 4 | (uusi) | **Kirjoita perustelut omin sanoin** – Älä kopioi selitystä. Kirjoita itse, miksi valitsit periaatteen ja miten vastaus seuraa siitä. Silloin huomaat, mikä on vielä epäselvää. |
| 38 | Näin opiskelet | kohta 5 | (uusi) | **Varmista, että osaat ilman tekoälyä** – Ratkaise samanlainen tehtävä myöhemmin ilman apua. Kokeessa et voi kysyä keneltäkään. |

Opettajan vastaus sanatarkasti: "hyväksyn 33–38".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-11-28 33–38, docs/hyvaksynnat.md`. Kohdat 33–38: PR #917. Tarkistus: suomenkieliset tekstit merkki merkiltä uusi-sarakkeen mukaiset (lihavointi on otsikko-osa, "–" erottaa selityksen); fi-easy ja en kuuluvat A1:een.

### B 2026-11-30 klo 02.2x (Suomen aikaa), koordinaattorin chat

Lista, jonka koordinaattori näytti (PR #927, kohta 37 vaihe 1, Opettajalle-sivu `tyokalut.html`; luonnos `docs/audits/2026-11-30-opettajalle-pedagogiikka-luonnos.md` osa 1; sijoitus ingressin ja esittelyvideon jälkeen, ennen Luokkanäyttöä):

| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 39 | Opettajalle | osion otsikko | (uusi) | Näin materiaali ohjaa opiskelua |
| 40 | Opettajalle | ingressi | (uusi) | Ruukkilabra ei anna vastausta heti. Opiskelija yrittää ensin itse, ja tuki tulee vasta sen jälkeen. |
| 41 | Opettajalle | kohta 1 | (uusi) | **Ennuste ennen näyttöä.** Opiskelija valitsee ennusteen ja perustelee sen ennen kokeilua. Palaute näkyy vasta, kun hän on tehnyt mittaukset tai lukenut teorian. Sen jälkeen hän voi palata ennusteeseensa. |
| 42 | Opettajalle | kohta 2 | (uusi) | **Vihjeet ennen ratkaisua.** Tehtävän vihjeet avautuvat yksi kerrallaan: ensin ohjaava kysymys, sitten yhteys ja lopuksi välivaihe. |
| 43 | Opettajalle | kohta 3 | (uusi) | **Mallivastaus vasta oman yrityksen jälkeen.** Ratkaisu ja mallivastaus avautuvat, kun opiskelija on tarkistanut vastauksensa tai kirjoittanut oman ratkaisunsa. Selitystehtävässä hän kirjoittaa ensin omin sanoin ja vertaa sitten mallivastaukseen ja kriteereihin. Opettaja avaa kaiken lisäämällä sivun osoitteeseen `?ratkaisut=1`. |
| 44 | Opettajalle | kohta 4 | (uusi) | **Itsearvio tarkistusten jälkeen.** Luvun lopussa opiskelija merkitsee omaksi tasokseen Harjoittelen vielä, Osaan osittain tai Osaan vasta tehtyään tarkistukset. Merkintä kertoo, mitä kertaa seuraavaksi. |
| 45 | Opettajalle | kohta 5 | (uusi) | **Tekoäly.** Näin opiskelet -sivu neuvoo: yritä ensin itse, pyydä vihje eikä valmista ratkaisua ja tarkista vastaus fysiikan tiedoilla. |
| 46 | Opettajalle | kohta 6 | (uusi) | **FY9.** Valmentaja ehdottaa enintään kolme tehtävää ja kertoo syyn. Tiedot pysyvät opiskelijan omalla laitteella. |

Opettajan vastaus sanatarkasti: "Hyväksyn 37".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-11-30 39–46, docs/hyvaksynnat.md`. Kohdat 39–46: kohta 37 (luonnos PR #927, toteutus jaetulla kaistalla). Tarkistus: suomenkieliset tekstit merkki merkiltä uusi-sarakkeen mukaiset (lihavointi on kohdan otsikko-osa; `?ratkaisut=1` on koodimuotoinen osoite); selkeä suomi ja englanti kuuluvat A1:een. Hyväksyntä kattaa uuden otsikon (yleinen UI-linja).

### B 2026-12-01 klo 14.4x (Suomen aikaa), koordinaattorin chat

Lista, jonka koordinaattori näytti:

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 47 | #985 | Sivupaneelitila (`html.tasks-split`, 1100 px:stä), jaettu: `templates/`, `site.css`, `scripts/check_layout.py` | Otsikon navigaatiolinkit piiloon sivunäkymässä; Edellinen/Seuraava vain nuolina (sanat aria-labelina); kielivalikko ei mene paneelin päälle; vaihepalkki kompaktina ("1/7 Pohdinta") eikä jää Kuuntele-painikkeen alle. Kuvat ennen ja jälkeen chatissa (fi 1280 px, FY4 ja FY8 luku 14) ja `docs/audits/sivupaneeli-otsikko/`. Ei uusia näkyviä tekstejä. |
| 48 | #977 | FY9 selkeä suomi: fy9-sahkokentta, fy9-liike, fy9-aallot | Auditoinnin Major-korjaukset sellaisinaan kuin PR:ssä (kolme katselmoijaa PASS, kierros 2). |

Opettajan vastaus sanatarkasti: "hyväksyn 985 ja hyväksyn 977".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-01 47–48, docs/hyvaksynnat.md`. Kattaa PR:ien sisällön sellaisena kuin se on hyväksyntähetkellä; myöhempi sisältömuutos tarvitsee uuden hyväksynnän.

### B 2026-12-01 klo 19.1x (Suomen aikaa), koordinaattorin chat

Kysymys, jonka koordinaattori esitti (kohta 2): "Saako FY9-tekijä tehdä #1002:lle (fy9-kaasut) 4. katselmointikierroksen? Korjaukset ovat valmiit ja kaikki katselmoijat PASS, mutta yksi ratkaisurivi (k = (100−50 kPa)/(400−200 K) = 0,25 kPa/K) leikkautuu puhelimessa 9 px. Korjaus jakaa rivin kahtia kolmella kielellä ja visual katsoo uudelleen." Kohta 1 oli kiintiökysymys.

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 49 | #1002 | fy9-kaasut, s8 b ratkaisun "Sijoitus"-rivi (fi, en, fi-easy) | Neljäs katselmointikierros vain tähän: rivin jako kahtia, visual-katselmointi kolmella kielellä ja `round.py --finish`. Ei muita muutoksia. |

Opettajan vastaus sanatarkasti: "25 left, may" (kohta 1: 25 % kiintiöstä jäljellä; kohta 2: may = lupa).
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-01 49, docs/hyvaksynnat.md`.

### B 2026-12-01 klo 20.5x (Suomen aikaa), koordinaattorin chat

Lista, jonka koordinaattori näytti:

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 50 | (uusi, jaettu) | Tehtäväkortin laajennuspainike (`site.css`/tehtäväkortti), havaittu FY1 (fy1-1, fy1-3, fy1-4, fy1-6) ja FY7 auditoinneissa | Jaetun korjauksen aloitus: painike ei saa peittää tehtävätekstin ensimmäistä riviä. Ei uusia näkyviä tekstejä. Ennen ja jälkeen -kuvat opettajalle ennen yhdistämistä (tämä kohta ei hyväksy kuvia). |
| 51 | #1004:n jatko (FY1) | fy1-3 selkeä suomi, tehtäväsarja, L3-01 | Neljäs katselmointikierros: toleranssi 0,17 → 0,3 ja pyöristysteksti yhtenäiseksi fi/en/fi-easy. Ei muita muutoksia. |
| — | — | en fy1-4: uusi "etsi virhe" -tehtävä kuvaajan esittämisestä | Ei hyväksytty. |

Opettajan vastaus sanatarkasti: "1 kyllä 2 kyllä 3 ei".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-01 50–51, docs/hyvaksynnat.md`.

### B 2026-12-01 klo 21.3x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti PR #1012:n kuvat chatissa (fy1-3 390 px ennen/jälkeen, fy7-5 1280 px sivupaneeli ennen/jälkeen; kaikki kuvat `docs/audits/laajennuspainike/`):

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 52 | #1012 | Tehtäväkortin laajennuspainike, jaettu (`templates/site.css`, `scripts/check_layout.py`, `scripts/test_check_layout.py`) | Otsikkorivi vähintään painikkeen korkuinen, jotta painike ei peitä tehtävätekstiä; uusi bigbtn-tarkistus. Kuvat sellaisinaan kuin PR:ssä. Ei uusia näkyviä tekstejä. |

Opettajan vastaus sanatarkasti: "Hyväksyn 1012".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-01 52, docs/hyvaksynnat.md`. Kattaa PR:n sisällön hyväksyntähetkellä; myöhempi muutos (muu kuin main-merge) tarvitsee uuden hyväksynnän.

### B 2026-12-01 klo 22.5x (Suomen aikaa), koordinaattorin chat

Opettajan viesti (kuvakaappaus puhelimesta, https://ruukkilab.fi/fy2-2.html, Pohjatiedot-osio), sanatarkasti: "Voisiko linkit olla suoraan noissa teksteissä ei erillisinä? Moninkertainenko -> Kuinka moninkertainen."

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 53 | #1007 (FY2 Minor, fy2-2) | `content/fi/FY2/fy2-2/lesson.md` rivi 121: "Moninkertainenko tankin energia on ruoan energiaan verrattuna?" | Muutos muotoon "Kuinka moninkertainen tankin energia on ruoan energiaan verrattuna?"; sama korjaus fi-easy-versioon, jos siinä on vastaava muoto. |
| 54 | (uusi, jaettu) | Luvun alun Pohjatiedot-lista (`scripts/build.py`, `templates/`, kaikki kurssit ja kielet) | Linkki siirretään erillisestä "luku <otsikko>" -rivistä suoraan pohjatiedon tekstiin (teksti on linkki lukuun); erillinen rivi poistuu. Toteutuksen ennen ja jälkeen -kuvat opettajalle ennen yhdistämistä (tämä kohta ei hyväksy kuvia). |

Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-01 53–54, docs/hyvaksynnat.md`.

### B 2026-12-01 klo 23.0x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti PR #1014:n kuvat chatissa (fy2-2 fi 390 px ennen/jälkeen; kaikki kuvat `docs/audits/pohjatiedot-linkit/`):

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 55 | #1014 (head 83d59d1) | Pohjatiedot-lista, jaettu (`scripts/inquiry.py` ym.) | Pohjatiedon teksti on linkki lukuun, erillinen "luku …" -rivi poistuu; jos lukua ei löydy, vanha muoto säilyy. Kuvat sellaisinaan kuin PR:ssä. Ei uusia näkyviä tekstejä. |

Opettajan vastaus sanatarkasti: "Hyväksyn 1014".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-01 55, docs/hyvaksynnat.md`. Kattaa PR:n sisällön hyväksyntähetkellä; myöhempi muutos (muu kuin main-merge) tarvitsee uuden hyväksynnän.


### B 2026-12-02 klo 05.0x (Suomen aikaa), koordinaattorin chat

Lista: työjono 36:n luonnos `docs/audits/2026-11-30-itsearvio-teoiksi-luonnos.md` (PR #943, mainissa; sisällön sha256 alku 71e47b3b4f89), 76 riviä FY1, FY2, FY3, FY5, FY7, FY8, FY9. Koordinaattori nimesi sen chatissa kohdaksi 36 ("76 self-assessment statements … needs word-for-word B approval"). Luonnoksen rivi n = B 55+n. Taulukot alla sanatarkasti luonnoksesta (vain numerot muutettu).

#### FY1
| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 56 | fy1-4 | tavoite-2 | Ymmärrän, mitä suoran kulmakerroin ja vakiotermi kertovat ilmiöstä. | Osaan lukea suoran kulmakertoimesta ja vakiotermistä, mitä ne kertovat ilmiöstä. |
| 57 | fy1-6 | tavoite-3 | Ymmärrän, milloin massa vaikuttaa putoamiseen ja milloin ei. | Osaan selittää omin sanoin, milloin massa vaikuttaa putoamiseen ja milloin ei. |
| 58 | fy1-7 | tavoite-2 | Ymmärrän, mitä massan ja tilavuuden kuvaajan kulmakerroin kertoo. | Osaan lukea massan ja tilavuuden kuvaajan kulmakertoimesta, mitä se kertoo aineesta. |

#### FY2
| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 59 | fy2-1 | tavoite-3 | Ymmärrän, miksi energia ei katoa vaan muuttuu. | Osaan selittää omin sanoin, miksi energia ei katoa vaan muuttuu. |
| 60 | fy2-2 | tavoite-3 | Hahmotan arjen ja yhteiskunnan energioiden suuruusluokat. | Osaan verrata arjen ja yhteiskunnan energioiden suuruusluokkia kymmenpotenssien avulla. |
| 61 | fy2-3 | tavoite-2 | Ymmärrän, miksi sähkölasku riippuu sekä tehosta että ajasta. | Osaan selittää laskulla, miksi sähkölasku riippuu sekä tehosta että ajasta. |
| 62 | fy2-4 | tavoite-2 | Ymmärrän, miksi todellisen laitteen hyötysuhde jää alle sadan prosentin. | Osaan selittää omin sanoin, miksi todellisen laitteen hyötysuhde jää alle $100\,\%$. |
| 63 | fy2-7 | tavoite-1 | Ymmärrän, miten sähkö ja lämpö siirtyvät voimalaitokselta käyttäjälle. | Osaan kuvata kaaviolla, miten sähkö ja lämpö siirtyvät voimalaitokselta käyttäjälle. |
| 64 | fy2-8 | tavoite-1 | Ymmärrän, miksi fossiilisten polttoaineiden polttaminen voimistaa kasvihuoneilmiötä. | Osaan selittää omin sanoin, miksi fossiilisten polttoaineiden polttaminen voimistaa kasvihuoneilmiötä. |

#### FY3
| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 65 | fy3-1 | tavoite-1 | Ymmärrän, miksi voima kertoo vuorovaikutuksen voimakkuudesta ja miten voimamittari sen mittaa. | Osaan selittää, miksi voima kertoo vuorovaikutuksen voimakkuudesta, ja osaan mitata voiman voimamittarilla. |
| 66 | fy3-2 | tavoite-3 | Tiedän, mitä teho kertoo, ja osaan verrata kahden laitteen tehoja. | Osaan selittää, mitä teho kertoo, ja osaan laskea ja verrata kahden laitteen tehoja. |
| 67 | fy3-3 | tavoite-2 | Ymmärrän hiukkasmallin avulla, mitä paine ja lämpötila ovat. | Osaan selittää hiukkasmallin avulla, mitä paine ja lämpötila ovat. |
| 68 | fy3-4 | tavoite-1 | Ymmärrän, miten sama voima voi aiheuttaa suuren tai pienen paineen. | Osaan laskea, miten sama voima aiheuttaa suuren tai pienen paineen eri pinta-aloilla. |
| 69 | fy3-6 | tavoite-2 | Ymmärrän, mitä ominaislämpökapasiteetti kertoo aineesta. | Osaan selittää, mitä ominaislämpökapasiteetti kertoo aineesta. |
| 70 | fy3-7 | tavoite-1 | Ymmärrän, mihin energia kuluu, kun lämpötila pysyy olomuodon muutoksen ajan vakiona. | Osaan selittää, mihin energia kuluu, kun lämpötila pysyy olomuodon muutoksen ajan vakiona. |
| 71 | fy3-9 | tavoite-3 | Ymmärrän, miten kaasun tilavuus riippuu kelvinlämpötilasta. | Osaan lukea kuvaajasta ja laskea, miten kaasun tilavuus riippuu kelvinlämpötilasta. |
| 72 | fy3-10 | tavoite-3 | Ymmärrän kaasun paineen hiukkasten törmäyksinä astian seiniin. | Osaan selittää kaasun paineen hiukkasten törmäyksinä astian seiniin. |
| 73 | fy3-11 | tavoite-2 | Ymmärrän, miksi lämpövoimakone ei voi muuttaa kaikkea lämpöä työksi. | Osaan selittää omin sanoin, miksi lämpövoimakone ei voi muuttaa kaikkea lämpöä työksi. |
| 74 | fy3-14 | tavoite-1 | Ymmärrän, miksi jää viilentää juomaa niin tehokkaasti. | Osaan selittää laskulla, miksi jää viilentää juomaa niin tehokkaasti. |
| 75 | fy3-15 | tavoite-2 | Tiedän, missä lauhdevoimalaitoksen suurin energiahäviö syntyy. | Osaan osoittaa energiavirtakaaviosta, missä lauhdevoimalaitoksen suurin energiahäviö syntyy. |
| 76 | fy3-15 | tavoite-3 | Ymmärrän, miksi yhteistuotanto hyödyntää polttoaineen paremmin. | Osaan selittää laskulla, miksi yhteistuotanto hyödyntää polttoaineen paremmin. |

#### FY5
| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 77 | fy5-1 | tavoite-1 | Ymmärrän, mitä voiman momentti ja voiman varsi ovat. | Osaan laskea voiman momentin ja tunnistaa kuvasta voiman varren. |
| 78 | fy5-2 | tavoite-3 | Ymmärrän, miten painopiste ratkaisee, kaatuuko kappale. | Osaan päätellä painopisteen avulla, kaatuuko kappale. |
| 79 | fy5-3 | tavoite-1 | Ymmärrän, miksi nopeus muuttuu ympyräliikkeessä, vaikka vauhti pysyy samana. | Osaan selittää omin sanoin, miksi nopeus muuttuu ympyräliikkeessä, vaikka vauhti pysyy samana. |
| 80 | fy5-4 | tavoite-3 | Ymmärrän, mikä voima kääntää autoa kaarteessa. | Osaan nimetä ja piirtää voiman, joka kääntää autoa kaarteessa. |
| 81 | fy5-5 | tavoite-1 | Ymmärrän, että kaksi kappaletta vetää toisiaan yhtä suurilla voimilla. | Osaan selittää Newtonin kolmannella lailla, miksi kaksi kappaletta vetää toisiaan yhtä suurilla voimilla. |
| 82 | fy5-6 | tavoite-1 | Ymmärrän, miksi satelliitti pysyy radallaan ja astronautti on painoton. | Osaan selittää omin sanoin, miksi satelliitti pysyy radallaan ja astronautti on painoton. |
| 83 | fy5-9 | tavoite-1 | Tiedän, mitkä suureet vaikuttavat värähtelyn jaksonaikaan. | Osaan päätellä kaavasta, mitkä suureet vaikuttavat värähtelyn jaksonaikaan. |
| 84 | fy5-10 | tavoite-1 | Ymmärrän, mitä aalto kuljettaa mukanaan. | Osaan selittää omin sanoin, mitä aalto kuljettaa mukanaan. |
| 85 | fy5-11 | tavoite-2 | Tiedän, miten pulssi heijastuu köyden kiinteästä ja vapaasta päästä. | Osaan piirtää, miten pulssi heijastuu köyden kiinteästä ja vapaasta päästä. |
| 86 | fy5-12 | tavoite-1 | Ymmärrän, mitä tapahtuu, kun kaksi aaltoa kohtaa. | Osaan piirtää ja selittää, mitä tapahtuu, kun kaksi aaltoa kohtaa. |
| 87 | fy5-12 | tavoite-3 | Tiedän, mihin Fourier-muunnosta käytetään äänen analysoinnissa. | Osaan kertoa esimerkin siitä, mihin Fourier-muunnosta käytetään äänen analysoinnissa. |
| 88 | fy5-14 | tavoite-1 | Ymmärrän, mikä määrää äänenkorkeuden ja sointivärin. | Osaan selittää, mikä määrää äänenkorkeuden ja sointivärin. |
| 89 | fy5-15 | tavoite-3 | Ymmärrän, miksi kaksi yhtä kovaa äänilähdettä ei kaksinkertaista desibelejä. | Osaan laskea, miksi kaksi yhtä kovaa äänilähdettä ei kaksinkertaista desibelejä. |
| 90 | fy5-16 | tavoite-3 | Ymmärrän kaiuttimen ja mikrofonin toimintaperiaatteen. | Osaan selittää kaiuttimen ja mikrofonin toimintaperiaatteen. |
| 91 | fy5-17 | tavoite-2 | Ymmärrän, miten ultraäänen taajuus vaikuttaa kuvan tarkkuuteen. | Osaan selittää, miten ultraäänen taajuus vaikuttaa kuvan tarkkuuteen. |

#### FY7
| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 92 | fy7-1 | tavoite-1 | Ymmärrän, miksi magneetti vetää rautaa ja kääntää kompassia. | Osaan selittää omin sanoin, miksi magneetti vetää rautaa ja kääntää kompassia. |
| 93 | fy7-2 | tavoite-1 | Ymmärrän, miksi magneettinen voima kääntää hiukkasen rataa mutta ei muuta vauhtia. | Osaan selittää omin sanoin, miksi magneettinen voima kääntää hiukkasen rataa mutta ei muuta vauhtia. |
| 94 | fy7-4 | tavoite-2 | Ymmärrän, miksi rinnakkaiset virtajohtimet vetävät tai hylkivät toisiaan. | Osaan päätellä suunnista, vetävätkö vai hylkivätkö rinnakkaiset virtajohtimet toisiaan. |
| 95 | fy7-5 | tavoite-3 | Ymmärrän, miksi liikkuvaan tankoon syntyy jännite. | Osaan selittää omin sanoin, miksi liikkuvaan tankoon syntyy jännite. |
| 96 | fy7-6 | tavoite-2 | Ymmärrän, miksi induktiovirta vastustaa muutosta. | Osaan selittää Lenzin lailla, miksi induktiovirta vastustaa muutosta. |
| 97 | fy7-7 | tavoite-1 | Ymmärrän, miksi pyörivään käämiin syntyy vaihtojännite. | Osaan selittää omin sanoin, miksi pyörivään käämiin syntyy vaihtojännite. |
| 98 | fy7-8 | tavoite-1 | Ymmärrän, miksi muuntaja ei toimi tasavirralla. | Osaan selittää omin sanoin, miksi muuntaja ei toimi tasavirralla. |
| 99 | fy7-9 | tavoite-1 | Ymmärrän, miten sähkömagneettinen säteily syntyy. | Osaan selittää omin sanoin, miten sähkömagneettinen säteily syntyy. |
| 100 | fy7-10 | tavoite-1 | Ymmärrän, miksi valo taittuu rajapinnassa. | Osaan selittää omin sanoin, miksi valo taittuu rajapinnassa,. |
| 101 | fy7-11 | tavoite-1 | Ymmärrän, miksi prisma hajottaa valkoisen valon. | Osaan selittää omin sanoin, miksi prisma hajottaa valkoisen valon. |
| 102 | fy7-12 | tavoite-1 | Tiedän, milloin valo kokonaisheijastuu. | Osaan laskea, milloin valo kokonaisheijastuu. |
| 103 | fy7-12 | tavoite-3 | Ymmärrän, miten valokuitu johtaa valoa. | Osaan selittää, miten valokuitu johtaa valoa. |
| 104 | fy7-13 | tavoite-1 | Ymmärrän, miten interferenssi ja diffraktio syntyvät hilassa. | Osaan selittää, miten interferenssi ja diffraktio syntyvät hilassa. |
| 105 | fy7-14 | tavoite-1 | Ymmärrän, miksi ohuen kalvon heijastukset vahvistavat tai heikentävät toisiaan. | Osaan selittää omin sanoin, miksi ohuen kalvon heijastukset vahvistavat tai heikentävät toisiaan. |
| 106 | fy7-15 | tavoite-1 | Ymmärrän, miksi polarisaatio osoittaa valon poikittaiseksi aalloksi. | Osaan selittää omin sanoin, miksi polarisaatio osoittaa valon poikittaiseksi aalloksi. |
| 107 | fy7-15 | tavoite-3 | Tiedän, miksi polaroidut lasit vähentävät häikäisyä. | Osaan selittää omin sanoin, miksi polaroidut lasit vähentävät häikäisyä. |
| 108 | fy7-16 | tavoite-1 | Ymmärrän, miten langaton laturi ja induktioliesi hyödyntävät induktiota. | Osaan selittää omin sanoin, miten langaton laturi ja induktioliesi hyödyntävät induktiota. |

#### FY8
| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 109 | fy8-1 | tavoite-1 | Ymmärrän, miksi valosähköinen ilmiö vaatii fotonimallin. | Osaan selittää omin sanoin, miksi valosähköinen ilmiö vaatii fotonimallin. |
| 110 | fy8-2 | tavoite-1 | Ymmärrän, miksi kaasun spektrissä on viivoja. | Osaan selittää omin sanoin, miksi kaasun spektrissä on viivoja. |
| 111 | fy8-3 | tavoite-2 | Ymmärrän, miksi vety lähettää vain tiettyjä aallonpituuksia. | Osaan selittää omin sanoin, miksi vety lähettää vain tiettyjä aallonpituuksia. |
| 112 | fy8-4 | tavoite-1 | Ymmärrän, miten kaksoisraon kuvio syntyy yksittäisistä osumista. | Osaan selittää, miten kaksoisraon kuvio syntyy yksittäisistä osumista. |
| 113 | fy8-5 | tavoite-1 | Ymmärrän, miten seisovat aallot johtavat elektronin sallittuihin tiloihin. | Osaan selittää, miten seisovat aallot johtavat elektronin sallittuihin tiloihin. |
| 114 | fy8-6 | tavoite-1 | Ymmärrän, miksi LEDin kynnysjännite riippuu sen väristä. | Osaan selittää omin sanoin, miksi LEDin kynnysjännite riippuu sen väristä. |
| 115 | fy8-7 | tavoite-1 | Ymmärrän stimuloidun emission ja populaatioinversion merkityksen laserissa. | Osaan selittää, mitä stimuloitu emissio ja populaatioinversio tarkoittavat laserissa. |
| 116 | fy8-7 | tavoite-3 | Tiedän, miten kvanttipisteen koko määrää sen värin. | Osaan selittää, miten kvanttipisteen koko määrää sen värin. |
| 117 | fy8-8 | tavoite-2 | Ymmärrän, miten järjestysluku ja massaluku muuttuvat kussakin hajoamisessa. | Osaan kirjoittaa, miten järjestysluku ja massaluku muuttuvat kussakin hajoamisessa. |
| 118 | fy8-9 | tavoite-1 | Ymmärrän, miksi satunnainen hajoaminen tuottaa vakion puoliintumisajan. | Osaan selittää omin sanoin, miksi satunnainen hajoaminen tuottaa vakion puoliintumisajan. |
| 119 | fy8-10 | tavoite-2 | Ymmärrän, miksi sekä fuusio että fissio voivat vapauttaa energiaa. | Osaan selittää omin sanoin, miksi sekä fuusio että fissio voivat vapauttaa energiaa. |
| 120 | fy8-11 | tavoite-1 | Ymmärrän fission ja fuusion energian sidosenergian avulla. | Osaan selittää sidosenergian avulla, mistä fission ja fuusion energia tulee. |
| 121 | fy8-12 | tavoite-3 | Ymmärrän, miten ionisoiva säteily vaurioittaa soluja. | Osaan selittää omin sanoin, miten ionisoiva säteily vaurioittaa soluja. |
| 122 | fy8-13 | tavoite-2 | Tiedän, mistä suomalaisen säteilyannos pääosin tulee. | Osaan nimetä, mistä suomalaisen säteilyannos pääosin tulee. |
| 123 | fy8-14 | tavoite-1 | Ymmärrän, miten röntgenkuvan kontrasti syntyy. | Osaan selittää omin sanoin, miten röntgenkuvan kontrasti syntyy. |
| 124 | fy8-14 | tavoite-2 | Tiedän, miten PET-laite paikantaa merkkiaineen. | Osaan selittää, miten PET-laite paikantaa merkkiaineen. |
| 125 | fy8-15 | tavoite-3 | Ymmärrän beetahajoamisen kvarkkitasolla. | Osaan selittää beetahajoamisen kvarkkitasolla. |
| 126 | fy8-16 | tavoite-2 | Ymmärrän, mitä taustasäteily kertoo varhaisesta maailmankaikkeudesta. | Osaan selittää, mitä taustasäteily kertoo varhaisesta maailmankaikkeudesta. |
| 127 | fy8-16 | tavoite-3 | Tiedän, missä vaiheissa alkuaineet syntyivät. | Osaan kertoa, missä vaiheissa alkuaineet syntyivät. |

#### FY9
| # | luku | tunniste | vanha | uusi |
|---|---|---|---|---|
| 128 | fy9-mittaaminen | tavoite-2 | Ymmärrän, mitä kuvaajan kulmakerroin ja vakiotermi kertovat ilmiöstä. | Osaan lukea kuvaajan kulmakertoimesta ja vakiotermistä, mitä ne kertovat ilmiöstä. |
| 129 | fy9-sailymislait | tavoite-3 | Ymmärrän, miksi liikemäärä säilyy törmäyksessä, vaikka liike-energia ei aina säily. | Osaan selittää omin sanoin, miksi liikemäärä säilyy törmäyksessä, vaikka liike-energia ei aina säily. |
| 130 | fy9-ympyraliike | tavoite-2 | Ymmärrän, mikä voima toimii keskeisvoimana eri ympyräliiketilanteissa. | Osaan nimetä, mikä voima toimii keskeisvoimana eri ympyräliiketilanteissa. |
| 131 | fy9-magnetismi-valo | tavoite-3 | Ymmärrän, miksi sähkö siirretään pitkiä matkoja suurella jännitteellä. | Osaan selittää omin sanoin, miksi sähkö siirretään pitkiä matkoja suurella jännitteellä. |

Opettajan vastaus sanatarkasti: "36 I approve".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 56–131, docs/hyvaksynnat.md`. Kattaa uusi-sarakkeen suomenkieliset tekstit sellaisinaan; selkeä suomi ja englanti tehdään niistä A1:n mukaan. Luonnoksen huomio fy5-5 (Newtonin kolmas laki) ja fy7-6 (Lenzin laki): nimet jäävät, koska opettaja hyväksyi rivit sellaisinaan.

### B 2026-12-02 klo 04.5x (Suomen aikaa), koordinaattorin chat

Koordinaattori kysyi: rivin 45 (B 100, fy7-10 tavoite-1) hyväksytty teksti päättyy "…miksi valo taittuu rajapinnassa,." (ylimääräinen pilkku); suositus: poistetaan pilkku, jolloin teksti on "Osaan selittää omin sanoin, miksi valo taittuu rajapinnassa." Lisäksi koordinaattori ehdotti tiheämpiä (30 min) yhdistyskierroksia.

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 132 | #1016 | itsearvio fy7-10 tavoite-1 (B 100) | Teksti: "Osaan selittää omin sanoin, miksi valo taittuu rajapinnassa." (pilkku ennen pistettä poistetaan). |

Opettajan vastaus sanatarkasti: "Go with your recommendation progress: Self-assessment statements (#1016): a couple of hours, once your answer on the comma arrives."
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 132, docs/hyvaksynnat.md`.

### B 2026-12-02 klo 11.4x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti PR #1035:n kuvat chatissa (Näin opiskelet, en 390 px ennen/jälkeen; kaikki kuvat `docs/audits/nain-opiskelet/`):

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 133 | #1035 (head ad90a64) | Näin opiskelet -sivu, jaettu (`scripts/build.py`, `site.css`, `scripts/check_layout.py`) | Ryhmät "Kun jäät jumiin" ja "Jos käytät tekoälyä" omiksi korteikseen väleineen; puhelimella suljettuina avattavina. Ei tekstimuutoksia. Kuvat sellaisinaan kuin PR:ssä. |

Opettajan vastaus sanatarkasti: "hyväksyn #1035".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 133, docs/hyvaksynnat.md`. Kattaa PR:n sisällön hyväksyntähetkellä; myöhempi muutos (muu kuin main-merge) tarvitsee uuden hyväksynnän.

### B 2026-12-02 klo 11.4x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti PR #1032:n kuvat chatissa (WhatsApp-tyylinen esikatselu fi/en ja jakokuva; kaikki kuvat `docs/audits/jakokuva/`):

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 134 | #1032 (head 1467fdf) | Linkin esikatselu, jaettu (jakokuvat `assets/shared/brand/ruukkilabra-jakokuva-fi.png` ja `-en.png`, og:image-tagit kaikille sivuille, etusivujen og:url/canonical) | Jakokuvat ja esikatselu sellaisinaan kuin PR:ssä (logo, nimi ja etusivun olemassa oleva iskulause; ei uusia tekstejä). |

Opettajan vastaus sanatarkasti: "hyväksyn #1032".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 134, docs/hyvaksynnat.md`. Kattaa PR:n sisällön hyväksyntähetkellä; myöhempi muutos (muu kuin main-merge) tarvitsee uuden hyväksynnän.

### B 2026-12-02 klo 12.0x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti chatissa listan otsikoilla #1020, #1034, #1036 ja Yo-tehtävä, kuvat #1020:stä (itsearvio ennen/jälkeen ja luvun alakehys, FY4 390 px; kaikki kuvat `docs/audits/40-4/`) ja #1034:stä (etusivu 1920 px ennen/jälkeen; kaikki kuvat `docs/audits/taustamuoto/`).

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 135 | #1020 (head b9f6d56) | Työjono 40.4, jaettu: itsearvio ja luvun kehys kaikilla kursseilla ja kielillä | Itsearvion viisi tasoa yhtenä värillisenä rivinä, valitun tason nimi rivin alla; Edellinen/Seuraava luku → nuoli + luvun nimi; "Lataa kaikki ratkaisut" → lataussymboli + "Ratkaisut"/"Solutions"; entiset tekstit ruudunlukijan nimenä. Kuvat sellaisinaan kuin PR:ssä. "Yo-tehtävä" ei sisälly. |
| 136 | #1034 (head 33d05cb) | Etusivun ja Sivustosta-sivun taustamuoto, jaettu (`site.css`) | Runko vähintään ikkunan korkuinen, jotta vasen taustamuoto ei katkea suoraan reunaan. Kuvat sellaisinaan kuin PR:ssä. |
| 137 | #1036 | Näin opiskelet -tekstin lyhennys | Koordinaattorin kysymys: "Teenkö luonnoksen, josta karsitaan noin kolmannes sisällöstä, ja hyväksyt sen sitten rivi riviltä?" — kyllä. Hyväksyy vain uuden luonnoksen tekemisen; tekstit hyväksytään erikseen rivi riviltä. |

Opettajan vastaus sanatarkasti: "1020 hyväksyn, 1034 hyväksyn, 1036 hyväksyn".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 135–137, docs/hyvaksynnat.md`. Yo-tehtävä-kysymykseen ei vastattu. Kattaa PR:ien sisällön hyväksyntähetkellä; myöhempi muutos (muu kuin main-merge) tarvitsee uuden hyväksynnän.


### B 2026-12-02 klo 12.1x (Suomen aikaa), koordinaattorin chat

Lista: PR #1036 luonnos `docs/audits/2026-12-02-nain-opiskelet-lyhennys-luonnos.md` versio 2 (commit 600f759b; sisällön sha256 alku e5d05bcdddf8), jonka koordinaattori lähetti chatissa tiedostona. Luonnoksen rivi n = B 137+n. Taulukko alla sanatarkasti luonnoksesta (vain numerot muutettu).

| # | osio | kohta | vanha | uusi | perustelu |
|---|---|---|---|---|---|
| 138 | Johdanto | ingressi | Fysiikkaa oppii kokeilemalla, pohtimalla, laskemalla ja keskustelemalla. Kaikkea ei tarvitse ymmärtää heti. Tärkeintä on yrittää itse, tarkistaa ja yrittää uudelleen. | Fysiikkaa oppii kokeilemalla, pohtimalla, laskemalla ja keskustelemalla; tärkeintä on yrittää itse, tarkistaa ja yrittää uudelleen. | Poistettu "Kaikkea ei tarvitse ymmärtää heti": sama ajatus kuin "yritä uudelleen". |
| 139 | 1 Näin Ruukkilabrassa opiskellaan | johdanto | Jokainen luku etenee samoin. Numerot ovat luvun vaihepalkin numerot. Voit palata mihin tahansa vaiheeseen. | Jokainen luku etenee samoin; numerot ovat luvun vaihepalkin numerot. | "Voit palata mihin tahansa vaiheeseen" sanotaan jo silmukassa. |
| 140 | 1 Näin Ruukkilabrassa opiskellaan | vaihe: Pohdinta | Tutustu ilmiöön, muista, mitä jo tiedät, ja katso, mitä luvussa opit. | Tutustu ilmiöön ja muista, mitä jo tiedät. | Poistettu "katso, mitä luvussa opit" (luvun tavoitteet näkyvät luvun alussa). |
| 141 | 1 Näin Ruukkilabrassa opiskellaan | vaihe: Ennusta | Tee perusteltu ennuste ennen kokeilua. Myöhemmin vertaat sitä havaintoihisi. | Tee perusteltu ennuste ennen kokeilua ja vertaa sitä myöhemmin havaintoihisi. |  |
| 142 | 1 Näin Ruukkilabrassa opiskellaan | vaihe: Tutki | Kokeile tai tutki simulaatiota. Muuta yhtä asiaa kerrallaan, kirjaa havainnot ja tulkitse ne. | Kokeile tai tutki simulaatiota, muuta yhtä asiaa kerrallaan ja kirjaa havainnot. | Poistettu "ja tulkitse ne" (tulkinta on Teoria-vaiheessa). |
| 143 | 1 Näin Ruukkilabrassa opiskellaan | vaihe: Teoria | Yhdistä havaintosi käsitteisiin, malleihin ja lakeihin. Mieti myös, missä malli toimii ja missä ei. | Yhdistä havaintosi käsitteisiin, malleihin ja lakeihin. | Poistettu "missä malli toimii ja missä ei" (rajoitukset kuuluvat teorian omaan tekstiin). |
| 144 | 1 Näin Ruukkilabrassa opiskellaan | vaihe: Esimerkit ja tehtävät | Tutki malliratkaisuja ja harjoittele vihjeiden avulla. Siirry vähitellen ratkaisemaan itse. | Tutki malliratkaisuja, harjoittele vihjeillä ja ratkaise vähitellen itse. |  |
| 145 | 1 Näin Ruukkilabrassa opiskellaan | vaihe: Testaa ja arvioi | Testaa osaamisesi, tunnista, mikä on vielä epäselvää, ja päätä, mitä harjoittelet seuraavaksi. | Testaa osaamisesi ja päätä, mitä harjoittelet seuraavaksi. | Poistettu "tunnista, mikä on vielä epäselvää" (sama kuin itsearvion tehtävä). |
| 146 | 1 Näin Ruukkilabrassa opiskellaan | silmukka: Takaisin harjoitteluun | Itsearvio ja palaute näyttävät, mitä kannattaa kerrata. Palaa teoriaan, esimerkkeihin tai tehtäviin ja yritä uudelleen. | Itsearvio ja palaute näyttävät, mitä kannattaa kerrata. | Poistettu kehotus palata teoriaan ja yrittää uudelleen: sama sisältö on osiossa 3 (sa_list). |
| 147 | 1 Näin Ruukkilabrassa opiskellaan | ydinpolku | Ydinpolkuun kuuluvat laskujen lisäksi tutkimukset, selitykset ja kuvaajat. Valinnainen-merkityt tehtävät tarjoavat lisäharjoittelua. | — poistetaan | Poistetaan: tehtävien ydin- ja Valinnainen-merkinnät selittyvät tehtäväkorteissa itsessään. |
| 148 | 2 Näin opit tehokkaammin | johdanto | Mikään keino ei toimi kaikkialla yhtä hyvin. Aloittelija tarvitsee yleensä enemmän tukea: lue esimerkit tarkasti ja käytä vihjeitä. Kun osaat enemmän, vähennä tukea. Valitse aluksi yksi tai kaksi keinoa. | Aloittelija tarvitsee enemmän tukea, jota voi vähentää osaamisen kasvaessa; valitse aluksi yksi tai kaksi keinoa. | Poistettu "Mikään keino ei toimi kaikkialla yhtä hyvin" ja "lue esimerkit, käytä vihjeitä" (sama kuin vinkki 4). |
| 149 | 2 Näin opit tehokkaammin | Muista, ennen kuin katsot | Kirjoita ensin ulkomuistista, mitä ymmärsit, ja tarkista vasta sitten. Se opettaa enemmän kuin pelkkä uudelleenlukeminen. | Kirjoita ensin ulkomuistista, mitä ymmärsit, ja tarkista vasta sitten. | Poistettu "se opettaa enemmän kuin uudelleenlukeminen" (perustelu). |
| 150 | 2 Näin opit tehokkaammin | Hajauta harjoittelu | Harjoittele lyhyesti useana päivänä, älä kaikkea yhdellä kerralla. Palaa vanhoihin lukuihin viikon tai parin kuluttua. | Harjoittele lyhyesti useana päivänä ja palaa vanhoihin lukuihin viikon tai parin kuluttua. | Poistettu "älä kaikkea yhdellä kerralla" (sama ajatus). |
| 151 | 2 Näin opit tehokkaammin | Sekoita tehtäviä | Kun perusasiat sujuvat, ota tehtäviä eri luvuista ja tehtävätyypeistä. Mieti jokaisessa ensin, mikä periaate sopii. | Ota tehtäviä eri luvuista ja tehtävätyypeistä ja mieti ensin, mikä periaate sopii. | Poistettu "Kun perusasiat sujuvat". |
| 152 | 2 Näin opit tehokkaammin | Opettele esimerkeistä ja vähennä tukea | Käy malliratkaisu läpi vaihe vaiheelta ja kysy, miksi se etenee noin. Käytä sitten vihjeitä ja ratkaise lopuksi ilman niitä. | Käy malliratkaisu läpi vaihe vaiheelta, käytä sitten vihjeitä ja ratkaise lopuksi ilman niitä. | Poistettu "kysy, miksi se etenee noin". |
| 153 | 2 Näin opit tehokkaammin | Selitä ja perustele | Sano omin sanoin, miksi ilmiö tapahtuu ja miksi valitsit juuri tämän kaavan. Perustelu paljastaa, mikä on vielä epäselvää. | — poistetaan | Poistetaan: sama kuin tekoälyryhmän vinkki "Kirjoita perustelut omin sanoin" ja Teoria-vaihe. |
| 154 | 2 Näin opit tehokkaammin | Tutki virheitäsi | Älä vain korjaa vastausta. Selvitä, mistä virhe johtui: käsitteestä, kuvasta, laskusta vai yksiköstä. Kirjoita korjattu ajatus muistiin. | Älä vain korjaa vastausta vaan selvitä, johtuiko virhe käsitteestä, kuvasta, laskusta vai yksiköstä. | Poistettu "kirjoita korjattu ajatus muistiin". |
| 155 | 2 Näin opit tehokkaammin | Tarkista fysiikan keinoin | Piirrä voimakuvio tai hahmottele kuvaaja. Tarkista yksiköt ja mieti, onko tulos järkevä: ovatko suuruusluokka ja suunta uskottavia? | — poistetaan | Poistetaan: sama kuin tekoälyryhmän vinkki "Arvioi vastaus fysiikan tiedoilla"; tehtävien omat vihjeet kertovat saman. |
| 156 | 2 Näin opit tehokkaammin | Tee ratkaisusi näkyväksi | Paperilla tai digitaalisesti: tee kuva, kirjaa annetut tiedot, periaate, välivaiheet ja vastaus yksikköineen sekä perustele päätelmäsi. Tärkeintä on, että ajattelusi näkyy. | — poistetaan | Poistetaan: sama kuin "Piirrä ja luettele" ja "Selitä ja perustele" -kohdat. |
| 157 | 2 Näin opit tehokkaammin › Kun tehtävä ei etene | Piirrä ja luettele | Mitä tiedät? Mitä pitää selvittää? Jo kuva auttaa usein eteenpäin. | Mitä tiedät ja mitä pitää selvittää? Jo kuva auttaa usein eteenpäin. |  |
| 158 | 2 Näin opit tehokkaammin › Kun tehtävä ei etene | Palaa teoriaan, esimerkkiin tai vihjeeseen | Lue tarvittava kohta uudelleen, katso vastaavan esimerkin ratkaisu tai avaa yksi vihje kerrallaan. Jos katsoit malliratkaisun, yritä sen jälkeen uudelleen ilman sitä. | Lue tarvittava kohta uudelleen, katso vastaava esimerkki tai avaa yksi vihje kerrallaan. | Poistettu "jos katsoit malliratkaisun, yritä uudelleen ilman sitä" (sama kuin vinkki 4). |
| 159 | 2 Näin opit tehokkaammin › Kun tehtävä ei etene | Ratkaiskaa yhdessä | Selittäkää vuorotellen ajatuksenne ja kysykää toisiltanne, miksi. Vertailkaa välivaiheita. Älkää kopioiko pelkkää vastausta. | Selittäkää vuorotellen ajatuksenne, kysykää toisiltanne, miksi, ja vertailkaa välivaiheita. | Poistettu "älkää kopioiko pelkkää vastausta" (sama kuin tekoälyryhmässä). |
| 160 | 2 Näin opit tehokkaammin › Kun tehtävä ei etene | Pyydä apua tarkasti | Kerro, mitä pitää selvittää, mitä olet jo yrittänyt ja mihin kohtaan jäit jumiin. Silloin apua on helppo antaa. Apua saa kysyä heti. | Kerro, mitä pitää selvittää, mitä olet jo yrittänyt ja mihin jäit jumiin. | Poistettu "Silloin apua on helppo antaa. Apua saa kysyä heti." |
| 161 | 2 Näin opit tehokkaammin › Jos käytät tekoälyä | Yritä ensin itse | Aloita tehtävästä itse, vaikka et pääsisi loppuun. Kun tiedät, mihin jäit, osaat kysyä tarkasti. | Aloita tehtävästä itse, vaikka et pääsisi loppuun. | Poistettu "kun tiedät, mihin jäit, osaat kysyä tarkasti" (perustelu). |
| 162 | 2 Näin opit tehokkaammin › Jos käytät tekoälyä | Pyydä vihje, älä valmista ratkaisua | Kysy seuraavaa askelta tai selitystä käsitteestä. Valmis ratkaisu vie sinulta juuri sen ajattelun, jota harjoittelet. | Kysy seuraavaa askelta tai selitystä käsitteestä. | Poistettu perustelu "valmis ratkaisu vie juuri sen ajattelun, jota harjoittelet" (otsikko sanoo saman). |
| 163 | 2 Näin opit tehokkaammin › Jos käytät tekoälyä | Arvioi vastaus fysiikan tiedoilla | Tekoäly voi erehtyä ja kuulostaa silti varmalta. Tarkista yksiköt, suuruusluokka ja suunta sekä se, sopiiko vastaus kuvaan ja teoriaan. | Tekoäly voi erehtyä ja kuulostaa silti varmalta; tarkista yksiköt, suuruusluokka ja suunta. | Poistettu "sopiiko vastaus kuvaan ja teoriaan". |
| 164 | 2 Näin opit tehokkaammin › Jos käytät tekoälyä | Kirjoita perustelut omin sanoin | Älä kopioi selitystä. Kirjoita itse, miksi valitsit periaatteen ja miten vastaus seuraa siitä. Silloin huomaat, mikä on vielä epäselvää. | Kirjoita itse, miksi valitsit periaatteen ja miten vastaus seuraa siitä. | Poistettu "Älä kopioi selitystä" ja "Silloin huomaat, mikä on vielä epäselvää"; vinkki "Selitä ja perustele" poistuu tämän takia. |
| 165 | 2 Näin opit tehokkaammin › Jos käytät tekoälyä | Varmista, että osaat ilman tekoälyä | Ratkaise samanlainen tehtävä myöhemmin ilman apua. Kokeessa et voi kysyä keneltäkään. | Ratkaise samanlainen tehtävä myöhemmin ilman apua; kokeessa et voi kysyä keneltäkään. |  |
| 166 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | johdanto | Palaute ja itsearvio kertovat, mitä kannattaa tehdä seuraavaksi. | — poistetaan | Poistetaan: toistaa otsikon ("Näin hyödynnät palautetta ja arvioit osaamistasi"). |
| 167 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | Hyödynnä palautetta: teksti | Opettajasi voi antaa säännöllisesti palautetta tehtäviesi oikeellisuudesta ja ratkaisujen laadusta, esimerkiksi pisteinä. | Opettajasi voi antaa palautetta tehtäviesi oikeellisuudesta ja ratkaisujen laadusta, esimerkiksi pisteinä. | Poistettu "säännöllisesti". |
| 168 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | Hyödynnä palautetta: huomautus | Yksittäinen pistemäärä ei kuvaa koko osaamistasi. Se kertoo vain, miten tietyt ratkaisut onnistuivat sillä kertaa. | Yksittäinen pistemäärä ei kuvaa koko osaamistasi. | Poistettu "kertoo vain, miten tietyt ratkaisut onnistuivat sillä kertaa" (sama ajatus). |
| 169 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | Hyödynnä palautetta: kun saat palautetta | Kun saat palautetta: | Kun saat palautetta: (ei muutosta) |  |
| 170 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | palautteen toimet 1 | Selvitä, missä onnistuit. | — poistetaan | Poistetaan: "Selvitä, missä onnistuit" ei ole tehtävä; palaute kertoo sen itse. |
| 171 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | palautteen toimet 2 | Tarkastele virheitäsi ja puutteellisia perusteluja. | Tarkastele virheitäsi ja puutteellisia perusteluja. (ei muutosta) |  |
| 172 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | palautteen toimet 3 | Korjaa ratkaisuja ja harjoittele tarvittaessa lisää. | Korjaa ratkaisuja ja harjoittele tarvittaessa lisää. (ei muutosta) |  |
| 173 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | palautteen toimet 4 | Seuraa osaamisesi kehittymistä. | — poistetaan | Poistetaan: sama kuin osion "Arvioi osaamistasi itse". |
| 174 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | Arvioi osaamistasi itse: teksti | Luvun viimeisessä vaiheessa vastaat ensin omin sanoin ja avaat vasta sitten mallivastauksen. Sen jälkeen merkitset, miten hyvin osasit: Harjoittelen vielä, Osaan osittain tai Osaan. Moduulin sivun Oma itsearvio -kohdassa näet luvun tavoitteiden arvioinnit. | Luvun lopussa vastaat ensin omin sanoin, avaat sitten mallivastauksen ja merkitset, miten hyvin osasit: Harjoittelen vielä, Osaan osittain tai Osaan. | Poistettu viittaus moduulin sivun Oma itsearvio -kohtaan (se selviää moduulin sivulla). |
| 175 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | Arvioi osaamistasi itse: päätä seuraava askel | Päätä sitten seuraava askel: | Päätä sitten seuraava askel: (ei muutosta) |  |
| 176 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | itsearvion toimet | Osaan: siirry eteenpäin ja kertaa asia myöhemmin. | Osaan: siirry eteenpäin ja kertaa asia myöhemmin. (ei muutosta) |  |
| 177 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | itsearvion toimet | Osaan osittain: tee lisää tehtäviä ja kirjoita, mikä on vielä epävarmaa. | Osaan osittain: tee lisää tehtäviä ja kirjoita, mikä on vielä epävarmaa. (ei muutosta) |  |
| 178 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | itsearvion toimet | Harjoittelen vielä: palaa teoriaan ja esimerkkeihin tai pyydä apua. | Harjoittelen vielä: palaa teoriaan ja esimerkkeihin tai pyydä apua. (ei muutosta) |  |
| 179 | 3 Näin hyödynnät palautetta ja arvioit osaamistasi | Arvioi osaamistasi itse: huomautus | Merkinnät tallentuvat tähän selaimeen. Ne auttavat sinua suunnittelemaan harjoitteluasi. | Merkinnät tallentuvat tähän selaimeen. | Poistettu "Ne auttavat sinua suunnittelemaan harjoitteluasi". |
| 180 | Lopetus | päätössana | Fysiikka ei ole pelkkää kaavojen muistamista. Tavoitteena on ymmärtää ilmiöitä ja oppia ratkaisemaan ongelmia. | Tavoitteena on ymmärtää ilmiöitä ja oppia ratkaisemaan ongelmia. | Poistettu "Fysiikka ei ole pelkkää kaavojen muistamista" (sama ajatus). |

Opettajan vastaus sanatarkasti: "hyväksyn #1036" hyväksyy kaikki rivit." (koordinaattorin ohje oli: "hyväksyn #1036" hyväksyy kaikki rivit).
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 138–180, docs/hyvaksynnat.md`. Kattaa uusi-sarakkeen suomenkieliset tekstit ja poistot sellaisinaan (myös tekoälyryhmän aiemmin hyväksytyt B 2026-11-28 33–38 korvautuvat näillä); selkeä suomi ja englanti tehdään hyväksytystä suomesta A1:n mukaan.

### B 2026-12-02 klo 12.2x (Suomen aikaa), koordinaattorin chat

Koordinaattorin kysymys (työjono 40.4, opettajan 28.11. antama teksti, kohta 33.3): "Yo-tehtävä: vaihdetaanko "Ratkaise yo-tyylinen tehtävä" → "Yo-tehtävä"? (kyllä / ei)"

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 181 | (uusi, jaettu, #1020:n jälkeen) | Painikkeen teksti "Ratkaise yo-tyylinen tehtävä" (fi) | Uusi teksti "Yo-tehtävä". Selkeä suomi ja englanti A1:n mukaan. |

Opettajan vastaus sanatarkasti: "Yo-tehtävä: vaihdetaanko "Ratkaise yo-tyylinen tehtävä" → "Yo-tehtävä"? (kyllä / ei) KYLLÄ".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 181, docs/hyvaksynnat.md`.

### B 2026-12-02 klo 16.0x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti PR #1040:n vertailukuvan chatissa (docs/audits/esitys-visuaalisuus/korjaus-4/vertailu-1280.png; ennen/jälkeen, mittaus: suurin siirtymä 42–84 px → 0 px koko näytön tilassa).

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 182 | #1040 (head fb9ceb6) | Esitys kehitystyon-organisointi.html: koko näytön tilan vakaus | Kiinteä tekstialueen korkeus koko näytön tilassa, vasemman nuolen preventDefault; kuvat sellaisinaan. Ei tekstimuutoksia. |

Opettajan vastaus sanatarkasti: "Hyväksyn 1040".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 182, docs/hyvaksynnat.md`. Kattaa PR:n sisällön hyväksyntähetkellä; myöhempi muutos (muu kuin main-merge) tarvitsee uuden hyväksynnän.

### B 2026-12-02 klo 16.1x (Suomen aikaa), koordinaattorin chat

Koordinaattori julkaisi PR #1039:n esitysluonnoksen (head f446d65) katseltavaksi: https://claude.ai/artifact/1eMQ9Z4sHznropUw4xjSM3 (versio 2: 11 diaa, dia 8 "Yhdestä nuoresta koko luokan kartaksi.", lähdeluettelo viimeisenä).

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 183 | #1039 | Uusi esitys `assets/shared/esitykset/ruukkilabran-pedagogiikka.html` (+ rivi esityslistaan, kuvat) | Esitys tekstit ja kuvat sellaisinaan, sillä muutoksella että merkintä "opettajan lähde, tarkistettava" ja "(täydet tiedot puuttuvat repossa)" poistetaan (lähdeluettelosta ja diojen alaviitteistä); lähteet Virtanen, Postareff & Hailikari (2015) ja Toivola & Silfverberg (2015) jäävät ilman merkintää. |

Opettajan vastaus sanatarkasti: "hyväksyn 1039 muutoksin jossa tuo "opettajan lähde, tarkistettava (täydet tiedot puuttuvat reposta) poistetaan".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 183, docs/hyvaksynnat.md`.

### B 2026-12-02 klo 20.0x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti chatissa PR #1049:n (työjono 44.0, `docs/audits/2026-12-02-fy9-kehittaminen-kartoitus.md`) kysymykset 1–11 suosituksineen. Kysymys 6: "hyväksytäänkö osaamistasojen (4), YO-tilojen (3), opiskelusyklin (6) ja 14 taitotunnisteen nimet sellaisinaan toimeksiannosta?"

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 184 | työjono 44 (FY9) | Opiskelijalle näkyvät tekstit (fi; en ja fi-easy pysyvän hyväksynnän A1 mukaan) | Osaamistasot: "En ole vielä harjoitellut", "Tarvitsen harjoitusta", "Osaan tuettuna", "Osaan itsenäisesti". YO-tehtävän tilat: "Ratkaistu itsenäisesti", "Tarkistettu ja pisteytetty", "Ratkaistu uudelleen". Opiskelusykli: "Palauta keskeiset asiat mieleen ilman materiaalia", "Ratkaise tehtävä itsenäisesti", "Tarkista vastaus", "Arvioi vastaus pisteytysohjeen avulla", "Tunnista ja korjaa virheet", "Ratkaise tehtävä myöhemmin uudelleen". Taitotunnisteet: "Kuvaajan piirtäminen", "Laskettu sarake", "Linearisointi", "Sovite", "Kulmakerroin", "Derivointi", "Integrointi", "Voimakuvio", "Kytkentäkaavio", "Tutkimuksen suunnittelu", "Luotettavuuden arviointi", "Fysikaalinen perusteleminen", "Suureyhtälön johtaminen", "Aineiston tulkinta". |

Opettajan vastaus sanatarkasti: "lisää fy9-koe-yksikköön, 2 suosituksen mukaan, sallitaan, 3 kyllä, 4 kyllä, 5 kyllä 6 kyllä 7 kyllä, 8 suosituksen mukaan, 9 kyllä, 10 kylllä, 11 kyl".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-02 184, docs/hyvaksynnat.md`. Muut kohdan 5 tekstit (suodattimen otsikko, painikkeet, sensoritehtävien ohjeet, kalenterin kentät, piirakan huomautus) hyväksytään PR kerrallaan.

### B 2026-12-03 klo 03.2x (Suomen aikaa), koordinaattorin chat

Koordinaattori kysyi chatissa avoimet päätökset suosituksineen (viesti klo 02.5x): "#1051: saako info.ylioppilastutkinto.fi avata ympäristöön, ja mikä piirakkavaihtoehto: a odotetaan kaikkien kokeiden tarkistusta (suositus), b julkaistaan nyt alustavana, c ei piirakkaa?" ja "#1050: saako fy9-lammolle tehdä neljännen katselmointikierroksen (suositus kyllä)?". Kysymyksissä #1052 ja #1053 ei ollut suositusta, joten tämä kirjaus ei koske niitä.

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 185 | #1051 (työjono 44.2) | §5:n kurssipiirakka | Verkko-osoite info.ylioppilastutkinto.fi sallitaan (lisätty ympäristöön). Vaihtoehto a: piirakkaa ei julkaista ennen kuin kaikki 16 koetta (myös kevät 2019 – kevät 2021) on tarkistettu. |
| 186 | #1050 | fy9-lampo (haara fy9-audit-3-lampo-wip) | Neljäs katselmointikierros sallitaan. |

Opettajan vastaus sanatarkasti: "Suositusten mukaan".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 185–186, docs/hyvaksynnat.md`.

### B 2026-12-03 klo 03.4x (Suomen aikaa), koordinaattorin chat

Koordinaattori lähetti chatissa PR #1053:n kuvat (minikoe fi, 390 ja 1280 px, ennen ja jälkeen; kaikki kuvat `docs/audits/40-5/`) ja kysyi kolme kohtaa, jotka opettaja lainasi vastaukseensa.

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 187 | #1053 (head 4633b56, työjono 40.5) | Koetila: kuvat `docs/audits/40-5/` | Murupolku ja Kuuntele-palkki piiloon kokeen ajaksi; tehtävänumerot alapalkissa (täytetty = vastattu, rengas = nykyinen, ontto = vastaamatta); taukosymboli; ajasta "jäljellä" pois; "Lopeta koe" sanana. |
| 188 | #1053 | Uusi ruudunlukijan teksti `koetila.answered` (fi) | "Vastattu" tehtävänumeropainikkeen tilaksi; en ja fi-easy pysyvän hyväksynnän A1 mukaan. |
| 189 | #1052 (head 8bf5391, työjono 44.1) | fy9-koe: kokeen rakenne, tehtävätyypit ja vastaustekniikka | Lupa yhdistää (PR:n sisältö sellaisinaan, kolme katselmointia PASS kaikilla kielillä). |

Opettajan vastaus sanatarkasti: "Hyväksyn nämä "1. #1053 (40.5 koetila): hyväksytkö lähettämäni kuvat? 2. #1053: lisätäänkö ruudunlukijalle tehtävänumeroon teksti "Vastattu"? Ilman sitä ruudunlukija ei kerro, onko tehtävään vastattu. Suosittelen lisäämistä. 3. #1052 (44.1 fy9-koe): saako sen yhdistää? Kaikki kolme katselmointia hyväksyivät sen kaikilla kolmella kielellä, ja testit menivät läpi. Suosittelen yhdistämistä".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 187–189, docs/hyvaksynnat.md`. Kattaa PR:ien sisällön hyväksyntähetkellä (#1053 lisäksi kohdan 188 tekstin); myöhempi muu muutos kuin main-merge tarvitsee uuden hyväksynnän.

### B 2026-12-03 klo 05.0x (Suomen aikaa), koordinaattorin chat

Koordinaattori kertoi chatissa PR #1056:n tuloksen (kaikki 16 koetta rakenteeltaan tarkistettu; 52 tehtävän otos, FY7 poikkeaa, tulkinnanvaraisia 23 %) ja kysyi kolme vaihtoehtoa: "luokitellaan kaikki 160 tehtävää; julkaistaan piirakka, jossa on epävarmuusmerkintä; jätetään piirakka kokonaan pois."

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 190 | työjono 44.2 (§5) | Kurssipiirakka | Piirakka julkaistaan epävarmuusmerkinnän kanssa (toinen vaihtoehto). Korvaa B 185:n vaihtoehdon a. Piirakan paikka, kuva ja tekstit (myös epävarmuusmerkinnän sanamuoto) hyväksytään erikseen siinä PR:ssä, joka sen tekee. |

Opettajan vastaus sanatarkasti: "toinen".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 190, docs/hyvaksynnat.md`.

### B 2026-12-03 klo 05.2x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti chatissa PR #1059:n kuvat (head 75e44dd; `docs/audits/44-6/fi-jalkeen-390.png` ja `-1280.png`) ja tekstit. Opettaja oli ensin pyytänyt lyhentämään merkintää ("pienennä tuota epävarmuusmerkintää. eiköhä tuo ole selvä että se on tulkinnanvarainen") ja valinnut jakaumaksi toimeksiannon §5:n 160 tehtävää ("b"). Kysymys: "hyväksytkö kuvan ja tekstit tällaisinaan?"

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 191 | #1059 (head 75e44dd, työjono 44.2 §5) | fy9-koe, *Koe ja ajankäyttö*, kohdan *Tehtävien valinta* jälkeen: piirakka (FY1 4, FY2 9, FY3 24, FY4 25, FY5 27, FY6 22, FY7 24, FY8 25 / 160; 3 · 6 · 15 · 16 · 17 · 14 · 15 · 16 %) ja tekstit (fi; en ja fi-easy A1:n mukaan) | Alaotsikko "Mihin moduuleihin tehtävät jakautuvat". Johdanto "Kuvassa on valinnaisten tehtävien (tehtävät 2–11) jakautuminen moduuleihin 16 kokeessa (kevät 2019 – syksy 2026), yhteensä 160 tehtävää. Jokainen tehtävä on luokiteltu yhteen pääosaan, vaikka moni tehtävä yhdistää useita moduuleja." Merkintä "Alustava luokittelu, ei YTL:n virallinen tilasto. Osuudet ovat suuntaa antavia." Kuva sellaisenaan. |

Opettajan vastaus sanatarkasti: "joo".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 191, docs/hyvaksynnat.md`. Myöhempi muutos (muu kuin main-merge) tarvitsee uuden hyväksynnän.

### B 2026-12-03 klo 05.3x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti chatissa PR #1055:n kuvat (head 3b79ee1; `docs/audits/esitys-pedagogiikka/simulaatio/jalkeen-1280-askel1.png`, `-askel2.png`, `jalkeen-390-askel1.png`) ja kaksi huomiota (voimamittarin asteikko 0–2500 N; askeleen 2 kysymys viittaa "taulukoidesi" riveihin). Kysymys: "hyväksytkö dian sellaisenaan, vai korjataanko jompikumpi kohta?"

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 192 | #1055 (head 3b79ee1) | Esitys `ruukkilabran-pedagogiikka.html`: uusi dia 5 "Ensin ennuste, sitten simulaatio." (kaksi askelta) | Dia sellaisenaan: otsikko, tunniste "Vaiheet 2 ja 3", askelmerkinnät, FY3-luvun 1 kysymykset sanatarkasti ja simulaation kuvakaappaukset kuvateksteineen. |

Opettajan vastaus sanatarkasti: "hyväksyn, hyväksyn".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 192, docs/hyvaksynnat.md`. Myöhempi muutos (muu kuin main-merge) tarvitsee uuden hyväksynnän.

### B 2026-12-03 klo 05.4x (Suomen aikaa), koordinaattorin chat

Koordinaattori kertoi chatissa, että fy9-lammon neljäs kierros (PR #1058, B 186) meni katselmoinneissa läpi, mutta uuden s8-tehtävän mallivastauksissa kaavoja leikkautui 360 px:llä; korjaus (haara fy9-lampo-layoutfix) muuttaa tekstiä, joten se vaatii viidennen kierroksen. Kysymys: "Sallitko fy9-lammolle viidennen katselmointikierroksen?"

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 193 | #1058 (fy9-lampo, haara fy9-lampo-layoutfix) | Katselmointikierrokset | Viides katselmointikierros sallitaan (asettelukorjaus: ΔT-rivit ja laskurivit, fi/en/fi-easy). |

Opettajan vastaus sanatarkasti: "sallin vielä katselmointikierroksen".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 193, docs/hyvaksynnat.md`.

### B 2026-12-03 klo 06.0x (Suomen aikaa), koordinaattorin chat

Koordinaattori selitti chatissa, miksi PR:t yhdistetään noin tunnin välein (sääntö 4: haara ajan tasalla mainin kanssa, uusi CI-ajo jokaisen yhdistyksen jälkeen), ja kysyi vaihtoehdot: "a) Nopeutus (suosittelen): kurssin sisältö-PR saa mennä mainiin, vaikka haara on jäljessä, kun se muuttaa vain yhden kurssin omia tiedostoja eikä yhteisiä tiedostoja, sen omat testit ovat menneet läpi ja GitHubin mukaan siinä ei ole konfliktia. Tarkistaisin mainin testit jokaisen yhdistyksen jälkeen. Jos main menee punaiseksi, yhdistäminen pysähtyy ja vika korjataan ensin. b) Niputus. c) Nykyinen tapa." Lisäksi: "Pikkukuvat FY9:n 'mistä tunnistan lain?' -kaavioon … Käynnistänkö pilotin?"

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 194 | (tämä PR) | Juuren `CLAUDE.md` sääntö 4 | Vaihtoehto a: kurssin sisältö-PR, joka muuttaa vain kurssin omia tiedostoja (ei säännön 3 jaettuja eikä muiden kurssien käyttämiä generoituja tiedostoja), saa yhdistää mainista jäljessä, kun oma CI on vihreä ja konfliktia ei ole; mainin ajo katsotaan jokaisen yhdistyksen jälkeen, punainen main pysäyttää yhdistämisen. |
| 195 | työjono 44.7 (uusi) | FY9:n "mistä tunnistan lain?" -kaaviot | Jokaisen laatikon viereen yksinkertainen tilannekuva (esim. lankku, tukipiste, voimat ja etäisyydet akselista; kaksi kappaletta ja etäisyys) kaikkiin FY9-yksiköihin suoraan, ilman erillistä pilottia. Kuvat hyväksytään vielä PR:ssä ennen yhdistämistä. |

Opettajan vastaus sanatarkasti: "a, käynnistä pilotti, 2 tee suoraan kaikkiin".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 194–195, docs/hyvaksynnat.md`.

### B 2026-12-03 klo 06.0x (Suomen aikaa), koordinaattorin chat

Koordinaattori listasi chatissa lisänopeutukset: "1. Kaikki sisältö-PR:t päivitetään yhtä aikaa … 2. Testien nopeutus (suositus, vaatii lupasi): hidas testijoukko checks-2 … jakaa useampaan rinnakkaiseen osaan … 20–30 minuuttia … oma yhteinen PR, kohta 0g–0h. 3. Useampi tekijä samaan aikaan (vaatii lupasi): … esimerkiksi viisi tekijää rinnakkain … 4. Kuvien ja tekstien hyväksyntä erissä: … kerran päivässä yhteen näkymään, jossa ne on numeroitu."

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 196 | (tämä PR) ja tuleva CI-PR | Työtavat | (2) CI:n hitaan checks-2-jobin jakaminen useampaan rinnakkaiseen jobiin (jaettu PR, kohta 0g–0h); (3) enintään viisi tekijää kerrallaan (juuren `CLAUDE.md` sääntö 3); (4) hyväksyttävät kuvat ja tekstit kootaan kerran päivässä yhteen numeroituun näkymään (B-menettely ennallaan). |

Opettajan vastaus sanatarkasti: "ok hyväksyn kaikki nopeuttavat muutokset, päivitä sitten aikataulu".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 196, docs/hyvaksynnat.md`.

### B 2026-12-03 klo 06.0x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti chatissa PR #1060:n kuvat (head 2213f6f; `docs/audits/44-7/fy9-voimat/ennen-fi-390.png`, `jalkeen-fi-390.png`, `jalkeen-fi-1280.png`) ja kysyi: "1. Kelpaako tyyli malliksi kaikkiin muihin 13 yksikköön? 2. Korjataanko yllä mainitut kolme kohtaa ennen jatkoa? Suosittelen korjausta." Kohdat: köysikuvan päällekkäiset merkinnät (T₂, m₁), selitystekstit ulottuvat kuvan reunaan, kuvat suuremmiksi (laatikon alle).

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 197 | #1060 ja työjono 44.7:n muut PR:t | FY9 "mistä tunnistan lain?" -tilannekuvat | Tyyli malliksi kaikkiin FY9-yksiköihin, kolmella korjauksella: köysikuvan merkinnät erilleen, tekstit eivät kosketa kuvaa, kuvat suuremmiksi laatikon alle. Valmiit kuvat näytetään opettajalle vielä koottuna (B 196 kohta 4) ennen kuin ne kirjataan teacher-figure-hyväksynnäksi. |

Opettajan vastaus sanatarkasti: "ok"; tarkennus heti perään: "tyyli kelpaa malliksi, korjaa kolme kohtaa.".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 197, docs/hyvaksynnat.md`.

### B 2026-12-03 klo 08.3x (Suomen aikaa), koordinaattorin chat

Koordinaattori lähetti chatissa kahdeksan FY9-yksikön "mistä tunnistan lain?" -kaaviot tilannekuvineen (1280 px:n kuvakaappaukset `docs/audits/44-7/<yksikkö>/jalkeen-fi-1280.png`) ja kysyi: "hyväksytkö nämä kahdeksan? Voit myös hyväksyä ne niin, että heilurin θ siirretään irti langasta." Sen jälkeen: "Vastaa 'hyväksyn tilannekuvat', jos lähettämäni kahdeksan yksikön kuvat kelpaavat".

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 198 | #1060 (head bd24a9e) | fy9-voimat: tilannekuvat kaavioon | Kuvat sellaisinaan (fi; en ja fi-easy samat kuvat, aria-tekstit A1:n mukaan). |
| 199 | #1062 (head 7ce6129) | fy9-liike, fy9-energia, fy9-tasavirta: tilannekuvat | Kuvat sellaisinaan. |
| 200 | #1063 (head 1de1eef) | fy9-aallot, fy9-sahkokentta, fy9-mittaaminen, fy9-kokeellisuus: tilannekuvat | Kuvat sellaisinaan (heilurin θ ennallaan). |

Opettajan vastaus sanatarkasti: "hyväksyn tilannekuvat".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 198–200, docs/hyvaksynnat.md`. Myöhempi muutos kuviin (muu kuin main-merge) tarvitsee uuden hyväksynnän.

### B 2026-12-03 klo 11.3x (Suomen aikaa), koordinaattorin chat

Koordinaattori kertoi chatissa, että fy9-lammon viides kierros (#1058, B 193) meni läpi muuten, mutta fi-easy science FAIL: tehtävän s2 lause "Varaava takka varastoi lämpöä kiveen ja antaa sitä huoneeseen pitkään." Ehdotettu korjaus (vain selkeä suomi): "Varaava takka varastoi energiaa kiveen ja luovuttaa sitä lämpönä huoneeseen pitkään." Kysymys: "sallitko kuudennen katselmointikierroksen, joka koskee vain selkeän suomen versiota ja tätä yhtä lausetta?"

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 201 | #1058 (fy9-lampo) | fi-easy sovella s2 ja katselmointikierrokset | Kuudes katselmointikierros vain selkeän suomen versiolle; lauseen korjaus ehdotetussa muodossa. |

Opettajan vastaus sanatarkasti: "saa kuudennen".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 201, docs/hyvaksynnat.md`.

### B 2026-12-03 klo 11.4x (Suomen aikaa), koordinaattorin chat

Koordinaattori kysyi chatissa: "fy1-3 (FY1:n kolmas otos, #1004 ja #1005): tekijä pyysi eilen neljättä katselmointikierrosta yhdelle tehtävälle, L3-01. Muutos on, että vastauksen sallittu poikkeama nostetaan 0,17:stä 0,3:een. Lisäksi pyöristystä koskeva lause muutetaan kaikilla kolmella kielellä. Sallitko neljännen kierroksen?"

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 202 | #1004 / #1005 (fy1-3) | Tehtävä L3-01 ja katselmointikierrokset | Neljäs katselmointikierros: toleranssi 0,17 → 0,3 ja yksi pyöristystä koskeva lause kaikilla kolmella kielellä. |

Opettajan vastaus sanatarkasti: "sallin neljännen kierroksen.".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 202, docs/hyvaksynnat.md`.

### B 2026-12-03 klo 16.0x (Suomen aikaa), koordinaattorin chat

Koordinaattori kysyi chatissa kaksi avointa asiaa: "1. 0h PR 2: siirretäänkö generoidut tiedostot CI:n tehtäväksi heti (a) vai myöhemmin (b)? Suositan a:ta. 2. #1058 (FY9, lämpö): saako tehdä 7. katselmointikierroksen? Siinä korjataan vain yhden rivin asettelu 390 px:n leveydellä."

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 203 | työjono 0h PR 2 | Generoidut tiedostot CI:n tehtäväksi | Vaihtoehto a: tehdään nyt, jaettuna muutoksena yksin ja ensimmäisenä yhdistettävänä (sääntö 3). |
| 204 | #1058 (fy9-lampo) | Sovella s8, Sijoitus-rivi 390 px, ja katselmointikierrokset | Seitsemäs katselmointikierros vain tämän rivin asettelukorjaukselle (ei tekstimuutoksia). |

Opettajan vastaus sanatarkasti: "a ja joo".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 203–204, docs/hyvaksynnat.md`.

### B 2026-12-03 klo 16.3x (Suomen aikaa), koordinaattorin chat

Koordinaattori näytti chatissa #1067:n (44.7 PR 4) jälkeen-kuvat yksiköistä fy9-moderni (9 tilannekuvaa) ja fy9-sailymislait (8 tilannekuvaa) ja kysyi: "Hyväksytkö kuvat? Jos hyväksyt, lisätäänkö heikkenemiskuvaan tuleva säde I₀?" (ehdotus: levyyn tuleva paksumpi nuoli I₀; kuvassa oli vain merkintä I₀). Lisäyksen jälkeen koordinaattori näytti muutetun heikkenemiskuvan chatissa.

| # | PR | kohde | mitä hyväksytään |
|---|---|---|---|
| 205 | #1067 (head b1776d63) | fy9-moderni, fy9-sailymislait: tilannekuvat "mistä tunnistan lain?" -kaavioon | Kuvat sellaisinaan; fy9-modernin heikkenemiskuvaan lisätty levyyn tuleva säde I₀ (ehdotettu muoto). en ja fi-easy samat kuvat, aria-tekstit A1:n mukaan. |

Opettajan vastaus sanatarkasti: "Hyväksyn".
Lähde kirjauksiin: `Koottu hyväksyntä B 2026-12-03 205, docs/hyvaksynnat.md`. Myöhempi muutos kuviin (muu kuin main-merge) tarvitsee uuden hyväksynnän.
