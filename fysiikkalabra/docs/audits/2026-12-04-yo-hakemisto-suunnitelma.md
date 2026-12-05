# YO-tehtävien hakemisto: suunnitelma

*Päivitys 2026-12-04 koordinaattorin välittämien opettajan vastausten jälkeen (viesti session_018S3zFwRMk5kLRdH1HcPCbj; B-kirjaus tekemättä): (1) ei valmista luokittelua, luokittelen itse ja merkitsen oletukset; (2) YTL:ltä ei kysytä, viite rajataan koekertaan, tehtävän numeroon, omaan aiheriviin ja linkkiin; (3) pilotissa vain Osa II:n tehtävät, monivalinnat myöhemmin (vaihtoehtona); (4) pilotti FY6. Seuraus: YTL:n antamaa tehtävännimeä ei näytetä sivulla, vain tallennetaan koneelliseen tarkistukseen.*

*Korjaus 47.1:ssä (2026-12-04, koneellinen luku `yo_index.py check --online`): syksyn 2018 kokeessa on tehtävät 2–11 (tehtävä 11 "Kiinteistön jäähdytys", 20 p), ei 2–10 kuten kohdissa 2 ja 8 sanotaan; numeroituja tehtäviä on siis 170 (ei 169).*

*Tekijä: suunnittelutekijä-istunto, 2026-12-04. Vain suunnitelma: ei toteutusta, ei muutoksia sivustoon, `tyojono.md`:hen eikä
`hyvaksynnat.md`:hen. Opettajan tehtävänanto on kohdan 12 alussa. Jokainen YTL:ää koskeva väite on merkitty
**TARKISTETTU** (lähde-URL ja hakupäivä) tai **OLETUS**. Tehtäviä tai pisteytysohjeita ei ole kopioitu: alla olevat
esimerkit ovat joko YTL:n sivuilta luettuja tietoja (kerta, numero, nimi, pisteet) tai merkitty kuvitteellisiksi.*

## 1. Yhteenveto (5 tärkeintä kohtaa)

1. **Linkittäminen on turvallinen, kopioiminen ei.** YTL ei anna yleislisenssiä: sen oma sivu sanoo, että muusta käytöstä julkaisijan on itse selvitettävä tekijänoikeuskysymykset (kohta 2). Hakemisto sisältää siksi vain viitteen (koekerta, tehtävän numero), yhden rivin oman aiheen ja linkin YTL:n omalle sivulle (opettajan päätös 2026-12-04; YTL:n tehtävännimeä ja pisteitä ei näytetä). Käyttöehtosivua ei löytynyt (`/fi/kayttoehdot` ja `/fi/tekijanoikeus` palauttavat 404), joten viitteen sallittavuus on **OLETUS** ja opettaja on päättänyt, ettei YTL:ltä kysytä (päätös 1).
2. **Yksi linkki riittää tehtävälle ja hyvän vastauksen piirteille.** YTL:n `grading-instructions.html` sisältää kokeen 2021 syksystä alkaen tehtävänannot, pisteet ja piirteet samalla sivulla, ja sivulla on tehtäväkohtaiset ankkurit (`#question-nr-N`, tarkistettu kolmesta kokeesta). Kevät 2019 – kevät 2021 ja syksy 2018 ovat vain PDF-tiedostoina (`info.ylioppilastutkinto.fi/hvp/…`), joissa ei ole tehtäväkohtaisia ankkureita.
3. **Yksi tietolähde FY9:n kanssa: nykyinen FY9 ei kuitenkaan sisällä tehtäväkohtaista YTL-dataa.** `kertaus/FY9.json` ja `valmentaja.py` käsittelevät vain Ruukkilabran omia FY9-tehtäviä; ainoa tehtäväkohtainen YTL-aineisto on `docs/audits/2026-12-02-yo-fysiikka-luokittelu-tarkistus.md` (16 koetta, 160 tehtävää, markdown-taulukko) ja siihen nojaava piirakka `fy9-koe`-yksikössä. Ehdotus: yksi uusi tiedosto `yo/tehtavat.json` (yksi rivi per osatehtävä), johon audit-taulukko tuodaan siemeneksi; hakemisto ja FY9:n piirakka lukevat vain sitä.
4. **Rivimäärä noin 700 osatehtävää (OLETUS, arvio kohdassa 8), mutta näytettäviä rivejä 3–6 per luku.** Ehdotan kaksitasoista työtä: ensin kaikkien kokeiden tehtävätason luokitus (halpa, audit-taulukko on jo olemassa), sitten osatehtävätaso vain valituille tehtäville kurssi kerrallaan. Pilotti: FY6.
5. **Linkkivalvonta omana, ei-estävänä työnä.** Viikoittainen verkkotarkistus erillisessä työnkulussa, joka ei punaa `fysiikkalabra-ci`:tä (muuten linkkivika pysäyttäisi kaiken yhdistämisen, juuren `CLAUDE.md` sääntö 1). Rakennus ei koskaan tee verkkopyyntöjä. Päivitys kahdesti vuodessa, kun lopulliset hyvän vastauksen piirteet on julkaistu.

**Päätettävät asiat (otsikot; vaihtoehdot kohdassa 11; kaikki ratkaistu, ks. kohta "Päätökset" 2026-12-04, B 232–233):** 1 Kysytäänkö YTL:ltä kirjallinen vahvistus (ei) · 2 Osa I:n monivalintakohdat (pilotissa ei, myöhemmin) · 3 Luvun YO-osion paikka sivulla · 4 Uudet tekstit (fi / en / fi-easy) · 5 Rivimäärä per luku ja valintaperuste · 6 Pilottikurssi (FY6) · 7 Hyvän vastauksen piirteet: vain linkki vai oma rivi · 8 Opettajan tehtäväkohtainen luokittelu (ei ole) · 9 Vanhan opetussuunnitelman tehtävät ja merkintä · 10 Linkkivalvonnan paikka ja hälytys · 11 Päivitysrytmi ja vastuu.

## 2. Mitä YTL:n ehdot sallivat ja mihin osoitteisiin voi linkittää

Hakupäivä kaikille: **2026-12-04** (luettu istunnossa WebFetch-työkalulla, jollei toisin mainita). Aiemmat audit-lukemat: 2026-12-02 ja 2026-12-03 (`docs/audits/2026-12-02-yo-fysiikka-luokittelu-tarkistus.md`).

### 2.1 Tekijänoikeus ja uudelleenkäyttö

| Väite | Tila | Lähde |
|---|---|---|
| YTL:n sivu "Koesuoritusten ja koetehtävien julkaiseminen ja opetuskäyttö" on ainoa luettu sivu, joka käsittelee koetehtävien uudelleenkäyttöä. Sen mukaan koetehtävät saattavat sisältää osia julkistetuista teoksista tekijänoikeuslain 14 § 3 mom. nojalla ja että tekijänoikeusneuvoston lausunnon mukaan ylioppilastutkinnon kokeita voi toisintaa "ylioppilastutkinnon asiayhteydessä myös koetilaisuuden ulkopuolella". | **TARKISTETTU** 2026-12-04 | https://www.ylioppilastutkinto.fi/fi/tietopalvelut/koesuoritusten-ja-koetehtavien-julkaiseminen-ja-opetuskaytto |
| Sama sivu: "Aineistojen muusta käytöstä julkaisijan tulee itse selvittää tekijänoikeuskysymykset." Eli ylioppilastutkinnon asiayhteyden ulkopuolinen julkaisu (kuten oppikirjasivusto) ei ole YTL:n yleisesti sallima. | **TARKISTETTU** 2026-12-04 | sama |
| Sama sivu: aiempien julkaisulupien katsotaan rauenneen. | **TARKISTETTU** 2026-12-04 | sama |
| Sivu ei käsittele hyvän vastauksen piirteitä (pisteytysohjeita) erikseen. Niiden uudelleenjulkaisusta ei löytynyt mitään. | **TARKISTETTU** (puuttuminen) 2026-12-04 | sama; https://www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/hyvan-vastauksen-piirteet |
| YTL:n etusivun alatunniste: "Kaikki oikeudet pidätetään © 2026". Erillistä käyttöehto-, tekijänoikeus- tai linkitysohjesivua ei ole linkitetty; `/fi/kayttoehdot`, `/fi/tekijanoikeus` ja `/fi/tietosuoja` palauttavat 404. | **TARKISTETTU** 2026-12-04 | https://www.ylioppilastutkinto.fi/fi |
| Examina-palvelu (vanhat kokeet opettajille): "Examina-palvelun käyttäjänä opettajalla on oikeus kopioida kokeiden sisältöä opetuskäyttöön"; tunnistautuminen MPASSid:llä, YTL ei myönnä omia tunnuksia. Examinan varsinaisia käyttöehtoja (https://www.examina.fi/fi/terms-of-use) ei avattu. | **TARKISTETTU** (sivun teksti) / käyttöehdot **OLETUS** | https://www.ylioppilastutkinto.fi/fi/tietopalvelut/vanhat-kokeet-examina |
| Linkittäminen YTL:n julkisille sivuille ei ole kielletty missään luetussa kohdassa; linkitysohjetta ei ole. Linkittäminen ei ole teoksen kopiointia. | **OLETUS** (ei oikeudellinen lausunto) | – |
| Viite (koekerta, tehtävän numero) ja oma yhden rivin aihe ovat tietoa tehtävästä, eivät sen toisintamista. YTL:n antamaa tehtävän nimeä ei näytetä (se voi olla teoksen nimi). | **OLETUS** (opettaja 2026-12-04: ei kysytä YTL:ltä) | – |
| Linkkien aukeaminen uuteen välilehteen ei lähetä YTL:lle mitään Ruukkilabran käyttäjästä; sivustolle ei lisätä seurantaa eikä keräystä (`fysiikkalabra/CLAUDE.md` "Never"). | omat säännöt | – |

**Johtopäätös.** Sallittua (TARKISTETTU-pohjalta, tulkinta OLETUS): linkki YTL:n julkiselle sivulle. Ei sallittua: tehtävänannon, osakohtien, kuvien, aineiston tai pisteytysohjeen kopiointi tai lähiparafraasi. Ehdotettu viite pysyy sen sisällä, ja epäselvyys (nimen käyttö) menee opettajalle (päätettävä 1).

### 2.2 Mihin osoitteisiin voi pysyvästi linkittää

**Pysyvyyden takuuta ei löytynyt yhdeltäkään YTL:n sivulta** (ei mainintaa pysyvyydestä, arkistoinnista tai siirroista luetuilla sivuilla; lisäksi vanhojen PDF-tiedostojen sivu sanoo: "mahdolliset linkit tiedostoissa eivät välttämättä enää toimi"). Pysyvyys on siis **OLETUS**, ja se on siksi hoidettava valvonnalla (kohta 7), ei luottamalla.

| Osoitemalli | Mitä | Tila |
|---|---|---|
| `https://tiedostot.ylioppilastutkinto.fi/kokeet/<YYYY-MM-DD>_FY_fi/grading-instructions.html` | koko koe: tehtävänannot, pisteet ja hyvän vastauksen piirteet, 2021 syksy – 2026 syksy | **TARKISTETTU** 2026-12-04 (HTTP 200: 2021-09-15, 2023-09-13, 2025-03-21, 2026-09-22; muut 7 koetta luettu 2026-12-02/03 audit-työssä). Ankkurit `#question-nr-1` … `#question-nr-11` ovat sivun HTML:ssä kokeissa 2023 syksy, 2025 kevät ja 2026 syksy (id-attribuutit laskettu). Kokeessa 2021 syksy ei ole `question-nr`-id:itä (id:t ovat muotoa `1`, `1.1`, `1.2`): ankkuri on tarkistettava koe kerrallaan (**OLETUS** muille kokeille). Kokeen "oma katseluversio" palautti 403 audit-työssä, tehtävänantoa ei ole erillisellä julkisella osoitteella (**TARKISTETTU** audit 2026-12-02/03; ei yritetty uudelleen tänään). |
| `https://info.ylioppilastutkinto.fi/hvp/final/<YYYY>_<k|s>_fy.pdf` ja `…/hvp/prel/…` | piirteet PDF:nä, syksy 2018 (prel) – kevät 2021 | **TARKISTETTU** 2026-12-04: `prel/2018_s_fy.pdf` HTTP 200 application/pdf (luettu `pdftotext`); aiemmin 2026-12-03 2019 kevät – 2021 kevät. `final/2019_k_fy.pdf` on 404; käytössä vain alustava `prel/2019_k_fy.pdf` (**riski**: alustava voi poiketa lopullisesta). Ei tehtäväkohtaisia ankkureita; sivunumero `#page=N` on **OLETUS** ja tarkistettava rivikohtaisesti. |
| `https://www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/hyvan-vastauksen-piirteet/lopulliset-hyvan-vastauksen-piirteet-<kausi>-<vuosi>` | YTL:n omat kausisivut, listaavat koekohtaiset linkit | **TARKISTETTU** 2026-12-04 syksy 2026 (HTTP 200); polku kevät 2025 -sivulla poikkeaa ("ilman lopulliset-etuliitettä", **OLETUS** kausi kerrallaan). Vara-linkki, jos koesivu hajoaa: kausisivu. |
| `https://www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/hyvan-vastauksen-piirteet/hyvan-vastauksen-piirteet-kevat-2013-kevat-2019` | vanhojen PDF:ien kokoelma | **TARKISTETTU** 2026-12-04 (HTTP 200; sivu sanoo, että tiedostot ovat alkuperäisessä muodossaan) |
| Examina (`examina.fi`) | vanhat kokeet opettajille | **TARKISTETTU** 2026-12-04: vaatii MPASSid-tunnistautumisen, joten **ei ole opiskelijan linkkikohde**. Ei linkitetä. |
| Abitti (`abitti.fi`, "Abitreenit") | Abitti 2 -koejärjestelmä | **TARKISTETTU** 2026-12-04: Abitti-sivuilta ei löytynyt vanhoja fysiikan kokeita eikä nimeä "Abitreenit" (etusivu: "Tervetuloa käyttämään Abitti 2 -koejärjestelmää!"). Vanhoille tehtäville ei ole Abitti-linkkiä; Abitti 2 -ohjelinkki on jo sivustolla (työjono 39c) ja pysyy erillisenä. |

**Linkkisääntö.** Rivin linkki on aina koesivu (`grading-instructions.html` + ankkuri) tai PDF (+ sivu), ei Examina eikä hakukone. Linkki tallennetaan koko osoitteena riviin; rakennus ei muodosta osoitetta. Lisäksi tallennetaan `vara`-linkki (YTL:n kausisivu), jota käytetään, jos ankkuri tai tiedosto häviää.

**Kattavuus.** Digitaaliset fysiikan kokeet syksystä 2018 alkaen: syksy 2018 (PDF, **TARKISTETTU** 2026-12-04: otsikko "FYSIIKAN KOE 28.9.2018"; rakenne 1 (20 p, monivalinta) + 2–8 (15 p) + 9–10 (20 p), eli yhdeksän numeroitua tehtävää 2–10, kun kokeissa 2019 kevät – 2026 syksy niitä on kymmenen (2–11), jonka audit vahvisti) ja 16 kokeen sarja kevät 2019 – syksy 2026. Yhteensä **17 koetta**. Syksy 2018 ei ole audit-taulukossa; sen tehtävät pitää lukea (tekstiuutto onnistui `pdftotext`-työkalulla). Syksyn 2018 ja myöhempien kokeiden rakenteen ero kirjataan `yo/kerrat.json`:iin (kohta 3).

## 3. Tietomuoto: yksi rivi per osatehtävä

**Tiedosto:** `fysiikkalabra/yo/tehtavat.json` (yksi lista, git-seurattu; ei generoitu, koska rivit ovat tarkistettua käsityötä). JSON eikä TSV, koska kentät `luvut` ja linkit ovat listoja; erillinen `yo/kerrat.json` kokeen tasoiset kentät (kerta, linkki, rakenne, opetussuunnitelma, lähdetiedoston päivä). Tarkistus: uusi `scripts/yo_index.py check` (skeema, avainten ehjyys, kentät, luvut olemassa `curriculum.json`:ssa, URL-mallit, pisteet laskevat yhteen).

**Rivi (kentät):**

| Kenttä | Sisältö | Lähde / tarkistaja |
|---|---|---|
| `id` | pysyvä, `<kerta>-t<tehtävä>-<osa>`, ei koskaan uudelleenkäytetä | koneellinen |
| `kerta` | `2025-03-21` (YTL:n polun päivä) | URL:sta, kone vertaa |
| `tehtava` | tehtävän numero kokeessa | YTL:n sisällysluettelo, kone vertaa |
| `nimi` | YTL:n antama tehtävän nimi sellaisenaan; **vain koneelliseen tarkistukseen, ei näytetä sivulla** (opettaja 2026-12-04) | sisällysluettelo, kone vertaa |
| `osa` | osatehtävän tunniste sellaisena kuin YTL sen näyttää (`1.1`, `2.3`, `b`); jos osatehtäviä ei ole, `-` | lähdesivu |
| `pisteet` | osatehtävän pisteet, tai `null` jos YTL ei erottele; vain tarkistukseen, ei näytetä | lähdesivu |
| `aihe` | yksi rivi omin sanoin (enintään noin 12 sanaa), ei kysymyksen sanamuotoa, ei lukuarvoja, ei vastausta | tekijä, toinen lukija |
| `luvut` | lista Ruukkilabran lukujen tunnuksista (`["fy6-4"]`); useammassa luvussa `paaluku` ja `muut` erikseen; sivusto näyttää rivin vain luvun, jossa viimeinen tarvittava asia on opittu | tekijä, toinen lukija, opettaja otoksena |
| `tyyppi` | `monivalinta`, `laskenta`, `selitys`, `kuvaaja`, `aineisto`, `suunnittelu` | tekijä |
| `ops` | `lops2019` / `lops2016-sama` / `lops2016-ero` + `ero` (yksi rivi, mikä ei kuulu moduuliin tai poikkeaa) | tekijä; ks. kohta 3.1 |
| `linkki` | koko URL ankkureineen; `vara` kausisivu | tekijä, kone tarkistaa viikoittain |
| `luettu` | päivä, jona rivi on luettu lähteestä | tekijä |
| `tarkistus` | `{ "toinen": "<istunto>", "pvm": …, "tila": "tarkistettu" | "luonnos" | "hylatty" }` | toinen lukija |

Näytetään vain `tila = tarkistettu`. Ei kenttää opiskelijan tiedoille eikä mitään seurantaa.

**Esimerkit.** Esimerkki A on **luettu YTL:n sivulta 2026-12-04** (kerta, numero, pisteet, osatehtävän aihe lauseen alku), mutta *luokitus lukuun on ehdotus* ja riviä ei ole toisen lukijan tarkistama, joten se on `luonnos`. Esimerkki B on **kuvitteellinen** (ei oikea kerta eikä numero), vain monen luvun rivin muotoa varten.

```json
{
  "id": "2025-03-21-t1-1.1",
  "kerta": "2025-03-21",
  "tehtava": 1,
  "nimi": "Monivalintatehtäviä fysiikan eri osa-alueilta",
  "osa": "1.1",
  "pisteet": 2,
  "aihe": "liikemuoto päätellään nopeus–aika-kuvaajasta",
  "luvut": ["fy4-1"],
  "paaluku": "fy4-1",
  "tyyppi": "monivalinta",
  "ops": "lops2019",
  "linkki": "https://tiedostot.ylioppilastutkinto.fi/kokeet/2025-03-21_FY_fi/grading-instructions.html#question-nr-1",
  "vara": "TÄYTETÄÄN: YTL:n kausisivu, luetaan pilotissa",
  "luettu": "2026-12-04",
  "tarkistus": { "tila": "luonnos" }
}
```
*(Rivin numero 1.1 ja tehtävän nimi on luettu sivulta; "fy4-1" vs "fy1-5" on luokitusehdotus, jota pilotti ei käytä, koska pilotti on FY6.)*

```json
{
  "id": "KUVITTEELLINEN-esim",
  "kerta": "KUVITTEELLINEN",
  "tehtava": 0,
  "osa": "b",
  "aihe": "KUVITTEELLINEN: kuvaajan tulkinta ja sen jälkeen energian laskeminen",
  "luvut": ["fy6-13", "fy6-6"],
  "paaluku": "fy6-13",
  "muut": ["fy6-6"],
  "tarkistus": { "tila": "luonnos" }
}
```

**Osatehtävät erikseen.** Rivi kuuluu yhteen osatehtävään (`1.3`, `2.2`, `b`). Jos tehtävän a-kohta kuuluu lukuun fy6-3 ja b-kohta lukuun fy6-13, ne ovat kaksi riviä, joilla on sama `tehtava` ja eri `luvut`. Tehtävässä, jossa ei ole osatehtäviä, `osa = "-"`.

**Tehtävätason ja osatehtävätason ero.** Audit-taulukko on tehtävätasolla (160 tehtävää, ei Osa I:tä, yksi pääosa per tehtävä). Siemen: audit-taulukko tuodaan `yo/tehtavat.json`:iin tehtävätason riveinä (`osa = "-"`, `tila = luonnos`, `luvut` tyhjä tai vain moduuli) **ilman että moduuliluokitusta pidetään valmiina**: auditin oma luokitus oli otos (52/160) ja 23 % tulkinnanvaraisia. Osatehtävätaso kirjoitetaan vain luvuille, joita pilotti tai myöhempi kurssi tarvitsee.

### 3.1 Vanha opetussuunnitelma
Opettajan sääntö: vanhan opetussuunnitelman tehtävä kelpaa, jos sen sisältö kuuluu LOPS 2019:n moduuliin; ero merkitään. Kenttä `ops` ja `ero`. **Mikä koe on ensimmäinen LOPS 2019:n mukainen ei ole varmistettu** (**OLETUS**; tarkistettava YTL:n määräyksistä pilotissa), joten kaikki kerrat 2018 syksy – 2026 syksy tarkistetaan sisällön mukaan. Sama tehtävätaulukko kertoo `fy9-koe`-yksikön lähteet: `Reaaliaineiden kokeiden määräykset ja ohjeet`, luettu 2.12.2026.

## 4. Yksi tietolähde FY9:n kanssa

**Nykytila (luettu repostosta, ei oletuksia).**
- `kertaus/FY9.json` ja `scripts/valmentaja.py` (`valmentaja/fy9.json` kielikohtaisesti): ovat FY9:n *omien* tehtävien, minikokeiden ja polkujen tietoja; niissä ei ole YTL:n kerta- tai numerotietoja.
- `content/fi/units/fy9-koe/unit.md`: YTL:n *rakenne*tiedot (lähteenä määräykset, luettu 2.12.2026) ja piirakka "Alustava luokittelu, ei YTL:n virallinen tilasto" (B 190/191 `docs/hyvaksynnat.md`).
- Tehtäväkohtainen YTL-aineisto on vain `docs/audits/2026-12-02-yo-fysiikka-luokittelu-tarkistus.md`:n taulukossa (ei koneluettavaa).
- `docs/FY9_ADAPTIVE_PLAN.md` kohta 10: YTL- ja Abitti-tietojen tarkistuslista (rakenne, ei tehtäviä).

**Ehdotus.** `yo/tehtavat.json` ja `yo/kerrat.json` ovat **ainoa** tehtäväkohtainen YTL-lähde. FY9 lukee niistä (a) piirakan (`yo_index.py stats` laskee osuudet `luvut`-kentistä; nykyinen käsin kirjoitettu piirakka korvataan vasta, kun rivit on tarkistettu, ja korvaus on oma PR, joka kuvan ja tekstin vuoksi tarvitsee opettajan hyväksynnän), (b) mahdollisen jatkossa FY9:n harjoituskoevalinnan viitteet. Tämä PR ei koske FY9:ää; FY9:n valmentaja ei muutu.

## 5. Rivien keruu ja tarkistus

**Roolit.** Kerääjä-agentti ei tarkista omaa työtään; tarkistaja ei näe kerääjän `aihe`- eikä `luvut`-ehdotusta ennen omaa lukuaan.

1. **Keruu** (worker-istunto, yksi kurssi tai yksi koe kerrallaan): lukee YTL:n koesivun tai PDF:n (HTML tekstinä, PDF `pdftotext`illä; ei kuvia tai aineistoja kopioida), kirjaa `kerta`, `tehtava`, `nimi`, `osa`, `pisteet`, `linkki`, `luettu` sellaisinaan; kirjoittaa `aihe` omin sanoin ja ehdottaa `luvut`. `tila = luonnos`.
2. **Koneellinen tarkistus** (`yo_index.py check --online`): hakee sivun, vertaa kerran, numeron, nimen, pisteiden ja ankkurin olemassaolon sisällysluetteloon. Tämä kattaa täsmälleen sen virheen, jota opiskelija ei huomaa (väärä kerta tai numero): kone lukee sivun jokaiselle riville, ei muisti.
3. **Toinen lukija** (eri istunto, tuore konteksti): lukee tehtävän YTL:n sivulta, ei kerääjän aihetta, ja kirjoittaa itse luvut ja aiheen; ristiriita menee opettajalle. Vain rivit, joiden `luvut` ja viite täsmäävät, ovat `tarkistettu`.
4. **Opettaja** (koordinaattorin kautta): hyväksyy kurssin luku–tehtävä-kartoituksen; pilotissa jokainen rivi, myöhemmin kurssin otos (esim. 20 %) ja kaikki ristiriitaiset rivit (`docs/hyvaksynnat.md` B-kirjaus).
5. **Katselmointi:** tiedot eivät ole oppituntisivun sisältöä, joten oppitunnin kolme katselmointia eivät koske rivejä; ne koskevat vasta käyttöliittymän muutosta (kohta 6), jolloin ulkoasukatselmointi tehdään delta-ajona.

Mikään rivi ei sisällä lukua tai arvoa, jota ei ole luettu sivulta; sivuilla näkyvä `aihe` ei sisällä kysymyksen sanamuotoa.

## 6. Luvun lopun ulkoasu puhelimella

Uusi näkyvä teksti vaatii opettajan luvan; tässä on ehdotus, ei toteutusta (päätettävä 3 ja 4).

**Paikka (ehdotus).** Luvun viimeisen vaiheen *Testaa ja arvioi* jälkeen, omana suljettuna `<details>`-lohkonaan, koska lukusivu on yksi lukukolonni (38 rem) eikä tehtäviä aseteta rinnakkain. Vaihtoehdot: (a) *Testaa ja arvioi* -vaiheen sisälle viimeiseksi lohkoksi (ei uutta vaihetta), (b) lukusivun alapuolelle kortiksi, (c) erillinen sivu. Suositus **(a)**: ei uutta vaihetta eikä vaihelistan muutosta.

**Rivi 360 px:llä.** Kaksi riviä per osatehtävä (opettajan päätöksen mukaan vain kerta, tehtävän numero, oma aihe; ei YTL:n nimeä eikä pisteitä), koko rivi on yksi linkki (kosketuskohde vähintään 44 px korkea):
```
Syksy 2025 · tehtävä 4        ↗
Voimakuvio ja noste ilmapallossa   ← KUVITTEELLINEN esimerkkiaihe
```
Kerta kauden nimellä, uusin ensin, ei päivämäärää. Linkki avautuu uuteen välilehteen (`rel="noopener noreferrer"`), ja ulkoinen linkki merkitään kuvakkeella, jolla on saavutettava nimi. Ei taulukkoa, ei kuvia, ei ladattavaa sisältöä. Rivit eivät rivity pikkuleveydellä (aihe rivittyy, linkkialue ei).

**Ehdotetut uudet tekstit (hyväksyttävä erikseen fi / en / fi-easy; en ja fi-easy A1:n mukaan vasta suomen hyväksynnän jälkeen):**
| # | Paikka | fi | en | fi-easy |
|---|---|---|---|---|
| T1 | lohkon otsikko | Näin tätä on kysytty YO-kokeessa | How this has been asked in the matriculation exam | Näin tätä on kysytty YO-kokeessa |
| T2 | yksi ohjerivi lohkon alussa | Yritä ensin itse; YTL:n sivulla on tehtävä ja hyvän vastauksen piirteet. | Try it yourself first; YTL's page has the task and the features of a good answer. | Yritä ensin itse. YTL:n sivulla on tehtävä ja ohje hyvästä vastauksesta. |
| T3 | linkin saavutettava nimi | Avaa YTL:n sivulla | Open on YTL's site | Avaa YTL:n sivulla |
| T4 | kausi | Kevät 2025 / Syksy 2025 | Spring 2025 / Autumn 2025 | Kevät 2025 / Syksy 2025 |

Rivin `aihe` (omin sanoin) on uusi tekstisisältö, jonka hyväksyntä tulee rivien tarkistuksessa (kohta 5.4), ei lang-avaimissa; en- ja fi-easy-versiot ovat omia rivejä (`aihe_en`, `aihe_fi-easy`) vasta hyväksynnän jälkeen, tai pelkkä suomi kunnes opettaja toisin päättää.

**Rakenne.** Lohko rakennetaan `templates/lesson.html`:ssä lukukohtaisesta datasta (`yo/tehtavat.json` → build), ei käsin lessonin markdowniin. Jos luvulla ei ole tarkistettuja rivejä, lohkoa ei näytetä eikä sen paikalla ole tekstiä. Muutos koskee jaettuja tiedostoja (`templates/`, `lang/`, `scripts/`) ja tehdään yksin ja yhdistetään ensin.

## 7. Linkkien rikkoutumisen valvonta

- **Rakennus ei käy verkossa** (rakennuksen on oltava toistettava ja nopea): rivi, jonka `tarkistus.tila` ei ole `tarkistettu`, jää pois sivulta. Linkkivian korjaus on aina PR, jossa rivin tila tai linkki muuttuu.
- **Viikoittainen verkkotarkistus** `yo_index.py check --online` omana työnkulkunaan (esim. `.github/workflows/yo-linkit.yml`, cron sunnuntaisin, `workflow_dispatch`); ei osa `fysiikkalabra-ci`:tä, koska punainen `main` pysäyttää yhdistämisen (juuren `CLAUDE.md` sääntö 1). Tarkistaa kullekin riville: HTTP 200 (uudelleenyritys kahdesti), ankkuri löytyy HTML:stä, sisällysluettelossa sama kerta, numero, nimi ja pisteet (PDF: `pdftotext` ja sama haku), `vara`-linkki 200. Tulos kirjoitetaan työnkulun yhteenvetoon (`GITHUB_STEP_SUMMARY`) ja artefaktiksi; vika → työnkulku epäonnistuu (punainen vain tässä työnkulussa).
- **Kuka reagoi:** koordinaattori katsoo työnkulun viikkoajon samalla kun se katsoo `main`:n ajon, ja kirjaa löydetyt viat työjonoon (ei GitHub Issues). Korjaus: ankkuri/URL korjataan tai rivi poistetaan `tila = hylatty`; kerran kuussa riittää, koska linkki ei ole kriittinen oppimisen kannalta.
- **Hiljainen sisältömuutos:** sisällysluettelovertailu havaitsee, jos YTL julkaisee koesivun uudelleen eri numeroinnilla (kuten alustavista lopullisiin; sivun yläosassa "Lopulliset hyvän vastauksen piirteet 12.11.2026").
- **Kohtuullisuus:** viikoittain noin 17 koesivua (ei yksi pyyntö per rivi), jotta YTL:n palvelinta ei kuormiteta; sama sivu haetaan kerran. Pyynnöissä ei lähetetä mitään henkilötietoja.
- **Varalogiikka sivulla:** ei automaattista; rikkinäinen rivi poistetaan PR:llä, ja jos koko kausi katoaa, `vara`-linkki otetaan käyttöön samassa PR:ssä.

## 8. Työmäärän arvio

**Kokeiden määrä (TARKISTETTU):** 17 koetta (2018 syksy + 16 kokeen sarja 2019 kevät – 2026 syksy). Tehtävät: kevät 2019 – syksy 2026 kymmenen tehtävää (2–11) kullakin kokeella = **160** (audit 2026-12-03) + syksy 2018 yhdeksän tehtävää (2–10; **TARKISTETTU** `pdftotext` 2026-12-04) = **169 numeroitua tehtävää** + Osa I (tehtävä 1) kullakin 17 kokeella.

**Osatehtävät (OLETUS, otanta neljästä kokeesta):** Laskin tänään koesivujen id- ja numerointimerkinnöistä (`N.M`) neljältä kokeelta (2021 syksy, 2023 syksy, 2025 kevät, 2026 syksy; karkea regex, osa osa-numeroista voi puuttua tai olla yli laskettu). Osa I on 10 monivalintaa (**TARKISTETTU** 2025 kevät: "osatehtävässä 1.1–1.10", 2 p kukin; muiden kokeiden Osa I:n kymmenen kohtaa **OLETUS**). Tehtävissä 2–11 osakohtia noin 2–4 per tehtävä (keskimäärin noin 3). Siis noin 10 + 10 × 3 ≈ **35–45 osatehtävää per koe → 17 kokeella noin 600–800, arvio noin 700.** Tämä on suuruusluokka eikä mittaus; tarkka luku saadaan pilotissa ja koneellisesta tehtäväluettelosta (`yo_index.py` listaa osatehtävät).

**Rivit, joita sivusto tarvitsee:** 113 lukua (FY1–FY8 `curriculum.json`: 8+8+16+16+17+16+16+16) × 3–6 = 340–680 riviä, jos jokaiselle luvulle löytyy 3–6 osuvaa. **Moni luku ei saa 3 riviä** (esim. soveltavat luvut, ääniympäristö, ydinturva), joten realistinen määrä on 250–450 riviä (**OLETUS**). Näytettävien rivien osuus kaikista osatehtävistä on alle puolet.

**Yhden rivin työ (OLETUS, ei mitattu):** kerääjä 2–4 min (lukeminen, aihe, luku) kun koesivun teksti on luettu kerran per koe; toinen lukija 1–2 min; kone 0 min. Noin 5 min per rivi kahdella lukijalla → 250–450 riviä ≈ **20–40 työtuntia** ihmistä vastaava, tai agenttina noin 17 koeluentaa. Token-arvio: yhden kokeen luku ja osatehtävien poiminta noin 100–150 k tokenia per lukija (**OLETUS**, koesivu on 0,5–1 MB HTML:ää, lukeminen vaatii tiivistyksen tai tekstiuuton), eli koko aineiston läpikäynti kerran noin 2–3 M tokenia, kahdella lukijalla noin 4–6 M. Mittaa pilotissa ennen kuin luku lukitaan.

**Kaksitasoinen työ vähentää kustannusta:** tehtävätason luokitus (169 + Osa I ei vielä) kertoo, mihin kurssiin tehtävä osuu; osatehtävätason luku tehdään vain tehtäville, jotka kurssille valitaan. Kurssit tehdään yksi kerrallaan (sama tiedosto), mutta aineiston lukeminen kokeittain palvelee kaikkia kursseja (jokainen koesivu luetaan kerran, ja luetut tehtävärivit tallennetaan `yo/tehtavat.json`:iin kaikille kursseille).

## 9. Rivimäärä per luku ja valintaperuste

**Ehdotus: 0–6 riviä per luku, normaalisti 3–6, uusimmat ensin.** Alle kolme riviä sallitaan, jos luvulle ei löydy tarkistettua osuvaa osatehtävää; silloin lohko näyttää vain ne, tai ei mitään. Rivien täyttäminen "pakolla" aiheuttaa viitteitä, jotka sivuavat vain luvun aihetta, ja se on juuri se virhe, jota ei haluta.

**Valintaperuste (järjestyksessä):**
1. Osatehtävän pääaihe on tämä luku (`paaluku`). Jos osatehtävä vaatii myös myöhemmän luvun asiaa, se näytetään vasta siinä luvussa (opiskelija ei näe osatehtävää, jota hän ei vielä pysty ratkaisemaan).
2. Uusimmat ensin (kerta laskevasti), koska uudempi kysymystyyli kertoo, mitä nyt kysytään; vanhemmat vain täytteeksi.
3. Tyyppien vaihtelu: vähintään kaksi eri tyyppiä (esim. laskenta ja selitys tai kuvaaja), jos valinnanvaraa on.
4. Vanhan opetussuunnitelman tehtävä vasta, kun `ops = lops2016-sama` (sisältö kuuluu moduuliin); `ero` näkyy riviltä vain, jos se vaikuttaa ratkaisemiseen (muuten sisäinen).
5. Sama osatehtävä voi esiintyä kahdessa luvussa vain jos molemmissa on omat `luvut`; tehtävän eri osakohdat ovat eri rivejä (kohta 3).

Valintaa ei tehdä pisteiden mukaan eikä "vaikeusasteen" (YTL ei anna sitä). Valinta on `yo/tehtavat.json`:n `luvut` + järjestys; rakennus ottaa enintään 6 uusinta, ja `yo_index.py check` varoittaa luvusta, jossa on alle kolme tai yli kuusi riviä.

## 10. Vuosittainen päivitys

- **Rytmi:** kaksi kertaa vuodessa, kun lopulliset hyvän vastauksen piirteet on julkaistu (syksyn koe: marraskuun puolivälissä; esim. syksy 2026 lopulliset 12.11.2026 (**TARKISTETTU** 2026-12-04, koesivun yläosa); kevään koe: toukokuussa; 2025 kevät lopulliset 13.5.2025 (**TARKISTETTU** 2026-12-04)). Alustavat piirteet julkaistaan koepäivänä aikaisintaan klo 17.15 (**TARKISTETTU** 2026-12-04, https://www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/hyvan-vastauksen-piirteet); rivejä ei lisätä alustavista, vain lopullisista.
- **Työ:** koordinaattori ajastaa kaksi toistuvaa muistutusta (touko- ja marraskuu) ja lisää työjonoon kohdan "YO-hakemisto: <kerta>"; työ: luetaan uusi koe (10 uutta tehtävää + Osa I), lisätään tehtävä- ja osatehtävärivit, toinen lukija, kone, opettajan otos. Arvio: yksi koe 100–150 k tokenia per lukija (**OLETUS**). Kun uusi kerta tulee, vanhin kerta *ei* poistu tiedostosta; sivu näyttää vain uusimmat.
- **Mitä uusi kerta muuttaa:** rakennus valitsee joka luvulle uusimmat 3–6, joten uusi rivi voi syrjäyttää vanhimman näytetyn rivin; muutos on PR, jossa `yo_index.py` listaa, mitkä luvut muuttuvat, ja ulkoasun delta-katselmointi koskee vain niitä sivuja (`scripts/ci_scope.py`).
- **Muistutus hallitus:** `yo_index.py check` varoittaa (ei estä), jos viimeisin kerta on yli 8 kuukautta vanha.

## 11. Päätettävät asiat (opettajalle)

| # | Päätös | Vaihtoehdot | Suositus |
|---|---|---|---|
| 1 | **RATKAISTU (opettaja 2026-12-04): ei kysytä; viite = koekerta, tehtävän numero, oma aiheriviin ja linkki.** Kysytäänkö YTL:ltä kirjallinen vahvistus siitä, saako sivusto näyttää kerran, numeron, YTL:n tehtävännimen, pisteet ja oman aiheriviin, sekä linkin | a) ei kysytä, viite rajataan kuvaukseen ja linkkiin · b) kysytään (lautakunta@ylioppilastutkinto.fi, osoite YTL:n sivulla) ennen julkaisua · c) vain linkki ja kerta+numero, ei nimeä | **b** pilotin aikana; julkaisu odottaa vastausta tai opettajan päätöstä. Jos opettaja ei kysy: **c** (ei YTL:n antamaa nimeä) on varmin. |
| 2 | **RATKAISTU pilotille (opettaja 2026-12-04): pilotissa vain Osa II:n tehtävät; Osa I myöhemmin.** Osa I:n monivalintakohdat (1.1–1.10) | a) mukaan (rivimäärä noin kaksinkertainen, tarkin luku-osuma) · b) ei mukaan · c) vain ne, jotka osuvat moduulin ydinaiheeseen | **a**, koska ne ovat juuri lukukohtaisia; viitataan kohtaan numerolla `1.3`, ei tehtävällä 1 |
| 3 | Lohkon paikka lukusivulla | a) *Testaa ja arvioi* -vaiheen viimeinen lohko · b) oma kortti sivun lopussa · c) oma sivu | **a** |
| 4 | Uudet tekstit T1–T4 (kohta 6) ja `aihe`-rivien kieli | a) hyväksytään T1–T4 sellaisenaan, `aihe` vain suomeksi · b) T2 pois (ei ohjetta) · c) muotoillaan | **a**; **b** jos yleislinja "ei tekstiä lisätä" painaa (T2 on ainoa ei-pakollinen) |
| 5 | Rivejä per luku | a) 0–6, normaalisti 3–6, uusimmat ensin (suositus) · b) tarkasti 3–6 · c) 1–3 | **a** |
| 6 | **RATKAISTU (opettaja 2026-12-04): FY6.** Pilottikurssi | a) FY6 Sähkö: 22 tehtävää opettajan jakaumassa, selkeä aihe, vähän useamman moduulin tehtäviä · b) FY8 (25 tehtävää, ydinfysiikka, vähän sivuamia) · c) FY4 (25, useita sivuamia) | **a** FY6 |
| 7 | Hyvän vastauksen piirteet | a) vain linkki (suositus) · b) oma yhden lauseen "tässä näkyy ..." -rivi | **a**: oma rivi lähenee pisteytysohjeen parafraasia, jota ei saa tehdä |
| 8 | **RATKAISTU (opettaja 2026-12-04): ei valmista luokittelua; luokittelu tehdään itse ja oletukset merkitään.** Opettajan oma tehtäväkohtainen luokittelu (160) | a) opettaja antaa jos on ja saa käyttää · b) ei | **a**, jos on: säästää tehtävätason luokituksen; auditin otos oli 52/160 ja 23 % tulkinnanvaraisia |
| 9 | Vanhan opetussuunnitelman tehtävät | a) mukaan, jos sisältö kuuluu LOPS 2019:n moduuliin, `ero` merkitään (opettajan sääntö) · b) vain LOPS 2019 -koekerrat | **a**; `ops`-kenttä pidetään |
| 10 | Linkkivalvonta | a) oma viikkotyönkulku, ei estä yhdistämistä (suositus) · b) osa `fysiikkalabra-ci`:tä · c) vain käsin | **a** |
| 11 | Päivitysrytmi ja vastuu | a) kaksi kertaa vuodessa lopullisten piirteiden jälkeen, koordinaattori ajastaa · b) vuosittain | **a** |

## Päätökset (opettaja 2026-12-04, B 232–233)

Opettaja 2026-12-04: "Mennään suositusten mukaan" (B 232–233, kirjattu PR #1092:ssa; koordinaattorin välittämä). **Kaikki 11 päätöstä on ratkaistu:**

| # | Ratkaisu |
|---|---|
| 1 | Ei kysytä YTL:ltä; viite = koekerta, tehtävän numero, oma aiheriviin ja linkki (aiemmin ratkaistu) |
| 2 | Pilotissa vain Osa II:n tehtävät; Osa I:n monivalinnat myöhemmin vaihtoehtona (aiemmin ratkaistu) |
| 3 | a: lohko *Testaa ja arvioi* -vaiheen viimeisenä lohkona |
| 4 | a: T1–T4 hyväksytty sellaisenaan (fi); en ja fi-easy A1:n mukaan; `aihe` vain suomeksi |
| 5 | a: 0–6 riviä per luku, normaalisti 3–6, uusimmat ensin |
| 6 | FY6 (aiemmin ratkaistu) |
| 7 | a: hyvän vastauksen piirteistä vain linkki, ei omaa riviä |
| 8 | Opettajalla ei ole valmista luokittelua; luokittelu tehdään itse ja oletukset merkitään (aiemmin ratkaistu) |
| 9 | a: vanhan opetussuunnitelman tehtävä mukaan, jos sisältö kuuluu LOPS 2019:n moduuliin; `ero` merkitään |
| 10 | a: linkkivalvonta omana viikkotyönkulkunaan, ei estä yhdistämistä |
| 11 | a: päivitys kaksi kertaa vuodessa lopullisten piirteiden jälkeen; koordinaattori ajastaa |

Taulukon "Suositus"-sarake kohdassa 11 on näin toteutunut päätös; toteutus alkaa vasta koordinaattorin luvalla työjonokohdasta 47.

## 12. Pilotti: FY6 (Sähkö)

*Opettajan tehtävänanto sanatarkasti:* "Suunnittele Ruukkilabralle (lukion fysiikan avoin verkkomateriaali, LOPS 2019, FY1–FY8) YO-tehtävien hakemisto. Olen sen opettaja. Idea: jokaisen luvun lopussa on lyhyt lista saman aiheen vanhoista fysiikan ylioppilaskoetehtävistä ja linkki tehtävään sekä hyvän vastauksen piirteisiin. Opiskelija näkee heti, miten luvun asiaa on kysytty kokeessa." Reunaehdot: ei kopioida tehtäviä eikä pisteytysohjeita, vain viite ja linkki; jokainen viite tarkistetaan itse tehtävästä; vain digitaaliset kokeet syksystä 2018; yksi tehtävä voi kuulua useaan lukuun, osatehtävät erikseen; FY9 käyttää samaa tietolähdettä.

**Pilotin laajuus.** Kurssi FY6 (16 lukua `curriculum.json`:n mukaan: fy6-1 … fy6-16). Vaiheet: (1) `yo/kerrat.json` ja `yo/tehtavat.json`:n tehtävätason siemen kaikille 17 kokeelle (koneluettu, ei luokittelua); (2) FY6:n osatehtävätason rivit kaikilta 17 kokeelta, vain Osa II:n tehtävät (2–11; opettaja 2026-12-04); Osa I:n monivalintakohdat (1.1–1.10) jäävät myöhempään vaiheeseen vaihtoehtona (arvio: noin kaksinkertaistaa rivimäärän, tarkimmat luku-osumat); (3) toinen lukija, kone, opettajan hyväksyntä; (4) ulkoasu yhdelle luvulle (esim. fy6-4) ja delta-katselmointi; (5) mittaukset: minuutit ja tokenit per rivi, osatehtävien lukumäärä, virheet joita toinen lukija löysi; (6) päätös laajentamisesta tai muutoksesta.

**Hyväksymiskriteerit.** Jokainen FY6:n näytettävä rivi: kerta, numero, nimi ja pisteet täsmäävät koneellisesti sivuun; toinen lukija on luokitellut itse ja `luvut` täsmäävät tai opettaja on ratkaissut; ankkuri toimii; ei tekstiä, jota opettaja ei ole hyväksynyt; ei mitään kopioitua; luvun sivu 360 px:ssä ilman vaakavieritystä ja linkkialue vähintään 44 px; `check_layout.py` PASS kaikilla leveyksillä.

## 13. Työjonokohta (valmis liitettäväksi `docs/tyojono.md`:hen; ÄLÄ liitä tässä PR:ssä)

```
## 47. YO-tehtävien hakemisto (opettaja 2026-12-04 koordinaattorin chatissa)
Opettajan toimeksianto ja suunnitelma: `docs/audits/2026-12-04-yo-hakemisto-suunnitelma.md` (kohta 12 sanatarkasti; päätettävät asiat kohta 11). Idea: jokaisen luvun lopussa lyhyt lista saman aiheen vanhoista fysiikan YO-tehtävistä (viite: koekerta, tehtävän numero, aihe omin sanoin; ei YTL:n nimeä eikä pisteitä; opettaja 2026-12-04, YTL:ltä ei kysytä) ja linkki YTL:n omalle sivulle. YTL:n tehtäviä ja pisteytysohjeita ei kopioida (`fysiikkalabra/CLAUDE.md` "Never"). Vain digitaaliset kokeet syksystä 2018. Ei seurantaa. Tietolähde on yksi: `yo/tehtavat.json` + `yo/kerrat.json`; FY9:n piirakka lukee sen. Tekstit T1–T4 hyväksytty (B 232–233; en ja fi-easy A1:n mukaan). Jaettujen muutosten PR:t yksin, yhdistetään ensin; opettaja hyväksyy kurssin luku–tehtävä-kartoituksen ja ulkoasun PR:ssä.
- 47.0 Suunnitelma (vain docs, `docs/audits/2026-12-04-yo-hakemisto-suunnitelma.md`): TEHTY; kaikki 11 päätöstä ratkaistu (opettaja 2026-12-04, B 232–233 ja aiemmat; ks. suunnitelman kohta "Päätökset").
- 47.1 Tietomuoto ja tarkistin (jaettu, yksin, yhdistetään ensin): `yo/kerrat.json`, `yo/tehtavat.json`, `scripts/yo_index.py` (`check`, `check --online`, `stats`), skeema ja testit (`scripts/test_yo_index.py`: URL-mallit, kentät, luvut olemassa, pisteet, ankkurit, kuvitteellinen esimerkki ei mene rakennukseen); audit-taulukon (160 tehtävää) tuonti tehtävätasolle `tila = luonnos`; syksyn 2018 PDF:n tehtävät mukaan (169 numeroitua tehtävää + Osa I). Ei sivumuutosta. Hyväksymiskriteeri: `yo_index.py check` PASS, jokainen kerran, numero, nimi ja pisteet verrattu koneellisesti YTL:n sivuun.
- 47.2 Linkkivalvonta (jaettu, `.github/workflows/`; yksin): `yo-linkit.yml` (viikoittain + käsin), ei estä `fysiikkalabra-ci`:tä; tulos yhteenvetoon ja artefaktiksi; testi mallilla ilman verkkoa. Hyväksymiskriteeri: rikkinäinen linkki (testidata) tuottaa epäonnistuneen ajon ja selkeän raportin; `main` ei muutu punaiseksi.
- 47.3 Pilotti FY6: kaikki 17 koetta, vain Osa II:n tehtävät (Osa I:n monivalinnat myöhemmin, vaihtoehtona), FY6:n osatehtävärivit, toinen lukija, kone, opettajan hyväksyntä (B-kirjaus koordinaattorin kautta); mittaa minuutit ja tokenit per rivi ja osatehtävien lukumäärä (korvaa suunnitelman arvion). Muuttaa vain `yo/tehtavat.json`:n FY6-rivejä (ja `yo/kerrat.json`:n puuttuvia kertoja). Kurssin kohta 47.1:n jälkeen.
- 47.4 Luvun lopun lohko (jaettu: `templates/lesson.html`, `scripts/build.py`, `lang/*`; yksin): T1–T4 sellaisenaan (hyväksytty), ulkoasu 360 px ja delta-katselmointi vain muuttuneille FY6-sivuille. Ei lohkoa luvulle, jolla ei ole tarkistettuja rivejä. Kohta 47.3:n jälkeen.
- 47.5 Kurssi kerrallaan: FY4, FY8, FY5, FY3, FY7, FY1–FY2 (järjestys opettajan päätöksen mukaan; yksi kurssi yksi PR; sama kurssi peräkkäin). Kohta 47.3:n mittausten ja opettajan hyväksynnän jälkeen.
- 47.6 FY9:n piirakan siirto lukemaan `yo/`-tiedostoa (`yo_index.py stats`; korvaa käsin kirjoitetun piirakan vasta, kun rivit on tarkistettu; FY9-sisältö ja kuva hyväksytään PR:ssä). Kohdan 44 mukainen FY9-PR-jono.
- 47.7 Päivitys (toistuva, touko- ja marraskuu, lopullisten piirteiden jälkeen): uusi kerta riveiksi, toinen lukija, kone, opettajan otos; koordinaattori ajastaa muistutuksen.
```

## 14. Riskit ja avoimet asiat

- **Ei oikeudellista lausuntoa.** YTL:n sivu viittaa lakiin ja tekijänoikeusneuvoston lausuntoon; en tee oikeudellista päätelmää. Linkkien ja viitteen sallittavuus on OLETUS kunnes opettaja päättää kysymisestä (päätettävä 1).
- **YTL voi siirtää tiedostoja.** Pysyvyyttä ei ole luvattu; valvonta (kohta 7) ja `vara`-linkki ovat korjaus, ei estokeino.
- **Alustava kevät 2019 -PDF** (`prel`): lopullista ei löytynyt (404); rivit ovat alustavan mukaisia, kunnes lopullinen löytyy (YTL:n "Alustavat hyvän vastauksen piirteet" ovat "suuntaa-antava kuvaus", **TARKISTETTU** 2026-12-04, kausisivu 2013–2019).
- **Opiskelija näkee vastauksen heti piirteiden linkistä.** YTL:n sivu yhdistää tehtävän ja piirteet; ohjeteksti T2 neuvoo yrittämään ensin (päätettävä 4 ja 7).
- **Rivit voivat vanhentua opetussuunnitelman muutoksessa.** `ops`- ja `ero`-kentät ja vuosipäivitys pitävät tämän näkyvissä.
- **Tämän suunnitelman luvut eivät ole mittauksia** (kohta 8): pilotti korvaa arviot.
- **Seurantaa ei ole:** hakemisto ei tallenna mitä opiskelija avaa; linkit ovat tavallisia ulkoisia linkkejä.
