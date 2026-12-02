# FY4 quality audit, kolmas otos (vain raportti) — 2026-12-02

`/quality-audit FY4` ilman `--fix`-valintaa (opettaja 2026-11-30 "Audit + fix all courses"; 2026-12-02 "82 % used … How to use all of it?"). Tähän PR:ään tulevat vain tämä raportti ja katselmoijien raakaraportit (`2026-12-02-FY4-quality-audit-3/`); sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Aiemmat otokset: `2026-11-30-FY4-quality-audit.md` (fy4-4, fy4-8, fy4-11, Sovella, koe) ja `2026-12-01-FY4-quality-audit-2.md` (fy4-2, fy4-6, fy4-10). Korjaukset (Critical ja Major) tehdään PR 2:ssa.

## Otos
Kolme lukua, joita aiemmat otokset eivät kattaneet, yksi kustakin kurssin kolmanneksesta; fy4-3:sta myös en ja fi-easy. Jokainen kohde sai kolme täyttä katselmointia (visual & editorial ensin; voimassa olevien PASS-raporttien varaan ei nojattu).

| kohde | mitä | hash |
|---|---|---|
| `fy4-3` Vuorovaikutus ja voima: Newtonin 1. ja 3. laki (alku) | suomi: luku + tehtäväsarja (visual); **en**; **fi-easy** (luku + tehtäväsarjan visual) | fi `51a92cdb314392cb` / `b916fcbcac5a7c18`, en `20f58c4e42ca67dc`, fi-easy `e37e5b90dd1278d1` / `c1d41f46cfde15be` |
| `fy4-7` Liike-energia, potentiaalienergia ja mekaaninen energia (keski) | suomi: luku + tehtäväsarja (visual) | luku `aa0209f03149aae2`, tehtävät `93a47efca522bc8d` |
| `fy4-16` Soveltava tunti: hissi, laskuvarjo ja kelkkamäki (loppu) | suomi: luku + tehtäväsarja (visual) | luku `57bbb6b981c6d04a`, tehtävät `8329bbbc066fe2f7` |

Ei otoksessa: fy4-7:n ja fy4-16:n en/fi-easy, fy4-3:n en/fi-easy-tehtäväsarjojen oma pedagogy/science, muut luvut (fy4-1, 5, 9, 12–15). Rajaukset (katselmoijien omat): pedagogy-katselmoijat avasivat vain 1–2 kaappausta ja arvioivat muuten paketin tekstistä; visual-katselmoijat avasivat osan kaappauksista vain kontaktilehtinä (kunkin raportin `Checked`-osa; fy4-16:n tehtäväsarjasta vain kaksi tason 2 kaappausta täydessä koossa, joten sen PASS on heikommin perusteltu); en-pedagogy ajettiin paketilla, jossa `check_lesson.py` ei ollut tuloksena. Tehtäväsarjojen science ja pedagogy kulkivat luvun mukana vain siltä osin kuin luvun paketti sisälsi tehtäviä; tehtäväsarjan oma visual-audit tehtiin luvun visual-ajossa (yksi agentti, kaksi raporttia).

## Esiehdot
- **Main**: viimeisin `fysiikkalabra-ci`-ajo mainissa onnistui (2.12. alussa); ei punaista mainia.
- **Avoimet PR:t** (2.12.): FY4:llä #990 (fy4-2, fy4-6 fi-easy Major-korjaukset) ja #1008 (fy4-8 Minor-korjaukset); ne eivät koske fy4-3:a, fy4-7:ää eivätkä fy4-16:ta, joten PR 2 ei odota niitä. #967 (fy4-4, fy4-8, fy4-11) ei ole enää avoimien listalla.
- **Tekniset tarkistukset**: `round.py fy4-3,fy4-7,fy4-16 --lang fi,en,fi-easy`: checks ok kaikille, kaikille kielille; "nothing to review" (voimassa olevat PASSit, carry `teacher-text`). Deterministisistä tarkistuksista ei löydöksiä.
- **Visual**: voimassa oleva visual-PASS on carry; visual-paketit luotiin pakottamalla täysi tila (kertakäyttöskripti, ei repossa) ja raporttipolut vaihdettiin `audit-visual.md`:ksi. Porttiraportit (`review/<rooli>.md`) ovat muuttumattomat; raakaraportit on siirretty tähän kansioon eikä `content/`-puuhun jätetty mitään.
- **Desimaalipiste**: aiempien otosten taulukkolöydökset olivat vääriä positiivisia (build näyttää pilkun); tähän raporttiin ei ole kirjattu yhtään desimaalipistelöydöstä.

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy4-3 (fi) luku | PASS | PASS (1 Major) | PASS |
| fy4-3 tehtäväsarja (fi) | PASS | — | — |
| fy4-3 en | PASS | PASS (1 Major) | **FAIL** (2 blokkaavaa, luokka A) |
| fy4-3 fi-easy | PASS | PASS | PASS |
| fy4-3 fi-easy tehtäväsarja | PASS | — | — |
| fy4-7 (fi) luku | PASS | PASS | PASS |
| fy4-7 tehtäväsarja | PASS | — | — |
| fy4-16 (fi) luku | PASS | PASS (2 Major) | PASS |
| fy4-16 tehtäväsarja | PASS | — | — |

Auditin FAIL ei poista sisältöä sivustolta eikä korvaa porttiraporttia. Löydökset: **Critical 0 · Major 4 (M1–M4; M1 koskee kolmea kieltä) · Minor noin 60**.

### Pisteet (1–5, vain missä katselmoija antoi)
| kohde | visual (kuvitus / typografia / suomi / saavutettavuus) | pedagogy (dim 2 / 3 / 4 / 5 / 6) | science (dim 1 / dim 6 fysiikka) |
|---|---|---|---|
| fy4-3 fi luku | 4 / 5 / 4 / 4 | 4 / 4 / 4 / 5 / 4 | 5 / 5 |
| fy4-3 fi tehtävät | 4 / 5 / 5 / 4 | — | — |
| fy4-3 en | 4 / 5 / 4 / 4 | 4 / 4 / 4 / 4 / 4 | 4 / 4 |
| fy4-3 fi-easy luku | 4 / 4 / 4 / 4 | 5 / 4 / 5 / 4 / 5 (katselmoijan oma jaottelu: aktiviteetit, muoto, esimerkit, S2-kieli, puhelin) | 5 / 5 |
| fy4-3 fi-easy tehtävät | 4 / 5 / 4 / 4 | — | — |
| fy4-7 luku + tehtävät | ei numeroina raportissa (PASS, ks. raaka) | 5 / 5 / 4 / 5 / 5 (katselmoijan oma jaottelu) | 5 / 5 |
| fy4-16 luku | 4 / 4 / 4 / 4 | ks. raaka | 5 / 4 |
| fy4-16 tehtävät | 4 / 4 / 4 / 4 | — | — |

## Critical
Ei yhtään.

## Major
Jokaisen kohdalla: kohde, todiste, ehdotettu korjaus ja PR 2:n rajaus.

**M1. fy4-3, `siirto`-tehtävän malliratkaisu nimeää väärän voiman ja käyttää eri nimiä tekstissä ja kuviossa** (science en FAIL; sama virhe fi:ssä ja fi-easy:ssä, joissa katselmoija ei merkinnyt sitä blokkaavaksi; en-pedagogy: symbolit Minor). Kohde `content/{fi,en,fi-easy}/FY4/fy4-3/inquiry.json`, `siirto`, `solution`. Todiste (tarkistettu lähteestä): ratkaisu sanoo "Auton voima koukkuun ei kuulu peräkärryn kuvioon, koska se vaikuttaa autoon" (en: "The force of the car on the hook does not belong in the force diagram of the trailer, because it acts on the car"). Auton voima omaan koukkuunsa ei ole kahden kappaleen vuorovaikutus; tarkoitettu voima on peräkärryn voima koukkuun, joka on vastavoima koukun voimalle peräkärryyn. Symbolit eroavat: fi tekstissä $F_{\text{PA}}$, kuviolohkossa `F_AP`; ilmanvastus $F_\text{i}$ tekstissä ja kuviossa mutta en tekstissä $F_\text{d}$ / $\overline{F}_\text{a}$ / kuviossa `F_i`; en tekstissä $F_{\text{CT}}$ ja $F_{\text{TC}}$ vuorotellen, kuviossa `F_AP`. Korjaus: kirjoita "Peräkärryn voima koukkuun vaikuttaa autoon, joten se ei kuulu peräkärryn kuvioon; peräkärryyn vaikuttaa koukun voima" ja käytä yhtä nimijoukkoa (fi/fi-easy $F_\text{PA}$ kuviossa `F_PA` jos kuvion nimi vaihdetaan; en $F_\text{TC}$/`F_TC`, $F_\text{d}$/`F_d`) tekstissä, kaavassa ja kuviossa. Rajauksessa (tekstimuutos olemassa olevaan tehtävään, kolme kieltä; kuvion nimi on `voimakuvio`-lohkon teksti, ei uutta piirrosta; jos `voimakuvio`-lohkon muutos vaatii uuden piirroksen, vain teksti korjataan ja nimeäminen jätetään **Opettajalle palattuaan**). Samalla Minor: ratkaisun kuvassa peräkärryn paino 1000 N on keksitty ja pieni 680 N:n vetoon verrattuna.

**M2. fy4-3, aliluku "Kaksi tapaa rajata systeemi" ja kuva `systeemit` ylittävät luvun paikan rajauksen** (pedagogy fi ja en, Major, ei blokkaava; fi-easy: sama kohta Minor). Kohde `content/fi/FY4/fy4-3/lesson.md`:65–74 (en, fi-easy vastaavasti). Todiste: `curriculum.json` fy4-3 sanoo "Ei vielä täydellisiä voimakuvioita" ja rajaa kahden kappaleen yksinkertaisiin tilanteisiin; aliluku esittelee systeemin rajauksen, sisäiset ja ulkoiset voimat ja kaksi voimakuviota; yksi lause ("Siksi vuorovaikutusparin voimia ei piirretä…") on ristiriidassa edellisen kanssa; `check-3` ja `siirto` pyytävät kokonaisia voimakuvioita. fi-easy-pedagogy: termit "systeemi", "ulkopuolinen voima", "sisäinen voima" selittämättä S2-lukijalle, eikä mikään tehtävä harjoita aihetta. Korjaus: lyhennä aliluku kahteen lauseeseen tai siirrä fy4-5:een. **Rajaus**: kuvan poisto on sisällön rakennepäätös ja se vaikuttaa kolmeen kieleen sekä `figcat`-luetteloon; PR 2 tekee vain tekstin tarkennuksen (ristiriitainen lause pois, termit selitetään) ja jättää aliluvun ja kuvan siirron **Opettajalle palattuaan**.

**M3. fy4-16, työkalun valinta (liikeyhtälö vai energiaperiaate) vain todetaan, ei harjoitella** (pedagogy, Major). Kohde `content/fi/FY4/fy4-16/lesson.md` (Ydinajatus), `inquiry.json`. Todiste: valintasääntö ja koukkukysymyksen vastaus ovat samassa Ydinajatus-kappaleessa; yksikään tehtävä ei pyydä oppilasta valitsemaan työkalua uudessa tilanteessa lukuun ottamatta lähtölipun muistitehtävää. Korjaus: rajattu, ei uutta tehtävää: muotoile olemassa olevan tehtävän (esim. `siirto` tai `check`) kysymys niin, että oppilas perustelee työkalun valinnan, ja siirrä valintasäännön lopullinen muotoilu vasta sen jälkeen. **Rajaus**: "älä lisää tehtäviä lukumäärän vuoksi" — korjaus tehdään vain M4:n yhteydessä uudistettavaan tehtävään; muuten **Opettajalle palattuaan**.

**M4. fy4-16, `siirto`-tehtävä on lähes toisto Laskuvarjo-osion tapauksesta** (pedagogy, Major). Kohde `content/fi/FY4/fy4-16/inquiry.json`, `siirto` (prompt: 78,0 kg, 5,0 m/s, 125 m, vastaus 95,6475 kJ = $mgh$, tarkistettu lähteestä). Todiste: tehtävä on sama laskuvarjotapaus eri luvuilla, ja vastaus on pelkkä $mgh$, joten uutta tilannetta ei tarvitse tunnistaa. Korjaus: vaihda tilanne toiseen vakionopeudelliseen liikkeeseen, jossa mekaanisen energian muutos pitää päätellä (esim. nosturi tai pulkka tasaisella nopeudella alas), säilytä vastaustyyppi; päivitä `lesson-answers.py`, ratkaisu ja vastausarvo, `answers.py`. Rajauksessa (olemassa olevan tehtävän uudelleenkirjoitus; fy4-16:lla vain suomi).

## Minor (tiivistelmä; sanatarkat todisteet raakaraporteissa)
- **fy4-3 (fi, en, fi-easy)**: köydenvetokuva on ensimmäisen lain osiossa, vaikka havainnollistaa kolmatta lakia (kaikki kolme visual- ja pedagogy-raporttia); Kaava-osion yksiköt "(N)", "(m/s)", "(kg)" symbolimääritelmissä sulkeissa tavallisena tekstinä (visual fi; määritelmämuoto, ei lukuarvo; ei kirjattu Majoriksi); `kone`-kuvan nimiöt $\overline{F}_1$, $\overline{F}_2$, $\overline{F}_\text{v}$ pieniä 390 px:llä (kaikki kielet); simulaation "Tilannekuva"-otsikko osuu ikkunaan 390 px:llä ja tapahtumakuva on pieni (jaettu komponentti); tehtävien laajennuspainike peittää 4-1:n ja 4-20:n ensimmäisen rivin (jaettu komponentti); 4-20:n magneettikuvassa $\overline{G}$ kulkee maaviivan läpi ja $\overline{F}_\text{m}$ ja $\overline{G}$ samalla suoralla (jaettu voimakuvio-komponentti); 4-10:n $\overline{G}_1$ leikkaa maan vinoviivoituksen; yksi Sijoitus-rivi antaa välituloksen 6,3765 N useammalla numerolla kuin vastaus; `systeemit`-kuvan oikean puolen yhteispainonuoli on yhtä pitkä kuin A:n paino vasemmalla (mittakaava 0,76; science fi, en, fi-easy); `lesson.md`:372 (fi-easy:360) perustelee, ettei 96 kN:ää pyöristetä, sillä "48 kN on tarkka arvo" — oikea syy on kaksi merkitsevää numeroa; `check-3` käyttää jännitysvoimaa $\overline{T}$, jota luvussa ei esitellä; `exp-1`:n F·s = vakio -kysymys paljastaa kuvion; `pred-1`:n väärän vaihtoehdon palaute mainitsee koe-luvut ennen koetta; `lesson.md`:118 (fi-easy) kitka "vastustaa liikettä" vs "vastustaa pintojen välistä liukumista"; `exp-1`:n virhearvon 5,625 palaute "yhtä suurin askelin" sopii löyhästi; `lesson-answers.py` ei laske `exp-1`:n 9,0 m; `figures.py` `collision_data` lisää kohinaa hetkellä 0,15 s kosketuksen jälkeen; en: "Common misconception" yksi 150 sanan kappale (raja 120), "At the front of each cart there is a force sensor" (B:n anturi on takana), "Sum of the thrust and the air resistance is zero" → "vector sum", simulaation kaksi suljettua "Assumptions"-laatikkoa; fi-easy: "Ne kumoavat toisensa." aloittaa kappaleen, "lentää vaakasuoraan suoraan eteenpäin" toistaa itseään, kaksi peräkkäistä "Siksi", perävaunun ratkaisun viimeinen virke S2:lle raskas, kolme ideaa 93 sanassa; Falcon 9 -kuvan viereen jää tyhjää 1280 px:llä; kokeilun "Kitka ei vaikuta" -mallivirke kömpelö ("Kitkavoimaa ei ole").
- **fy4-7**: `exp-1`:n kolmas vihje kirjoittaa koko jakolaskun; `pr-nousu` sanoo $v^2/2g$-suhteen ennen ennustusta; vain `check-1` testaa jousi- ja sähkövoimalauseet; $E_\text{p} \propto h$ oletetaan $E_\text{k}$:n johdossa ilman perustelua; `polut`-kuvassa katkoviiva kulkee $\overline{v}$-nimiön läpi; avauskuva sisältää LaTeX-nimiöitä (NOTES §3: ei tekstiä); vuoristorata-kuva rajattu noin 150 px leveäksi ja koriste; esimerkin lukujen ryhmittely epäyhtenäinen (4896 J vs 16 677 J); vaiheen 7 lause katkeaa display-ketjuun; "Moninkertaiseksi sen liike-energia muuttuu?" → "Kuinka…"; tehtävä 10-2: "= 196,2 J" pitäisi olla $\approx$; 10-14:n taulukkokortti kapeampi kuin tekstisarake; `lesson.md`:125 "energia siirtyy nostettuun kappaleeseen" (hitaasti nostettaessa), `lesson.md`:186 johdon yksi lause.
- **fy4-16**: Kelkkamäki-kappaleen kömpelö virke ("Yhtä korkeassa mäessä tukivoima ja kitka ovat jyrkässä rinteessä pienempiä…"); esimerkin Sijoitus-ketjun ensimmäinen rivi paljas lauseke; Tutki-vaiheen voima-anturikuvaaja pieni (noin 8 px akseliteksti 390 px:llä) ja eri tyyliä kuin tehtäväsarjan kopio; esimerkkikuvan nimiöt pieniä; `kitkatyo`-kuva osion lopussa eikä "Kuvasta nähdään" -kappaleen vieressä; 16-16:n "0,5…1 m/s²" leveä väli, kulmaketjujen aste-välit, 16-14:n taulukon otsikko monella rivillä; `kelkka-taulukko`:n oikean vaihtoehdon palaute jaettu riveille niin että rivit näyttävät vääriltä ("10,4+49,6 = 16,5 / +43,5…") ja oikea vaihtoehto on ainoa jossa on luku ja "vaikka"; hissiesimerkki "649 N, pyöristettynä 650 N" vs tehtävän 1,02 m/s²; "Muuttuu ilman liikkeeksi" voi lukea "ilman liikettä"; `pysahdy` heti sen vastauksen kappaleen jälkeen; ydinpolku raskas tunnille; avauskohtauksen "tasan yhtä kaukana" vs teorian "hiukan aiemmin" (→ "lähes yhtä kaukana"); esimerkin "pulkka ja lapsi yhdessä" vs "Pulkka piirretään"; lähtölipun ensimmäinen vastaus "$W = F s$" lukee yleisenä työkaavana; laskuvarjokappaleen yksi epämääräinen virke.

## Mitä piti paikkansa (ei löydöstä)
Science-katselmoijat laskivat jokaisen luvun, vastauksen ja virhearvon omalla skriptillään (fy4-3: 96 kN, simulaation 130/110/100/90 N, liukumatkat 1,125/2,25/4,5 m, `exp-1` 9,0 m, `siirto` 680 N; fy4-7: 0,378 m, 2,41 m/s, 2,91 J, 21 573 J → 22 kJ, 9,83 m, 0,50 kg; fy4-16: v = 8,69 m/s, 95,6 kJ, 48,3 kg, T ≈ 150 N, kolmen kaltevan tason $x_1 + x_2 = 60{,}0$ m) ja kaikki täsmäsivät `lesson-answers.py`:hin ja teksteihin; fy4-7:n simulaatio laskee liikkeen täsmällisesti kitkallakin; jokaisella valintatehtävällä on täsmälleen yksi oikea vaihtoehto ja jokaisen väärän vaihtoehdon palaute on oikea. Voimakuviot (curling, luistelijat, auto, lentokone, lamppu; fy4-16:n esimerkki mitattuna SVG:n koordinaateista) läpäisevät tarkistuslistan. Värikäytäntö (voima punainen, nopeus sininen, kiihtyvyys oranssi) pitää; vektorit yläviivalla; luvut yksiköineen LaTeXina; ei leikkautumista tai ylivuotoa katselmoiduissa kaappauksissa.

## Kolme tärkeintä korjausta
1. M1: fy4-3:n `siirto`-ratkaisun väärin nimetty voima ja yhtenäiset symbolit kolmella kielellä (en science FAIL).
2. M4 (ja M3): fy4-16:n `siirto` vaihdetaan uuteen tilanteeseen, jotta työkalun valinta tulee harjoitelluksi.
3. M2: fy4-3:n systeemi-aliluvun ristiriitaisen lauseen ja selittämättömien termien korjaus; aliluvun siirto fy4-5:een opettajan päätökseksi.

## Menetelmä ja kulutus
`round.py fy4-3,fy4-7,fy4-16 --lang fi,en,fi-easy` (checks, carry; kaappaukset `screenshot.py --if-stale`: fy4-3 fi, en, fi-easy; fy4-7 fi; fy4-16 fi), science- ja pedagogy-paketit `review_packet.py … --audit`, visual-paketit pakotettuina täyteen tilaan (lukuun ja tehtäväsarjaan yhdessä paketissa) ja audit-poluille; kolme katselmoijaa jokaiselle kohteelle: visual Sonnet medium (5 ajoa, joista kukin kaksi raporttia), pedagogy Sonnet medium (5), science Opus medium (5). Agenttien lopulliset kontekstikoot: visual noin 65–83 k (yhteensä noin 0,38 M), pedagogy noin 68–79 k (yhteensä noin 0,37 M), science noin 87–107 k (yhteensä noin 0,50 M); yhteensä noin 1,25 M tokenia kolmelle luvulle (viisi kielikohdetta), ei mittaa per id (`usage.py collect` kuuluu PR 2:een). Raakaraportit ovat kansiossa `2026-12-02-FY4-quality-audit-3/` nimillä `<kieli>-<id>[-exercises]-audit-<rooli>.md`; alkuperäisissä kansioissa (`content/…/review/`) niitä ei jätetty, jotta PR on vain docs.
