# Vihkojen tulostustarkistus 23.12.2026

**Tulos: yksikään FY1–FY8-vihko ei ole tulostusvalmis.** Kaikissa lukujen QR-koodit ovat rikki, ja FY4–FY8:ssa neliöjuuret
tulostuvat tyhjinä. Lisäksi julkaistut PDF:t (7.12.) ovat jäljessä sivustosta. Kolme pääsyytä korjautuu yhdessä jaetussa
muutoksessa (`scripts/print_book.py`) ja vihkojen uudelleenjulkaisulla. Jos FY4–FY8-vihkoja on jo tulostettu julkaistuista
tiedostoista, niissä on tyhjät neliöjuuret.

Vain raportti: sivuja, sisältöä ja koodia ei muutettu.

## Mitä tarkistettiin ja miten

- **Julkaistut** (`booklets/`, mitä opettaja lataa Vihkot-sivulta): 58 A5-osaa ja FY9-kertausvihko. Koneellinen tarkistus
  (QR, neliöjuuret, sivumäärä, sisällys, katkenneet vastaukset) ja tekstivertailu uusiin. Silmällä vain yksittäiset sivut ja
  FY1 osa 1 sekä kertausvihko kokonaan.
- **Uudet**, rakennettu nykyisestä mainista `print_book.py`:llä: 29 fi-, 29 en- ja 29 fi-easy-osaa. **Kaikki sivut katsottu
  kuvina kontaktiarkeilla**, epäilyttävät täydessä koossa.
- Rakennus vaati `pypdf<7`:n (ks. löydös 4).
- Satulanidonta: A5 kaksi vierekkäin A4-vaakaan on täsmälleen 100 %. Koetaitto FY5 osa 1 meni oikein. Kaikkien osien
  sivumäärä on jaollinen neljällä ja enintään 15 arkkia. Fyysistä tulostusta ei tehty.

## Kurssit

Sivumäärät ovat kaikkien osien summa. "Muuttunut" kertoo, miltä julkaistun vihkon teksti eroaa nykyisestä sivustosta.

| Kurssi | Julkaistu fi / en | Uusi fi / en | Tyhjiä juuria (julkaistu, sivuja fi / en) | Muuttunut julkaisun jälkeen | Tulostusvalmis |
|---|---|---|---|---|---|
| FY1 | 92 / 92 | 92 / 96 | – | luku 5 (kuvaajia ja esimerkkejä lisätty), vähän luvuissa 4 ja 8 | **ei**: QR |
| FY2 | 84 / 84 | 84 / 84 | – | ei muutoksia | **ei**: QR |
| FY3 | 184 / 184 | 184 / 184 | – | luvusta 8 puuttuu *Kylläinen höyry* | **ei**: QR, vanhentunut |
| FY4 | 180 / 188 | 192 / 196 | 7 / 8 | **puuttuu koko luku *Noste*** (16 lukua, sivustolla 17) | **ei**: juuret, QR, puuttuva luku |
| FY5 | 200 / 208 | 200 / 208 | 13 / 12 | lähes ei | **ei**: juuret, QR, tyhjä sivu |
| FY6 | 192 / 204 | 192 / 204 | 2 / 2 | lähes ei | **ei**: juuret, QR |
| FY7 | 208 / 212 | 208 / 212 | 13 / 13 | luvut 4, 6, 7 (mm. *Induktiovirran suunta kolmessa vaiheessa*) | **ei**: juuret, QR, vanhentunut |
| FY8 | 220 / 236 | 228 / 236 | 1 / 1 | luvut 1, 4, 9, 10, 13 (mm. *pysäytysjännite*, *Valo työntää pintaa*, hajoamislaki) | **ei**: juuret, QR, vanhentunut |
| FY9-kertausvihko | 28 s. A4 (fi) | – | – | ei verrattu (valmis PDF) | **kyllä A4:lle kaksipuolisena**; ei A5-vihkoksi (10 pt → 7 pt) |

Juurisivuja on yhteensä **72 sivua 20 julkaistussa osassa**. fi-easy-vihkoja ei ole julkaistu (Vihkot-sivu näyttää
selkokielen lukijalle tavalliset suomenkieliset), eikä niitä voi julkaista nykyisellään: samat viat ja löydös 10.

## Löydökset vakavuusjärjestyksessä

Polut ovat `fysiikkalabra/`-kansiosta.

### Estävät tulostuksen

**1. Neliöjuuren alla oleva lauseke ei näy** (jaettu). FY4–FY8, fi, en ja fi-easy, julkaistut ja uudet. Esimerkiksi
$v=\sqrt{\gamma M/r}$ tulostuu pelkkänä juurimerkkinä (FY5 fi osa 2 s. 6), $T=2\pi\sqrt{\dots}$ tyhjänä (s. 40) ja
kolmivaiheteho muodossa "√ UI cos φ" ilman kolmosta (FY7 fi osa 2 s. 45).
- Sivut (PDF-sivu), julkaistu fi: FY4 o1 19, 29, 30; o3 19, 22; o4 44, 45. FY5 o2 6, 7, 11–14, 40, 41, 44–46; o4 48, 50.
  FY6 o3 37, 38. FY7 o1 10, 12, 13, 15, 18; o2 31–35, 44, 45; o4 24. FY8 o1 41.
- Julkaistu en: FY4 o1 20, 21, 30, 31; o3 20, 23; o4 46, 47. FY5 o2 6, 7, 11, 13, 14, 40, 42, 44, 46, 47; o4 49, 51.
  FY6 o3 38, 39. FY7 o1 10, 12, 13, 15, 18; o2 33–37, 46, 47; o4 24. FY8 o1 42.
- Syy: `scripts/print_book.py:50` `main svg,svg.fig-hero{background:#fff!important}` maalaa valkoisen taustan myös
  KaTeXin juuri-SVG:lle, joka on lausekkeen päällä.
- Korjaus (kokeiltu yhdellä sivulla, juurrettava tulee näkyviin): lisää `main .katex svg{background:transparent!important}`.

![juuri](02-neliojuuri-julkaistu-ja-korjattu.webp)
![juuri kolme](03-fy7-teho-juuri-kolme.webp)

**2. Lukujen QR-koodit ovat leikkautuneet eivätkä aukea** (jaettu). Kaikki vihkot, jokaisen luvun aloitussivu. Oikea ja
alareuna puuttuvat, myös yksi kolmesta kohdistusruudusta. Takakannen QR toimii, samoin painettu osoite.
- Syy: `scripts/print_book.py:116` tekee SVG:n ilman `viewBox`ia (124 × 124 px), ja `.book-qr svg{width:21mm}` eli 79 px
  rajaa sen eikä skaalaa.
- Korjaus: lisää `segno`n `save`-kutsuun `omitsize=True`. viewBoxilla koodi luettiin koneellisesti (fi, en, fi-easy).
- Sama `segno`-kutsu ilman `viewBox`ia on tiedostossa `scripts/esitykset_qr.py:23`. Esitysten tarkistajan kannattaa
  katsoa, näkyvätkö niiden koodit kokonaisina (tässä ei tarkistettu).

![qr](01-qr-leikkautunut.webp)

**3. Julkaistut PDF:t ovat vanhoja** (jaettu, `booklets/`). Ks. taulukko. Pahin on FY4, josta puuttuu luku *Noste*.
Korjaus: kun 1, 2, 4 ja mieluiten 5–6 on korjattu, `print_book.py <FY> --lang fi|en --publish` kaikille 16 parille.
Mikään CI-vaihe ei huomaa, että vihko on jäljessä.

### Suuret

**4. `print_book.py` kaatuu pypdf 7:llä** (jaettu). `requirements-ci.txt:10` ei kiinnitä versiota; 7.4.2 antaa
`DeprecationError` kohdassa `scripts/print_book.py:311` (`merge_page` sivulle, jota ei ole liitetty kirjoittajaan). Yhtään
vihkoa ei voi rakentaa puhtaassa ympäristössä. Korjaus: liitä sivu ensin kirjoittajaan (tai `pypdf<7`), ja lisää CI:hin
yhden luvun vihkorakennus, joka tarkistaa myös QR:n. Nyt `print_book.py`:tä ei aja mikään testi.

**5. Laatikot katkeavat sivunvaihdossa** (jaettu; osin tunnettu, työjono 65.5a).
- "Pysähdy ja mieti": kysymys jää yhdelle sivulle ja ylösalainen vastaus siirtyy seuraavalle: 16 kertaa julkaistuissa
  fi-vihkoissa, 21 en-vihkoissa (esim. FY1 fi osa 1 s. 6–7).
- Pelkkä laatikon otsikko sivun lopussa ("Pysähdy ja mieti", "Tiivistelmä", "Yleinen virhekäsitys", kaavalaatikon nimi):
  kymmeniä (esim. FY6 fi osa 1 s. 7, FY3 fi osa 4 s. 7, FY7 en osa 4 s. 39).
- Korjaus: lisää `.stop-think` kohtaan `scripts/print_book.py:84` `break-inside:avoid` -listaan ja pidä `summary` sisällön
  kanssa (`break-after:avoid`).

![katkennut](04-katkennut-laatikko.webp)

**6. Vihkot-sivun tulostusohje johtaa väärään sivujärjestykseen** (jaettu, käyttöliittymäteksti, opettajan lupa).
`lang/fi.json` `booklets.print_2` (samoin `en`, `fi-easy`): "Tulosta A5-sivut vihkotulostuksena **tai kaksi sivua
arkille**, taita ja nido käsin." PDF:n sivut ovat lukujärjestyksessä, joten tavallinen kaksi sivua arkille -tuloste ei
taitu vihkoksi. Ehdotus: "Tulosta vihkotulostuksena (A4 vaaka, kaksipuolinen, käännä lyhyeltä reunalta), taita ja nido."

### Pienet

**7. Tyhjä sivu keskellä vihkoa:** FY5 osa 4 s. 17 (painettu 149), lukujen 14 ja 15 välissä, julkaistussa ja uudessa.
Sivulla on vain ohut viiva. Lisäksi FY3 osa 2 s. 32:lla on vain kolmen rivin lasku. Jaettu (sivunvaihto).

![tyhja](05-tyhja-ja-vajaa-sivu.webp)

**8. Verkkosivun jäänteet paperilla** (jaettu, `scripts/print_book.py:64–66` piilotuslista):
- "Harjoittele lisää: …" -linkit, joilla ei paperilla ole osoitetta (uusissa vihkoissa; FY1 en osa 1 s. 27 on pelkkä tämä
  rivi). Korjaus: lisää `.rutiini-linkki` piilotettaviin.
- ▾-kolmiot (Vastaus, Tiivistelmä, Yleinen virhekäsitys) ja Pohjatiedot-laatikon ^-nuoli.
- Laatikoiden oikea reunaviiva leikkautuu osittain.

**9. Ylösalaiset vastaukset, joissa on tasattu yhtälöketju,** hajoavat: vasen puoli jää kauas "="-merkistä ja a)/b) jäävät
yksin (FY8 fi osa 5 s. 27, FY8 en osa 5 s. 28, FY8 fi osa 1 s. 6). Jaettu. Sama kuva alla (keskellä).

![jaanteet](06-verkkojaanne-kaannetty-vastaus-irto-otsikko.webp)

**10. fi-easy-vihkoista ei näe, että ne ovat selkosuomea:** ei merkintää kannessa, sisällyksessä eikä takakannessa
(`scripts/print_book.py`, `TEXT["fi-easy"]`). *Luvun tärkeät käsitteet* on jokaisessa luvussa.

**11. Harmaasävytuloste:** FY4 fi osa 3 s. 15 (Ep- ja Ek-pylväät samaa harmaata) ja FY6 fi osa 4 s. 6 (punaisen ja
sinisen LEDin käyrät samat). Vihkot-sivu pyytää väritulostusta, joten tämä koskee vain mustavalkotulostinta.
Kurssikohtainen (kuvat).

![harmaa](07-harmaasavy.webp)

**12. Painoksen versiota ei lue vihkossa.** Korjausluettelo puhuu "PDF-versiosta 2027", mutta kansissa ei ole versiota
eikä päivää, joten paperivihkoa ei voi verrata luetteloon. Jaettu.

**13. Kannen taustaväri** (#f7f3ec) ei tavallisella A4-tulostimella ulotu reunaan, vaan kansiin jää valkoinen kehys.
Tiedoksi, ei vaadi muutosta.

## Kunnossa

- Sisällysluettelon sivunumerot vastaavat lukujen alkusivuja kaikissa 145 tarkistetussa osassa.
- Sivunumerointi, satulanidonnan sivumäärät, kansi, sisäkansi ja takakansi.
- Takakannen ja kertausvihkon QR vievät etusivulle; painetut lukujen osoitteet vastaavat sivuston sivuja.
- En-vihkoissa ei näkynyt suomenkielisiä kuvatekstejä eikä desimaalipilkkuja; kansissa ja sisällyksissä ei näkynyt
  kielivirheitä (ei oikolukua leipätekstille).
- Vastaustilaa ei tarvitse arvioida: vihkoissa on vain teoria ja esimerkit, ei tehtäviä eikä erillisiä ratkaisuosia.

## Ehdotettu järjestys

1. Yksi jaettu PR: löydökset 1, 2, 4, 5 ja 8 (`print_book.py`), mukana testi, joka rakentaa yhden vihkoluvun.
2. Silmäys FY4:n, FY5:n ja FY7:n juurisivuihin ja yhteen QR-koodiin puhelimella.
3. `--publish` kaikille FY1–FY8 (fi, en) ja yksi koetuloste satulanidontana.
4. Opettajan päätös: tulostusohjeen teksti (6) ja julkaistaanko fi-easy (10).
