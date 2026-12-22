# 88.5 Kaksikielinen käsitetila: suunnitelma (vaihe 1)

Hyväksytty rivi: B 416 (brief `docs/briefs/itsenainen-opiskelu-2026-12-13-suunnitelma.md`, 88.5 ja päätös 8). Tässä PR:ssä on vain
suunnitelma ja mallikuvat. Kuvat on tehty luvun `fy4-2` esikatselusivulle lisäämällä ehdotus selaimessa; koodia ei muutettu.

## Mitä opiskelija näkee

**Kortti (88.5c).** Käännetyllä puolella käsitteen alla on sama käsite toisella kielellä ja pieni kielimerkki. Suomen ja
selkosuomen sivulla englanniksi (EN), englannin sivulla suomeksi (FI). Etupuoli ei muutu, joten vastaus ei paljastu kumpaankaan
suuntaan. Sama korttikomponentti on luvussa, Käsitetakomossa, kertauspakassa ja Sovella-sivulla.

| | nyt | ehdotus |
|---|---|---|
| 360 px | ![](kortti-nyt-360.png) | ![](kortti-ehdotus-360.png) |
| 1280 px | ![](kortti-nyt-1280.png) | ![](kortti-ehdotus-1280.png) |

**Luvun käsitteet (88.5b), pilotti FY4.** Teorian loppuun tulee suljettu laatikko: käsite · toisen kielen käsite, määritelmä sivun
kielellä ja linkki *Kaikki moduulin kortit →*. Jos luvulla ei ole kortteja, laatikkoa ei ole. Kuvat avattuina:
[360 px](laatikko-ehdotus-360.png), [1280 px](laatikko-ehdotus-1280.png).

Huomio kuvista: `fy4-2`:ssa on 16 korttia, joten avattu laatikko on puhelimessa noin kuusi näytöllistä. Samat käsitteet ovat jo
Tiivistelmän jälkeisinä painikkeina (määritelmä ponnahdusikkunassa) ja Esimerkkien korteissa. Laatikon uusi hyöty on parit yhtenä
listana.

**Haku (88.5a).** `acceleration` löytää suomen haussa Kiihtyvyyden ja `kiihtyvyys` englannin haussa Accelerationin. Näkyvä rivi on
sivun kielellä, uusia tekstejä ei ole.

## Mistä tekstit tulevat

`kortit/fy*.json` ja `kortit/en/fy*.json`, parit pysyvällä `id`:llä (briefin mittaus: 691 paria, ei yhtään identtistä). Sisältöä ei
kirjoiteta eikä käännetä. fi-easy käyttää suomen kortteja. Jos pari puuttuu, riviä ei näytetä.

## Mitä muutetaan

| Tiedosto | Muutos |
|---|---|
| `scripts/concept_cards.py` | rakennus liittää korttiin kentän `pari` (sivujen data, julkaistu `site/kortit/*.json`, JavaScriptitön lista); `check` vaatii parin jokaiselle kortille; laatikko (b) |
| `templates/kortit.js` | parin rivi kortin kääntöpuolelle (molemmat suunnat) ja ponnahdusikkunaan, `lang`-attribuutti |
| `templates/site.css` | rivin, kielimerkin ja laatikon tyyli |
| `scripts/build.py`, `scripts/inquiry.py` | laatikon paikka Teorian lopussa |
| `lang/{fi,en,fi-easy}.json` | alla olevat tekstit |
| `scripts/haku.py` | parin nimi käsiterivin hakusanaksi (a) |

`lesson.md`:t ja korttien tekstit eivät muutu, joten yksikään katselmointi ei vanhene.

## Testit

- `concept_cards.py check`: jokaisella kortilla on pari toisella kielellä.
- Uusi selaintesti (CI-askel): etupuolella ei ole toisen kielen nimeä; takapuolella on oikea pari ja oikea `lang` kaikilla kolmella
  sivukielellä, myös Määritelmä ensin -suunnassa; laatikko on kiinni, siinä on luvun kaikki kortit, ja sitä ei ole ilman kortteja.
- Ääneenluku: laatikko jätetään pois luettavista lohkoista, jotta tallenteiden lohkot eivät muutu (`test_readaloud.py`).
- `check_layout.py` (kahdeksan leveyttä, avatut tilat), `check_a11y.py`, haun osumatesti molempiin suuntiin.
- Visuaalinen katselmointi kuvista (b ja c), kuten brief sanoo.

## PR-jako (jaetut muutokset, yksi kerrallaan)

1. **Kortti (c):** parien liittäminen, kääntöpuoli, ponnahdusikkuna, testit.
2. **Laatikko (b), FY4:** pilotin jälkeen erillinen päätös muista moduuleista.
3. **Haku (a):** vasta kun hakuindeksi on mainissa (avoimet #1722 ja #1731).

88.3 (#1744) koskee kielen vaihtoa, ei näitä tiedostojen kohtia; pienet päällekkäisyydet `site.css`:ssä mahdollisia.

## Uudet käyttöliittymätekstit (opettajan lupa tarvitaan)

| Kohta | fi | en | fi-easy |
|---|---|---|---|
| Laatikon otsikko | Käsitteet suomeksi ja englanniksi | Concepts in English and Finnish | Käsitteet suomeksi ja englanniksi |
| Kielimerkki kortissa | EN | FI | EN |

Ruudunlukija ohittaa merkin ja lukee nimen sen omalla kielellä (`lang`).

## Avoimet päätökset

1. **Kielimerkki EN / FI kortissa?** Suositus: kyllä. Ilman sitä toinen nimi näyttää synonyymiltä tai alaotsikolta.
2. **Pari myös ponnahdusikkunaan** (Teorian alleviivatut käsitteet ja painikkeet)? Brief mainitsee vain kortin. Suositus: kyllä; sama
   kortti, sama rivi, ei uutta tekstiä.
3. **Laatikko (b) FY4-pilottina?** Päätös 8 on jo hyväksytty. Suositus: toteutetaan edellä olevalla otsikolla, suljettuna. Jos
   pituus tai toisto häiritsee, b voidaan jättää pois ja luottaa kohtaan 2.
4. **Järjestys?** Suositus: c ensin, sitten b, a heti kun haku on mainissa.
