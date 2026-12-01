# FY5 quality audit (vain raportti) — 2026-11-30

`/quality-audit FY5` ilman `--fix`-valintaa (opettaja 2026-11-30 koordinaattorin chatissa: "Audit + fix all courses"). Tähän PR:ään tulevat vain tämä raportti, raakaraportit (`2026-11-30-FY5-quality-audit/`) ja työjonon rivi; sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Critical- ja Major-korjaukset tehdään erillisessä PR:ssä; Minor-löydökset ja kaikki uudet tai muutetut piirrokset odottavat opettajaa (2.12.).

## Otos
Kaikki kolme katselmoijaa (visual & editorial ensin, sitten pedagogy ja science), jokainen täytenä auditointina (voimassa olevia PASS-raportteja ei käytetty).

| kohde | mitä | hash |
|---|---|---|
| `fy5-4` (fi, luvut 1–6) | luku + tehtäväsarja | luku `5031c2f6a4fc8722`, tehtävät `afd4fbbebd320dc8` |
| `fy5-9` (fi, luvut 7–12) | luku + tehtäväsarja | `af77cb8fd91bfc39`, `23cf1121d1015995` |
| `fy5-15` (fi, luvut 13–17) | luku + tehtäväsarja | `9054ba69aea437c8`, `6e8c288a49a9ffda` |
| `fy5-9` en | luku (science, pedagogy, visual) | `519a3e95523af70a` |
| `fy5-9` fi-easy | luku + tehtäväsarja (visual), luku (science, pedagogy) | `a762564c544f5387`, `bbb908bdb2fcfb8e` |
| FY5 Sovella itsenäisesti | 4 tehtävää | `e15d7cb149da0d0d` |
| FY5 Esimerkkikoe | 7 tehtävää | `7b67e96be537b1db` |

Rajaukset: katselmoijat avasivat kaappauksista osan (raakaraporttien "opened"/"not opened"-kohdat kertovat tarkasti); fy5-4:n ja fy5-15:n tehtäväsarjoille ei tehty omaa science- eikä pedagogy-auditointia (paketti ei pyydä niitä); en- ja fi-easy-tehtäväsarjoja ei auditoitu science- ja pedagogy-puolelta. Muut 14 lukua ja `fy5-9`:n en/fi-easy-tehtäväsarjojen science/pedagogy jäivät otoksen ulkopuolelle.

## Esiehdot
- Avoimet PR:t 2026-11-30: mm. #940 (kohta 10, FY5:n simulaatioiden käyttöliittymä; koskee FY5:n kaikkia lukuja), #953–#955 (FY4, FY3, FY1-auditit), #949–#952. Tämä audit arvioi `main`in tilaa (`dd0ef725`); #940:n muutokset eivät ole mukana, ja sim-havainnot (alla) voivat olla jo #940:ssä.
- Deterministiset tarkistukset: `round.py fy5-4,fy5-9,fy5-15` kaikki `ok`; kaikki kolme katselmointia olivat jo PASS nykyisille hasheille.

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy5-4 | PASS (luku ja tehtävät) | PASS | PASS |
| fy5-9 fi | PASS (luku ja tehtävät) | PASS | PASS |
| fy5-15 | PASS (luku ja tehtävät) | PASS | PASS |
| fy5-9 en | PASS | PASS | PASS |
| fy5-9 fi-easy | luku PASS, **tehtävät FAIL** (1 Major) | PASS* | **FAIL** (2 Minor-perustetta) |
| Sovella | PASS | PASS | **FAIL** (1 Major) |
| Esimerkkikoe | PASS | PASS* | **FAIL** (1 Major) |

*) Raportin verdikti on PASS, mutta se luokittelee itse Major-löydöksen (alla). Auditointi-FAIL ei poista sisältöä sivustolta eikä korvaa julkaisevaa PASSia.

Löydökset: **Critical 0 · Major 6 · Minor** ks. alla (katselmoijakohtaiset määrät, ei duplikaatteja yhdistetty). Jokainen Major on tarkistettu itse lähdetiedostosta ennen kirjaamista.

### Pisteet (1–5, vain missä katselmoija antoi)
| kohde | visual (kuvitus / typografia / suomi / saavutettavuus) | pedagogy (dim 2·3·4·5·6) | science (dim 1 · 6) |
|---|---|---|---|
| fy5-4 | 4·4·5·4 (tehtävät 4·4·4·4) | 4–5 (aktiviteetit 4, lomake 4, tehtävät 5, suomi 5, puhelin 5) | 5 · 4 |
| fy5-9 | 4·4·4–5·4 | 4·4·4·5·4 | 5 · 5 |
| fy5-15 | 4·4·4·4 | 4·4·4·5·4 | 5 · 5 |
| fy5-9 en | 4·4·4·4 | 4·4·4·4·4 | 5 · 4 |
| fy5-9 fi-easy | 4·4·4·4 (tehtävät suomi 3) | 4·4·4·3·– | 4 · 4 |
| Sovella | 4·4·4·4 | ei numeroina (6 Minor) | fysiikka 5, määrällinen 4, johdonmukaisuus 5, arviointi 4, rajaus 5 |
| Koe | 4·4·4·4 | linjaus 5, päättely 5, taso 4, arvostelu 4, puhelin 4 | 4 · 5 · 5 · 4 · 4 |

## Critical
Ei yhtään.

## Major
1. **Sovella `fy5-s1` b — enimmäiskuorma pyöristetty väärään suuntaan** (science; tarkistettu). Kohde: `sovella/tasks.json` (vastaus 2580 kg, `units_precision` "m ≈ 2,6 t"), `sovella/solutions.md` rivit 23 ja 108. Todiste: $m = 1\,012\,020\,\text{Nm}/(9{,}81\,\text{m/s}^2\cdot 40\,\text{m}) = 2579\,\text{kg}$; 2,6 t antaa momentin 608 kNm yli rajan 600 kNm. Talon sääntö (CLAUDE.md, P7): "enintään"-arvo pyöristetään alas, eli 2,5 t; oikein pyöristävä opiskelija on 3,1 % alle 2580 kg:n eikä mahdu 3 %:n toleranssiin. Ehdotus: vastaus 2,5 t tai 2580 kg tarkalla toleranssilla, korjaa rubriikki ja "Hyväksytään myös" ja perustele pyöristys alaspäin. Samalla c-kohdan "noin 3,1 t" → 3,0 t (Minor).
2. **Esimerkkikoe `fy5-k4` b — mallivastaus väittää suoraan verrannollisuutta** (science; tarkistettu). Kohde: `koe/solutions.md` rivi 366: "jaksonajan neliö on suoraan verrannollinen pituuteen", ja samassa kappaleessa suora leikkaa $T^2$-akselin kohdassa $0{,}09\,\text{s}^2$; d-kohta kysyy, miksi suora ei kulje origon kautta. Mitattu pituus $l$ ei ole heilurin pituus ($L = l + r$). Ehdotus: "$T^2$ riippuu lineaarisesti langan pituudesta $l$ (mallin mukaan $T^2$ on suoraan verrannollinen heilurin pituuteen $L$)".
3. **Esimerkkikoe `fy5-k3` c — kameran "nopeus" kahdella tulkinnalla** (pedagogy; tarkistettu). Tehtävä: kamera "leijuu satelliitin suhteen paikallaan", sitten "merkitse … kameran nopeus"; rubriikki vaatii nopeusnuolen radan tangentin suuntaan. Kirjaimellisesti lukeva (nopeus satelliitin suhteen nolla) menettää pisteen. Ehdotus: nimeä vertailukehys ("Maan suhteen") tai hyväksy molemmat tulkinnat rubriikissa.
4. **fy5-9 `inquiry.json` `epavarmuus` — vaihtoehdon "Noin 2 s eli satakertainen" palaute ristiriitainen** (science, pedagogy fi/en/fi-easy; tarkistettu fi, fi-easy ja en). Palaute alkaa "Epävarmuus ei kasva, kun mitataan vähemmän jaksoja", vaikka oikea vastaus sanoo jaksonajan epävarmuuden kasvavan kymmenkertaiseksi (0,02 s → 0,2 s). Luokitus: fi-easy-pedagogy Major, muut Minor; kirjattu Majoriksi, koska väite on vastakkainen tehtävän pointin kanssa. Ehdotus: "Ajanoton epävarmuus ei kasva vähemmällä jaksomäärällä …" (kaikki kolme kieltä).
5. **fy5-9 tehtäväsarja `solutions.md` L3-03 (Periaate, rivi 120, fi ja fi-easy) — sotkeutunut lause** (visual fi-easy; tarkistettu: sama teksti myös fi-versiossa, en on kunnossa). "Kello laskee jaksoja ja lisää jokaisesta kevään jaksonajan $T$ …" (en: "adds the period T it had in spring for each of them"): "kevään" on virheellinen muoto; ratkaisun periaate on epäselvä. Korjaus: "… lisää jokaisesta jaksosta jaksonajan $T$, jonka se oli keväällä".
6. **fy5-9 fi-easy — työmäärä yli tunnin S2-opiskelijalle** (pedagogy; harkinta, ei objektiivisesti mitattava). Neljä pakollista koetta, kaksi ennustetta, esimerkki, mittaus- ja epävarmuustehtävät, tehtävät, kolme tarkistusta ja Pohdintatehtävä. Rakenteellinen päätös; jätetään opettajalle (ei korjata PR 2:ssa).

## Minor (katselmoijakohtaisesti; täydet lainaukset raakaraporteissa)

### fy5-4
- visual: `\tfrac`-murtoluvut esimerkin vaiheissa 4 ja 7 noin 9 px 390 px:llä (jaettu komponentti); Yleinen virhekäsitys noin 190 sanaa; $\overline{a}_\text{n}$-nimiö kaarre-kuvassa tien reunalla ja simulaatiossa keskipisteen päällä; tehtävä L2-08 korkea tyhjä solu avatun palautteen vieressä; 4-3:n ratkaisussa pyöristämättömiä välitulosta.
- pedagogy: Yleinen virhekäsitys 124 sanaa ja kaksi ajatusta (lesson.md:265); exp-1:n a_n ja vaadittu kitka ovat kaavan tulosta; pred-1:n palaute "enemmän kuin 11,8 kN" (marginaali 2 %) → "hieman enemmän".
- science: "Jos tie on liukas, lepokitka ei riitä" (lesson.md:167) → lisää "ja vauhti liian suuri"; Siirto-ratkaisun järkevyystarkistus 15,3²/12,0 ≈ 19,6 (19,5 pyöristetyillä); simulaation a_n-nuoli piirtyy μ₀g:stä, kun lukema näyttää v²/r.

### fy5-9 (fi)
- visual: `xt`-kuvassa $A$ kiinni käyrässä; `heiluri`: $G_\text{t}=G\sin\alpha$ irti nuolesta ja $\overline{G}_\text{t}$ katkoviivakaarella; `energia`: $E$-viivalla ei arvoa; Foucault-kuva ennen heilurin esittelyä; esimerkin vaihe 5 näyttää 24,67 N/m ilman huomautusta; sim 1280 px:llä kokoruutupainike peittää "n = 0" -lukeman (jaettu); `jousi`: $\overline{a}$ ja $\overline{F}$ tiheästi, "x = 0" vaalean harmaa; `kuvaaja-k`: x-asteikon luvut koskevat käyrää, y-asteikko vain 3, 1, −1, −3; kapeat taulukot; L2-05/L2-06 Kaava-lohkon yhtäsuuruusmerkit eivät samassa sarakkeessa; yksikkö $400\,\tfrac{1}{\text{s}^2}$ → $\text{s}^{-2}$.
- pedagogy: johto ympyräliikkeen kautta ei sano, miksi jaksonajat ovat samat; amplitudi-argumentti olettaa tuloksen ("samassa ajassa"); ensimmäinen `pysahdy` kysyy sanatarkasti edellä sanotun; työmäärä tiukka tunnille.
- science: lesson.md:66 "Se riippuu vain massasta ja jousen jäykkyydestä" seuraa yleistä harmonisen värähtelijän väitettä (pätee vain jouselle) → aloita "Jousen ja kappaleen jaksonaika …"; `inquiry.json:471` ΔT = 0,2 s/10 ei huomioi viiden toiston keskiarvoa (turvallisella puolella).

### fy5-9 en
- visual: kuvaaja fig-9 y-asteikko ja x-luvut käyrän päällä; `xt` $A$ ja origo ilman nollaa; `heiluri` ja Foucault kuten fi; esimerkin 24.67 N/m.
- pedagogy: sim näyttää $T$:n jo ennen Startia (ennuste 1 luettavissa); "n = 0" -laskuri piilossa 1280 px:llä; Foucault-kuva väärässä kohdassa; suhteet kaksoispisteellä ($T : T_0$) ovat suomalaista käytäntöä englannissa; `putoamiskiihtyvyys`-ratkaisun viittaama tutkimus ei löydy otsikolla (tarkistamatta).
- science: vain kohdan 4 palaute.

### fy5-9 fi-easy
- visual (luku): johto ympyräliikkeen kautta tiheä S2:lle; "kumoaa painon langan suuntaisen komponentin" tarvitsee yksinkertaisemman selityksen; $G_\text{n}$ ja $G_\text{t}$ -nimiöt tiukat 390 px:llä. Tehtävät: kaksi display-lohkoa lauseen keskellä (L2-06, L3-04), ylimääräinen "siis" (L2-05).
- pedagogy: "sama 0,02 s" -vaihtoehto ei kerro 0,02 s:ää kymmenen jakson tuloksena ennen `mittaus`-tehtävää; energia $E=\tfrac12 kA^2$ vain valinnaisessa `tarkistus-3`:ssa eikä k:ta vaihdeta kokeissa; Foucault-kuva; S2-sanat ilman ensiselitystä (verrannollinen, kumoaa, supistuu pois, likimain, jakautuu; NOTES.md §12.3).
- science: `inquiry.json:559` "vaa'at eivät toimi, koska kaikki on painotonta" väärä syy (asemalla paino ≈ 0,9 mg; vaaka ei näytä, koska ei tukivoimaa); `lesson.md:10` tasapainoasema "jousi ei vedä eikä työnnä" pätee vain vaakajouselle (→ "kokonaisvoima on nolla"); `inquiry.json:550` virhe-palaute olettaa pienet heilahdukset.

### fy5-15
- visual: `kuvaaja`: aria-label sanoo käyrän alkavan 0 m:stä (piirretty 1 m:stä) ja 12,6 mW vain aria-labelissa, arvot eri kuin Ennuste 1:ssä; kuvan kuvateksti viisi virkettä; 1280 px:llä slider-nimiöt eri korkeudella ja "Yhden kaiuttimen ääniteho" rivittyy (jaettu); esimerkin vaihe 2 `\tfrac` pieni; taulukon 15-15 kuvateksti ahdas; 15-21 kolme kysymystä ja vihje yhdessä kappaleessa.
- pedagogy: "Mitä mittari mittaa" noin 150 sanaa ja tavoitteiden ulkopuolella (A-painotus toistuu kolmessa muussakin paikassa); logaritmille ei kertausta; ennusteiden oikea vaihtoehto kantaa päättelyn; kokeet vain laskevat kaavan; valinnaisen `tarkistus-3`:n mallivastaus sekava.
- science: `tarkistus-1` oikea vaihtoehto "juuri ja juuri kuultava" ilman ehtoa (→ "noin 1000 Hz:llä"); esimerkin järkevyystarkistus "noin 1 %" (torviPA-kaiuttimille useita prosentteja → "1–5 %").

### Sovella
- visual: yksiköt epäyhtenäisiä (kNm/Nm vs. kN·m, 2000 vs. 42 000); kuva 5 (Urkupilli) signaaliakselilla ei yksikköä; kuva 3: Io ja Europa -nimiöt irti pisteistään; "t:n"/"m:n" kömpelö.
- pedagogy: s1 c "ei käy sellaisenaan" nojaa 1,3 %:n ylitykseen kahden merkitsevän numeron tiedoilla; s1:n teksti sulkee jo pois ensimmäisen yleisen virheen; s1 d rubriikki vaatii 0,6° vaakasuoran resultantin, jota piirros ei voi näyttää; s2 ja s3 samaa tyyppiä (linearisoi, sovita suora, lue kulmakerroin); ei heijastusta, diffraktiota, interferenssiä eikä Dopplerin ilmiötä (`docs/coverage/FY5.md` tarkistamatta); noin 64 pistettä 19 osassa on raskas moduulin loppuun.
- science: s1 c "noin 3,1 t" → 3,0 t (3058 kg); s3 c "vain 0,02 s" ei ole pieni $T^2$:ssa (0,019–0,034 s²); johtopäätöksen kantaa havaittu hajonta, ei 0,2 s:n arvio.

### Esimerkkikoe
- visual: fig-2 (Doppler-valintakuvaajat) aria-labeliin "kaaviomaisia"; fig-6 ja fig-8: sovitettu suora ulottuu viimeisen pisteen yli (katkoviiva tai maininta aria-labeliin); k3 a) Sijoitus ilman yksiköitä ketjussa (noudattaa ilmoitettua käytäntöä).
- pedagogy: k7 (Osa 3): koko mallin antaa tehtävänanto, osat b–e toistavat puolituksen; k6 b: "kuvaaja, jonka kulmakerroin on äänen nopeus" määrää kuvaajan suunnittelun; k6 d: kaksi epävarmuutta 4 p:ssä, tulkinta 1 p; k4 c: rubriikin lukupiste (0,10 m; 0,49 s²) mitta-alueen (0,30–1,30 m) ulkopuolella ja g-hyväksymisväli 9,5–10,2 m/s² laaja; k1 c D "pyrkivää matkustajaa" kömpelö suomi.
- science: k6 a 0,090 s kaksi merkitsevää numeroa, vastaus 333 m/s kolme, ei perustelua (yleisemmin vastausten merkitsevien numeroiden perustelu puuttuu k2 b:tä lukuun ottamatta); k6 b rubriikki: hyväksytyt (t, d)- ja (2d, t)-kuvaajat eivät anna kulmakerrointa nopeudeksi, eikä sanota menettääkö kohta 1. kriteerin; k1 d "2,4 on lähempänä lukua 1 kuin lukua 10" toimii vain koska $2{,}4<\sqrt{10}$ (käytä eksponenttia $\lg F\approx -6{,}6$).

## Havaintoja menetelmästä
- Raaka-auditointi tarvitsi täyden visual-paketin, vaikka PASS oli voimassa: `review_packet.py … --role visual` antaa tilan `none`. Paketit tehtiin ohjelmallisesti ohittamalla tilan valinta (ei skriptimuutosta); `--audit`-lippu visualille on ehdotus koordinaattorille (jaettu, ei tehty tässä).
- fi-easy-visuaalikatselmoija kirjoitti ensin raporttinsa fi-kansioon, ja fi-raportit puuttuivat sen jälkeen; fi-ajo uusittiin. Raportit ovat nyt kunkin kielen omilla nimillään.

## Kolme arvokkainta korjausta
1. Sovella s1 b pyöristys (väärä suunta; hyvä vastaus hylätään).
2. Esimerkkikoe k4 b: lineaarinen riippuvuus ≠ suora verrannollisuus (fysiikkavirhe mallivastauksessa).
3. fy5-9 `epavarmuus`-palaute (kolme kieltä) ja L3-03:n sotkeutunut lause (fi, fi-easy).

## Avoimet kohdat opettajalle (2.12.)
- Kaikki Minor-löydökset ja fi-easy-työmäärä (Major 6).
- Mahdolliset piirrokset: `heiluri` (nimiön paikka), `xt`, `energia`, `jousi`, `kuvaaja-k`, Sovella-kuvat 3 ja 5, koekuvat fig-2/6/8: kaikki uudet tai muutetut piirrokset odottavat opettajan hyväksyntää.
- Jaetut (ei tehdä tässä): sim-kokoruutupainike peittää lukeman, slider-nimiöiden korkeus, `\tfrac`-koko esimerkeissä.
