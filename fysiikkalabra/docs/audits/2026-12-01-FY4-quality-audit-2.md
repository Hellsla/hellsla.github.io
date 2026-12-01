# FY4 quality audit, toinen otos (vain raportti) — 2026-12-01

`/quality-audit FY4` ilman `--fix`-valintaa (opettaja 2026-11-30 "Audit + fix all courses", 2026-12-01 "lisää työntekijöitä"; työjono 43). Tähän PR:ään tulevat vain tämä raportti ja katselmoijien raakaraportit (`2026-12-01-FY4-quality-audit-2/`); sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Ensimmäinen otos: `2026-11-30-FY4-quality-audit.md` (fy4-4, fy4-8, fy4-11, Sovella, Esimerkkikoe). Korjaukset (Critical ja Major) tehdään PR 2:ssa.

## Otos
Kolme lukua, joita ensimmäinen otos ei kattanut, yksi kustakin kurssin kolmanneksesta; fy4-6:sta myös en ja fi-easy. Jokainen kohde sai kolme täyttä katselmointia (visual & editorial ensin; voimassa olevien PASS-raporttien varaan ei nojattu).

| kohde | mitä | hash |
|---|---|---|
| `fy4-2` Kiihtyvyys ja tasaisesti kiihtyvä liike (alku) | suomi: luku + tehtäväsarja (visual) | luku `8df177d66909339f`, tehtävät `f9d814df52959b10` |
| `fy4-6` Paino, kitka ja kalteva taso (keski) | suomi: luku + tehtäväsarja (visual); **en**; **fi-easy** (luku + tehtäväsarjan visual) | fi `ba8f7eb650ab0b44` / `525d746e2d9a472a`, en `bfff422659ff41cb`, fi-easy `09cb2d0dd07b1508` / `b44adea7e92680f5` |
| `fy4-10` Liikemäärän säilyminen ja törmäykset (loppu) | suomi: luku + tehtäväsarja (visual) | luku `b8482498f955dae5`, tehtävät `95fdb7a6565fcd50` |

Ei otoksessa: fy4-2:n ja fy4-10:n en/fi-easy, muut 10 lukua, Sovella ja koe (ensimmäinen otos). Rajaukset (katselmoijien omat): pedagogy-katselmoijat arvioivat paketin tekstistä eivätkä avanneet kaappauksia (fy4-6 en ja fi-easy: paketissa ei kaappauksia, mobiilikäytettävyys ei arvioitu; fi-easy pedagogy antoi dimensiolle 6 pisteet 3 tästä syystä); osa visual-katselmoijista avasi osan kaappauksista vain kontaktilehtinä (kunkin raportin `Checked`-osa); tehtäväsarjojen science ja pedagogy kulkivat luvun mukana vain siltä osin kuin luvun paketti sisälsi tehtäviä, tehtäväsarjan oma visual-audit tehtiin fy4-2:lle, fy4-6:lle (fi, fi-easy) ja fy4-10:lle.

## Esiehdot
- **Main**: viimeisin valmistunut `fysiikkalabra-ci` main-ajo (121b2d87) onnistui; tuoreimmat kaksi olivat vielä käynnissä (ei punaista). Ei punaista mainia.
- **Avoimet PR:t** (1.12.): FY4:llä on #967 (Major-korjaukset fy4-4, fy4-8, fy4-11 ja niiden en/fi-easy); se ei koske fy4-2:ta, fy4-6:ta eikä fy4-10:tä, joten PR 2 ei odota sitä. Muut avoimet PR:t (#972, #971, #970, #969, #968, #966, #964, #963, #960, #958, #957, #956, #954, #951) koskevat muita kursseja tai jaettuja tiedostoja.
- **Tekniset tarkistukset**: `round.py fy4-2,fy4-6,fy4-10`: checks ok kaikille, kaikille kielille; "nothing to review" (voimassa olevat PASSit, carry `teacher-figure`). Löydöksiä deterministisistä tarkistuksista ei ole.
- **Visual**: kaikkien kolmen luvun visual-PASS on carry (`teacher-figure`) tai baseline; visual-paketit luotiin pakottamalla täysi tila (kertakäyttöskripti, ei repossa), joten tämä on kohteiden ensimmäinen aito täysi visual-katselmointi. Raporttipolut vaihdettiin `audit-<rooli>.md`:ksi. Kaksi katselmoijaa (fy4-6 fi pedagogy, fy4-6 fi-easy science) kirjoitti silti porttiraportin polkuun (`review/pedagogy.md`, `review/science.md`); ne palautettiin gitistä ennalleen ja sisältö siirrettiin audit-raporteiksi, joten porttiraportit ovat muuttumattomat.

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy4-2 (fi) luku | **FAIL** (1 Major) | **FAIL** (1 Major) | PASS |
| fy4-2 tehtäväsarja | **FAIL** (2 Major) | — | — |
| fy4-6 (fi) luku | PASS | PASS | PASS |
| fy4-6 tehtäväsarja | PASS | — | — |
| fy4-6 en | PASS | PASS | PASS |
| fy4-6 fi-easy | PASS | PASS (yksi löydös luokiteltu Majoriksi, ks. M4) | PASS |
| fy4-6 fi-easy tehtäväsarja | PASS | — | — |
| fy4-10 (fi) luku | PASS | PASS | PASS |
| fy4-10 tehtäväsarja | PASS | — | — |

Auditin FAIL ei poista sisältöä sivustolta eikä korvaa porttiraporttia. Löydökset: **Critical 0 · Major 4 · Minor noin 70**.

### Pisteet (1–5, vain missä katselmoija antoi)
| kohde | visual (kuvitus / typografia / suomi / saavutettavuus) | pedagogy | science (dim 1 / dim 6 fysiikka) |
|---|---|---|---|
| fy4-2 luku | 4 / 4 / 4 / 4 | ks. raaka (Scores-osa) | 5 / 5 |
| fy4-2 tehtävät | 5 / 4 / 4 / 4 | — | — |
| fy4-6 luku | 4 / 4 / 5 / 4 | ks. raaka | 5 / 5 |
| fy4-6 tehtävät | 4 / 5 / 5 / 4 | — | — |
| fy4-6 en | 4 / 4 / 4 / 4 | ks. raaka | 5 / 5 |
| fy4-6 fi-easy | 4 / 4 / 4 / 4 (myös tehtävät) | dim 2 = 4, 3 = 4, 4 = 4, 5 = 4, 6 = 3 | 5 / 5 |
| fy4-10 luku + tehtävät | 4 / 4 / 4 / 4 (tehtävät 4 / 4 / 5 / 4) | ks. raaka | 5 / 5 |

## Critical
Ei yhtään.

## Major
Jokaisen kohdalla: kohde, todiste, ehdotettu korjaus ja se, onko korjaus PR 2:n rajauksessa.

**M1. fy4-2, ennustuksen `pred-2` kysymys paljastaa vastauksen** (pedagogy, FAIL). Kohde `content/fi/FY4/fy4-2/inquiry.json`, `pred-2`. Todiste: kysymysteksti sanoo "kiihtyvyys on koko ajan −2,0 m/s²" ja että v = 0 hetkellä t = 3 s, vaikka kysytään kiihtyvyyttä sillä hetkellä; väärät vaihtoehdot "a = 0" ja "a muuttuu positiiviseksi" ovat ristiriidassa kysymyksen kanssa, joten kukaan ei valitse niitä, eikä väärinkäsitys "a = 0 kun v = 0" tule ennustetuksi; oikea vaihtoehto on lisäksi pisin. Korjaus: poista kysymyksestä "koko ajan" ja a:n arvo (anna vain v(t) tai nopeuden muutos), tai kysy ensin a hetkellä v = 0. Rajauksessa (inquiry.json, tekstimuutos, ei uutta tehtävää). Vaikuttaa kolmeen kieleen jos en/fi-easy-versiot kopioivat kysymyksen (tarkistetaan PR 2:ssa; kielet carry vain jos fi säilyy muuttumattomana, muuten uudelleen).

**M2. fy4-2, stroboskooppikuvan nimiö on katkoviivan päällä** (visual, FAIL). Kohde `lesson.md`:16–24, kuva `strobe` (`lessons/FY4/fy4-2/figures.py`); kaappaukset fig-3-390, fig-row-1280. Todiste: nimiö "hidastuva liike, kuvat 1 s välein" on katkoviivan päällä; viiva leikkaa tekstiä 1280 px:llä ja koskettaa sitä 390 px:llä; nimiö on toisen rivin ainoa nimi. Korjaus: siirrä jakoviiva ylös tai nimiötä alas noin 14 yksikköä (`figures.py`, `python scripts/figures.py fy4-2`). **Rajaus**: kuva on opettajan hyväksymä (`teacher-figure`-carry); pieni asettelukorjaus (ei uutta piirrosta) tehdään PR 2:ssa vain jos CI:n ja `reviews.py`:n sääntö sallii sen carry-luokalla `presentation-only`/uudella katselmoinnilla ilman uutta opettajan hyväksyntää; muuten **Opettajalle palattuaan**. Tarkistetaan PR 2:n alussa (`reviews.py scope`).

**M3. fy4-2 tehtäväsarja, display-kaavan jälkeinen kappale alkaa yksinäisellä välimerkillä** (visual, FAIL). Kohde `content/fi/FY4/fy4-2/exercises/` tehtävät 2-8 (oppilaan ratkaisu: kappale alkaa ". Syvyys on …") ja 2-20 (polynomi, kappale alkaa ", kun suunta ylöspäin on positiivinen."). Todiste: välimerkki jää yksin vasemmalle reunalle kaappauksissa L1-08 ja L3-20. Korjaus: 2-8: kaava inline tai piste displayn sisään; 2-20: lisä "kun suunta ylöspäin on positiivinen" ennen kaavaa tai pilkku displayn sisään. Rajauksessa (tehtävien tekstimuutos, sama muutos en ja fi-easy, jos niissä sama rakenne).

**M4. fy4-6 fi-easy, esimerkin vaihe "Kaava ratkaistuna" ohittaa algebra-askeleen** (pedagogy; verdict PASS, mutta katselmoija luokitteli löydöksen Majoriksi). Kohde `content/fi-easy/FY4/fy4-6/lesson.md`, Esimerkki. Todiste: siirtymä $mg\sin\alpha - \mu N = ma$ ja $N = mg\cos\alpha$ → $a = g(\sin\alpha-\mu\cos\alpha)$ ei näytä sijoitusta eikä jakoa massalla; S2-lukija ei pysty täyttämään aukkoa. Korjaus: lisää yksi rivi "Sijoitetaan $N$ ja jaetaan massalla $m$". Sama askel on suomenkielisessä versiossa; PR 2:ssa tarkistetaan, onko aukko myös fi/en. Rajauksessa, ei uusia käyttöliittymätekstejä.

## Minor (tiivistelmä; sanatarkat todisteet raakaraporteissa)
- **fy4-2 luku**: toisen rivin kärryt koskettavat 390 px:llä; esimerkin vaihe 4 kirjoittaa "(m, m/s, m/s²)" tavallisina yksiköinä; vaiheen 5 ensimmäinen rivi on paljas lauseke; simulaation akselien lukuarvot pieniä 390 px:llä; `exp-3`:n kysymys antaa tangentin päätepisteet (lukemista ei jää tehtäväksi) ja sanoo 16 m, vihje ja ratkaisu 16,2 m (objektiivinen, korjataan PR 2:ssa); "Piirrä kuvaajasta lukemillasi pisteillä tangentin kulmakerroin" epäselvä; lokin kuva koriste; luku raskas tunnille (ehdotus: `exp-3` valinnaiseksi); `exp-2`:n oikea vaihtoehto pisin; 1 : 3 : 5 : 7 -sääntöä ei sidota `exp-1`:n dataan; vapaan pudotuksen sovitustehtävän "kolme merkitsevää numeroa kuten matkat" (alkumatkoissa 1–2); `exp-2`:n v₀ = 6 m/s vs 6,0 m/s; avauskuvan nopeusnuolet eivät kasva tasaisesti kuten alt-teksti sanoo.
- **fy4-2 tehtäväsarja**: 2-20:n kertoimien yksiköt pinottuina murtolukuina ahtaita; taulukot vain puolet kortin leveydestä 1280 px:llä; 2-8:n lause jaettu kahteen kohtaan; ex-tangent ja fall-points katsottu vain kontaktilehdeltä.
- **fy4-6 (fi)**: esimerkkikuvan nimiöt ($G_x$, $G_y$, $25^\circ$) pieniä 390 px:llä ja $\overline{a}$-nuoli kaukana laatikosta; esimerkin "Kaava ratkaistuna" alkaa komponenttiyhtälöistä, $\Sigma\overline{F}=m\overline{a}$ vain sanoin; simulaation valintaruudun nimiö omalla rivillään, Kulma-liukusäätimen nimiö ahdas, kankaan nimiöt noin 9 px (jaettu komponentti); `kalteva-ydin`/`kalteva`: $\overline{G}_x$ koskee katkoviivan nuolenkärkeä; lumikelkkakuva ei selitä viereistä kappaletta; kitkakuvaaja μ = 0,35 vs simulaation ja esimerkin 0,30; `kitka`-kuvan aria-label kirjoittaa μ₀:n foneettisesti; "Etsi virhe" -vaihtoehdot päättyvät kaikki "Virhe on tukivoiman suunnassa" (paljastaa vastauksen); esimerkissä 8 vaihetta vs 7; Ydinajatus-kuvan 40° vs μ₀ ≥ 0,84; `lesson.md`:185 "raskas kaappi"; johtopäätöksen "noin 27°" vs mallin 26,6°; tehtäväsarja: ratkaisukuvat pieniä 390 px:llä, välitulos 259,2 N neljällä numerolla; taulukoiden kuvatekstit kapeita (8-14, 8-15, 8-22); ratkaisun 8-11 Kaava-kappale yhtenä rivinä; `mittaus`-kuvan aria-label ei sano esimerkkiaineistoksi.
- **fy4-6 en**: "F : mg" → "F : (mg)"; `exp-1`:n paljas vihje 1; "virhe"-palaute toistaa vastauksen; `pred-2` löysä puolikas perustelu; kaksoiskuvaukset; kitkakuvaajan punainen viiva leikkaa tekstin "static friction"; simulaation kaksi lähes samaa suljettua laatikkoa (jaettu); `lesson.md`:123 "static friction … equal to the pull" vain vaakasuoralle vedolle; `aineisto`-ratkaisun μ kulmakertoimena vs keskiarvona; `check-2`:n merkitsevien numeroiden perustelu; `sim.js`:1108 nuolen mittakaava riippuu massasta.
- **fy4-6 fi-easy**: "Kaava ratkaistuna" -lohkossa yksi `&` rivin alussa (`=` eivät kohdakkain); "$\mu = F : mg$" → "$F : (mg)$"; selittämättä: Newtonin toinen laki, merkitsevä numero, verrannollinen, kulmakerroin, rajakulma; "Oletetaan, että … kohtisuorassa" neljästi; kitkakuvaaja ei sano esimerkkiluvuiksi; tyhjä "Yksikkömuunnokset"-vaihe; lähtölipun kysymys 1 vaatii johtamista; koukun "tyhjä vs täysi laatikko" suljetaan vain valinnaisessa `reflect`-osassa; `lesson.md`:25 "Lepokitka on yhtä suuri kuin veto" vain vaakavedolle; `F_μ0` kahdessa merkityksessä (talon käytäntö); `sim-spec.md` vanhentunut (mittakaava per massa); `kalteva-ydin`-kuvassa laudan yläpää ei lepää tolpalla (visual); tehtävien ratkaisun 8-19 Kaava-rivi kolmena yhtälönä.
- **fy4-10**: `tyypit`-kuvan räjähdysrivin $p_\text{kok}=0$ tiukalla kärryjä vasten 390 px:llä; `tarra`-kuvan $\tfrac12\overline{v}$ ahdas; "Se, minkä toinen vaunu saa … minkä toinen menettää" kahdella "toinen"; `vuorovaikutus`-kuvan johtoviivat pitkiä; `exp-3` ja `pred-3` valinnaisia, mutta `siirto` ja lähtölippu nojaavat räjähdykseen; biljardivastauksen algebra hyppää (2v₁'v₂' = 0); `pred-2` ratkeaa poissulkemalla; `check-1` toistaa virhekäsityskappaleen; "Periaate"-vaihe yksi tiheä kappale; `lesson.md`:184 "voi jäädä hiukan liikkeeseen" (hyppivä pallo palaa ~2/7 nopeuteen: sano että pysähtyy kun liukuu pyörimättä); simulaation laskentalaatikko sanoo, ettei liikemäärän säilymistä ole mallissa, vaikka tarttumistapauksessa yhteisnopeus asetetaan liikemäärästä; `lesson-answers.py`:n kommentti Verlet vs `model.js` RK4; tehtävät: lukuarvot ilman yksiköitä ratkaisuissa L2-08, L2-09, L3-04, L3-05, L2-09:n B-käyrä lähellä kiihtyvyyden väriä, "Annettu"-rivit toistavat taulukon.

## Mitä piti paikkansa (ei löydöstä)
Science-katselmoijat laskivat jokaisen luvun, vastauksen ja virhearvon omalla skriptillään kullekin otoksen kohteelle (fy4-6 myös en ja fi-easy erikseen; fy4-10:n simulaatio ajettiin nodella ja liikemäärä pysyy 0,240 kg·m/s kaikissa tapauksissa); kaikki täsmäsivät `lesson-answers.py`:hin ja teksteihin. Jokaisella valintatehtävällä on täsmälleen yksi oikea vaihtoehto. Kitkatermit (lepokitka, lähtökitka, liukukitka) ja $N = mg\cos\alpha$:n ehto ovat ohjeiden mukaiset kaikilla kolmella kielellä. Värikäytäntö (voima punainen, nopeus sininen, kiihtyvyys oranssi) pitää kaikissa kuvissa; vektorit yläviivalla; luvut yksiköineen LaTeXina; ei leikkautumista tai ylivuotoa kaappauksissa.

## Kolme tärkeintä korjausta
1. M1: fy4-2:n `pred-2` ei saa paljastaa vastaustaan (ennustus ei muuten ennusta mitään).
2. M3: fy4-2:n tehtävien yksinäiset välimerkit display-kaavojen jälkeen (2-8, 2-20) ja `exp-3`:n 16 m → 16,2 m.
3. M4: fi-easy fy4-6:n algebra-aukko esimerkissä; M2 (stroboskooppikuvan nimiö) odottaa opettajan hyväksynnän ratkaisua.

## Menetelmä ja kulutus
`round.py fy4-2,fy4-6,fy4-10` (checks, carry; kaappaukset `screenshot.py --if-stale` kaikille kolmelle kielelle fy4-6:lle), science- ja pedagogy-paketit `review_packet.py … --audit`, visual-paketit pakotettuina täyteen tilaan ja audit-poluille; kolme katselmoijaa jokaiselle kohteelle: visual Sonnet medium (8 ajoa), pedagogy Sonnet medium (5), science Opus medium (5). Agenttien lopulliset kontekstikoot: visual noin 58–88 k (yhteensä noin 0,59 M), pedagogy noin 58–73 k (yhteensä noin 0,33 M), science noin 100–138 k (yhteensä noin 0,56 M); yhteensä noin 1,5 M tokenia kolmelle luvulle (viisi kielikohdetta), ei mittaa per id (`usage.py collect` kuuluu PR 2:een). Raakaraportit ovat kansiossa `2026-12-01-FY4-quality-audit-2/` nimillä `<kieli>-<id>[-exercises]-audit-<rooli>.md`; alkuperäisissä kansioissa (`content/…/review/`) niitä ei jätetty, jotta PR on vain docs.
