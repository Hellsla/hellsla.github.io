# FY5 quality audit, kolmas otos (vain raportti) — 2026-12-01

`/quality-audit` ilman `--fix`-valintaa (opettaja 2026-11-30 "Audit + fix all courses", 2026-12-01 "lisää työntekijöitä" ja "start new workers"). Aiemmat otokset: `2026-11-30-FY5-quality-audit.md` (fy5-4, fy5-9, fy5-15, Sovella, koe) ja `2026-12-01-FY5-quality-audit-2.md` (fy5-2, fy5-6, fy5-12; PR #979). Tähän PR:ään tulevat vain tämä raportti, raakaraportit (`2026-12-01-FY5-quality-audit-3/`) ja round.py:n kirjoittamat `review/checks.txt`- ja `audit-*.md`-tiedostot; sisältöä, `lang/`-, skripti- ja pohjatiedostoja ei muuteta.

## Otos
Kolme lukua, joita kumpikaan aiempi otos ei kattanut, yksi kurssin kustakin kolmanneksesta (luvut 1–6, 7–12, 13–17): `fy5-3` (ympyräliike), `fy5-8` (jousivoima ja jousen energia), `fy5-14` (ääni, Doppler). Suomeksi kokonaan (luku + tehtäväsarja), `fy5-8` lisäksi en ja fi-easy. Kaikki kolme katselmoijaa, visual & editorial ensin; jokainen täytenä auditointina (voimassa olevia PASS-raportteja ei käytetty; visual-paketit pakotettu `full`-tilaan ohjelmallisesti, ei skriptimuutosta, kuten aiemmissa otoksissa).

| kohde | mitä | hash |
|---|---|---|
| `fy5-3` fi | luku (visual, pedagogy, science), tehtävät (visual) | `eb9ef072c678baf2`, tehtävät `a87d1199dc24605e` |
| `fy5-8` fi | luku (kaikki kolme), tehtävät (visual) | `b2a62e4c8445f2f5`, `50ffe8c82ceb5c83` |
| `fy5-8` en | luku (kaikki kolme), tehtävät (visual) | `9bf85ca201cc7216`, `42e62b5db7bbd438` |
| `fy5-8` fi-easy | luku (kaikki kolme), tehtävät (visual) | `7eca01cc6a2ac2d9`, `17ed22ef1a49baa7` |
| `fy5-14` fi | luku (kaikki kolme), tehtävät (visual) | `c897343f417a1ed3`, `206ea06db80075c7` |

Rajaukset: tehtäväsarjoille vain visual-auditointi (science/pedagogy-paketti ei pyydä niitä). Katselmoijat avasivat kaappauksista vain osan; täsmälliset "opened"-listat ovat raakaraporteissa. Pedagogy-paketeissa ei ole kaappauksia: kuvat arvioitiin kuvauksista ja `aria-label`-teksteistä. fy5-14:n tehtävien visual-katselmoija ei avannut 390 px:n tehtäväkaappauksia (niitä ei ollut). Poikkeamat menetelmässä: (a) fy5-8 fi:n tehtävien ensimmäinen visual-ajo ei saanut avattua yhtään kuvaa, koska rinnakkaiset katselmoijat kirjoittivat samaan kaappauskansioon; sen "Critical" oli työkaluvika eikä sisältölöydös, ajo toistettiin yksin ja raportti on uusinta-ajon (PASS); (b) fy5-8 en:n pedagogy-agentti kirjoitti ensimmäisellä ajolla raporttinsa fi-polkuun ja se ylikirjoittui; ajo toistettiin eksplisiittisellä polulla (en-hash `9bf85ca201cc7216` varmistettu).

## Esiehdot
- Avoimet PR:t 2026-12-01: ei FY5-sisältö-PR:ää (#979 on FY5:n toisen otoksen pelkkä raportti; #940 ja #965 on yhdistetty). Audit arvioi `main`in tilaa (`f43c6b17`).
- Deterministiset tarkistukset: `round.py fy5-3,fy5-14 --lang fi` ja `round.py fy5-8 --lang fi,en,fi-easy` kaikki `ok`; kaikki kolme katselmointia olivat jo PASS nykyisille hasheille ("no review needed").

## Tulos

| kohde | visual & editorial | tehtävät (visual) | pedagogy | science |
|---|---|---|---|---|
| fy5-3 fi | PASS | PASS (visual-katselmoijan FAIL oli väärä positiivinen, ks. alla) | PASS | PASS |
| fy5-8 fi | PASS | PASS | PASS | PASS |
| fy5-8 en | PASS | PASS | PASS (1 Major-perusteinen, ks. alla) | PASS |
| fy5-8 fi-easy | PASS | PASS | PASS | PASS |
| fy5-14 fi | PASS | **FAIL** (1 Major) | PASS | **FAIL** (1 Major) |

Löydökset: **Critical 0 · Major 2 (+1 harkintakohta, +1 peruttu) · Minor** ks. alla. Major 2 ja 3 on tarkistettu lähdetiedostosta ja Major 2 myös luvun omasta merkintätavasta. Alun perin kirjattu Major 1 (fy5-3 taulukkojen desimaalipisteet) tarkistettiin vain lähdetiedostosta ja osoittautui vääräksi positiiviseksi, kun sivu rakennettiin: se on peruttu (ks. "Peruttu löydös"). Auditointi-FAIL ei poista sisältöä sivustolta eikä korvaa julkaisevaa PASSia.

### Pisteet (1–5, vain missä katselmoija antoi)
| kohde | visual (kuvitus · typografia · suomi · saavutettavuus) | pedagogy (dim 2·3·4·5·6) | science (dim 1 · 6) |
|---|---|---|---|
| fy5-3 | 4·4·4·4 (tehtävät 4·4·4·4) | 5·4·4·4·4 | 5 · 4 |
| fy5-8 fi | 4·4·4·4 (tehtävät 5·4·4·4) | 4·4·4·4·4 | 5 · 4 |
| fy5-8 en | 4·4·4·4 (tehtävät 4·4·4·4) | 5·4·4·4·3 | 5 · 4 |
| fy5-8 fi-easy | 4·5·4·4 (tehtävät 4·4·4·4) | 4·4·4·4·4 | 5 · 4 |
| fy5-14 | 4·4·4·4 (tehtävät 4·4·4·4) | 5·4·4·4·4 | **3** · 4 |

## Critical
Ei yhtään.

## Major

1. **fy5-14 tehtävät — symboli $v_\text{L}$ kahdella merkityksellä** (visual; tarkistettu). Kohde: `content/fi/FY5/fy5-14/exercises/exercises.json` rivi 281 (L2-07) ja `solutions.md` (L2-07 rivit 172–181, L2-04 rivit ~152–157, L3-01 rivit ~100–109). Todiste: tehtävätekstissä "kaava $f = f_0 \cdot (v + v_\text{L})/v$" tarkoittaa kuulijan nopeutta (liikkuvan kuulijan kaava), mutta ratkaisussa $v_\text{L} = 30{,}0\,\text{m/s}$ on auton eli lähteen nopeus ja $\lambda = (v - v_\text{L})T_0$; tehtävä pyytää löytämään virheen juuri tästä kaavasta. Sanasto: lähde $v_\text{s}$, kuulija $v_\text{h}$. Luvun oma merkintätapa on $v_\text{L}$ = lähde ja $v_\text{H}$ = havaitsija (lesson.md, ratkaisut, L2-03); vain L2-07:n tehtäväteksti rikkoo sen. Ehdotus (PR 2): tehtäväteksti $v_\text{H}$ kaikilla kielillä. Sanaston $v_\text{s}$/$v_\text{h}$ poikkeaa koko luvun merkinnästä (jaettu `glossary.json`; opettajalle).
2. **fy5-14 `inquiry.json` kohta `fft` — kriteeri vaatii mahdotonta** (science; tarkistettu). Kohde: `content/fi/FY5/fy5-14/inquiry.json` rivit 258 ja 261. Todiste: kriteeri 1 "perustaajuuden ja ainakin kolmen muun piikin taajuudet" kummastakin äänestä; saman kohdan mallivastaus ja teksti antavat ääniraudalle yhden piikin (440 Hz). Ehdotus: "muiden näkyvien piikkien taajuudet (enintään kolme)" kehotteessa ja kriteerissä 1.
3. **Harkintakohta, ei korjata PR 2:ssa: fy5-8 en pedagogy — kokeet 1–2 vahvistavat laskentaa, eivät fysiikkaa** (pedagogy en luokitteli Major; fi- ja fi-easy-katselmoijat Minor, science ei löydöstä). Simulaatio laskee $F = -kx$ ja $E_\text{p} = \tfrac12 kx^2$ suoraan, joten kokeet 1–2 eivät voi kumota ennusteita 1–2; kokeessa 3 ja `mittaus`-tehtävässä $k$ löytyy datasta. Havainto on kaikilla kielillä sama ja pätee jokaiseen simulaatioon, joka toteuttaa luvun mallin; korjaus olisi simulaation tai kokeen uudelleensuunnittelua, ei virheen korjaus. Luokiteltu jäljempänä opettajalle.

## Peruttu löydös
**fy5-3 tehtävät — "taulukoiden desimaalipisteet" (visual) on väärä positiivinen.** Visual-katselmoija kirjasi Majorin, koska `exercises.json`:n `data.rows`-solut ovat `"41.2"`, `"6.92"`, `"5.2"` jne., ja arvioi kaappauksen perusteella sivun näyttävän pisteen. Tarkistin alun perin vain lähdetiedoston. PR 2:n yritys kirjoittaa solut pilkulla hylättiin: `lint_lesson.py` vaatii JSON-soluihin desimaalipisteen ("write 41,2 with a decimal point; the page shows the comma", `scripts/lint_lesson.py:398`), ja `build.py fy5-3` tuottaa fi- ja fi-easy-sivulle `<td>6,92</td>` ja `<td>41,2</td>`; vain en-sivu näyttää pisteen, kuten pitää. Alkuperäinen raakaraportti (`fi-FY5-fy5-3-exercises-audit-visual.md`) jätetty muuttamatta. Audit 2:n vastaava Minor (fy5-12 taulukoiden "desimaalipiste") on todennäköisesti sama väärä positiivinen ja kannattaa tarkistaa renderöidystä sivusta ennen korjaamista; ehdotettu tarkistus "numeerinen solu `\d\.\d` fi-sisällössä" on turha, koska lint kattaa jo asian.

## Minor (katselmoijakohtaisesti; täydet lainaukset raakaraporteissa)

### fy5-3 fi
- visual (luku): hero-kuvan nuolet; simulaatio 390 px:llä kenttä koskettaa Käynnistä- ja Alusta-painikkeita; katkaistun langan pätkä päättyy kesken; tangenttikuvan harmaalla kaarella ei nimiötä; tuloksissa liikaa merkitseviä numeroita välivaiheissa (28,90 m/s; 6,185 m; 5,341/19,23). Tehtävät: laajennuskuvake peittää ensimmäisen rivin (jaettu komponentti); `r_B`-nimiö koskee kehää, `r_A` pyöriä; tehtävien tekstien yksiköt osin tavallisena tekstinä ("m/s", "1/min", "km/h"), L1-11 LaTeXilla; L1-07:n Vastaus-rivi toistaa itseään; taulukoiden otsikot ahtaat.
- pedagogy: `kertaus`-tehtävä kysyy ympyrän kehää $2\pi r$, vaikka luku ei sitä edellytä (→ Newtonin I laki karusellin kautta); `koe-2` vahvistaa lähinnä simulaation oman laskun; Pohdintatehtävä testaa vain laskua ja suhdetta, ei ydinajatusta (nopeus muuttuu vakiovauhdilla; tangenttilähtö); koukku sulkeutuu vasta valinnaisessa `pohdi`-kohdassa.
- science: hero-kuvan nuolet piirretty rintakorkeudelle ja näyttävät osoittavan keskitappiin (mitattu: suunnilleen tangentteja, pituussuhde noin 2 : 1, ei virhe; ehdotus: nuolet lattiatasolle, vaatii uuden kuvan → opettajalle); kaavan nimi MAFY:n *kierrostaajuus* vs. teksti *pyörimistaajuus* (lisää "eli kierrostaajuus" kerran).

### fy5-8 fi
- visual: teoriassa `pari`-kuva jättää ~100 px aukon tekstisarakkeeseen (jaettu asettelu); fig-3:n harmaa "tilanne"-nimiö heikko kontrasti; L3-malli: oranssi kiihtyvyysnuoli irti kappaleesta; tehtävän 8-3 ratkaisussa yksikkö `N/m` kerran tekstinä, kerran pinottuna murtolukuna (myös 8-1; ehdotus: `250\,\text{N/m}` ketjuissa); esimerkin vaihe 2:n `y`-akselin merkki pieni 390 px:llä; 8-13:n taulukon kuvateksti kääntyy viidelle riville 390 px:llä; L3-jousiammunnan Kaava-laatikossa viisi kaavaa.
- pedagogy: kokeet 1–2 vahvistavat kaavaa (ks. harkintakohta 3); työmäärä yli tunnin; tarkistus 3 ("Piirrä itse") raskas; kaavan nimi *harmonisen värähtelijän potentiaalienergia* jousitekstin jälkeen; "Jousen voima ja jousta venyttävä voima" ennen kuin $F = -kx$ on esitelty; esimerkin Periaate-vaihe perustelee vain $k = mg/x$ (ei $E_\text{p} = \tfrac12 kx^2$:n soveltuvuutta).
- science: `lesson.md:222, 226` "jousen venymä tai puristuma lepopituudesta" mutta seuraavat lauseet käsittelevät $x$:ää etumerkillisenä (negatiivinen puristuksessa); `siirto`-tehtävä käyttää "puristuma 6,0 cm" positiivisena suuruutena (→ "paikka; venymä kun $x>0$, puristuma kun $x<0$", kuten Ydinajatuksessa).

### fy5-8 en
- visual: esimerkin vapaakappalekuvan nimiöt pienet 390 px:llä; kaksi lähes samaa suljettua laatikkoa simulaatiossa ("Assumptions of the model and explanation" / "Assumptions of the model"); simulaation kuvaajan y-alue ±10 (390 px) vs. ±15 (1280 px); "equal to the weight mg of the weight" kömpelö; esimerkin vaihe 3 "equation of motion" levossa olevalle kappaleelle. Tehtävät: laajennuskuvake peittää ensimmäisen rivin (8-6, 8-8, 8-2, 8-3, 8-10; jaettu komponentti); `ex-suora`/`ex-kaksi`: ratkaisussa luetut pisteet merkitsemättä; L2-08 loppuu kahteen kohdistamattomaan riviin, L3-04 "W = ΣW_i" omalla rivillään; "gradient" ja "slope" samalle suureelle; "extension" L2-02:ssa puristumasta; L3-03:n vapaakappalekuvassa N-nuoli kulkee kappaleen läpi.
- pedagogy: (ks. harkintakohta 3) ennuste 2:n "3.5 N" -houkutin mielivaltainen; avauskysymyksen vastaus ($v \propto x$) vasta siirtotehtävässä, Summary ei sano sitä; $F$, $F_k$, $F_v$, $G$ yhtä aikaa, alaindeksit selitetty vain laskentalaatikossa; "equation of motion" levossa; kaavan nimi "potential energy of a harmonic oscillator" (→ elastic); laboratoriolinkki suomenkieliselle sivulle.
- science: `virhe`-tehtävän toisen vaihtoehdon palaute "towards its equilibrium position" (ripustettu kappale on jo tasapainossa; →"towards the position where the spring has its rest length"); `siirto`: tehtävä sanoo pöydän kallistuksen jätettävän huomiotta, ratkaisu "pöytä on vaakasuora" (→ tehtävän sanamuoto).

### fy5-8 fi-easy
- visual: ensimmäinen Ydinajatus-kappale ~125 sanaa, kolme ajatusta (katko ennen "Valitaan $x$-akseli…"); "Silloin poikkeama tasapainoasemasta on $x$." tarpeeton; "yhtä venymämetriä kohti" luonnoton (→ "kun jousta venytetään yhden metrin"); tehtävän 8-1 ratkaisu "Suuruuteen riittää lausekkeen itseisarvo" S2:lle läpinäkymätön (→ "Kysytään vain voiman suuruutta, joten riittää laskea lausekkeen itseisarvo."); esimerkkikuvan $y$-, $\overline{F}$- ja $\overline{G}$-nimiöt ~7 px 390 px:llä, `pari`-kuvan "tilanne" himmeä. Tehtävät: 8-19:n kuvassa N-nuoli kärryn läpi ja G ylittää radan; 8-19:n ratkaisu `ΣF = F_1 + F_2` ilman "x-komponentit"; yksikkö `N/m` vuoroin murtolukuna; 8-14:n tehtäväteksti tiheä.
- pedagogy: luvun teksti kutsuu työtä kolmioksi ("työ on … kolmio") eikä kirjoita auki ½·kanta·korkeus-vaihetta ennen $E_\text{p} = \tfrac12 kx^2$:ta; "kumoavat toisensa" selittämättä ensimmäisellä kerralla; kaavan nimi toisena nimenä sanaston termille; kokeessa 2 simulaatio ottaa $E_\text{p}$:n testattavasta kaavasta; simulaatio näyttää kolme yhtä suurta voimaa kerralla (raskas S2:lle). NOTES.md §12: fysiikka ennallaan, `key_concepts` 3 kpl, lauseet lyhyet — vain edellä mainitut sanamuotolipsahdukset.
- science: `inquiry.json:277` kolmannen kokeen ratkaisu perustelee voimien yhtäsuuruuden levolla (kolmas laki pätee levossa tai ei); `inquiry.json:356` "mittausvirhe on suhteessa suurin" (→ "suhteellinen mittausepävarmuus"); `exit-ticket.json:3` kysymys sanoo jousen A jäykemmäksi kuin B, mutta simulaatiossa A on pehmein; `inquiry.json:507, 510` sama symboli $x$ akselille ja venymälle; `lesson.md:120` Pysähdy-kysymyksen vastaus "Puristunut" edellyttää seinän vasemmalla puolella eikä sitä toisteta.

### fy5-14 fi
- visual (luku): fig-5:n "20 Hz"/"20 kHz"-nimiöt lähes pisteviivojen päällä 390 px:llä; fig-2:n ja spektri-tehtävän y-akselin nimi "korkeus" epämääräinen (→ "suhteellinen korkeus"); esimerkin vaihe 5:n välitulokset (341,10; 285,78; 55,32 Hz) viidellä numerolla, vaihe 6 kolmella; pinotut murtoluvut pieniä 390 px:llä; teoriassa 1280 px:llä kuva ensimmäisen kappaleen vieressä jättää oikean sarakkeen tyhjäksi (sallittu); fig-6:n spektrin x-akselilla ei 220 Hz:n merkkiä.
- visual (tehtävät): huojuntataajuus kirjoitettu $f_\text{H}$, sanasto $f_\text{h}$; L2-07 Periaate: rivi katkeaa heti "(" jälkeen ennen kaavaa; L2-07:n opiskelijan kaava pienellä `\tfrac`-murtoluvulla; L2-08:n 531 Hz -vaihtoehdon palaute hyvin pitkä; L1-10:n spektrin y-akselin nimi "korkeus".
- pedagogy: sointi-kuvan `aria-label` "äänirauralla" (→ "ääniraudalla"); ennuste-1:n kehote "kuten simulaation kuulija A" ennen simulaation esittelyä; `lesson.md:217` irrallinen lause ultraäänilaitteesta ilman selitystä; ambulanssikuva Huojunta-osan lopussa, ei Doppler-osassa; Pohdintatehtävä testaa huojuntaa ja lämpötilaa, ei Doppler-ydinajatusta.
- science: `inquiry.json:231` (`spektri`) "soitetun sävelen", vaikka oppilas lauloi vokaalin (→ "lauletun äänen"); `lesson.md:627` $\Delta f = 55{,}32\,\text{Hz}$ pyöristetyistä välituloksista, tarkka arvo $55{,}31\,\text{Hz}$ (vastaus "noin 55 Hz" ennallaan).

## Havaintoja menetelmästä
- Toistuvia, objektiivisesti tarkistettavia asioita: (a) visual-katselmoijat lukevat taulukon desimaalipisteen väärin (fy5-3 tässä, mahdollisesti fy5-12 audit 2:ssa; lint ja render ovat oikein) — katselmoijille muistutus, että JSON-soluissa piste on sääntö; (b) yksikkö `N/m` vuoroin pinottuna murtolukuna ja tekstinä ratkaisuketjuissa (fy5-8 fi, en, fi-easy; sama mathlayout-asia kuin aiemmin); (c) sama jaettu laajennuskuvake peittää tehtäväkortin ensimmäisen rivin (fy5-3, fy5-8 en; kirjattu myös fy5-12:ssa) — jaettu komponentti, ei tehdä tässä; (d) simulaatio, joka laskee testattavan kaavan suoraan, ei voi kumota ennustetta (fy5-8; aiemmin fy5-6, fy5-12). Uutta tarkistusta ei ehdoteta tässä (toisto vain muutamassa luvussa); Ehdotus koordinaattorille: ks. (a) ja kaappausten ajo ennen rinnakkaisia katselmoijia.
- `review_packet.py … --role visual` antaa tilan `none`, kun PASS on voimassa; paketit pakotettiin `full`-tilaan ohjelmallisesti (`--audit`-lippu visualille on edelleen ehdotus, jaettu, ei tehty).
- Rinnakkaiset katselmoijat jakavat luvun `review/shots/`-kansion: yhtä aikaa ajettu `screenshot.py` jätti toisen katselmoijan ilman avattavia kuvia. Ehdotus koordinaattorille: ajetaan kaappaukset kerran `round.py`:llä ennen katselmoijia, ja katselmoijille kielletään `screenshot.py`.
- Katselmoijan oma kirjoituspolku: pedagogy-agentti kirjoitti ensimmäisellä ajolla toisen kielen raportin väärään kansioon; kehotteessa nimettävä täsmällinen polku ja hash.

## Kolme arvokkainta korjausta
1. fy5-14 L2-07: tehtävätekstin kuulijan nopeus $v_\text{H}$ (luvun oma merkintä) eikä $v_\text{L}$ (Major).
2. fy5-14 `inquiry.json` `fft`: kehote ja kriteeri 1 "muiden näkyvien piikkien taajuudet (enintään kolme)" (Major).
3. Ei kolmatta Majoria; Minor-löydöksistä arvokkaimpia: fy5-8:n `x`:n etumerkillinen kuvaus ja fi-easy-version `exit-ticket.json:3` (jousi A "jäykempi" vs. simulaatio).

## Avoimet kohdat opettajalle
- Kaikki Minor-löydökset ja harkintakohta 3 (fy5-8:n kokeet 1–2 ja simulaation rooli).
- Piirrokset ja kuvat, jotka vaativat uutta tai muutettua kuvaa: fy5-3 hero-kuvan nuolet, katkaistun langan pätkä, tangenttikaaren nimiö; fy5-8 `pari`-kuvan nimiö, L3-malli ja 8-19:n nuolet, esimerkkikuvan akselinimiöt; fy5-14 fig-5 ja fig-6. Ei tehty (uusi piirros → opettaja).
- Jaettu (ei tehdä tässä): laajennuskuvake tehtäväkortin ensimmäisen rivin päällä; teoriakuvan asettelu (aukko tekstisarakkeessa); ehdotettu `--audit`-lippu visualille; kaappausten ajo ennen rinnakkaisia katselmoijia.
