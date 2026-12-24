# Tavoite → harjoitus: suunnitelma FY1 (työjono 86.11–86.12, vaihe 1)

Vain docs: ei koodia eikä sivun muutoksia. Nykytila: `KARTTA.md`. Pohjana `docs/briefs/loydettavyys-2026-12-13-suunnitelma.md` kohdat 3 ja 5 (B 409 hyväksyi sen 14 päätöstä suosituksineen; B 380 kohta 5 antoi tiedoston nimen) ja rivin 25 periaatteet: selaimessa, ei palvelinta, ei kirjautumista, ei opiskelijatietojen keruuta, ehdotus eikä ohjaus.

## 1. Missä kartta säilytetään
`kertaus/tavoite-yhteydet.json`: yksi tiedosto, kielineutraali, vain tunnisteita. Ei `exercises.json`- eikä `inquiry.json`-muutoksia, joten katselmoinnit eivät vanhene.

```json
{"v": 1, "fy1-6": {"tavoite-2": {"learn": "3f9a1c02", "tutki": ["exp-1"], "tehtava": ["L1-04"], "rutiini": [], "siirto": ["L3-05"]}}}
```

`learn` on tavoitelauseen (fi) tiiviste: jos tavoite muuttuu, tarkistus pakottaa katsomaan rivin uudelleen. Puuttuva kenttä = varapolku (alla). Numerointi ja linkkitekstit haetaan rakennuksessa sivun omista tiedoista.

## 2. Automaattinen tarkistus
`scripts/tavoite_yhteydet.py check` CI:ssä, virhe jos:
- tunniste ei löydy (aktiviteetti, tehtävä, rutiinikortti ja sen `luvut`, Sovella-kohta);
- `learn`- ja itsearviointiväitteiden määrät (fi, en) eivät täsmää tai tiiviste on vanhentunut;
- rakennetulla sivulla ei ole linkin ankkuria.
Varapolkua vailla jäävät ja tehtävättömät tavoitteet raportoidaan, mutta eivät kaada ajoa. `ci_scope.py` saa rivin `kertaus/tavoite-yhteydet.json`. Sisällön oikeellisuutta (harjoittaako tehtävä tavoitetta) kone ei näe: sen katsoo `pedagogy-reviewer` kerran per kurssi.

## 3. Suositus puhelimella
Näkyy vasta valinnan jälkeen, saman rivin alla; yksi ensisijainen linkki, enintään yksi toinen. 360 px:

```
2. Pystyn lukemaan putoamiskiihtyvyyden
   kuvaajan kulmakertoimesta.
   [■][■][■][■][■]
   Harjoittelen vielä
   Seuraavaksi: [ Tutki uudelleen ]
```

| Taso | Ensisijainen | Varapolku | Toinen |
|---|---|---|---|
| `x` Ei vielä | Teoria `#selita` | – | – |
| `d` Harjoittelen vielä | `tutki` | `#tutki`, muuten `#herata` | rutiini |
| `c` Osaan osittain | Esimerkki `#sovella` | – | rutiini |
| `b` Osaan | tavoitteen ydintehtävä, muuten ensimmäinen T1/T2 | `#exercises` | – |
| `a` Osaan opettaa | tavoitteen T3-tehtävä tai `siirto` | ei suositusta | – |

Tallennetta ei muuteta: `itsearvio:<luku>` vain luetaan, historiaa ei käytetä (B 409 kohta 7: vain taso ja tavoite). Vanha valinta näyttää suosituksen heti. Linkki tehtävään avaa sen suljetun tasolaatikon jo nyt (`lesson.js` `openTo`). Tulosteessa, palautustiedostossa ja ilman JavaScriptiä suositusta ei ole; koetilaan se ei koske. Puhelimella tasojen nimet näkyvät vasta valinnan jälkeen; 86.4 (B 409 kohta 1) korjaa sen, mutta ei ole tämän ehto.

## 4. Tekstit (ehdotus, vaatii B:n; numero `6-3` tulee sivulta)

| Avain | fi | fi-easy | en |
|---|---|---|---|
| johdanto | Seuraavaksi: | Tee seuraavaksi: | Next: |
| `x` | Lue teoria | Lue teoria | Read the theory |
| `d` | Tutki uudelleen | Tutki ilmiötä uudelleen | Explore again |
| `c` | Katso esimerkki | Katso esimerkki | See the example |
| `b` | Tee tehtävä 6-3 | Tee tehtävä 6-3 | Try task 6-3 |
| `a` | Haasta itsesi: tehtävä 6-21 | Vaikeampi tehtävä: 6-21 | Challenge: task 6-21 |
| rutiini | Harjoittele: Suora sijoitus | Harjoittele: Suora sijoitus | Practise: Direct substitution |

## 5. PR-jako
1. **Data ja tarkistus** (jaettu, yksin): `kertaus/tavoite-yhteydet.json` FY1, skripti, testi, `ci_scope.py`. Ei näkyvää muutosta.
2. **Väitteiden korjaus** (`itsearvio/fi.json`, `en.json`; B): neljä kohtaa (kohta 6). Avaimet `tavoite-n` säilyvät.
3. **Suositus** (86.12; jaettu, yksin; B teksteille): `inquiry.py`, `inquiry.js`, `site.css`, `lang/`; testit: 5 tasoa × FY1, vanha tallenne, 360 px, fi/en/fi-easy.
4. **Puutteiden täyttö** (sisältö, `/exercises` ja `/rutiinit`, voi tulla milloin vain): fy1-1 tavoitteet 1 ja 3, fy1-5 tavoite 3, fy1-6 $v = g\,t$ -rutiinivariantti, fy1-4 tavoite 3.
5. FY2–FY8 kurssi kerrallaan: vain data ja sen katselmointi.

## 6. Väitteiden uudet lauseet (ehdotus, ei hyväksytty)

| Kohta | Kieli | Nykyinen | Ehdotettu |
|---|---|---|---|
| fy1-1 t1 | fi | Osaan kuvata aineen rakenteen molekyyleistä kvarkkeihin. | Osaan kuvata aineen rakenteen ja Maan paikan maailmankaikkeudessa. |
| | en | I can describe the structure of matter from molecules to quarks. | I can describe the structure of matter and Earth's place in the universe. |
| fy1-3 t3 | fi | Pystyn arvioimaan, onko mittaus toistettava ja oikea. | Osaan korjata systemaattisen virheen ja arvioida, onko mittaus toistettava ja oikea. |
| | en | I can judge whether a measurement is repeatable and correct. | I can correct a systematic error and judge if a result is repeatable and accurate. |
| fy1-5 t3 | fi | Erotan matkan ja paikan toisistaan. | Osaan selittää, milloin matka tai paikka on suoraan verrannollinen aikaan. |
| | en | I can tell distance and position apart. | I can explain when distance or position is proportional to time. |
| fy1-7 t3 | fi | Pystyn tunnistamaan aineen sen mitatusta tiheydestä. | Pystyn määrittämään tiheyden mittauksista ja tunnistamaan aineen. |
| | en | I can identify a substance from its measured density. | I can determine a density from measurements and identify the substance. |

fy1-5 t3:n uusi lause jättää pois ”erotan matkan ja paikan”; ero sisältyy siihen vain välillisesti. Selkosuomi käyttää fi-lauseita.

**en verrattuna fi-väitteisiin (24 riviä).** Merkitys vastaa 23 rivillä. Ero: fy1-3 t3, jossa ”oikea” on käännetty ”correct”; luvun englanninkielinen tavoite käyttää sanaa ”accurate” (korjattu yllä). Samat neljä poikkeamaa tavoitteista ovat molemmissa kielissä. Lievemmin suppeampia kuin tavoite ovat lisäksi fy1-3 t1 (virhelähteet puuttuvat) ja fy1-8 t3 (pöytäkirja puuttuu); niille ei ehdoteta muutosta.

## 7. Avoimet päätökset

| # | Kysymys | Suositus |
|---|---|---|
| 1 | Korjataanko neljä väitettä kohdan 6 lauseilla? fy1-5 tavoite 3 mittaa nyt eri asiaa. | Kyllä, ennen PR 3:a. Jo tallennettu fy1-5:n arvio jää koskemaan uutta väitettä; hyväksytään. |
| 2 | Tavoitteet ilman tehtävää: odotetaanko täyttöä? | Ei. Julkaistaan varapolulla, täyttö PR 4:ssä. |
| 3 | Onko Esimerkkikoe suosituskohde? | Ei: koe säilyy omana harjoituksenaan. |
| 4 | Näytetäänkö rutiini toisena linkkinä (`c`, `d`)? | Kyllä, kun tavoitteella on kortti. |
| 5 | Tekstit (kohta 4) | Hyväksytään ehdotetussa muodossa; lyhyt johdanto ja toimintolinkki, ei selityslausetta. |
| 6 | Vaatiiko aloitus vielä rivin 50.2? (brief merkitsi sen riippuvuudeksi) | Ei: 50.x muuttaa rubriikkirasteja, ei `sa-rate`-komponenttia. |

Huomio koordinaattorille: `tyojono.md` rivi 86.1–86.13 sanoo yhä ”odottaa opettajan hyväksyntää”, vaikka B 409 kirjaa hyväksynnän.
