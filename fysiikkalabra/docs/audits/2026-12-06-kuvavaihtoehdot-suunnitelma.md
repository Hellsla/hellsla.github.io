# Kuvavaihtoehdot monivalintoihin: suunnitelma (työjono 61.0)

Opettaja 2026-12-06 (kuvakaappaus luvun *Ympyräliike*-ennusteesta "naru katkeaa", jossa vaihtoehdot a–d ovat pieniä
kuvia): **"Haluan näitä kuvia kaikkialle mihin sopii"**. Tämä tiedosto on suunnitelma; se ei muuta sisältöä.
Toteutus alkaa vasta, kun opettaja on vastannut kohdan 7 kysymyksiin.

## 1. Nykytila

**Missä kuvavaihtoehtoja on nyt: 22 tehtävässä.**

| Paikka | Määrä | Tehtävät |
|---|---|---|
| `inquiry.json`, `layout: "figures"` | 8 / 909 monivalintaa | fy4-4 `valitse`, fy4-5 `hissi`, fy4-6 `valitse`, fy4-14 `valitse`, fy5-4 `valitse` (Esimerkit); fy5-3 `ennuste-1` (Ennusta); fy6-1 `check-3`, fy6-15 `tarkistus-2` (Testaa ja arvioi) |
| Tehtäväpankki `exercises.json` (vaihtoehdolla `figure`) | 14 / 308 | fy1-5-L2-08, fy3-1-L1-09, fy3-9-L2-08, fy4-1-L1-09, fy4-5-L1-09, fy4-12-L2-08, fy5-4-L2-08, fy5-7-L1-09, fy6-3-L1-09, fy6-11-L2-08, fy7-2-L2-08, fy7-7-L1-09, fy8-2-L2-08, fy8-9-L1-09 |
| Esimerkkikokeet `koe/tasks.json` | 0 / 80 | `options` on tekstilista; 13 tehtävässä on kuva tehtävänannossa, ei vaihtoehdoissa |

Lisäksi 25 monivalinnassa on yksi kuva tehtävänannossa (`figure` tehtävän tasolla); ne eivät ole kuvavaihtoehtoja.

**Miten se toteutuu (kaikki jaettua koodia, valmiina):**
- `scripts/inquiry.py`: `layout` saa arvot `list`, `models`, `figures`; `figures` vaatii kuvan jokaiselle
  vaihtoehdolle (rivit 107 ja 119); `choice_html` kirjoittaa `<fieldset class="choice figures">`. Vaihtoehdon teksti
  säilyy kuvan vieressä, ja palaute, lukitus ja `reveal` toimivat kuten tekstivaihtoehdoissa.
- `scripts/build.py` `exercise_choice`: tehtäväpankin monivalinta saa asettelun `figures` itsestään, kun yhdelläkin
  vaihtoehdolla on `figure`.
- `templates/site.css` rivit 880–882: ruudukko `repeat(auto-fit, minmax(15rem, 1fr))`. Lukupalstassa (38 rem) kuvat
  ovat 2 × 2, puhelimessa (360 px) allekkain yhdessä sarakkeessa.
- Kuvat piirtää luvun oma `lessons/<KURSSI>/<id>/figures.py` (`figlib.Fig`), tavallisesti yksi parametroitu funktio
  (fy5-3: `_option(fid, label, kind)`) ja neljä nimeä `opt-…` `FIGURES`-sanakirjassa; `REUSE` kertoo jokaisesta
  "safe: one option …, no verdict". Tehtävä viittaa kuvaan tunnisteella (`"figure": "fy5-3/opt-tangent"`), ei koskaan
  liitetyllä SVG:llä. Käännösten kuvatekstit ovat `content/<kieli>/…/figures.json`:ssa.
- Tarkistukset: `lint_lesson.py` (tunniste on olemassa), `test_inquiry.py`, `check_layout.py` kahdeksalla leveydellä
  palaute auki, `test_notation.py` (kuvien merkinnät).

## 2. Mihin kuvavaihtoehdot sopivat

**Aineisto:** 129 `inquiry.json`-tiedostoa (FY1–FY8 113, FY9-yksiköt 16) ja 113 tehtäväpankkia, suomenkieliset:
909 + 308 monivalintaa, lisäksi 80 kokeiden monivalintaa. Yhteensä 1 297.

**Menetelmä ja sen raja:** avainsanaluokittelu tehtävänannosta ja vaihtoehdoista (suunta, kuvaaja, kytkentä, rata,
vektori), tarkistettu noin 60 tehtävän otoksella. Luvut ovat arvio, eivät tehtävälista: otoksessa A-luokan
ehdokkaista noin 70 % ja B-luokan noin 40 % sopi oikeasti, ja "sanalliseksi" luokitelluista noin joka kahdeskymmenes
olisi sopinut. Jokaisen kurssin PR alkaa siksi sillä, että tekijä lukee kurssin kaikki monivalinnat ja kirjoittaa
tarkan listan PR:n kuvaukseen ennen yhtään kuvaa.

**Sopii**, kun kaikki kolme täyttyvät:
1. vaihtoehdot eroavat toisistaan jollakin, minkä voi piirtää: suunta (voima, kenttä, nopeus), kuvaajan muoto,
   vektorin pituus tai suunta, kytkentä, rata tai säteen kulku, tilanne;
2. jokainen vaihtoehto saa eri kuvan (kaksi vaihtoehtoa "ylös, koska …" eri perusteluin eivät sovi: kuva olisi sama);
3. kuva ei kerro oikeaa vastausta eikä korvaa tehtävän ajattelua (tehtävä, jossa pitää *lukea* annettua kuvaajaa tai
   etsiä virhe annetusta kuviosta, pidetään tekstinä).

**Ei sovi:** laskennalliset (vaihtoehdot lukuarvoja, noin 86), syyn tai selityksen valinta ("miksi", "mikä väite on
oikein", noin 1 000), `layout: "models"` (28, kilpailevat selitykset), tosi–epätosi ja järjestystehtävät.

**Ehdokkaat kursseittain** (A + B = avainsanaluokittelun ehdokkaat; arvio = todennäköisesti sopivat):

| Kurssi | Monivalintoja (luku + pankki) | Jo kuvina | Ehdokkaita A + B | Arvio | Tyypillinen sisältö |
|---|---|---|---|---|---|
| FY1 | 67 + 21 | 1 | 1 + 11 | 6–9 | kuvaajat: sovitussuora, murtoviiva, origon kautta |
| FY2 | 62 + 22 | 0 | 0 | 0–2 | ei juuri piirrettävää |
| FY3 | 116 + 46 | 2 | 0 + 4 | 2–4 | lämpötilan kuvaaja ajan funktiona |
| FY4 | 114 + 45 | 7 | 7 + 17 | 11–15 | voiman suunta, (t, x)- ja (t, v)-kuvaajat, voimakuviot |
| FY5 | 100 + 52 | 4 | 8 + 8 | 8–11 | ympyräliikkeen voimat, momentti, heijastuminen |
| FY6 | 87 + 45 | 4 | 5 + 5 | 5–7 | kytkennät, kentän ja voiman suunta |
| FY7 | 89 + 34 | 2 | 11 + 10 | 10–14 | magneettikenttä ja voima, taittuminen, sateenkaari |
| FY8 | 90 + 43 | 2 | 0 + 2 | 1–3 | LEDin ominaiskäyrä |
| FY9-yksiköt | 184 + 0 | 0 | 2 + 21 | 8–12 | kertaus samoista aiheista |
| **Yhteensä** | **909 + 308** | **22** | **34 + 78** | **noin 50–75** | |

**Lukuittain (A + B; "on" = jo kuvina):**
- FY1: fy1-3 0+1, fy1-4 1+6, fy1-5 0+2 (on 1), fy1-6 0+1, fy1-7 0+1
- FY3: fy3-1 (on 1), fy3-5 0+1, fy3-6 0+1, fy3-9 0+2 (on 1)
- FY4: fy4-1 2+1 (on 1), fy4-2 1+1, fy4-3 0+2, fy4-4 1+2 (on 1), fy4-5 0+2 (on 2), fy4-6 2+0 (on 1), fy4-7 0+2,
  fy4-8 0+2, fy4-12 (on 1), fy4-13 0+1, fy4-14 1+3 (on 1), fy4-16 0+1
- FY5: fy5-1 1+1, fy5-3 0+1 (on 1), fy5-4 2+2 (on 2), fy5-6 1+0, fy5-7 (on 1), fy5-8 1+0, fy5-9 1+0, fy5-10 0+1,
  fy5-11 1+2, fy5-12 1+0, fy5-14 0+1
- FY6: fy6-1 (on 1), fy6-2 0+1, fy6-3 (on 1), fy6-4 0+2, fy6-6 0+1, fy6-8 1+1, fy6-9 1+0, fy6-11 2+0 (on 1),
  fy6-12 1+0, fy6-15 (on 1)
- FY7: fy7-1 3+0, fy7-2 0+1 (on 1), fy7-3 1+2, fy7-4 2+2, fy7-6 1+0, fy7-7 0+1 (on 1), fy7-10 2+2, fy7-11 2+0,
  fy7-12 0+1, fy7-15 0+1
- FY8: fy8-2 (on 1), fy8-6 0+2, fy8-9 (on 1)
- FY9: fy9-kaasut 0+1, fy9-koe 0+3, fy9-kokeellisuus 0+1, fy9-lampo 0+1, fy9-liike 0+3, fy9-magnetismi-valo 0+2,
  fy9-mittaaminen 0+3, fy9-sahkokentta 1+1, fy9-sailymislait 0+1, fy9-tasavirta 0+2, fy9-voimat 1+0,
  fy9-ympyraliike 0+3

Vaiheittain ehdokkaat ovat: Ennusta 32, Testaa ja arvioi 19, Esimerkit 19, Pohdinta 11, tehtäväpankki 23, muut 8.

**Työmäärä:** yksi tehtävä = yksi parametroitu piirtofunktio ja 3–4 kuvaa, kuvatekstit kolmella kielellä, kaksi
riviä `inquiry.json`:iin tai `exercises.json`:iin kolmessa kielessä. Koko työ on noin 50–75 tehtävää eli 180–270
pientä kuvaa. Tokenikulutusta ei ole mitattu; pilotti mittaa sen (`usage.py`), ja loput kurssit arvioidaan siitä.

## 3. Kuvien tuotanto

1. **Ensin haku:** `python scripts/figcat.py find …`. Olemassa olevaa kuvaa käytetään vain, jos sen `reuse` on
   "safe"; "reveals: …" -kuva ei kelpaa vaihtoehdoksi.
2. **Piirto luvun omaan `figures.py`:hyn** fy5-3:n mallilla: yksi `_option(fid, label, kind)`, nimet `opt-<mikä>` (tehtäväpankissa `pick-<mikä>`),
   jokaiselle rivi `REUSE`-sanakirjaan ("safe: one option of …, no verdict"). Kuvaajat `figlib`in `Axes`-luokalla,
   samat akselit ja mittakaava kaikissa vaihtoehdoissa. Tehtäväpankin kuvat samaan tiedostoon.
3. **Sama pohja, yksi ero.** Vaihtoehdot eroavat vain kysytyssä asiassa (nuolen suunta, käyrän muoto), jotta
   koko, väri tai asettelu ei vihjaa vastausta. Oikea vaihtoehto ei ole huolellisemmin piirretty.
4. **Paletti ja merkinnät:** kuvapaletti (NOTES.md §3), väri ei koskaan yksin (katkoviiva, nuolenkärki, tunnus),
   jokainen merkintä LaTeXina (`foreignObject`), vektorit yläviivalla, suureet mittakaavassa. Kuva näkyy noin
   240 px leveänä, joten merkintöjä on vähän ja ne ovat riittävän suuria (11 px:n sääntö, `check_layout.py`).
5. **Kuvateksti (`label`)** sanoo, mitä on piirretty, ei koskaan sitä, onko vaihtoehto oikea. en ja fi-easy:
   `figures.json`.
6. **Vaihtoehdon teksti ei muutu.** Kuva tulee tekstin viereen; näin tekstihyväksyntää ei tarvita, ja ruudunlukija
   ja ääneenluku toimivat kuten ennen.
7. **Ei oikeita ihmisiä, ei valokuvia;** hahmot kaavamaisia kuten nykyisissä kuvissa.
8. **Ennusteen sitoutuminen säilyy:** `reveal`, `justify` ja palautteet ennallaan; mikään ei avaudu aiemmin.

## 4. Katselmointiportti

- Jokainen uusi kuva on uusi piirros: pysyvä hyväksyntä A ei kata sitä. PR:n kuvaus näyttää jokaisen tehtävän
  ennen ja jälkeen (360 px ja 1280 px, palaute kiinni ja auki). Koordinaattori kokoaa kuvat B-näkymään, opettaja
  hyväksyy numeroittain, ja tekijä kirjaa `python scripts/reviews.py approve-figures <id>` lähteenä B-rivi.
- Opettajan hyväksymä kuva ja tehtävä, joka saa sen `figure`-avaimella, on luokka `teacher-figure`
  (`reviews.py`: kaikille kolmelle katselmoijalle `none`); luvun ja tehtäväpankin PASS siirtyy `carry.tsv`:hen, ja
  `verify` johtaa sen uudelleen CI:ssä. Asettelun tarkistaa `check_layout.py`. Käännösten kuvatekstit kuuluvat
  A1:een.
- Jos `reviews.py scope` antaa jollekin luvulle muuta kuin `none` (esimerkiksi tekstiä jouduttiin muuttamaan),
  se luku käy tavallisen portin: `round.py`, vain tarvittavat katselmoijat, **enintään kolme kierrosta**, sitten
  pysähdys ja raportti. Vain Blocking- ja Major-löydökset korjataan; Polish kirjataan PR:ään.
- Ennen kuvien näyttämistä opettajalle: `check_lesson.py <id>` läpi (360 px, kaikki auki). Hylätty kuva piirretään
  uudelleen ja näytetään uudelleen; mitään ei yhdistetä ennen kuin B-rivi on `main`issa.

## 5. PR-jako

Yksi kurssi kerrallaan, yksi tekijä (Sonnet) ja yksi PR per kurssi; kurssin omat tiedostot (`content/*/<KURSSI>/`,
`lessons/<KURSSI>/`), joten eri kurssit saavat kulkea rinnakkain säännön 3 rajoissa. Samaa kurssia muokkaavat muut
jonon työt (46, 50.3–50.10, 53.x, 57, 58.x) kulkevat peräkkäin tämän kanssa.

| Kohta | Sisältö | Arvio |
|---|---|---|
| 61.1 | **Pilotti FY1** (ehdotus, kysymys 1): tarkka lista, kuvat, kolme kieltä, mittaus (tokenit, puhelinnäkymä) | 6–9 tehtävää |
| 61.2 | Arvio pilotista: valintakriteerit, puhelinasettelu (kysymys 3), kulutus; suunnitelman tarkennus (md) | – |
| 61.3 | FY4 | 11–15 |
| 61.4 | FY7 | 10–14 |
| 61.5 | FY5 | 8–11 |
| 61.6 | FY6 | 5–7 |
| 61.7 | FY3, FY8 ja FY2 (pienet, kolme omaa PR:ää) | 3–9 yhteensä |
| 61.8 | FY9-yksiköt, vain opettajan erillisellä sanalla (kysymys 4) | 8–12 |

Jokaisessa PR:ssä: (1) tekijä lukee kurssin kaikki monivalinnat ja listaa sopivat perusteluineen; (2) piirtää;
(3) `check_lesson.py`; (4) kuvat PR:n kuvaukseen ja B-näkymään; (5) hyväksynnän jälkeen `approve-figures`,
`round.py --finish`, CI vihreäksi; (6) koordinaattori yhdistää opettajan luvalla.

## 6. Jaetut muutokset, käyttöliittymätekstit ja uudelleenkäyttö

- **Pilotti ei tarvitse jaettua muutosta.** Komponentti, CSS, tarkistukset ja hyväksyntäluokka ovat olemassa.
- **Uusia käyttöliittymätekstejä ei tarvita** eikä lisätä. Kuvatekstit ja mahdolliset "Kuvaaja A" -tunnukset ovat
  sisältöä, eivät käyttöliittymää.
- **Mahdolliset jaetut muutokset, vain opettajan päätöksellä, kukin yksin ja ensin:**
  - a) puhelinasettelu 2 × 2 (`templates/site.css`), jos neljä kuvaa allekkain on pilotissa liian pitkä (kysymys 3);
  - b) kokeiden vaihtoehtokuvat (`scripts/practice.py`: `options` hyväksyy nyt vain tekstin; myös tulostus ja
    koetila; kysymys 5);
  - c) pieni tarkistus `lint_lesson.py`:hyn: vaihtoehtokuvan `REUSE` on "safe" ja vaihtoehtojen kuvat ovat keskenään
    eri piirroksia. Ei muuta sivua; suositellaan pilotin jälkeen.
- **Uudelleenkäytettävää:** fy5-3:n `_option`-malli; 22 valmiin tehtävän piirtofunktiot (voimakuviot fy4-4…fy4-6,
  kuvaajat fy1-5, fy4-1 ja fy6-3; tehtäväpankissa nimet `pick-…`); `figlib.Axes`; `figcat.py find`; `reviews.py approve-figures`;
  `/figure-fixes`-komennon ennen–jälkeen-näkymä.

## 7. Kysymykset opettajalle

1. **Pilottikurssi.**
   a) **FY1 (suositus):** 8 lukua, 6–9 tehtävää, lähes kaikki kuvaajia, joten yksi piirtomalli riittää.
   b) FY4: eniten ehdokkaita ja monipuolisin (suunnat, voimakuviot, kuvaajat), mutta kaksinkertainen työ pilotiksi.
2. **Laajuus: mitkä tehtävät.**
   a) **Luvun monivalinnat ja tehtäväpankki (suositus);** kokeet ja FY9 erikseen (kysymykset 4 ja 5).
   b) Vain luvun Ennusta-vaihe (32 ehdokasta), kuten kuvakaappauksessa.
3. **Puhelinnäkymä (360 px).** Nyt kuvat ovat allekkain, neljä kuvaa on noin kolme ruudullista.
   a) **Pidetään nykyinen pilotissa ja päätetään pilotin kuvista (suositus).**
   b) Tehdään heti jaettu muutos 2 × 2 puhelimessa (kuvat noin 160 px, merkinnät pienenevät).
4. **FY9-yksiköt** (8–12 tehtävää; fi täysi katselmointi, en ja fi-easy kevyt).
   a) **Viimeisenä, erillisellä sanallasi FY1–FY8:n jälkeen (suositus).**
   b) Ei lainkaan.
   c) Heti oman kurssinsa tavoin.
5. **Esimerkkikokeet** (80 monivalintaa; vaatii jaetun muutoksen `practice.py`:hyn).
   a) **Ei nyt; kirjataan muistiin kohtaan 49 (suositus).**
   b) Otetaan mukaan omana jaettuna PR:nään FY1–FY8:n jälkeen.
6. **Painosmalli 2027 (kohta 45, B 229):** jäädytys koskee vihkon kuvia, ei tehtäviä. Kuuluvatko luvun
   Ennusta- ja Testaa ja arvioi -monivalinnat vihkoon?
   a) **Eivät kuulu: kuvavaihtoehdot saa lisätä jäädytyksestä riippumatta (suositus, jos vihko ei näytä niitä).**
   b) Kuuluvat: luvun monivalintojen kuvat tehdään ennen kunkin kurssin jäädytystä tai vasta vuosikierroksessa;
      tehtäväpankki milloin vain.
7. **Kun vaihtoehdoissa on perustelu** ("Ylöspäin, koska …") ja kaksi vaihtoehtoa saisi saman kuvan:
   a) **Jätetään tekstiksi (suositus);** tekstiä ei muuteta kuvan takia.
   b) Tehtävä kirjoitetaan uudelleen kuvalle sopivaksi (uusi teksti, tekstihyväksyntä ja katselmoinnit).
8. **Jo olemassa olevat 22 tehtävää:**
   a) **Ennallaan (suositus);** ne ovat katselmoituja.
   b) Käydään läpi samalla, kun kurssin PR tehdään (yhtenäinen ilme), muutokset `/figure-fixes`-työnä.
