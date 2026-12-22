# Rutiinipilotti 46.4: FY1:n ensimmäinen sisältöerä ja mittaus (2026-12-12)

Suunnitelma `docs/audits/2026-12-04-satunnaistetut-harjoitukset-suunnitelma.md` osat 12–13, PR 4. Tämän mittauksen jälkeen voidaan aloittaa FY9:n rutiinipohjat (69.6).

## Mitä tehtiin

| Pohja | Luku | Variantit | Ilmentymiä | Käsin laskettuja testejä |
|---|---|---|---|---|
| `fy1-r-yksikot` | fy1-2 | km/h→m/s, m/s→km/h, cm²→m², g/cm³→kg/m³, min→s, cm³→L | 1 800 | 27 |
| `fy1-r-etuliitteet` | fy1-1, fy1-2 | mm→m, m→km, nm→µm, µm→mm, ms→s, mg→g | 1 800 | 24 |

Tiedostot: `rutiinit/FY1/*.json`, `content/{fi,en,fi-easy}/FY1/rutiinit/*.json`, kolme katselmointiraporttia per pohja `content/fi/FY1/rutiinit/<id>/review/`. Ei kuvia: puhdas yksikönmuunnos ei tarvitse kuvaa. Ei jaettuja tiedostoja, ei uusia näkyviä tekstejä (T1–T7 olivat jo `lang/`-tiedostoissa; pohjien tekstit T8–T9 odottavat opettajan B-hyväksyntää). `reviews.py rutiini-status FY1`: molemmat pohjat reviewed (tiede, pedagogiikka, ulkoasu PASS nykyiselle sormenjäljelle), joten `build.py` julkaisee ne.

## Mittarit

**Oikeellisuus.** Generaattori: kaksi laskutapaa (Fraction ja Decimal), dimensiotarkistus, kaikki 51 käsin laskettua testiä täsmäävät. Tiedekatselmoija laski itse kaikki 3 600 riviä ja kaikki virhearvot uudelleen: 0 väärää riviä. Pudotettuja (tasapeli) ilmentymiä 111 (km/h→m/s).

**Katselmoinnin löydökset (ensimmäinen kierros, yksi korjauskierros).** Blokkaavia 3, kaikki korjattu: (1) virhearvon kaava ja sen palaute eivät vastanneet toisiaan (`kmh-ms-jaettu-1000`: `v / 1000` → `v * 1000`), (2) `min-s` oli `tarkka`, vaikka 60·t ei ole tarkka kolmella merkitsevällä (→ `tavallinen`, yksi virhearvo pois, koska pienet virhearvot eivät erotu ±2 %:n leveydestä), (3) kynän pituus 100–999 mm (→ 100–199 mm). Lisäksi pedagoginen kehitysehdotus (sijoitusrivi) tehtiin. Generaattorin tarkistukset eivät löytäneet yhtään näistä: ne ovat sisältö- ja palauteharkintaa, joten kolme katselmointia ei ole turha.

**Työmäärä ja kulutus.** Katselmoijien mitattu kulutus (agenttien lopulliset kontekstit): tiede 89 k + 57 k, pedagogiikka 66 k + 15 k + 26 k, ulkoasu 77 k + 26 k + 28 k ≈ 384 k tokenia kahden korjauskierroksen kanssa (kierros 2 kevyempi; kaksi raporttia piti pyytää kirjoittamaan uudelleen, koska agentti vastasi tuloksen mutta ei päivittänyt tiedostoa). Työn tekijän oma istunto on tässä mukana vain arviona (noin 150–200 k). Luku ei ole `usage.py`-mittaus.

**Säästö (arvio, ei mittaus).** 3 600 ilmentymää ≈ 107 tokenia katselmointia per ilmentymä. Käsin kirjoitettu harjoitus maksaa lukukohtaisen tehtäväsarjan katselmoinnissa `lesson.md`:n budjettien mukaan karkeasti 50–110 k tokenia 20 tehtävää kohti eli noin 2,5–5 k tokenia per tehtävä, ja tehtävä on yksi ilmentymä. Pohjan marginaalikustannus uudelle ilmentymälle on nolla, ja uusi variantti kasvattaa kustannusta vain tekstin verran. Säästö riippuu siitä, että harjoitus on rakenteeltaan toistuva (yksikönmuunnos, suora sijoitus); se ei koske pohdintaa vaativia tehtäviä.

**Laatu oppilaan näkökulmasta.** Tilanteet ovat vaihtelevia mutta taito on yksi; palaute kertoo todennäköisen virheen (19 virhekohtaista palautetta pohjassa yksikot, 24 pohjassa etuliitteet), ei vastausta; ratkaisu noudattaa sääntöä 7 seitsemällä vaiheella ja aukeaa ensimmäisen tarkistuksen jälkeen. Sivu toimii 360 px:llä kaikilla kolmella kielellä (ei sivuttaisvieritystä, ei KaTeX-virheitä 20 satunnaisessa latauksessa kielittäin kuudella leveydellä).

## Rajoitukset ja opit

- Generaattorin sääntö "monitulkintainen merkitsevä numero pudotetaan" estää kaikki vastaukset ≥ 1 000 (kolmella merkitsevällä). Siksi etuliitepohjan variantit menevät kaikki pienestä yksiköstä suureen (vastaus < 1) ja g/cm³→kg/m³ on neljällä merkitsevällä. Toiseen suuntaan (km→m, GHz→Hz) ja kymmenpotenssimuotoon tarvitaan tieteellisen muodon vastaus tai `valinta`-tyyppi (kirjataan 46.5:een).
- `tavallinen`-tarkistus ei erota virhearvoja, jotka ovat alle hyväksymisleveyden päässä toisistaan (esim. `t` ja `t/60`). Pienen virheen palaute jää yleiselle tekstille.
- Vastauksen yksikkö syöttökentän vieressä tulee jaetusta JS:stä (`\text{µm}`, pysty), tekstissä `\mu\text{m}` (kursivoitu µ): ulkoasu ei estänyt, ehdotus jaettuun korjaukseen (ei tässä PR:ssä).
- Tarkistukset, jotka olisivat löytäneet katselmointilöydökset koneellisesti: virhearvon kaavan ja palautetekstin vastaavuus ei ole mekaanisesti tarkistettavissa; ehdotus: pohjan `virheet`-kenttään lyhyt kuvaus ("v·1000 = vain kilometrit metreiksi"), jonka tiedekatselmoija vertaa. Ei toteutettu.
- Aika: 46.4 vaati kaksi korjauskierrosta; seuraavissa pohjissa tehtävä on rakentaa virheitä ensin ja tarkistaa kaikkien rivien erottuvuus ennen katselmointia (`rutiini.py review` ajettuna kehittäjän päässä).

## Kolme jaettua muutosta (koordinaattorin luvat 2026-12-12)

Ensimmäinen julkaistu FY1-pohja toi esiin kaksi vikaa, joita 46.2/46.3 eivät voineet nähdä, koska mikään pohja ei ollut vielä julkaistu. Muu jaettu ei muuttunut.

1. `scripts/test_home.py:108`: poikkeustuplen lisäys `"-rutiinit.html"` (kurssisivulle tulee laatta `FY1-rutiinit.html`).
2. `scripts/rutiini_sivu.py` `add_scripts(html, up="")` ja `scripts/build.py` (kutsu välittää `UP`): `build.py` viimeistelee sivun `page()`:n `rebase()`n jälkeen, joten lisätyt KaTeX-, `virhe.js`- ja `rutiini.js`-linkit ja KaTeX-CSS:n korvaus eivät saaneet kielikansion `../`-etuliitettä ja `en/`- ja `fi-easy/`-sivut rikkoutuivat (CI: "broken relative link"). Suomenkielisen sivun HTML ei muutu (`up=""`); varmistettu paikallisella rakennuksella (`build.py fy1-1`: `preview/FY1-rutiinit.html` polut ilman etuliitettä, `en/` ja `fi-easy/` `../`-etuliitteellä).
3. `scripts/test_rutiini_selain.py`: uusi tarkistus, että `add_scripts` antaa muun kielen sivun jaetuille tiedostoille `../`-etuliitteen ja suomenkieliselle ei.

## Jäljellä (kirjattu jonoon)

46.5 pohjat 3–5 (`fy1-r-sn`, `fy1-r-ratkaise`, `fy1-r-sijoitus`; vaatii `valinta`-tyypin tai sen väliaikaisen korvaajan ja `/rutiinit`-komennon: `.claude/` jaettu, omana PR:nään ensin), 46.6 linkit luvuista (T4, kurssisivun laatta käyttöön), 46.7 opettajan kokeilu 360 px:llä ja tietokoneella sekä päätös FY2:een siirrosta.
