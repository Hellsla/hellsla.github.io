# C. Visuaaliset ehdotukset

**Tila: valmis (mockupit ovat staattisia luonnoksia).** Lähde: `mockupit/mockupit.html` (ei JavaScriptiä, ei ulkoisia resursseja, esitysten omat värit ja fontit); kuvat `mockupit/*.jpg` on otettu siitä. **Mockupien kestot, diamäärät ja ryhmittelyt ovat paikanpitäjiä, eivät mitattuja tai päätettyjä.** Visuaalinen identiteetti (Ruukkilabra: kerma `#f7f3ec`, tummanvihreä `#1a4d2e`, oranssi aksentti; väripalkki; Fraunces + Plus Jakarta Sans; Kiviruukki: oma tyylinsä) säilyy; mitään uutta tyyliä ei ehdoteta.

## C.1 Katalogi: kolme vaihtoehtoa

| | A lista | B ruudukko | C esittelyesitys + ryhmitellyt kortit |
|---|---|---|---|
| Kuva | `mockupit/C1A-lista.jpg` | `C1B-ruudukko.jpg` | `C1C-esittelyesitys-ryhmat.jpg` |
| Rakenne | Nykyisen kaltainen kortti riville; lisätty esikatselu, kysymys, kesto, diamäärä, yleisö, kielet, päivitysaika, Esitä / Lue | 3 saraketta, esikatselu pääosassa, suodatinpillit (aihe) | Yksi esittelykortti ("aloita tästä": lippulaiva, 15 / 30 min -napit), sen alla kolme ryhmää portfolion kolmen kysymyksen mukaan |
| Etu | Pienin muutos, helppo ylläpitää, toimii 20 esitykseen asti | Visuaalinen, selattava | Selkein reitti uudelle yleisölle; portfolion kolme kysymystä näkyvät rakenteena; lippulaiva löytyy |
| Haitta | Ei erota lippulaivaa; neljä kysymystä ei erotu | Esikatselukuvat pitää generoida; korttiteksti lyhyt | Eniten suunnittelua; ryhmittely on sisällöllinen päätös (opettaja) |
| Kustannus | S | M | M |

**Suositus: C**, toteutettuna listakorttien (A) rikkailla kentillä kaikissa ryhmissä; ruudukko (B) vasta jos esityksiä on yli noin kymmenen. Perustelu: katalogilla on kaksi tehtävää (löytää esitys ja kertoa miksi); portfolion kolme kysymystä ovat opettajan oma kehys; esikatselu ja diamäärä generoidaan buildissa, joten sisältöä ei kirjoiteta kahteen kertaan (D.2). Ryhmittely (mikä esitys kuuluu mihin kysymykseen) on **päätös opettajalle**.

**Kortin kentät** (kaikissa vaihtoehdoissa): pieni esikatselu (1. dian pienoiskuva), otsikko, keskeinen kysymys, lyhyt kuvaus, kesto, diamäärä, yleisö, päivitysaika, kielet, esitystila (Esitä), lukutila (Lue), napit *Esitä* ja *Lue esitys*. **Mitkä näistä ovat generoituja ja mitkä käsin kirjoitettuja:** generoituja: esikatselu, diamäärä, kielet, päivitysaika; käsin (esityksen `data-*`-metatiedoissa): keskeinen kysymys, kuvaus, kesto, yleisö. "Kesto" on esittäjän oma arvio, ei mittaus, ja merkitään niin.

## C.2 Esitystila
`mockupit/C2-esitystila.jpg`. Yläpalkki: **Esitä | Lue | Sisällys | Koko näyttö | EN** (+ ajastin). Alapalkki: edellinen / seuraava, dianumero ja kokonaismäärä, edistymispalkki, **reveal-ilmaisin** (pisteet: täytetty = paljastettu, oranssi = seuraava; teksti "askel 3 / 5"), "Näytä koko dia" ja "Seuraava dia". Ilmaisin on ohjausrivillä, ei dian sisällössä (ei lisää tekstiä diaan; esityksen UI-teksti on esityksen omaa). Näppäimet: nuolet, Shift+nuolet (dia kerrallaan ohi askeleiden), Space, Home, End, F, A (näytä koko dia), O (yleiskatsaus), R (aloita alusta tai reveal; **päätös**, E-moottori), L (lukutila), ? (ohje), Esc (sulje).

## C.3 Lukutila
`C3-lukutila.jpg`. Jatkuva vieritys, kaikki reveal-sisältö näkyvissä, **sisällysluettelo** (vasen reuna, nykyinen korostettu; mobiilissa ylävalikko), jokaisella dialla **linkki dian osoitteeseen**, selittävä teksti (puhujan muistiinpano muunnettuna lukijalle), viitteet, laajennettavat kaaviot ja taulukot (`<details>`), animaation toisto valinnaisena (ei automaattisesti), tulostusystävällinen. **Sama sisältölähde** kuin esitystilassa (sama HTML; D.3). Aseman säilyminen tilanvaihdossa: `Esitä ↔ Lue` säilyttää dian numeron/id:n (`#agentti`).

## C.4 Dia-yleiskatsaus (valopöytä)
`C4-yleiskatsaus.jpg`. Ruudukko dia-pienoiskuvista (CSS-skaalattuja klooneja), nykyinen dia korostettu, Enter siirtyy, Esc sulkee; dian otsikko ja askelmäärä pienoiskuvan alla. Toimii myös hyppyvalikkona mobiilissa.

## C.5 Puhujan muistiinpanot
`C5-puhujan-muistiinpanot.jpg`. Esittäjän näkymä toisessa ikkunassa: nykyinen dia, seuraava dia/askel, muistiinpanot, ajastin. Tekninen arvio D.8.

## C.6 Tiivistetty tiheä dia
`C6-tiivis-dia.jpg`. Kielitietoinen dia 7: taulukko → yksi suurennettu rivi kerrallaan (22 px+), reveal-ilmaisin "rivi 1 / 4", koko taulukko vain lukutilassa. Sama periaate: reflective 23 ja 25 (yksi esimerkki kerrallaan), Kiviruukki 9 (2–3 organisaatiota, loput liitteeseen).

## C.7 Mobiiliasettelu (390 px)
`C7a-mobiili-esitys.jpg`, `C7b-mobiili-luku.jpg`. Esitystila: yksi kortti, 17 px+ teksti, alapalkki (‹ n/N › ⛶); vaakavieritys ei saa vaihtaa diaa (E-moottori-5); iframe/kuva ei nielaise pyyhkäisyä. Lukutila on oletus pienellä näytöllä, jos dia on liian tiheä (esim. taulukko).

## C.8 Kehitystyön animaation käyttöliittymä
`C8-kehitystyon-animaatio.jpg`. **Skenenavigaattori** (vasen lista, linkit `#skene`-osoitteisiin), **nykyisen sijainnin ilmaisin** (korostettu laatikko + "skene 3 / 5"), **staattinen koko arkkitehtuurikaavio** (yksi kuva, zoomattava) ja **yksinkertaistettu yleisnäkymä** (mobiili), sanasto (agentti, harness, skill, PR, CI), **uusinta**-painike, kielen säilyminen. **Tasomerkit:** *toteutettu* / *havainnollinen* / *tulevaisuus* (väri + sana, ei pelkkä väri). Yksi konkreettinen tehtävä läpi järjestelmän ("FY4-oppitunnin luominen", 13 vaihetta) ja esimerkki, jossa arvioija hylkää ehdotuksen. SVG skaalautuu ilman `min-width: 680 px` -pakkoa (mobiilissa vierityksen sijaan yksi skene kerrallaan).

## C.9 Esitysten suunnittelustandardi (ehdotus)

| Asia | Sääntö |
|---|---|
| Tiheys | 30–50 sanaa tavallisella dialla; yli 50: siirrä muistiinpanoihin tai lukutilaan; lähde- ja taulukkodiat poikkeuksia |
| Reveal | 2–4 askelta dialla; yli 4: ryhmittele `data-f`-arvolla; jokaisella askeleella yksi uusi asia |
| Kuva | yksi kuva dialla; kuva ei paljasta sitä, mitä dia kysyy (pedagogiikka dia 5) |
| Kappaleet | ei pitkiä kappaleita; luettelo ≤ 5 riviä |
| Typografia | otsikko 1,7–2,9 em; runko ≥ 1 em (≈ 24 px 1280 px:llä); pienin sallittu esitysteksti 14 px mobiilissa, 18 px projisoituna; tiivistetty merkki (`.tiny`) vain lähteille |
| Otsikko | viesti, ei aihe ("Agentti: malli valitsee askeleet itse", ei "Agentti") |
| Väri | `--hot-text` pienelle tekstille (kontrasti ≥ 4,5:1); väri ei yksin kanna merkitystä |
| Kaavat | oikea matemaattinen merkintä (fi pilkku, en piste; ohut väli ennen yksikköä); sama merkintä fi ja en |
| Esimerkit | keksitty / havainnollinen / dokumentoitu merkitään näkyvästi |
| Lopetus | portfolio-dia: keskeinen viesti, esimerkki, 1–2 liittyvää esitystä, demo-linkki, lisälukemista, URL/QR |
| Muistiinpanot | fi + en jokaisella dialla (`aside.notes`) |
