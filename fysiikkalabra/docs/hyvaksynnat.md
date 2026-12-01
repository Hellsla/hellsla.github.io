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
