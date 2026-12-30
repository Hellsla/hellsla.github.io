# Selaintestaus: SIM-01…SIM-10 ja UX-01…UX-09 (työjono 110.10)

Haara `claude/korjauslista-selain`. Chromium 1243 (Playwright), sivusto rakennettu `scripts/build.py --all`:lla.

## Mitä CI jo kattaa (ei toistettu)

- `scripts/test_sims.py` (kaikki simulaatiosivut): `tests/sims/<id>.json`:n väitteet, liukujen min/keski/max × valinnat ×
  valintaruudut leveyksillä 360, 390 ja 1280 px, NaN ja ∞ `simState`:ssa, tekstilaatikoiden ja KaTeX-nimiöiden törmäykset,
  raahauskahvat näppäimillä, hiirellä ja kosketuksella.
- `scripts/check_layout.py` (kaikki sivut; 360, 390, 640 eli 200 %, 768, 1024, 1280, 1440 ja 1920 px, avaukset auki):
  ylivuodot, leikkautuvat kaavat, taulukot, teksti vähintään 17 px, ohjaimet vähintään 40 px, navigaation alle jäävät otsikot.
- `scripts/check_a11y.py` (staattinen HTML: nimet, viittaukset, tekstivastineet), `scripts/test_axe.py` (vain valmentaja),
  `scripts/test_inquiry.py`.

## Mitä tässä ajettiin lisäksi

| Ajo | Kattavuus |
|---|---|
| Kaikki liukujen portaat ja valintojen vaihtoehdot yksitellen; painikkeet oletus-, min-, max- ja nolla-asennossa ajan yli; reset; NaN/∞/undefined myös näkyvässä tekstissä | 97 FY1–FY8:n suomenkielistä simulaatiosivua |
| Näppäimistö: Tab koko sivun läpi (kohdistusrengas, ansat), liukujen nuolinäppäimet | samat 97 sivua |
| Kosketus 360 px: jokainen painike napautettu, vaakavieritys ja ohjainten korkeus | samat 97 sivua |
| Riippumaton vertailuarvo: vähintään yksi itse laskettu arvo simulaatiota kohti | kaikki FY1–FY8:n simulaatiot (neljä lukevaa agenttia; viat toistettu itse ennen korjausta) |
| Dialogien kohdistus näppäimistöllä (Suurenna simulaatio, Suurenna kuva, Esc) | fy4-6 ja fy5-6 |
| Harmaasävytarkistus voimakuvioille | fy3-1, fy4-5, fy4-6 (silmämääräisesti) |
| axe-core (WCAG 2.x A/AA ‑säännöt), 360 px, avaukset auki | 149 FY1–FY8-sivua (luvut, moduulisivut, etusivu) |

Tuloksessa: ei NaN-/∞-arvoja, ei konsolivirheitä, ei näppäimistöansoja, ei 360 px:n vaakavieritystä. Ainoa kohde ilman
näkyvää kohdistusrengasta oli selaimen oma päivämääräkenttä (fy1-2). Sovelluksen ajurin ensimmäiset napautus- ja
kaatumisvirheet olivat ajurin omia, ja ne toistettiin puhtaina.

axe löysi kolme sääntörikkomusta: `label-content-name-mismatch` (149 sivua, etusivulinkki), `label` (85 sivua,
matematiikkavalinnat) ja `color-contrast` (4 sivua). Muita WCAG A/AA ‑sääntörikkomuksia se ei ilmoittanut.

## Korjatut viat (simulaatioiden koodi ja testit)

Jokaisen testin on todettu kaatuvan vanhalla koodilla ja läpäisevän uudella. Korjausten jälkeen kuusi sivua × kolme kieltä läpäisee `test_sims.py`:n (18/18).

| Luku | NYT | UUSI | Testi |
|---|---|---|---|
| fy4-6 | Liukumatka laskettiin piirretyn laatikon koosta: sama a, mutta loppunopeus riippui massasta ja näyttöleveydestä (kumi 40°: 1,98 / 1,90 / 1,88 m/s) | Liukumatka 0,94 m aina, tarkka s = at²/2; kuva alkaa ja päättyy samoihin kohtiin | `tests/sims/fy4-6.json` |
| fy4-8 | Suoralla radalla, F = 0, mekaaninen energia muuttui jopa 40 J ja h₂ ≠ h₁ (askel ylitti taitekohdan) | Suora rata lasketaan tarkasti paloittain | `tests/sims/fy4-8.json` |
| fy5-6 | Näkymästä poistuvalle radalle näytettiin ”ylin korkeus” = leikkauskohta (35 786 km, 4,20 km/s: 337 012 km, oikea lakipiste noin 582 600 km) | ”ylin korkeus –” | `tests/sims/fy5-6.json` |
| fy5-13 | Suurilla taajuuksilla solmuja näytettiin liian vähän (700 Hz, 1,50 m, 60 m/s: 26, oikea 36) | 36 | `tests/sims/fy5-13.json`, kuvapari `selain/fy5-13-700Hz-*.png` |
| fy6-9 | Purkautuvalle akulle ”η = 0 %” | ”η = –”; latautuessa ennallaan (82 %, 84 %). %-merkki siirretty `lang/{fi,en,fi-easy}.json`:sta `sim.js`:ään (koordinaattorin pyynnöstä); näytetyt lukemat verrattu ennen ja jälkeen kolmella kielellä | `tests/sims/fy6-9.json` |
| fy8-5 | R:n viimeinen desimaali väärä (1s, 90 %: 0,140 nm, oikea 0,141) | tiheämpi säderistikko s-orbitaaleille | `tests/sims/fy8-5.json` (toleranssi 0,0001 nm) |

**Katselmoinnit ovat tekemättä, ja niitä ilman yhdistäminen ei onnistu:** `sim.js`:n muutos vanhentaa luvun
tiede- ja pedagogiikkakatselmoinnit (visuaalinen delta), jolloin rakennus jättää luvun pois sivustolta. FY4:n, FY5:n ja
FY8:n haarat muuttavat samoja lukuja (fy4-6, fy4-8, fy5-6, fy5-13, fy8-5), joten katselmoinnit kannattaa ajaa kerran
yhdistetyssä tilassa. fy6-9:n tiedostoihin FY6:n haara ei tällä hetkellä koske.

## Kurssien tekijöille (simulaation tekstit, ei muutettu)

| Luku | Havainto |
|---|---|
| fy4-14 (FY4) | Simulaatio sallii varjon avaamisen pää edellä noin 87 m/s:ssa (huippuvoima 6752 N, noin 8,6 g). Mallilaatikko ei kerro, että näin ei hypätä. Turvallisuusteksti vaatii opettajan päätöksen. |
| fy5-12 (FY5) | Vaihe-erolla k ≠ 0 lukema Δs = \|s₁ − s₂\| on sama x = +3 ja x = −3, vaikka amplitudi on eri (luettu koodista, vain x = +3 ajettu). |
| fy6-12 (FY6) | Elektronin animaatio on 40 kertaa enemmän hidastettu kuin protonin ja alfan; sitä ei kerrota opiskelijalle. Lukuarvot ovat oikein. |
| fy7-8 (FY7) | Siirtolinjakuvassa taajaman puolen nimiö on aina 20 kV, vaikka linjahäviö olisi puolet jännitteestä. |
| Värikontrasti teoriakuvissa (FY4, FY8) | Oranssit tekstit vaalealla taustalla: fy8-9 ja fy8-13 3,23:1 (12 px), fy4-11 3,93:1; axe vaatii 4,5:1. Neljäs sivu on FY8-koe (kuvan sana ”ekstrapolointi”). |
| fy3-3 (FY3) | Törmäys seinään asettaa hiukkasen seinälle; mitattu paine voi jäädä noin 1 % alle (394,7 / 400, noin 2σ). Ei korjattu. |

## Jaettuihin tiedostoihin (yhteisten tekijälle)

- `templates/`: etusivulinkin `aria-label="Ruukkilabra, etusivu"` ei sisällä koko näkyvää tekstiä ”Ruukkilabra Lukion
  fysiikka” (axe `label-content-name-mismatch`).
- Pelkkää matematiikkaa sisältävien valintojen saavutettava nimi luetaan MathML:stä paloina (esim. ”1 0 10 km” luvulle
  10¹⁰ km; axe `label`). Ruudunlukijalla ei testattu.
- Simulaatioiden selitteissä (`lang/*.json`) nuolet nimetään väreillä (”Punaiset nuolet ovat voimia”). Tarkistetuissa
  kuvioissa nuolilla on myös tunnukset, joten tieto ei ole pelkän värin varassa. Kaikkia simulaatioita ei katsottu.
- Simulaation canvasin tekstivastine on vain ”Simulaatio: <otsikko>”; arvot ovat lukemarivissä.

## Toinen kierros: SIM-04, SIM-06, SIM-07, UX-06

**SIM-04 (avoin tutkimus).** FY1–FY8:n 97 sivulla on 237 koetta. Jokaisessa muutettava muuttuja on valittu valmiiksi ja
muut on lukittu; opiskelija valitsee mittauspisteet (vähintään 2–3) ja kirjoittaa sivun lopussa johtopäätöksen. Kokeen
ulkopuolella liukuja saa muuttaa vapaasti, mutta mikään tehtävä ei pyydä valitsemaan muuttujaa itse. Omaa tutkimusta
harjoitellaan luvussa fy1-8. Uusia tehtäviä ei tehty.

**SIM-06 (ei pelkkää kopiointia).** 97 sivusta 94:llä on selitystehtävä, jossa johtopäätös kirjoitetaan omista
taulukoista (mallivastaus ja arviointikriteerit). Kolmella muulla (fy1-1, fy2-8, fy4-1) on muita tulkintatehtäviä.
Jokaisella sivulla on myös ennuste, joka paljastuu kokeen tai teorian jälkeen. Luettu: selitystehtävien alut ja
rakenne; kaikkia mallivastauksia ei luettu.

**SIM-07 (oikeat tutkimukset).** FY10:n 27 kokeellisen tutkimuksen esitiedot viittaavat FY1–FY8:n lukuihin, mutta
lukujen tekstistä on linkki tutkimukseen vain kahdesta (fy5-8 → jousivakio, fy6-8 → paristo).

**Kopiointi (SIM-05, korjaus aiempaan).** Jokaisessa 237 koetaulukossa on ”Kopioi taulukko” -painike (sarkaimilla
eroteltu taulukko laskentaohjelmaan; `test_inquiry.py` testaa). CSV-latauskin on tuettu (`export`-kenttä), mutta sitä
ei ole kytketty millekään FY1–FY8:n kokeelle. Aiempi maininta ”CSV-vientiä ei ole” oli väärä.

**UX-06, 320 px:n reflow** (141 suomenkielistä FY1–FY8-sivua, sivun oma kaavojen sovitus ajettu): suljettuna 0 sivulla
vaakavieritystä; 360 px:ssä 0 sivulla myös kaikki avattuina. 320 px:ssä kaikki avattuina 12 sivua vierii enintään 24 px
(pitkät kaavat tekstin seassa): fy1-1, fy2-2, fy2-3, fy2-4, fy2-5, fy2-8, fy3-11, fy4-10, fy6-12, fy7-14, fy8-10, fy8-15.
CI ei tarkista 320 px:ää. `check_layout.py --width 320` (kokeiltu fy2-2, fy3-10, fy6-3) näyttää lisäksi helpotetussa
suomessa kaavoja, jotka vaativat vieritystä 6–27 px. Korjaus kuuluisi jaettuun ulkoasuun (`site.css`, kaavojen rivitys).

**UX-06, simulaatioiden tekstikontrasti** (97 sivua, 1280 ja 360 px, alkutila): tekstin väriä verrattiin alla olevan
canvasin yleisimpään väriin. Alle 4:1:

- oranssi `#e8590c` vaalealla pohjalla 2,75–3,6:1: fy4-7, fy4-8, fy5-4, fy7-6, fy7-8, fy8-7, fy8-9, fy8-14;
- muut: fy1-6 (oranssi ”A”, 2,86), fy6-2 (vaalea oranssi harmaalla näytöllä, 2,79), fy7-14 (pinkki, 3,57),
  fy3-5 (vihreä, 3,77).

Lisäksi 11 sivulla on 4,1–4,5:1:n tekstejä (harmaat asteikkoluvut, vihreä, punaoranssi). Mittaamatta: viivojen ja
symbolien kontrasti (3:1), käynnistetyn simulaation muut tilat ja ruudunlukija. Simulaatioiden värejä ei muutettu.

**Teoriakuvien kuvaparit** (mitään kuvaa ei muutettu; UUSI on tehty vain selaimessa): `selain/kontrasti-*.png`.
Sävyt: oranssi `#e8590c` → `#b84700` (4,8:1), ruskea `#b8622d` → `#9c4f22` (5,3:1), FY8-kokeen harmaa ”ekstrapolointi”
`#6b7480` → `#5f6874` (5,1:1). fy4-11:n viidestä kuvasta axe liputti vain ruskean tekstin; loput on näytetty samalla.

## Kolmas kierros: oranssien simulaatiotekstien tummennus (B 1032)

Opettajan hyväksyntä on kirjattu B 1032:een haarassa `claude/korjauslista-pohja` (”Kyllä, tummenna kaikki”). Sen on oltava
`main`in `docs/hyvaksynnat.md`:ssä ennen yhdistämistä. Kahdeksassa simulaatiossa vain `lab()`-tekstien `#e8590c` →
`#b84700`; nuolet, käyrät ja kappaleet ennallaan. Tummalla pohjalla oranssia tekstiä ei näissä kahdeksassa ollut.
Kuvaparit `selain/kontrasti-sim-*.png`. Teoriakuvat tekevät FY4:n ja FY8:n tekijät.

| Luku | Ennen | Jälkeen (1280 ja 360 px, alkutila) |
|---|---|---|
| fy4-7, fy4-8, fy8-7, fy8-9 | 3,58 | 5,33 |
| fy7-6, fy7-8 | 3,25–3,31 | 4,84–4,92 |
| fy8-14 | 3,01 | **4,48** (beige pohja, vaatimus 4,5) |
| fy5-4 | 2,75–2,80 | **4,10–4,17** radalla vihreällä pohjalla |

fy5-4 ja fy8-14 eivät vielä täytä 4,5:1:tä hyväksytyllä sävyllä. Sävy `#a84300` antaisi 4,66 ja 5,09; sitä ei ole
otettu käyttöön, koska hyväksyntä nimeää `#b84700`:n.

Ehdotukset (ei muutettu), `selain/ehdotus-sim-*.png`: fy1-6 `#b35400`, fy7-14 `#c2255c`, fy3-5 `#237a34`.
fy6-2:n vaaleaa oranssia tekstiä harmaalla mittarilla ei korjaa tekstin väri (valkoinenkin on 4,49:1); mittarin pohjaa
pitäisi tummentaa, ja oranssi korostus näyttää valitun mittausalueen, joten se kannattaa säilyttää.

**Jatko (B 1037, ”Hyväksyn kaikki kuusi suositusten mukaan”):** fy5-4 ja fy8-14 `#a84300`, fy1-6 ”A” `#b35400`,
fy3-5 vihreä W ja arvo `#237a34`, fy7-14 ½λ `#c2255c`; vain tekstit. Mitattu kolmella kielellä 1280 ja 360 px:llä:
fy1-6 4,81, fy3-5 4,66, fy5-4 4,66, fy7-14 5,42, fy8-14 5,09 (pienimmät arvot). Yllä olevan taulukon kaksi alle
4,5:1:n arvoa on näin korjattu. B 1037 on pohjahaarassa; ennen yhdistämistä sen on oltava `main`issa. Tämän jälkeen
`sim.js`-muutokset kuuluvat kurssien tekijöille (haarat `claude/sim-fyN`).

## Kysymykset opettajalle

1. **Puhelimen simulaationimiöt (UX-02):** 360 px:ssä canvas on 294 px leveä, ja pienimmät KaTeX-nimiöt ovat
   9,4–12,5 px (pienin fy3-1). Teoriakuvissa pienimmät: fy2-4 ja fy4-10 8,2 px, fy4-6 8,8 px, fy3-13 8,9 px. Suurentaminen muuttaa
   ulkoasua. Ehdotus: tavoite vähintään 12 px simulaatio kerrallaan, kuvaparit hyväksyttäväksi.
2. **fy5-13:** korjaus näyttää 700 Hz:llä 36 solmupistettä (ennen 26). Hyväksytäänkö (kuvapari)?
3. **SIM-07, ehdotus:** lisätäänkö ”Tee mittaus oikeasti” -linkki näihin viiteen lukuun: fy4-6 → liukukitka,
   fy4-10 → liikemäärä, fy5-9 → heiluri, fy5-13 → resonanssi, fy7-10 → taitekerroin?
4. **SIM-04, ehdotus:** yksi avoin tehtävä (”valitse itse, mitä muutat, ja perustele johtopäätös”) lukuihin fy5-9
   (mistä jaksonaika riippuu), fy4-6 (mistä kiihtyvyys riippuu) ja fy6-3 (mistä langan resistanssi riippuu)?

## Kohtien tila

| Kohta | Tila | Mitä tarkistettiin ja mitä ei |
|---|---|---|
| SIM-01 | korjattu | Laskentamalli verrattu omaan arvoon jokaisessa simulaatiossa; 6 vikaa korjattu. Katselmoinnit puuttuvat. |
| SIM-02 | vaatii päätöksen | Puutteet yllä (fy4-14, fy6-12, fy7-8, fy5-12). Muut mallilaatikot vain agenttien lukemina. |
| SIM-03 | jo kunnossa | Luettu fy1-3, fy1-4, fy5-7, fy8-16: simuloitu tai esimerkkiaineisto nimetään. Ei kaikkia lukuja. |
| SIM-04 | vaatii päätöksen | Ohjattuja kokeita 237, avointa muuttujan valintaa ei pyydetä; kysymys 4. |
| SIM-05 | jo kunnossa | Kopioi taulukko jokaisessa koetaulukossa; CSV-latausta ei ole kytketty. |
| SIM-06 | jo kunnossa | Ennuste ja oma johtopäätös tai tulkinta joka sivulla; mallivastauksia ei luettu kaikkia. |
| SIM-07 | vaatii päätöksen | Linkki oikeaan tutkimukseen vain kahdesta luvusta; kysymys 3. |
| SIM-08 | korjattu | Ääriarvot, nolla, reset, NaN, satunnaisuus: ks. ajot yllä. |
| SIM-09 | jo kunnossa | Natiivit ohjaimet, nuolinäppäimet, napautukset; raahauskahvat `test_sims.py`. Oikealla laitteella ei testattu. |
| SIM-10 | korjattu | fy5-6 ja fy8-5 (yllä). Kuvaajien pikselisijainteja ei verrattu kaikissa. |
| UX-01 | jo kunnossa | CI:n `check_layout.py`; ei ajettu uudelleen. |
| UX-02 | vaatii päätöksen | Kysymys 1. |
| UX-03 | jo kunnossa | Vain kolme simulaatiota silmämääräisesti; teoriakuvien voimakuviot ovat CI:n ja kurssikatselmointien varassa. |
| UX-04 | jo kunnossa | CI:n `check_layout.py` (≥ 17 px); kaavojen ulkoasua ei arvioitu uudelleen. |
| UX-05 | jo kunnossa | CI:n `check_layout.py`. |
| UX-06 | vaatii päätöksen | axe, 320/360 px:n reflow ja simulaatiotekstien kontrasti mitattu, puutteita on; **WCAG 2.2 AA:n täyttymistä ei väitetä.** Ruudunlukijaa ja viivojen kontrastia ei testattu. |
| UX-07 | jo kunnossa | Tab-kierros simulaatiosivuilla ja `test_inquiry.py`; haaria ja valikkoa ei erikseen käytetty näppäimistöllä. |
| UX-08 | jo kunnossa | Ei ansoja; kuvan ja simulaation suurennus palauttavat kohdistuksen. Haun ja valikon dialogeja ei testattu. |
| UX-09 | jo kunnossa | CI:n `check_a11y.py`; canvas nimetty. Vastineiden laatua ei arvioitu kuva kerrallaan. |
