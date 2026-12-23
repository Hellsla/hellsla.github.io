# Valikko: Materiaalit, haku yläpalkissa, Opettajalle ja Sivustosta alatunnisteessa (2026-12-23)

Koordinaattorin välittämä suunnitelma (opettajan hyväksyntä ei ole vielä `docs/hyvaksynnat.md`:ssä; kirjattava ennen yhdistämistä):

1. Kirjavinkit, Kuuntele ja katso, Vihkot, Kaavat ja Käsitetakomo ovat yksi kohta **Materiaalit** (uusi käyttöliittymäteksti
   `site.materials`; englanniksi Materials). Kohta on avattava ryhmä, joka näyttää linkit nykyisillä nimillään; uutta sivua ei ole.
2. Haku ei ole valikon rivi; suurennuslasi on yläpalkissa kaikilla leveyksillä (ennen se piilotettiin alle 420 px:n).
3. Opettajalle ja Sivustosta ovat alatunnisteessa. Alatunnisteen entinen Työkalut-linkki (sama sivu kuin Opettajalle)
   on jätetty paikalleen, kunnes opettaja päättää, yhdistetäänkö ne.
4. Etusivun ja hakusivun pikalinkeiksi jäävät Simulaatiot ja YO-kertaus (Kaavat ja Käsitetakomo siirtyivät valikkoon).
   360 px:ssä pikalinkit mahtuvat nyt yhdelle riville: ensimmäinen kurssilaatta alkaa kohdasta 520 px (ennen 571 px).
5. Kaavasivun johdanto (fi, en): "MAFY-taulukoiden nimillä" → "taulukkokirjan nimillä" opettajan sanamuodolla.
   Selkosuomen johdannossa sanaa ei ollut; sitä ei muutettu.

Valikossa ja yläpalkissa: Moduulit (etusivun yläpalkissa ei, kuten ennenkin), Näin opiskelet, Materiaalit.

## Kuvat (vasemmalla tai ylempänä ennen, sitten jälkeen)

360 px, etusivu ja luku, valikko auki:

![valikko 360](valikko-360.png)

1280 px, etusivu ja luku, Materiaalit auki:

![valikko 1280](valikko-1280.png)

Alatunniste 360 ja 1280 px:

![alatunniste 360](alatunniste-360.png)
![alatunniste 1280](alatunniste-1280.png)

Selkeä suomi ja English, 360 px:

![kielet 360](kielet-360.png)

Etusivu 360 ja 1280 px (pikalinkit):

![etusivu 360](etusivu-360.png)
![etusivu 1280](etusivu-1280.png)

## Opettajan päätettäväksi

- **Selkeä suomi ja English 360 px:ssä**: suurennuslasi, valikkopainike ja pitkä kielen nimi eivät mahdu sanan
  Ruukkilabra viereen. Tässä toteutuksessa näillä kahdella kielellä näkyy alle 420 px:n vain logomerkki (linkin nimi
  säilyy ruudunlukijalle). Vaihtoehdot: yläpalkki kahdelle riville (+52 px) tai suurennuslasi pois näillä kielillä
  kapealla näytöllä. Suomenkielinen sivu mahtuu sellaisenaan.
- **Työkalut ja Opettajalle** alatunnisteessa vievät samalle sivulle: pidetäänkö molemmat vai yksi linkki.
- Linkit vaihtuvat valikkopainikkeeksi edelleen alle 1152 px:n. Kolme kohtaa mahtuisi jo paljon kapeampaan; rajaa
  ei ole muutettu tässä.
