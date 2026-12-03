# FY1: laatuauditointi, kolmas otos (vain raportti), 2026-12-01

`/quality-audit` ilman `--fix`-valintaa kurssille FY1, kolmas otos. Tämä PR lisää vain tämän raportin ja katselmoijien raakaraportit
(`2026-12-01-FY1-quality-audit-3/`); sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Major-korjaukset tehdään erillisessä
PR 2:ssa (työjono 43; opettaja 2026-11-30 "Audit + fix all courses", 2026-12-01 "lisää työntekijöitä", "start new workers").
Aiemmat otokset: `2026-11-30-FY1-quality-audit.md` (fy1-2, fy1-5, fy1-7, Sovella, koe) ja `2026-12-01-FY1-quality-audit-2.md` (fy1-1, fy1-6, fy1-8).

## Otos
Tehtävänanto pyysi kolmea lukua, joita aiemmat otokset eivät kattaneet. FY1:ssä on kahdeksan lukua, ja kuusi niistä oli jo
auditoitu, joten katsomatta jäi vain **kaksi: fy1-3** (kurssin alkupuoli) ja **fy1-4** (keskikohta). Kolmatta, uutta lukua ei ole;
otos on siksi kaksi lukua. Kumpikin suomeksi, oppitunti ja tehtäväsarja; **fy1-4 lisäksi en- ja fi-easy-versiona**
(fi-easy myös NOTES.md §12:n mukaan). Kaikki kolme katselmoijaa tehtiin täysinä auditteina (voimassa olevia PASS-raportteja ei luotettu),
visual & editorial ensin. Sovella ja Esimerkkikoe olivat ensimmäisessä otoksessa eivätkä kuulu tähän.

| kohde | kieli | hash | visual | science | pedagogy |
|---|---|---|---|---|---|
| fy1-3 oppitunti | fi | `e33eeabe0760019d` | **FAIL** (1 Major, jaettu komponentti) | PASS | PASS, **2 Major** |
| fy1-3 tehtävät | fi | `4af0f192ef8ecb79` | **FAIL** (sama Major) | PASS | PASS, **2 Major** |
| fy1-4 oppitunti | fi | `93390456432de3c2` | PASS | PASS | PASS, **1 Major** |
| fy1-4 tehtävät | fi | `185e679af584e570` | PASS | PASS | PASS, **2 Major** |
| fy1-4 oppitunti | en | `0dca5b5e4df10101` | PASS | PASS | PASS, **2 Major** |
| fy1-4 tehtävät | en | `473bd73c289cfb43` | PASS | PASS | PASS, **1 Major** |
| fy1-4 oppitunti | fi-easy | `12818391684b0010` | PASS (1 Major "voi odottaa") | PASS | PASS, **2 Major** |
| fy1-4 tehtävät | fi-easy | `2d8ab788261cf4e2` | PASS | PASS | PASS, **2 Major** |

Raportin PASS/FAIL on katselmoijan oma verdikti; Major voi olla myös PASS-raportin "Findings"-osiossa. Audit-FAIL ei poista sisältöä
sivustolta eikä ole portin raportti. Jokaisen raportin sisältöhash oli alussa ja lopussa sama.

**Deterministinen tarkistus:** `round.py fy1-3,fy1-4 --lang fi`: fy1-3 ja fy1-4 `checks: ok` (myös `answer positions` menee läpi), kaikki
kolme katselmointia jo PASS nykyisillä hasheilla ("nothing to review"), siksi täydet audit-paketit pakotettiin skriptillä (ks. Menetelmä).

**Löydökset: Critical 0 · Major 13 erillistä (katselmoijan raporteittain 17) · Minor noin 80** (laskettu karkeasti raporteittain, ei yhdistetty).

### Pisteet (1–5)
| kohde | science (dim 1 / 6) | visual (kuvitus / typografia / suomi / saavutettavuus) | pedagogy |
|---|---|---|---|
| fy1-3 oppitunti fi | 5 / 5 | 4 / 5 / 4 / 4 | polku 5 · tutkimus 4 · muoto 4 · työmäärä 3 · suomi 5 · puhelin 5 |
| fy1-3 tehtävät fi | 4 / 5 | 4 / 5 / 4 / 4 | tasot 3 · vaihtelu 4 · palaute ja ratkaisut 4 · kattavuus 4 |
| fy1-4 oppitunti fi | 5 / 5 | 4 / 5 / 4 / 4 | 4 kaikissa |
| fy1-4 tehtävät fi | 5 / 5 | 4 / 4 / 4 / 4 | dim 4: 4, dim 5: 3, dim 6: 4 |
| fy1-4 oppitunti en | 4 / 5 | 4 / 4 / 4 / 4 | 4 kaikissa |
| fy1-4 tehtävät en | 4 / 4 | 4 / 4 / 4 / 4 | 4 kaikissa |
| fy1-4 oppitunti fi-easy | 4 / 5 | 4 / 5 / 4 / 4 | 4 kaikissa |
| fy1-4 tehtävät fi-easy | 4 / 4 | 4 / 5 / 4 / 4 | 4 kaikissa (dim 4: 4) |

Pedagogy-raporttien ulottuvuuksien nimet vaihtelevat; tarkat pisteet ovat raakaraporttien `## Scores`-osioissa. Ulottuvuuksia 7–10 ei pisteytetty
muuten kuin visual-katselmoijan neljällä pisteellä.

Rajoitukset, jotka katselmoijat itse mainitsivat: visual ei avannut kaikkia kaappauksia täysikokoisina (esim. fy1-3:n Ennusta-, Tarkista- ja
exit-ticket-kaappaukset ja useimmat taso 2–3 -tehtävien kaappaukset vain kontaktilehdiltä; fy1-4:n inquiry-vaiheet 390 px:llä); fi-easy-tehtäväsarjalla ei
ole omaa kaappauskansiota, vaan se arvioitiin oppitunnin `open-exercises-*`-kaappauksista; pedagogy-katselmoijat eivät ajaneet simulaatiota
selaimessa (fy1-3:n pedagogy ei avannut myöskään muita kuin yhden sim- ja yhden tehtäväkaappauksen); en-tehtäväpaketin "exercise brief" -lohko oli tyhjä
(sama generaattorivika kuin edellisessä otoksessa, jaettu skripti).

## Critical
Ei yhtään.

## Major
Yhdistetty; "(fi, en, fi-easy)" = sama sisältö useammassa kielessä, korjaus fi:ssä ja carry. **[PR 2]** = korjataan PR 2:ssa;
**[opettaja]** = vaatii jaetun muutoksen, uuden piirroksen tai päätöksen.

### fy1-3
1. **pred-2 paljastaa vastauksensa** (pedagogy, lesson). `inquiry.json` `pred-2`: kysymys antaa systemaattisen virheen (+0,30 s) ja oikea
   vaihtoehto toistaa "noin 0,30 s yläpuolelle" selityksineen; se on pisin ja täsmällisin vaihtoehto. Ennuste on heikompi kuin pred-1.
   Ehdotus: vaihtoehdot ilman lukua ("ylös, alas, nollaan"), syy vain palautteeseen. **[PR 2]**
2. **"Kaava: Keskiarvo ja virhearvio" kantaa kuusi asiaa yhdessä lohkossa** (pedagogy, lesson). `lesson.md`: keskiarvo, vaihteluvälin
   puolikas, pyöristyssääntö, asteikon lukema d/2, erotuskyky vs. epävarmuus, suhteellinen epävarmuus, systemaattisen virheen korjaus; yksi
   pysähdy-tarkistus, pyöristystä ei harjoiteta ennen esimerkkiä. Ehdotus: `###`-alaotsikot (Virhearvio, Pyöristys, Lukeman epävarmuus,
   Suhteellinen epävarmuus, Systemaattisen virheen korjaus). **[PR 2, alaotsikot; uutta pysähdy-kohtaa ei lisätä]**
3. **L2-09 (CERN/OPERA) on tason 3 tehtävä tasolla 2** (pedagogy, tehtävät). Nelikohtainen kirjoitettava tehtävä (a–d, essee) ja yksi
   automaattisesti tarkistettu luku (osa b). Ehdotus: siirto tasolle 3 (id säilyy) tai kohdat a–c. **[PR 2]**
4. **Taso 3 on ohut ja kaksi sen tehtävää on yksivaiheisia** (pedagogy, tehtävät). L3-01 = kahden viiveen etumerkillinen summa, L3-03 =
   keskiarvo miinus vertailuarvo (toistaa oppitunnin kaavan). Ehdotus: tee monivaiheisiksi (esim. L3-03: yksikkösekoitus, epävarmuus,
   "ylittääkö poikkeama hajonnan?") tai siirrä tasolle 2. **[PR 2, vain tekstillä ja data-arvoilla; uusia tehtäviä ei lisätä]**
5. **Tehtäväkortin laajennuspainike peittää tehtävätekstin ensimmäisen rivin lopun** (visual, lesson ja tehtävät; verdikti FAIL).
   3-2 "antaa", 3-7 "ja", 3-20 "viivaimella", 3-21 "cm.", 390 px:llä 3-6 "esimerkki". Ehdotus: oikea täyte ensimmäisille riveille
   tehtäväkortin jaetussa CSS:ssä. Sama löydös näkyi fy1-1:n, fy1-6:n ja fy1-4:n en-raportissa Minorina. **[opettaja]** (jaettu `site.css`)

### fy1-4
6. **koe-1 ja koe-2: d on neliökeskiarvo, jota silmä ei laske; "yhtä monta pistettä molemmin puolin" ei kytkeydy d:hen** (pedagogy fi;
   science: sim-lukema "keskimääräinen poikkeama" on RMS, kaikissa kielissä Minor). `inquiry.json` koe-1/koe-2: tavoite "sovita suora" muuttuu luvun
   minimoinniksi, vain koe-3:ssa on "näytä paras suora". Ehdotus: yksi virke koe-1:een tai johtopäätökseen: laske pisteet suoran ylä- ja alapuolella pienimmällä d:llä.
   **[PR 2, vain tekstiosat; simulaatiota ei muuteta]**
7. **L3-05: menetelmää ei opeteta, suorat kulkevat mittapisteiden kautta** (pedagogy fi ja en, tehtävät). `exercises.json` fy1-4-L3-05:
   jyrkin ja loivin suora kulkevat mittapisteiden kautta, mitä oppitunti kieltää ("pisteet luetaan sovitetulta suoralta"); "virhe" on
   kokonaishaarukan ja puolikkaan valintaa (konventio). Ehdotus: muotoile neutraaliksi vertailuksi, pudota "etsi virhe". **[PR 2]**
8. **L2-02: sama data kuin ennuste-1, ratkaisu lukee mittapisteen suoran pisteenä, toleranssi ei vastaa ratkaisun hyväksymää väliä**
   (pedagogy fi ja fi-easy, tehtävät). Kuusi pistettä on ennuste-1:n datasta; ratkaisu lukee pisteen (6 s; 2,9 m) suoralta ja saa k = 0,4833, kun oppitunnin sovitus
   k = 0,5 antaa 4,0 m; vastaus 3,9 m ±2 % (fi-easy-raportin mukaan 3,82–3,98 m), ratkaisu sanoo "3,6…4,2 m kelpaa". Ehdotus: uudet luvut ja luku suoralta;
   toleranssi ja ratkaisun väli yhteen. **[PR 2]**
9. **L2-09: malli vedetään mittapisteen kautta tai "ohut käyrä pisteiden kautta"** (pedagogy fi-easy ja en, tehtävät). fi-easy `solutions.md`
   L2-09 Mallivastaus c) ja Periaate: suora kulkee mitatun pisteen (6 h; 7,2 °C) kautta ja kulmakerroin kahdesta mittapisteestä, eli juuri se virhe,
   jonka Yleinen virhekäsitys nimeää; en-mallivastaus a) sallii "thin curve … through them". Ehdotus: sovita suora jaksolle 6–12 h, lue kaksi kaukaista pistettä
   suoralta, "suoran ei tarvitse osua pisteeseen"; "trendiviiva sovitetaan silmällä, ei käyrää jokaisen pisteen läpi". Fi-versiossa tarkistetaan sama kohta. **[PR 2, carry en ja fi-easy]**
10. **fi-easy: "Lineaarinen malli" -kappale on sanamuuri ja vaikeita sanoja on selittämättä** (pedagogy fi-easy Major; visual fi-easy Major "voi odottaa").
    `lesson.md` Lineaarinen malli, 1.–2. kappale: noin 110–140 sanaa, neljä mallityyppiä; "kvantitatiivinen", "origo", "systemaattisesti", "kaareutua", "kumoavat"
    selittämättä. NOTES §12.3. Ehdotus: jaa kolmeen kappaleeseen; "kvantitatiivinen eli lukuarvoja antava", "origo eli piste (0; 0)", "kaareutua eli taipua käyräksi". **[PR 2]**
11. **fi-easy: suoran asettamista silmällä ei näytetä** (pedagogy fi-easy). Esimerkki antaa suoran valmiina piirrettynä; teoria sanoo "keskeltä", mutta ei kerro,
    miten viivain asetetaan (suora pisteiden keskeltä, yhtä paljon ylä- ja alapuolella). Ehdotus: yksi virke tai vaihe ennen A:n ja B:n lukemista. **[PR 2]**
12. **en: tulosten esittäminen kuvaajana (slotin tavoite) on ohut** (pedagogy en, lesson). Akselit, yksiköt ja tasainen asteikko mainitaan kerran; mikään aktiviteetti ei pyydä
    arvioimaan asteikkoa tai huomaamaan huonosti piirretty kuvaaja. Ehdotus: yksi etsi-virhe-kohta. **[PR 2 vain, jos ratkeaa nykyisten kohtien sanamuodoilla; muuten opettaja]**
    Uusi tehtävä tai kuva ei kuulu PR 2:een.
13. **en (fi, fi-easy sama sisältö): `johtopaatos`-kriteerit eivät kata koe-3:a** (pedagogy en, lesson). Johtopäätös kattaa koe-1:n ja koe-2:n, vaikka `after` luettelee koe-3:n;
    kolmas oppimistavoite (tunnista, milloin suora ei sovi) arvioidaan vain suljetun "Lisää tutkittavaa" -osion valinnalla. Ehdotus: kriteeri systemaattisesta poikkeamasta
    (ylös päissä, alas keskellä). **[PR 2, carry kaikille kielille]**

Muut Majorit: ei. Science-katselmoijat eivät löytäneet yhtään Major- tai Critical-löydöstä kahdeksasta raportistaan; kaikki numeeriset vastaukset laskettiin uudelleen
(fy1-3: 21 tehtävän vastausta ja oppitunnin luvut; fy1-4: 18–20 per kieli) eikä yksikään ollut väärin.

## Minor (yhteenveto; yksityiskohdat ja todisteet raakaraporteissa)
Minor-löydökset eivät kuulu PR 2:een, paitsi objektiivisesti virheelliset sanat, jos ne osuvat samaan tiedostoon korjatun Majorin kanssa. Pääteemat:
- **Tiede (sanamuoto):** fy1-3 lesson.md:124 "Virhearvio eli mittausepävarmuus" (puolikas haarukka) vs. seuraava kappale; `lesson-answers.py:38` laskee luvun, jota ei ole tekstissä;
  pred-1/exp-1 "kumoavat toisensa" vs. teorian "osin"; L2-08 "yli viisinkertainen" (täysi haarukka vs. puolikas); L3-03 0,6 mm työntömitan nollavirhe "uskottava"; L1-02 päätelmä yhdestä lukemasta.
  fy1-4: d on RMS mutta nimetty "keskimääräiseksi poikkeamaksi" (fi, en, fi-easy; sim-nimiö); lesson.md:235 pysähdy "x = 2…10" ilman suureen nimeä; tarkistus-3-mallivastaus ja L3-03 "virhe" vs. "(suhteellinen) epävarmuus";
  `inquiry.json:94` väärän vaihtoehdon palaute "noin 63 g" vs. 61 g muualla; L3-04 "kimmoisen alueensa yli" (FY-kurssin ulkopuolella, oikein); L2-09 tuntihavainnot vs. kahden tunnin taulukko; L2-07 m = kV mutta nollasta poikkeava vakiotermi;
  en: lesson.md:303 "kulmakerroin on tiheys" vain yhdelle aineelle, simulaatio näyttää desimaalipilkun englanniksi (jaettu koodi: opettaja).
- **Kuvat ja kaavat:** fy1-3 avauskuvan sekuntikellon osoittimet leikkautuvat kehyksen alareunaan, kuvanimiöt noin 9–10 px 390 px:llä, simulaation Käynnistä/Alusta koskettaa canvasia;
  fy1-4 fig-4 (vedenkeitin) x-akselin tunnisteet 2, 2,5, 3 ahtaalla, fig-5 (pyöräilijä) P₂ osuu suoraan, scatter-pointsin kuvaus vs. akseli (4,5 m vs. 4); tehtävien taulukkojen otsikot kapeissa sarakkeissa;
  usean rivin Kaava-lohkot eivät jaa yhtä =-saraketta (en); väärin valittu vaihtoehto säilyttää vihreän reunan punaisen palautteen kanssa (en); `\textsf{l}` muistuttaa luvun 1 vieressä (en).
- **Typografia ja yksiköt:** "noin 2,5 minuutin", "yhden asteen", "30 minuuttia" jne. ilman LaTeXia (fy1-4 Tulos/Järkevyys, tehtävien ratkaisut); fy1-3 3-18:n a)–d)-osat yhtenä kappaleena, yksi syöttökentän "µm" ilman LaTeXia, 3-21:n Annettu-rivit ilman yksiköitä; yksi fy1-3-kappale noin 125 sanaa.
- **Pedagogia:** fy1-3 työmäärä korkea yhdelle tunnille; exp-1:n oikea vaihtoehto sotkuinen; LIGO-kuva koristeellinen; L1-03:n toleranssi ±0,15 s arvolle 0,35 s liian väljä; L2-01 4,83 % vs. "yksi tai kaksi merkitsevää numeroa"; L2-06 ja L2-09 arvostelevat vain luvun.
  fy1-4: Pysähdy 2:n x nimeämättä; ennuste-1 ei ole kumottavissa simulaatiolla (en: "murtoviiva"-vaihtoehto); esimerkin piste A (0 min; 20 °C) tekee b:stä triviaalin; check-c2 ja tarkistus-2 toistavat ennuste-1:n; L1-09 on tasoltaan 2; L2-09 neljä osaa yhdellä tarkistuksella;
  hahmotellut kuvaajatehtävät (L2-05…07, L3-04) tarkistavat vain luvun; L3-03 ja L3-05 vaativat fi-easyssä oppimatonta "kulmakertoimen epävarmuutta"; "Syy on se, että…" toistuu lähes jokaisessa fi-easy-vastauksessa; hero-kuva ennakoi suoran.

## Mikä piti (ei löydöstä)
Science-katselmoijat laskivat kaikki numeeriset vastaukset uudelleen itsenäisillä skripteillä; ei virheitä. Kuvat, jotka väittävät olevansa mittakaavassa, ovat mittakaavassa (tarkistettu SVG-koordinaateista); simulaation d ja paras suora vastaavat
oppitunnin mallia. Ennusteiden ja tarkistusten monivalinnoilla on tasan yksi oikea vastaus, ja väärien palaute nimeää oikean syyn. Staged-esimerkki, exit ticket ja kokeiden lukitut muuttujat pitivät. Visual: KaTeX, rivitetyt ketjut ja
pilkkudesimaalit renderöityvät puhtaasti; ei vaakasuuntaista ylivuotoa; ei leikkautuneita kaavoja.

## Kolme arvokkainta korjausta
1. fy1-4: L2-02:n, L2-09:n ja L3-05:n ratkaisujen ristiriidat oppitunnin sääntöön "suora ei kulje mittapisteen kautta" (Major 7–9): oikea vastaus voi nyt tulla hylätyksi (L2-02) ja ratkaisu opettaa vastaan.
2. fy1-3: pred-2:n vastauksen paljastus ja Kaava-lohkon jako (Major 1–2) sekä L2-09:n ja L3-01/L3-03:n tasot (Major 3–4).
3. fy1-4: koe-1/koe-2:n d ↔ "yhtä monta pistettä" (Major 6), koe-3:n kriteeri (Major 13) ja fi-easy-selitykset (Major 10–11).

## Ehdotuksia (ei toteutettu)
Tehtäväkortin laajennuspainikkeen peitto (Major 5) on nyt toistunut fy1-1:ssä, fy1-3:ssa, fy1-4:ssä ja fy1-6:ssa: korjaus kuuluu jaettuun `site.css`:ään (opettaja).
Toistuva löydös kaikissa kolmessa FY1-otoksessa: tehtäväsarjat toistavat oppitunnin datan tai esimerkin (fy1-4 L2-02) ja ratkaisun sanamuoto on ristiriidassa oppitunnin säännön kanssa; ehdotan
`EDITORIAL_QUALITY_STANDARD.md`:iin tarkistusta "tehtävän ratkaisu ei saa rikkoa luvun nimeämää virhekäsitystä", mutta en pakota sitä.

## Menetelmä (koordinaattorille)
- `round.py fy1-3,fy1-4 --lang fi`: molemmat `checks: ok`, kaikki katselmoinnit jo PASS ("nothing to review"). Kaappaukset `screenshot.py <id> --if-stale` (fy1-4 myös `--lang en` ja `--lang fi-easy`).
  Täydet audit-paketit pakotettiin scratch-skriptillä (`review_packet.scope` korvattu täydellä tilalla; ei commitattu): `packet(..., audit=True)` science- ja pedagogy-oppitunneille, `exercise_packet` ja `visual_packet` pakotettuina täysiksi.
  Raporttipolku ohjattiin agentin promptissa kansioon `2026-12-01-FY1-quality-audit-3/` (nimi `<kieli>-<id>[-ex]-audit-<rooli>.md`); mihinkään `review/`-kansioon ei kirjoitettu.
- Yksi agentti ajoi sekä oppitunnin että tehtäväsarjan kullekin rooli × luku × kieli -yhdistelmälle (12 ajoa; visual & editorial ensin, sitten science ja pedagogy; fi-easy-pedagogy ja -science aloitettiin heti kun saman version visual oli valmis).
  Mallit: visual ja pedagogy Sonnet, science Opus (medium).
- Kulutus (subagenttien raportoima): visual 4 ajoa noin 0,37 M; pedagogy 4 ajoa noin 0,46 M; science 4 ajoa noin 0,68 M; yhteensä noin 1,5 M tokenia.
- Huomio: yhteisessä scratchpadissa oli satunnainen `re.py`, joka varjosti stdlibin ja häiritsi kahta agenttia; poistettu.
- Avoimet PR:t tarkistettu 2026-12-01: yksikään avoin PR ei muuta fy1-3:a eikä fy1-4:ää (#987 koskee fy1-6:ta ja fy1-8:aa). PR 2:ssa tarkistetaan uudelleen. `main`-CI oli ajossa tarkistushetkellä.
