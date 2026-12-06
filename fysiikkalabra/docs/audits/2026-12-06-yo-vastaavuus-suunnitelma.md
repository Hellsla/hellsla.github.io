# YO-vastaavuus: suunnitelma (työjono 63.0)

*Suunnittelija-istunto 2026-12-06. Vain suunnitelma: ei tehtäviä, ei opetussisältöä, ei muutoksia sivustoon. Opettajan toimeksianto 2026-12-06 (koordinaattorin välittämä): sivustoa verrattiin fysiikan yo-kokeisiin K2019–S2026; (a) YO-sekoittimen jakauma poikkeaa kokeen jakaumasta, (b) harjoituskokeesta puuttuu induktio ja magnetismi, (c) muutama toistuva aihe on ohut. YTL:n tehtäviä tai hyvän vastauksen piirteitä ei ole luettu, kopioitu eikä kirjattu tätä varten. Luvut, joiden perässä on **OLETUS**, ovat arvioita. Luettu `main` 13969304.*

**Tila: hyväksytty B 289** (opettaja 2026-12-06, "kaikki suosituksin"; `docs/hyvaksynnat.md`): kysymykset 1–13 suosituksen (a) mukaan. Uudet tekstit ja kuvat hyväksytään edelleen PR kerrallaan (osa 5).

## 1. Löydökset: rakenne

### 1.1 Mistä sivut syntyvät

"Hellsla/ruukkilabra" on julkaisukopio, jonka CI rakentaa. Lähteet ovat tässä repositoriossa kansiossa `fysiikkalabra/`; `site/` ei ole gitissä.

| Sivu | Lähde (fi; `en` ja `fi-easy` samalla rakenteella omassa kielikansiossaan) | Rakentaja |
|---|---|---|
| Luku, esim. `fy5-4.html`, `fy3-4`, `fy3-7`, `fy8-4` | `content/fi/<FYn>/<id>/` (`lesson.md`, `meta.json`, `inquiry.json`, `exit-ticket.json`, `exercises/exercises.json` + `solutions.md`, `review/`) ja kieliriippumaton `lessons/<FYn>/<id>/` (`answers.py`, `lesson-answers.py`, `figures.py`) | `scripts/build.py`, `inquiry.py`, `templates/` |
| Moduulin Sovella itsenäisesti, `FY7-sovella.html` | `content/fi/<FYn>/sovella/tasks.json` + `solutions.md` | `scripts/practice.py` |
| FY9-luku, esim. `fy9-aallot.html`, `fy9-harjoituskoe.html` | `content/fi/units/<id>/` (`unit.md`, `unit.json`, `inquiry.json`, `exit-ticket.json`, `sovella/tasks.json` + `solutions.md`, `review/`) ja `lessons/units/<id>/` (`figures.py`, `sovella/answers.py`, `sovella/figures.py`) | `scripts/units.py`, `practice.py` |
| FY9-kurssisivu, lukujen järjestys, Rakenteilla-merkintä | `local-courses.json` (`FY9.chapters`, `status: "building"`, `sessions: 16`, `overview`), käännökset `content/{en,fi-easy}/local-courses.json` | `scripts/local_courses.py` |
| `yo-sekoitin.html` | ei omaa lähdettä: lista kootaan julkaistuista tehtäväsarjoista | `scripts/mixer.py`, `templates/invfilter.js` |
| Minikokeet `fy9-minikoe-<id>.html`, koetila | `kertaus/FY9.json` (`minikokeet`, `koetila`); kortit leikataan rakennetuista FY9-sivuista, tekstiä ei kopioida | `scripts/koetila.py`, `templates/koetila.js` |
| Valmentaja `FY9-valmentaja.html` | tehtäväindeksi rakennetaan yksiköistä; `kertaus/FY9.json` (`items`: diagnoosikohdan kertaama yksikkö) | `scripts/valmentaja.py` |
| TVT-ohjeet `tvt-*.html` | `content/fi/tvt/<id>/guide.md` + `guide.json` + `review/` | `scripts/guides.py` |

Kaikki julkaistaan vain, kun kolme katselmointia (fysiikka, pedagogiikka, ulkoasu) ovat PASS sisällön nykyiselle tiivisteelle (`scripts/reviews.py`). FY9-yksikön tiiviste kattaa myös sen tehtäväsarjan, joten **jokainen yksikköön lisätty tehtävä vanhentaa yksikön katselmoinnit** kyseisellä kielellä (`reviews.py scope` päättää, kuka katsoo uudelleen ja kuinka laajasti).

### 1.2 Yo-tyylinen tehtävä

Yo-tyylinen tehtävä on yksi olio tiedostossa `sovella/tasks.json` (moduulin tai FY9-yksikön):

- `id` (esim. `fy9-moderni-s5`), `title`, `text` (tilanne ja aineisto), `source` / `source_note`, valinnainen `figure` (kuvan tunnus, ei liitettyä SVG:tä);
- `parts`: kohdat a), b) …, kullakin `kind` (`calc`, `graph` tai `word`), `points`, `text`, laskukohdassa `answer` (`value`, `unit`, `tolerance`), valinnaiset `hints` (1–3; harjoituskokeessa ei), ja `criteria`: pisteytysohjeen rivit, joko jaettu avain (`key`: `equation`, `calculation`, `units_precision` …) tai oma `text` + `tag`;
- `skills`: luvut, joiden taitoja tehtävä käyttää (näkyvät luvun nimellä), ja `links`: osaamisalue → kerrattava luku.

Mallivastaus on `sovella/solutions.md`:ssä otsikon `## <tehtävän id>` alla: kohdittain `### a)` … seitsemän vaiheen rakenteella (Annettu, Kysytty, Periaate, Kaava, Muunnokset, Sijoitus, Vastaus, Järkevyys), lopuksi `### Yleisiä virheitä` ja `### Hyväksytään myös`. Sivun otsikot *Mallivastaus*, *Yleisiä virheitä*, *Hyväksytään myös* ja *Pisteytys ja itsearviointi* ovat valmiita käyttöliittymätekstejä (`lang/fi.json` `practice.*`); uusi tehtävä ei tarvitse uutta käyttöliittymätekstiä. Laskukohtien vastaukset laskee `lessons/units/<id>/sovella/answers.py` (moduulissa `lessons/<FYn>/sovella/`), kuvat `figures.py`; `practice.py check` ja `test_practice.py` tarkistavat rakenteen ennen katselmointia.

Pisteet nyt: FY9-yksiköissä tehtävä on tavallisesti 15 p ja yksi aineistotehtävä per yksikkö 20 p (harjoituskoe: Osa II 7 × 15 p, Osa III 3 × 20 p), mutta poikkeuksia on (11–19 p). Moduulien Sovella-tehtävät ovat 15–20 p ilman osajakoa.

### 1.3 Kytkentä YO-sekoittimeen

Sekoittimeen ei kirjoiteta mitään käsin. `mixer.py` lukee jokaisen julkaistun moduulin Sovella-sarjan ja jokaisen julkaistun FY9-yksikön sarjan ja laskee tehtävälle:

- `data-module`: moduulin Sovella-tehtävällä oma moduuli; lisäksi **jokaisen `skills`-luvun kurssi**. Tehtävä, jonka `skills` on `fy8-9, fy1-3, fy1-8`, saa siis arvon `FY1 FY8`;
- `data-kind`: kohtien `kind`-arvot (`calc`, `graph`, `word`);
- `data-tag`: pisteytysrivien osaamisalueet (`tag` tai jaetun avaimen alue).

Tehtävä näkyy sekoittimessa kullakin kielellä vasta, kun sen oma sivu on julkaistu sillä kielellä.

**Jakauma nyt (laskettu lähteistä, fi, 163 tehtävää, 265 moduulimerkintää):**

| | FY1 | FY2 | FY3 | FY4 | FY5 | FY6 | FY7 | FY8 |
|---|---|---|---|---|---|---|---|---|
| Osuus moduulimerkinnöistä (opettajan mittaustapa) | 25 % | 8 % | 14 % | 20 % | 10 % | 11 % | 6 % | 6 % |
| Osuus tehtävistä ensimmäisen `skills`-luvun mukaan ("päämoduuli") | 12 % | 6 % | 14 % | 21 % | 15 % | 13 % | 10 % | 9 % |

FY1:n suuri osuus syntyy lähes kokonaan siitä, että aineisto- ja mittaustehtävät nimeävät taidoikseen myös luvut fy1-3, fy1-4 ja fy1-8; "puhtaita" FY1-tehtäviä on vähän. Yo-kokeen jakauma on laskettu yhdestä pääkurssista per tehtävä, joten rivit eivät ole suoraan vertailukelpoisia (kysymys 9).

### 1.4 Rinnakkaisversiot

- **FY9-yksiköt:** kaikki 16 ovat kolmella kielellä (`content/{fi,en,fi-easy}/units/`). Opettajan päätös B 184 (9): FY9:ssä fi + fi-easy + en samassa PR:ssä. Käännös on oma sisältönsä omalla tiivisteellään ja kolmella katselmoinnillaan; `check_i18n.py` ja `test_unit_i18n.py` vertaavat rakennetta. Hyväksytyn suomen käännös ei tarvitse opettajan erillistä sanaa (pysyvä hyväksyntä A1).
- **FY1–FY8:n luvut:** `en` ja `fi-easy` ovat olemassa jokaiselle kurssille; `fi-easy` seuraa suomea (työjono 45).
- **TVT-ohjeet:** vain `tvt-abitti2` on käännetty; muut yhdeksän ohjetta ovat vain suomeksi.
- Minikokeet, valmentaja ja sekoitin rakentuvat kullekin kielelle sen omista julkaistuista sivuista: jos tehtävä lisätään vain suomeksi, se puuttuu `en`- ja `fi-easy`-sekoittimesta, ja minikoe, joka viittaa siihen, ei rakennu niillä kielillä.

### 1.5 Toimeksiannon aiheet nykysisällössä

| Aihe | Nyt | Huomio |
|---|---|---|
| Induktio harjoituskokeessa | ei ole; Osa II: lämpö, voimat, ääni, tasavirta, valo, ydin, energia/kaasu | `fy9-magnetismi-valo`:ssa on yksi induktiotehtävä (s9, 12 p) ja yksi generaattoritehtävä (s1) |
| FY7 yo-tyyliset | `FY7/sovella` 5 tehtävää, `fy9-magnetismi-valo` 9 (joista valoa 4) | |
| FY8 yo-tyyliset | `FY8/sovella` 5, `fy9-moderni` 9 | heikennyslaki on luvussa *Säteilyannos ja säteilyturvallisuus Suomessa* (fy8-13) |
| Noste | yksi kappale FY4:n luvussa *Kitka* (fy4-6); FY3:ssa ei teoriaa | MAOL:n tukimateriaali sijoittaa nosteen FY4:ään; FY3:n rajaus (`curriculum.json` `scope_notes`) sanoo, että FY3 käsittelee voimaa vain vuorovaikutuksen mittana ja Newtonin lait kuuluvat FY4:ään. FY3:ssa ja FY4:ssä on kummassakin jo 16/16 lukua |
| Kylläinen höyry, kosteus, kastepiste | ei missään (ei lukuja, ei FY9:ssä) | ei MAOL:n tukimateriaalissa; `docs/mafy-arvot.tsv`:ssä ei kylläisen höyryn painetta. Tilanyhtälö opetetaan vasta luvussa fy3-10, kolme lukua fy3-7:n jälkeen |
| Kiertoprosessi (2.2) | fy3-11 käsittelee lämpövoimakoneen, ei kiertoprosessia | MAOL: "kiertoprosessit eivät kuulu keskeisiin sisältöihin" (kirjattu fy3-11:n `meta.json`:iin) |
| De Broglie (2.3) | ei opeteta | opettajan päätös 2026-11-03 (`curriculum.json` FY8 `scope_notes`, fy8-4 `meta.json`): "the de Broglie wavelength is not taught at all"; MAOL: ei tarvetta käsitellä |
| Desibelit, Doppler, interferenssi, seisovat aallot | FY5:n luvuissa on; `fy9-aallot`: 8 tehtävää (4 värähtely/seisova aalto, 4 ääni) | |
| Kulmanopeus (3.3) | FY5:n rajaus: "No angular quantities (ω, rad/s) … (LOPS täsmennys)"; sana esiintyy `fy9-ympyraliike`:ssä ja `fy9-magnetismi-valo`:ssa | "Tasapaino ja momentti" on myös ÄLÄ KOSKE -listalla (kysymys 12) |

## 2. Sovitus nykyiseen jonoon

### 2.1 Säännöt, jotka määräävät jaon

- **Kurssi kerrallaan** (juuren `CLAUDE.md` sääntö 3): FY9 on yksi kurssi. Kohdat 1.1, 1.2, 1.3 ja 1.6 sekä (suosituksen mukaan) kohtien 1.4 ja 1.5 yo-tyyliset tehtävät ovat kaikki FY9:n tiedostoja, joten ne **kulkevat peräkkäin**, eivät rinnan. FY3:n teoria (1.4, 1.5) on oma kaistansa ja voi kulkea FY9:n rinnalla.
- **Jaetut yksin ja ensin:** `curriculum.json`, `local-courses.json`, `kertaus/FY9.json`, `scripts/`, `lang/`, `glossary.json`.
- **Kolmen katselmoinnin portti:** jokainen uusi tehtävä ja teoriamuutos käy läpi kolme katselmointia kullakin kielellä. FY9:ssä se on 3 roolia × 3 kieltä per PR.
- **Painosmalli 2027 (työjono 45) ja vihkot (16):** FY1–FY8:n teoria jäädytetään, kun FY8:n vihko on hyväksytty; jäädytys ei koske tehtäviä, Sovellaa eikä FY9:ää. Kohdat 1.4, 1.5, 2.2 ja 2.3 ovat **teoriamuutoksia** FY3:een ja FY8:aan: ne on tehtävä ennen kyseisen kurssin vihkoa tai ne siirtyvät vuosikierrokseen 2028 (kysymys 5). FY3:n vihkotiedostot ovat jo `booklets/`-kansiossa.

### 2.2 Päällekkäisyydet avoimien PR:ien ja varattujen kohtien kanssa (tarkistettu 2026-12-06)

| PR / kohta | Koskee | Suhde tähän työhön |
|---|---|---|
| #1129, #1117 (57.1 / 51.1 suuruusluokka, FY1-pilotti) | FY1:n lukujen `exercises/` | ei päällekkäisyyttä vaiheessa 1 (FY1:een ei kosketa). Vaihe 2.4 (suuruusluokka Osa I -muotona) käyttää samaa tehtävätyyppiä 5: tehdään vasta pilotin päätösten jälkeen |
| #1131 (60.1 tunnistuskaaviot, pilotti `fy9-lampo`) + jaetut `check_layout.py`, `figcat.py`, CI | `fy9-lampo/unit.md`, myöhemmin kaikki FY9-yksiköt | sama kurssi: FY9-kaistan PR:t eivät kulje sen kanssa rinnan. Tehtävälisäykset koskevat `sovella/`-tiedostoja, eivät `unit.md`:tä, joten ristiriitoja ei synny, mutta yksikön tiiviste on yhteinen. Kohta 1.6 (jako) muuttaa `fy9-aallot/unit.md`:tä ja sen kaaviota: 60.x tehdään `fy9-aallot`:lle vasta jaon jälkeen |
| #1138 (61.0 kuvavaihtoehdot, suunnitelma) | toteutus 61.1– koskee monivalintoja kurssi kerrallaan | ei tiedostopäällekkäisyyttä vielä; 61.x:n kurssi-PR ei kulje saman kurssin 63.x:n kanssa rinnan |
| #1139 (Tarjousapuri) | oma kansio, `deploy_site.py` | ei päällekkäisyyttä; vei numeron 62, siksi tämä on 63 |
| #1136 (restyle vaihe 0), #1123 (etusivun hover) | suunnitelma, `site.css` | ei päällekkäisyyttä |
| 44.3b, 44.4, 44.7 (FY9 P0: `fy9-kokeellisuus`, etusivu, tilannekuvat kaikkiin FY9-yksiköihin) | FY9-yksiköt | sama kurssi, peräkkäin. 44.7 koskee `unit.md`:n kaavioita: `fy9-aallot` jaon jälkeen |
| 47 (YO-hakemisto; PR 5 FY9:n hakemistosivu, 47.4 luvun lopun lohko) | `yo/`, `build.py`, `templates/` | **kohta 3.4 on sama asia** (linkit oikeisiin yo-tehtäviin luvun lopussa): ks. kysymys 11 |
| 50 (itsearviointi rastein; 50.12 FY9 vain opettajan sanalla) | `practice.py`, kriteeritekstit | uudet tehtävät kirjoitetaan jo havaittavina tekoina (50:n periaate), mutta ilman `rasti`-lippua kunnes 50.12 päätetään |
| 52.2 (mittausdatan vienti, pilotti fy3-4 `exp-3`) | `content/*/FY3/fy3-4/inquiry.json` | jos noste tehdään fy3-4:n jatkona, samat tiedostot: 52.2 ensin. Omana lukuna ei päällekkäisyyttä |
| 53.5–53.7, 58.5–58.10 (simulaatiot FY3, FY7, FY8) | `fy3-3`, `fy3-8`, `fy7-*`, `fy8-1`, `fy8-3` … | eri lukukansiot kuin 1.4–1.5 (`fy3-4`/uusi luku, `fy3-7`), mutta sama kurssi FY3 → peräkkäin. FY7 ja FY8 vapautuvat, jos 1.2 ja 1.3 tehdään FY9-yksiköihin (kysymys 2) |
| 45, 16 (jäädytys, vihkot) | FY3:n ja FY8:n teoria | ks. 2.1 |
| 48 (esitietokartta) | `needs`-tiedot | uusi luku tarvitsee omat rivinsä; ei estä |

## 3. Vaihe 1: PR-jako

Arviot tokeneista ovat **OLETUKSIA**, johdettu työjonon kohdasta 6 (kaksi kuvatehtävää FY9-yksikköön kolmella kielellä katselmointeineen noin 300 k, eli noin 150 k per tehtävä) ja `/lesson`-ajojen mittauksista. Jokainen PR kirjaa todellisen kulutuksen.

| Kohta | Sisältö | Laji | Ennen | Koko |
|---|---|---|---|---|
| 63.1 | **Jaettu, yksin:** `curriculum.json` (FY3:n rajauslisäys: noste ja kylläinen höyry opettajan sanalla; uusi lukupaikka ja `planned_lessons` 17, jos kysymys 3 = oma luku), `glossary.json` (noste, kylläinen höyry, kylläisen höyryn paine, suhteellinen kosteus, kastepiste, heikennyslaki jos puuttuu; fi, en), `docs/mafy-arvot.tsv` (kylläisen vesihöyryn paine lämpötilan funktiona, lähde-URL). Ei sivumuutoksia | jaettu | – | pieni, noin 100 k |
| 63.2 | **1.1** `fy9-harjoituskoe`: Osaan II kahdeksas tehtävä (induktiolaki, Lenzin laki, selitys tai kuvaaja; 15 p), fi + en + fi-easy; `kertaus/FY9.json` `koetila` ei muutu (valitaan edelleen neljä). Yksikön katselmoinnit delta | FY9 | – | noin 250 k |
| 63.3 | **1.2** 6–8 yo-tyylistä FY7-tehtävää `fy9-magnetismi-valo`:n sarjaan (suositus, kysymys 2): induktio 3, varattu hiukkanen magneettikentässä 1–2, voima virtajohtimeen 1, vaihtovirran teholliset arvot 1–2; vähintään yksi 20 p:n aineistotehtävä; kolme kieltä | FY9 | 63.2 | suuri, 1,0–1,3 M |
| 63.4 | **1.3** 6–8 yo-tyylistä FY8-tehtävää `fy9-moderni`:n sarjaan: hajoamislaki ja eksponenttisovitus aineistoon + puoliintumisaika, heikennyslaki, reaktioyhtälöt ja massavaje, valosähköinen ilmiö aineistosta, säteilylajien sanallinen vertailu; kolme kieltä | FY9 | 63.3 | suuri, 1,0–1,3 M |
| 63.5 | **1.6** `fy9-aallot` kahdeksi yksiköksi (a) värähtely ja seisovat aallot, (b) ääni, intensiteettitaso, Doppler, interferenssi, diffraktio; nykyiset 8 tehtävää jakautuvat 4 + 4, kumpaankin noin 4 uutta. **Sama PR sisältää jaetut muutokset**, koska CI ei mene läpi ilman niitä (lista alla). Yksin, ei muuta FY9-työtä rinnalla | jaettu + FY9 | 63.4, opettajan vastaukset 6–8 | hyvin suuri, 1,8–2,3 M; voidaan jakaa: 63.5a jako nykyisillä tehtävillä, 63.5b ja 63.5c uudet tehtävät yksikkö kerrallaan |
| 63.6 | **1.4 teoria** Noste (Arkhimedeen laki nesteessä ja ilmassa, kelluminen, osittain upoksissa), esimerkit ja perustehtävät, `/lesson`-putkella; suomi. Käännökset (en, fi-easy) heti perään omana PR:nään 63.6b | FY3 | 63.1, kysymykset 3–5 | suuri, 0,8–1,2 M + käännökset 0,4 M |
| 63.7 | **1.5 teoria** fy3-7:n laajennus (kylläisen höyryn paine, höyrynpainekäyrä ja faasikaavio, suhteellinen kosteus ja kastepiste); tilanyhtälöä käyttävä lasku sijoitetaan kysymyksen 4 mukaan; suomi, käännökset 63.7b | FY3 | 63.6 | keskisuuri, 0,5–0,7 M + 0,3 M |
| 63.8 | **1.4 ja 1.5: 2 + 2 yo-tyylistä tehtävää** `fy9-kaasut`:n (noste) ja `fy9-lampo`:n (kylläinen höyry) sarjoihin, kolme kieltä; `skills` viittaa uusiin lukuihin, joten vasta kun 63.6 ja 63.7 on julkaistu | FY9 | 63.5, 63.6, 63.7 | 0,6 M |

**Kaistat:** FY9: 63.2 → 63.3 → 63.4 → 63.5 → 63.8. FY3: 63.1 → 63.6 → 63.7. Kaistat kulkevat rinnan; yhteensä kaksi työntekijää kerrallaan. Koko vaihe 1 noin 7–8 M tokenia (**OLETUS**).

**Kohdan 63.5 jaetut muutokset** (löydetty hakemalla tunnusta `fy9-aallot`): `local-courses.json` ja `content/{en,fi-easy}/local-courses.json` (luku "Värähtely ja aallot" saa kaksi yksikköä; `sessions` 16 → 17 ja `overview`-teksti "16 oppituntia … tunnit 2–15"); `kertaus/FY9.json` (diagnoosikohdat `fy9-koe#testi-14` ja `-15` → oikea yksikkö; viisi minikoesarjaa viittaa `fy9-aallot`:n tehtäviin: `m30-aihe-4`, `m30-osa1-1`, `m30-osa1-2`, `m60-osa2-1`, `m60-osa2-2`); `scripts/practice.py` (`LONG_CHECK_UNITS`, `LONG_CHECK_SKIP`); `itsearvio/{fi,en}.json` (yksikön väittämät); `docs/fy9/kaavanimet.tsv` ja `mafy-tunnukset.tsv`; `lessons/FY9/ASETTELU.tsv`; `docs/teacher-figures.tsv` (hero- ja kaaviokuva: uusi yksikkö tarvitsee omat kuvansa ja opettajan kuvahyväksynnän); `docs/clipped-formulas/FY9.tsv`; `scripts/test_figimage.py` (käyttää `fy9-aallot`:ta testiaineistona). Valmentajan loki opiskelijan laitteella käyttää avainta `<yksikkö>#<tehtävä>`: toiseen yksikköön siirtyvän tehtävän aiempi näyttö jää orvoksi, eikä `valmentaja.js`:ssä ole uudelleennimeämisen käsittelyä (kysymys 7).

**Ei tehdä vaiheessa 1:** muutoksia ÄLÄ KOSKE -listan sisältöihin (voimakuviot, tasapaino ja momentti, Kirchhoff, sisäinen resistanssi, diodin ominaiskäyrä, graafinen integrointi, kokeen suunnittelu, `fy9-koe`). `fy9-koe`:n tiedostoihin ei kosketa; `kertaus/FY9.json`:n rivit, jotka kertovat mitä yksikköä sen diagnoosikohta kertaa, ovat eri tiedosto.

**Jokaisessa sisältö-PR:ssä:** tehtävät omia (tyyppi ja vaikeustaso toimeksiannosta, tilanne ja luvut omat); jokainen luku `answers.py`:stä; mittausaineisto generoidaan mallista siemenellisellä hajonnalla ja kirjataan `source: "example"`; arvot `docs/mafy-arvot.tsv`:stä; Osa II -tyyppi 15 p, Osa III -tyyppi 20 p; tehtävien otsikot ja tekstit opettajan luettavaksi (uusi suomenkielinen sisältö ei kuulu pysyvään hyväksyntään A).

## 4. Vaiheet 2 ja 3: karkea jako

| Kohta | Sisältö | Laji | Huomio |
|---|---|---|---|
| 63.9 (2.1) | Uusi TVT-ohje paraabelin ja eksponenttifunktion sovittamisesta Abitti 2:n työkaluilla + tehtävä kummastakin | `content/fi/tvt/` uusi ohje; tehtävät FY9-yksikköön (`fy9-mittaaminen` tai `fy9-moderni`) | Abitti 2:n työkalujen toiminta luetaan YTL:n ohjeista, ei muistista (kuten `tvt-abitti2`, jonka "Mitä tämä ohje ei vielä kerro" -kohta listaa avoimet asiat); vain suomi, ellei opettaja muuta sano |
| 63.10 (2.2) | fy3-11: kiertoprosessi + 2 tehtävää pV-kuvaajan etumerkeistä | FY3, teoria | rajaus (MAOL: ei keskeistä sisältöä) ja jäädytys: kysymys 5 |
| 63.11 (2.3) | fy8-4: elektronin de Broglie -aallonpituus + 1–2 tehtävää | FY8, teoria; `curriculum.json` (jaettu) | kumoaa päätöksen 2026-11-03: kysymys 5 |
| 63.12 (2.4) | Minikokeisiin kolme vaihtoehtoista Osan I muotoa: täydennys (10 virkettä), oikein/väärin (noin 20), suuruusluokka ja yksikkötarkastelu | jaettu (`koetila.py`, `inquiry.py`, `templates/`, `lang/`, `kertaus/FY9.json`), sitten FY9-sisältö | täydennys ja oikein/väärin eivät ole nykyisiä tehtävätyyppejä (`inquiry.TYPES`); oma suunnitelma ja tekstit ensin. Suuruusluokka = nykyinen tyyppi 5 (#1129:n pilotin jälkeen) |
| 63.13 (2.5) | Sekoittimen jakauman tarkistus | vain mittaus (`mixer.py`:n luvuista), ei sivumuutosta | arvio vaiheen 1 jälkeen (noin +30 tehtävää): moduulimerkinnöistä FY5 noin 12 %, FY7 9 %, FY8 8 %; päämoduulin mukaan FY5 noin 17 %, FY7 13 %, FY8 12 % (**OLETUS**). Tavoite ≥ 13 % moduulimerkinnöistä vaatisi noin 15–20 lisätehtävää kumpaankin (FY7, FY8), koska FY1 kasvaa jokaisen aineistotehtävän mukana: kysymys 9 |
| 63.14 (3.1) | 2–3 Osan III tehtävää pitkällä tekstiaineistolla OPS:n ulkopuolisesta aiheesta | FY9 (yksiköihin aiheen mukaan tai harjoituskokeeseen) | aineistoteksti oma tai lähde linkillä; ei kopioitua tekstiä |
| 63.15 (3.2) | 2–3 tehtävää sivuston oman simulaation tai videon aineistolla | FY9 | simulaatioiden kehityskierroksen (58) jälkeen niille simulaatioille, joita se muuttaa |
| 63.16 (3.3) | Kulmanopeus ja pyörivä kappale tasapainotehtävässä; heittoliikkeen lakipiste Osan I kohtana | FY9 (`fy9-ympyraliike`, harjoituskoe tai minikoe) | kysymys 12 |
| 63.17 (3.4) | "Oikeita yo-tehtäviä tästä aiheesta" FY9-lukujen loppuun | suositus: työjonon 47 lohkolla, ei käsin | kysymys 11; URL:eja ei keksitä |
| – (3.5) | FY9:n Rakenteilla-merkintä säilyy | – | `local-courses.json` `status: "building"`; mikään tämän suunnitelman PR ei muuta sitä |

Vaihe 2 alkaa, kun vaiheen 1 FY9-kaista on tyhjä; 63.9 ja 63.12:n suunnitelma voivat alkaa aiemmin, koska ne eivät koske FY9-yksiköiden tiedostoja.

## 5. Uusien tekstien tarve (mitään ei lisätä ilman lupaa)

Tehtävien lisääminen ei tuo yhtään uutta käyttöliittymätekstiä. Hyväksyttäviksi tulevat:

| Kohta | Teksti | Missä |
|---|---|---|
| 63.2–63.4, 63.8 | uusien tehtävien otsikot ja sisältö (sisältöä, ei käyttöliittymää) | PR kerrallaan |
| 63.5 | kahden yksikön nimet ja kuvaukset (fi, en, fi-easy), niiden Miksi-kysymykset, itsearvion väittämät; kurssisivun `overview` ("16 oppituntia", "tunnit 2–15") ja `sessions`; muuttuvat minikoesarjat (opettajan 2026-11-23 hyväksymät) | `local-courses.json`, `unit.json`, `itsearvio/`, `kertaus/FY9.json` |
| 63.6 | uuden luvun nimi, esimerkin nimi (`example-names.json`), sanaston termit, mahdolliset käsitekortit | `curriculum.json`, `glossary.json`, `kortit/` |
| 63.7 | fy3-7:n uudet alaotsikot; jos luvun nimi "Olomuodon muutokset" muuttuu, myös se | `curriculum.json` |
| 63.9 | TVT-ohjeen nimi ja kuvaus | `guide.json` |
| 63.12 | uusien Osa I -muotojen nimet, ohjerivit ja palautetekstit; uudet minikoesarjat | `lang/`, `kertaus/FY9.json`: oma tekstitaulukko suunnitelmassa |
| 63.17 | otsikko "Oikeita yo-tehtäviä tästä aiheesta" (tai 47:n hyväksytyt T1–T4) | kysymys 11 |

## 6. Kysymykset opettajalle (suositus ensin)

1. **Käännökset samalla?** Suositus: **a)** FY9-tehtävät aina fi + en + fi-easy samassa PR:ssä (B 184 (9); muuten tehtävä puuttuu en- ja fi-easy-sekoittimesta ja minikokeista), FY3:n teoria ensin suomeksi ja käännökset heti perään omana PR:nään, TVT-ohje vain suomeksi. b) Kaikki ensin vain suomeksi, käännökset vaiheen 1 lopuksi (halvempi alku; en- ja fi-easy-sivut jäävät jälkeen). c) Kaikki kolme kieltä joka PR:ssä.
2. **Mihin FY7:n ja FY8:n uudet yo-tyyliset tehtävät (1.2, 1.3)?** Suositus: **a)** FY9-yksiköihin `fy9-magnetismi-valo` ja `fy9-moderni` (sama 15/20 p:n muoto kuin muissa kertaustehtävissä, valmentaja ja minikokeet saavat ne käyttöönsä, FY7 ja FY8 jäävät vapaiksi simulaatio- ja hakemistotöille; sarjat kasvavat 9 → 15–17 tehtävään). b) Moduulien `FY7-sovella` ja `FY8-sovella` -sivuille (5 → 11–13). c) Puolet kumpaankin.
3. **Noste: oma luku vai fy3-4:n jatko?** Suositus: **a)** oma luku heti luvun *Paine ja hydrostaattinen paine* jälkeen (FY3:n 17. luku, kuten FY5:llä on 17): Arkhimedeen laki on oma lakinsa omine kaavaosioineen, esimerkkeineen ja tehtävineen, ja fy3-4 on jo täysimittainen luku sekä mittausdatan viennin pilotti (52.2). Vaatii opettajalta lukupaikan (nimi ja paikka järjestyksessä) ja FY3:n rajaukseen lisäyksen, että nosteen ja painon tasapaino käsitellään FY3:ssa. b) fy3-4:n jatko (ei uutta lukupaikkaa; luku kasvaa noin kaksinkertaiseksi ja saa kaksi kaavaosiota). c) Luku FY4:ään, jossa noste on LOPS:n mukaan (fy4-6:ssa on jo kappale).
4. **Kylläinen höyry: mihin tilanyhtälölasku?** fy3-7 on ennen tilanyhtälön lukua (fy3-10). Suositus: **a)** fy3-7 saa laadullisen teorian (kylläisen höyryn paine, käyrä, faasikaavio, suhteellinen kosteus, kastepiste taulukkoarvoilla) ja tiivistyvän veden massa lasketaan fy3-10:n uutena esimerkkinä tai tehtävinä sekä kahdessa yo-tyylisessä tehtävässä. b) Kaikki fy3-7:ään, tilanyhtälö annettuna. c) Oma luku fy3-10:n jälkeen.
5. **Rajaus ja jäädytys.** Kylläinen höyry, kiertoprosessi (2.2) ja de Broglie (2.3) ovat nyt rajauksen ulkopuolella (de Broglie opettajan päätöksellä 2026-11-03). Suositus: **a)** opettaja vahvistaa, että nämä kolme lisätään moduuleihin yo-kokeen takia; kirjataan `curriculum.json`:n rajauksiin päiväyksellä, ja FY3:n ja FY8:n teoriamuutokset tehdään ennen kyseisen kurssin vihkon hyväksyntää (FY3: noste ja kylläinen höyry nyt, kiertoprosessi samaan jonoon; FY8: de Broglie ennen FY8:n vihkoa). b) Aiheet vain FY9-yksiköihin (`fy9-kaasut`, `fy9-lampo`, `fy9-moderni`) "kokeessa on kysytty myös" -teoriana; moduulit ja vihkot eivät muutu. c) FY3 nyt, FY8 ja kiertoprosessi vuosikierrokseen 2028.
6. **FY9-luvun jako: tunnukset.** Suositus: **a)** `fy9-aallot` säilyy osan (a) tunnuksena (linkit, kuvahyväksynnät ja suurin osa valmentajan näytöstä säilyvät) ja osa (b) saa uuden tunnuksen (esim. `fy9-aani`); neljä äänitehtävää siirtyy sinne uusin tunnuksin. b) Kaksi uutta tunnusta ja `fy9-aallot.html` poistuu sivustolta (`docs/site-removals.tsv`; vanhat linkit ja kirjanmerkit rikkoutuvat).
7. **FY9-luvun jako: valmentaja ja minikokeet.** Siirtyvien tehtävien aiempi näyttö opiskelijan laitteella jää orvoksi. Suositus: **a)** hyväksytään (FY9 on rakenteilla, siirtyviä tehtäviä on neljä pitkää ja niihin liittyvät lyhyet); viisi minikoesarjaa päivitetään osoittamaan uusiin tunnuksiin samoilla tehtävillä, ei uutta koostumusta. b) `valmentaja.js`:ään vanhan avaimen siirto uuteen (jaettu lisätyö, oma testi).
8. **FY9-luvun jako: tuntimäärä.** Suositus: **a)** kurssissa on jaon jälkeen 17 oppituntia; `sessions` ja esittelyteksti päivitetään (uusi teksti hyväksyttäväksi). b) Kaksi yksikköä jakaa yhden 75 minuutin tunnin (kumpikin noin 40 min); tuntimäärä pysyy 16:ssa.
9. **Sekoittimen mittari (2.5).** Suositus: **a)** jakauma lasketaan tehtävän päämoduulin mukaan (ensimmäinen `skills`-luku), kuten yo-kokeen jakaumakin; silloin vaihe 1 tuo FY5:n, FY7:n ja FY8:n noin 12–17 %:iin, ja FY1:n osuus ei vääristy aineistotaidoista. Sekoittimen suodatin toimii kuten ennenkin. b) Nykyinen mittari (kaikki moduulimerkinnät) ja tavoite ≥ 13 %: tarvitaan noin 15–20 lisätehtävää sekä FY7:ään että FY8:aan vaiheen 1 jälkeen.
10. **Harjoituskoe (1.1): lisätäänkö vai vaihdetaanko?** Suositus: **a)** induktiotehtävä lisätään Osan II kahdeksanneksi (valitaan edelleen neljä; mitään hyväksyttyä ei poistu). b) Vaihdetaan yksi nykyisistä (opettaja nimeää: *Kiuas ja löyly*, *Laatikko peräkärryssä* tai *Squashpallon lämpötila*).
11. **Kohta 3.4 ja YO-hakemisto (työjono 47).** Suositus: **a)** FY9-lukujen "Oikeita yo-tehtäviä" tehdään 47:n luvun lopun lohkolla ja sen hyväksytyillä teksteillä T1–T4, kun hakemiston rivit on tarkistettu; ei toista, käsin ylläpidettävää linkkilistaa. Tämä suunnitelma ei silloin tee 3.4:ää erikseen. b) Erillinen osio opettajan otsikolla ja opettajan itse valitsemilla tehtävillä; linkkipaikat merkitään ja ehdotukset listataan opettajalle.
12. **Kohta 3.3 ja ÄLÄ KOSKE.** Kulmanopeus on FY5:n rajauksessa suljettu pois, ja "tasapaino ja momentti" on koskemattomien listalla. Suositus: **a)** uudet tehtävät lisätään `fy9-ympyraliike`:n sarjaan ja kulmanopeuden lyhyt teoria FY9-yksikköön koskematta nykyisiin tasapaino- ja momenttisisältöihin; FY5:n luvut eivät muutu. b) Kulmanopeus lisätään myös FY5:n lukuun (rajauksen muutos, jäädytys).
13. **Kiireellisyys ja järjestys.** Suositus: **a)** FY9-kaista järjestyksessä 63.2 (harjoituskoe) → 63.3 (FY7) → 63.4 (FY8) → 63.5 (jako), ja kohdat 44.7 ja 60.x `fy9-aallot`:lle vasta jaon jälkeen; FY3-kaista rinnalla. b) Jako ensin. c) Opettajan oma järjestys.
