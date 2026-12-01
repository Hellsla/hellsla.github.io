# FY7 quality audit (report only) — 2026-11-30

`/quality-audit FY7` ilman `--fix`-valintaa (opettaja 2026-11-30 koordinaattorin chatissa: "Audit + fix all courses"). Tähän PR:ään tulevat vain tämä raportti ja katselmoijien raakaraportit (`2026-11-30-FY7-quality-audit/`); sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Major-korjaukset ovat PR 2:ssa; Minor-löydökset ja kaikki uudet tai muutetut piirrokset odottavat opettajaa (2.12.).

## Otos
`/quality-audit` kattaa yhden tunnuksen kerrallaan, joten kurssista otettiin otos: yksi luku kurssin kustakin kolmanneksesta, yksi niistä myös englanniksi ja selkeällä suomella, sekä kurssin Sovella itsenäisesti ja Esimerkkikoe. Kaikki kolme katselmoijaa (visual & editorial, pedagogy, science) ajettiin täytenä auditointina kaikille kohteille; nykyisiä PASS-raportteja ei nojattu.

| kohde | sisältö (hash) | huomio |
|---|---|---|
| fy7-2 Valon heijastuminen ja taittuminen (fi) | `8c950558e4f8652d` | kurssin alku; pyydettyä "kolmannesta" vastaa luvut 1–5 |
| fy7-9 Sähkömagneettinen säteily ja mustan kappaleen spektri (fi) | `4612c17ebdb6e5fc` | kurssin keskiosa; sama luku myös en (`4767acb6926783d8`) ja fi-easy (`32f374343d0b2f9a`) |
| fy7-14 Ohuen kalvon interferenssi (fi) | `56fc8534c241136f` | kurssin loppu |
| FY7 Sovella itsenäisesti (fi) | `ecc3b4f9a728f045` | 5 tehtävää, 83 pistettä |
| FY7 Esimerkkikoe (fi) | `addb9d598021ee63` | enintään 70 pistettä |

Rajaukset (katselmoijien omat): kaikkia vaihe- ja tehtäväkaappauksia ei avattu täysikokoisina, vaan yhteenvetoarkit ja valitut kuvat; kuvat arvioi vain visual-katselmoija; en- ja fi-easy-versioiden science- ja pedagogy-katselmoinnit vertasivat käännöstä paketin tekstiin, eivät suomenkieliseen lähdetiedostoon; fi-easy-paketti ei sisältänyt `meta.json`:in `key_concepts`-kenttää, joten sitä ei arvioitu. Ei otosta: muut 13 lukua, muut kielet, Sovella ja koe en/fi-easy-kielillä.

## Esitarkistukset
- Avoimet PR:t: FY7:llä ei ole avointa sisältö-PR:ää (tarkistettu 2026-11-30). #937 ja #935 koskevat FY1/FY2-lukuja.
- `main`: viimeisin `fysiikkalabra-ci`-ajo oli tarkistushetkellä käynnissä (ei punainen).
- Deterministiset tarkistukset: `round.py fy7-2`, `fy7-9`, `fy7-14` kaikilla kielillä: checks ok, ei katselmoitavaa (kaikki PASSit nykyisille hasheille); `practice.py check FY7` ok (fi, en, fi-easy: 5 tehtävää, 83 pistettä).

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy7-2 | PASS | PASS | PASS |
| fy7-9 (fi) | PASS | **FAIL** (2 Major) | PASS |
| fy7-9 (en) | PASS | PASS | PASS |
| fy7-9 (fi-easy) | PASS | **PASS, 1 Major** (ks. alla) | PASS |
| fy7-14 | PASS | PASS | PASS |
| Sovella | PASS | PASS | PASS |
| Esimerkkikoe | PASS | PASS, 2 Major (ks. alla) | PASS |

Auditointi-FAIL ei poista sisältöä sivustolta eikä ole portin raportti. Katselmoija antoi fi-easy:lle ja kokeelle verdiktin PASS, mutta kirjasi Major-löydöksiä; ne luetaan tässä Major-löydöksiksi.

**Löydökset: Critical 0 · Major 5 · Minor 95** (Minor katselmoijittain, ei yhdistetty: visual 44, pedagogy 32, science 19; useat toistuvat samassa tekstissä eri kielillä).

## Critical
Ei yhtään.

## Major
1. **fy7-9 (fi), johdanto paljastaa ennusteiden vastaukset** (pedagogy). Kohde: `inquiry.json`, `herata`. Todiste: "Huoneenlämpöinen tanko ei hehku, mutta lämpökamera näkee sen ja sinut pilkkopimeässäkin" (Ennuste 2:n vastaus) ja "tummanpunaisena, … oranssiksi, keltaiseksi ja lähes valkoiseksi" (Ennuste 1:n suunta). Vastaus on annettu ennen kuin opiskelija on sitoutunut (CLAUDE.md "no answer is disclosed before the student has acted"). Korjausehdotus: lopeta johdanto hehkun väreihin ja kysymykseen; siirrä lämpökamera-lause Johtopäätökseen tai pohdintaan. Tarkistettava sama kohta en- ja fi-easy-versioista.
2. **fy7-9, basalttilaavakuvan kuvateksti on fysiikaltaan harhaanjohtava** (pedagogy Major; science ja kaikki kolme kieliversiota Minor). Kohde: `lesson.md`, kuvateksti. Todiste: "Jäähtynyt pinta näyttää harmaalta, koska se säteilee lähes pelkästään infrapunaa" (en: sama; fi-easy: "Kivi säteilee vain infrapunaa", vahvempi kuin lähde). Oma säteily on silmälle näkymätöntä; harmaa on heijastunutta päivänvaloa. Korjausehdotus: "Jäähtynyt pinta näyttää harmaalta, koska se heijastaa päivänvaloa; sen oma säteily on lähes pelkästään infrapunaa, jota silmä ei näe." Kaikilla kolmella kielellä.
3. **fy7-9 (fi-easy), vaikeat sanat ilman selitystä ensimmäisessä käytössä** (pedagogy; NOTES.md §12). Todiste: "absoluuttinen lämpötila" (ennustekehotteessa ilman selitystä), "indusoi", "kohtisuorassa", "kiihtyvässä liikkeessä", "jatkuva spektri", "kääntäen verrannollinen", "ionisoiva". Korjausehdotus: yksi lyhyt selitys ensimmäisessä käytössä (esim. "absoluuttinen lämpötila eli kelvinasteikon lämpötila, jonka nollakohta on kaikkein kylmin mahdollinen lämpötila"). Tarkistettava, onko sanat jo `key_concepts`:ssa.
4. **Esimerkkikoe toistaa Sovellan tilanteet** (pedagogy). Kohde: `tasks.json` fy7-k4 a), k5, k6, k7 d). Todiste: s2 a) ja k4 a) (kuvaajalta huippuarvo, jakso, taajuus, tehollinen arvo); s3 ja k6 (20 kV vastaan 110 kV, 5,5-kertainen jännite, 30-kertainen häviö, muuntaja); s5 ja k5 (hila, kulmanlukuepävarmuus, d usean viivan perusteella); s4/luku ja k7 d). Koe ei ole uusi siirtotehtävä. Korjausehdotus: vaihda koetehtävien tilanteet ja sarjan muoto (esim. massaspektrometri, kaiutin, induktioliesi, prismaspektrometri).
5. **Esimerkkikoe, Osa 3 -tehtävät pysyvät yhdessä luvussa** (pedagogy). Kohde: `tasks.json` fy7-k6 (vain fy7-8) ja fy7-k7 (vain fy7-9); k7 d) ja e) ovat pelkkää sijoitusta Wienin lakiin. Korjausehdotus: tuo kuhunkin toinen luku mukaan ja anna k7 d):n ja e):n kysyä mallin valintaa. Löydökset 4 ja 5 korjataan yhdessä; ne vaativat uuden tilanteen, ja mahdollinen uusi piirros odottaa opettajaa.

## Minor (tiivistettynä, tarkka teksti raakaraporteissa)
### fy7-2
- Pedagogy: Ennuste 3 vaatii magneettivoiman riippuvuuden q:sta ja v:stä, jotka teoria opettaa vasta kokeen jälkeen; revontuli- ja syklotronikuvatekstit kuvaavat sellaista, mitä teksti ei opeta; johtopäätöskriteeri "luvut ovat mallin arvoja" arvioi sanamuotoa; lähtölippu 1 on pelkkää sijoitusta; virhepalautteessa display-kaava lauseen keskellä.
- Science: syklotronikuvateksti sanoo hiukkasten kulkevan ympyrällä (radan spiraali, puuttuva ehto); revontulikuvateksti yksinkertaistaa; avauskuvan kaksi ilmaisinpiikkiä eivät ole mittakaavassa suhteessa 1 : 10¹².
- Visual: simulaation vektoritunnisteet pieniä; massaspektrometrikuvan $B_2$-tunniste leikkautuu reunaan; kaava katkeaa "("-merkin jälkeen esimerkissä; tehtävässä pisteet piirtyvät matemaattisina pisteinä; kuvan 11 hiukkasella ei ole merkkiä.
### fy7-9
- Pedagogy: liian pitkät kappaleet; Stefan–Boltzmannin laki ylittää luvun tavoitteet; aineesta riippumattomuutta ei tutkita; 900 °C:n virhe-esimerkki toistaa tekstin virhekäsityslaatikon; kertaus käyttää 700/400 nm, teksti 750/380 nm; lähtölippu ei testaa säteilyn lähteitä.
- Science: "muuttuva magneettikenttä synnyttää sähkökentän" esitetty jokaisen indusoituneen jännitteen syynä (puuttuva ehto); kolmen merkitsevän numeron perustelu "kuten 2430 °C" on ristiriidassa nollasääntöön nähden; "Auringon huippu tarkemmin 502 nm" on mustan kappaleen arvo 5772 K:lle.
- Visual: näkyvän valon alue kuvaajassa ilman nimeä ja tilaa huipun kohdalla; "infrapuna"-tunniste matala kontrasti simulaatiossa; "Säteilyn vaikutukset" yli 120 sanaa; antennikuvan λ-hakasulku ei kiinnity kahteen yhtäläiseen harjaan; "µm:iin" kömpelö.
### fy7-14
- Pedagogy: vaiheenkääntösäännön köysianalogia ei vastaa suurempaa taitekerrointa; Ennuste 2:n oikea vaihtoehto sisältää oman mekanisminsa; "Matkaero kalvossa" toistava; esimerkin sijoituksessa 2. kertaluku ennen laskemista; heikko vaihtoehto virheenetsinnässä; kolme koetta on suuri työmäärä.
- Science: näkyvä valo "noin 400–700 nm" tässä, 380–750 nm säteilyluvussa.
- Visual: "Matkaero kalvossa" noin 150 sanaa ja toistaa asiansa; vinot säteet eivät ole selvästi kaaviollisia; kuvan 4 värikaista ilman nimeä; "400–700 nm" katkeaa viivasta; simulaation kangastekstit pieniä 390 px:llä.
### fy7-9 en ja fi-easy
- en: jakoviiva-kaksoispiste (`f = c : λ`) kulkeutuu englantiin; jäykkä koe 1:n johdanto; kömpelö palautelause; "i.e." simulaation lukemassa; E-tunniste ahdas kuvassa; liukusäätimen otsikko koskee kangasta; Hz→1/s-murtoluku pieni tehtävissä; kaksi ratkaisukappaletta noin 150 sanaa.
- fi-easy: "Aallonpituusalue on lyhyet aallonpituudet" jäykkä; yksi kappale kaksi ajatusta; johtopäätöskysymys neljä kysymystä yhdessä; jakoviiva-kaksoispiste rivin alussa; spektrikuvassa "UV"/"röntgen", tekstissä "ultravioletti"/"röntgensäteily"; "absoluuttinen lämpötila" kehämääritelmä; samat taitto-löydökset kuin en.
### Sovella
- Pedagogy: fy7-s5 a) paljastaa kehotteessa suunnitelman (yksi origon kautta kulkeva suora); fy7-s4 c) ja e) nimeävät kokonaisheijastuksen ja ohuen kalvon; fy7-s4 a) kolme merkitsevää numeroa mutta d) ±36 K; polarisaatio ja magneettinen dipoli eivät esiinny missään tehtävässä; fy7-s1 b–d kantavat virheen osasta toiseen.
- Science: s4 a: lukema 2,0 µm kolmella numerolla, oikeaa 1,2·10³ °C ei hyväksytty erikseen; s3 e: tehollisesta virrasta laskettu voima on vain aikakeskiarvo; s2 c: e₀ = NBA·2πf vain verrannollisuuteen f:ään.
- Visual: `solutions.md` rivit 23–24 (tehtävä 1 a) näkyvät kirjaimellisena "- " (tyhjä rivi puuttuu ennen listaa); tehtävän 4 kuvaajan akselitekstit noin 9–10 px 390 px:llä; johdanto toistaa "päätä itse"; nopeusvalitsimen kuvan E-nuolet voi lukea voimiksi.
### Esimerkkikoe
- Pedagogy: k6 a) yksi 8 pisteen osa; k5 b) ratkaisu on ristiriitainen ("0,8 %:n sisällä" mutta k=2 ja k=3 eroavat yli lukemaepävarmuuden); k1 e), f), j): oikea vaihtoehto on pisin.
- Science: k5 b) malliratkaisu ja kriteeri sanovat tulosten sopivan yhteen, vaikka k=2 ja k=3 eroavat; k6: täyskuorman häviö × 4000 h on yläraja, säästö liioiteltu eikä malli sano sitä; k3 d) "vastus saisi lämpöä" rikkoo fysiikkavartijan sanamuodon ("sisäenergia kasvaisi").
- Visual: λmax–1/T-kuvaajan sovitusviiva jatkuu origoon datan ohi merkitsemättä ekstrapoloitua osaa; sähkömotorisen jännitteen kuvaajassa ei nollaa origossa ja aikamerkinnät reunassa; johdanto on yksi tiivis aihelista; useita malliratkaisukappaleita ≥ 120 sanaa.

## Pisteet (1–5, vain missä katselmoija antoi)
| kohde | pedagogy | science | visual |
|---|---|---|---|
| fy7-9 (fi) | dim 2 = 3, 3 = 3, 4 = 4, 5 = 5, 6 = 4 | — | — |
| muut | katselmoijien raporteissa | dim 1 = 4, dim 6 = 5 (Sovella, koe, käännökset) | kuvat, typografia, suomi, saavutettavuus raporteissa |

Dimensioita 7–10 ei pisteyttänyt kukaan.

## Mikä piti
Kaikki luvut ja pistemäärät laskettiin katselmoijien omilla skripteillä uudelleen (fy7-2, fy7-9, fy7-14; Sovellan pisteet 16, 16, 17, 17, 17 = 83; kokeen enimmäispisteet 70): ei yhtään väärää lukua. Simulaatioiden voimasuunnat ja Planckin käyrä täsmäävät; en- ja fi-easy-versioiden luvut ja kuvien geometria ovat samat kuin suomenkielisessä.

## Kolme arvokkainta korjausta
1. fy7-9: johdanto ei saa kertoa ennusteiden vastauksia, ja laavakuvan kuvateksti korjataan kolmella kielellä (Major 1 ja 2).
2. fy7-9 fi-easy: ensimmäisen käytön selitykset (Major 3).
3. Esimerkkikoe: uudet tilanteet kokeen tehtäviin 4–7 (Major 4 ja 5); vaatii uuden sisällön ja mahdollisesti piirroksia, joten PR 2 tekee vain sen, mikä onnistuu ilman uutta piirrosta, ja loput kirjataan "Opettajalle palattuaan".

## Menetelmänote
`review_packet.py` palauttaa mode none ajantasaisille raporteille, joten täydet paketit tehtiin pakottamalla scope täyteen (kertakäyttöskripti, ei commitoitu) ja ohjaamalla raportit `audit-<rooli>.md`-tiedostoihin; science- ja pedagogy-lukupaketit `review_packet.py --audit` (lukuihin) ja `practice.py packet` (Sovella, `FY7/koe`). Kulutus: kuusi katselmoija-ajoa (visual 97 k + 134 k, pedagogy 163 k + 162 k, science 211 k + 272 k; yhteensä noin 1,04 M, ei jaettu kohteittain).
