# Uudet painettavat vihkot (työjono 65), 2026-12-31

Vihkot on rakennettu ja tarkistettu, mutta **niitä ei ole julkaistu**. Julkaistut vihkot (ruukkilab.fi/vihkot) ovat ennallaan
7.12. tehdyt. Julkaisu (`publish_booklets.py --publish` ja `booklets/`-kansion PDF:t) tehdään vasta opettajan luvalla.

## Osat ja sivumäärät, vanha → uusi

Osia on edelleen 58, osassa enintään 15 arkkia ja sivumäärä aina neljällä jaollinen. Luvut 226 → 228 (FY4:n noste lisätty
kummallekin kielelle). Sivuja yhteensä 2768 → 2992 (+224). Kasvusta osa on 7.12. jälkeen korjattua ja lisättyä sisältöä, osa
johtuu siitä, että laatikot pidetään nyt kokonaisina.

| Kurssi | fi vanha → uusi | en vanha → uusi | uuden fi-version osat: sivut (luvut) |
|---|---|---|---|
| FY1 | 92 → 96 | 92 → 100 | 52 (1–4), 44 (5–8) |
| FY2 | 84 → 92 | 84 → 96 | 40 (1–4), 52 (5–8) |
| FY3 | 184 → 192 | 184 → 200 | 48 (1–4), 60 (5–9), 48 (10–13), 36 (14–16) |
| FY4 | 180 → 204 | 188 → 208 | 56 (1–5), 60 (6–10), 36 (11–13), 52 (14–17) |
| FY5 | 200 → 216 | 208 → 224 | 56 (1–5), 52 (6–9), 48 (10–13), 60 (14–17) |
| FY6 | 192 → 212 | 204 → 220 | 56 (1–5), 52 (6–9), 60 (10–13), 44 (14–16) |
| FY7 | 208 → 220 | 212 → 224 | 56 (1–4), 52 (5–8), 56 (9–12), 56 (13–16) |
| FY8 | 220 → 244 | 236 → 244 | 56 (1–4), 44 (5–7), 56 (8–11), 52 (12–14), 36 (15–16) |

FY4:n noste (tunnus fy4-17) on vihkossa **luku 9, osa 2** (`fy4-17-alku.jpg`, näyte `FY4-fi-osa2.pdf`). Luvut ovat kurssin
järjestyksessä, joten luvun numero ja tunnus eivät aina ole samat.

## Korjatut asetteluviat

1. **Kaavat leikkautuivat kaavakortissa** (yläviiva ja alapuoliset merkit; sama vika 7.12. vihkoissa ja verkkosivulla puhelimessa;
   `pari-4-kaava.jpg`). Korjaus on tyylitiedostossa (`templates/site.css`), joten se korjaa myös verkkosivun.
2. Kaavakortti ja muu laatikko, joka mahtuu sivulle, **ei enää katkea** sivun yli (`pari-3-laatikko.jpg`). Vain sivua
   korkeampi laatikko saa katketa.
3. Kaavan johdantolause ja "missä …" -selitys pidetään kaavan kanssa, kun selain sen sallii.
4. Valokuvan yläpuolella on normaali väli, ja kuvan lähderivi on saman kokoinen kuin kuvateksti.
5. Järkevyys-vaiheen laskurivit olivat harmaita ja pienempiä (tyylin nimien törmäys; korjattu myös verkossa).
6. Kahden piirroksen reunassa oleva teksti leikkautui painossa (en/fy4-4, en/fy6-9).
7. Aiemmat 65.5:n korjaukset (B 326): QR-koodi ja osoite ilman `.html`-päätettä avauskuvan vieressä (`pari-1-qr.jpg`), ja
   laskuketjun ensimmäinen rivi on `s = …` (`pari-2-laskuketju.jpg`).

`pari-3` on rakennettu `main`-haaran skriptillä ja uudella skriptillä samasta sisällöstä. Muiden parien NYT-puoli on
julkaistu vihko.

## Tarkistukset

- Koneellisesti kaikki 58 osaa: jokainen luku mukana, sivumäärä neljällä jaollinen, ei tyhjiä keskisivuja (julkaistuissa 2),
  ei vajaata viimeistä tekstisivua (julkaistuissa 6). Marginaalitarkistimen 33 osumaa ovat rivinlopun tavuviivoja (julkaistuissa 35).
- Jokainen kaava piirretty leikkaavan laatikon kanssa ja ilman sitä (228 lukua): leikkautumia ei jäänyt. Koneellinen testi on
  `test_print_book.py`:ssä (fy4-9), ja se kaatuu vanhalla tyylillä.
- QR-koodit: kaikki 228 lukukoodia ja takakannen koodit luettiin, ja kaikki osoitteet vastasivat.
- Silmin noin 110 dpi:llä: FY4:n suomenkieliset neljä osaa kokonaan sekä otos 16 valokuvasivua muista kursseista.
  **Muita sivuja ei ole tämän viimeisen version jälkeen katsottu suurina kuvina**; niistä on vain koneelliset tarkistukset ja
  aiemman version yhteenvetoarkit.
- Vihkoissa on teoria ja esimerkit, ei tehtäviä eikä vastausosiota (kuten ennenkin).

## Tiivistys (opettaja 2026-12-31: "Vihkoissa ei saa olla noin paljon tyhjää")

Tehty ja mitattu **vain FY4:n suomenkielisillä osilla 2 ja 4**. Yllä oleva sivumäärätaulukko ja koneelliset tarkistukset
koskevat edellistä, tiivistämätöntä rakennusta. Muut 56 osaa rakennetaan vasta, kun tämä on hyväksytty.

Täyttöaste mitataan sivun alimmasta tekstistä, kaavasta tai kuvasta. Laatikon vaalea reunaviiva ei ole sisältöä.
Luvun viimeinen sivu lasketaan erikseen. Molemmat versiot on mitattu samalla mittarilla.

| Osat 2 ja 4 yhteensä | NYT (9022f67ab) | UUSI | tavoite |
|---|---|---|---|
| sivuja | 112 | 100 | selvästi vähemmän |
| mediaani | 84,2 % | 91,1 % | vähintään 92 % |
| sivuja, jotka vähintään 80 % täynnä | 61,7 % | 87,7 % | vähintään 90 % |
| sivuja, jotka vähintään 65 % täynnä | 92,6 % | 97,5 % | kaikki |
| lukujen viimeisiä sivuja alle 25 % | 1 | 0 | 0 |

Vertailuaukeamat: `tiivistys-1-fy4-luku6.jpg`, `tiivistys-2-fy4-luku14.jpg`. Näytteet `FY4-fi-osa2.pdf` ja `FY4-fi-osa4.pdf`
ovat uutta versiota.

Mitä muuttui:

- Pohjatiedot mahtuu kokonaan luvun avaussivulle (tarkistettu osien 2 ja 4 kaikista yhdeksästä luvusta). QR-koodi ja
  osoite ovat rinnakkain avauskuvan vieressä, joten rivi on kuvan korkuinen. Kuvan leveys ja QR-koodin koko ovat ennallaan.
  Miksi- ja Tällä tunnilla opit -laatikoissa on vähemmän täytettä, ja vähintään viiden rivin Pohjatiedot-lista on tiiviimpi.
- Tiivistelmä, Yleinen virhekäsitys, pitkä luettelokohta ja kappale saavat jatkua seuraavalle sivulle. Katkeava laatikko
  jää alareunasta avoimeksi.
- Kun kuva ei mahdu, rakennus kokeilee siirtää sen (kuvateksteineen) yhden leipätekstikappaleen yli tai pienentää sitä
  15 % (vain kuvaa). Tekstit, kaavat ja laatikot eivät koskaan vaihda järjestystä. `scripts/check_book_order.py` vertaa
  vihkon tekstin järjestystä verkkosivuun (FY4 fi ja en: 0 poikkeamaa), ja `test_print_book.py` ajaa sen.
  Edellisessä näytteessä tämä oli rikki (esim. osa 2 s. 36–37, kaavakortti G = mg väärässä kohdassa).
- Pienennetyn kuvan sisäiset merkinnät pienenevät samassa suhteessa. B 307–309 antaa vähimmäiskoon tekstille (8,2 pt),
  ei kuvan merkinnöille.
- Käsitekortin lihavoitu termi (esim. osa 2, ”8. Liikeyhtälö.”) tulostui lihavoimattomana. Vika oli vihkon tyylissä, ei
  lähdetekstissä.
- **Ehdotus:** vihkotulostuksen takia sivumäärä on neljän kerrannainen. Ylimääräiset sivut ennen takakantta ovat nyt 5 mm:n
  ruutupaperia ilman tekstiä (osa 2: 1 sivu, osa 4: 3 sivua). Osassa 2 on 48 lukusivua, 2 kannen sivua ja takakansi eli
  51, joten se pyöristyy 52:een. Osassa 4 on 42 + 3 = 45, joten se pyöristyy 48:aan.

Tavoitteet, jotka eivät täyty:

- Mediaani 91,1 % (tavoite 92 %) ja vähintään 80 % täysiä sivuja 87,7 % (tavoite 90 %). Järjestys menee täyttöasteen edelle. Avaussivulle jää tilaa, koska Pohdinta ei aina mahdu Pohjatietojen perään.
- Kaksi sivua on alle 65 %: osa 2, PDF-sivu 25 (55 %) ja osa 4, PDF-sivu 42 (57 %, esimerkin alku; seuraava vaihe
  voimakuvioineen ei mahdu, eikä vaihetta katkaista).
- Muut alle 80 %:n keskisivut johtuvat samasta syystä: seuraava lohko (vaihe, kuva tai otsikko ja kaavakortti) ei mahdu
  edes 15 % pienemmällä kuvalla tai siirrolla.

## Avoimet asiat opettajalle

1. **Edellisen rakennuksen tyhjä tila** (korjaus yllä FY4:n osille 2 ja 4). Alle 55 % täysiä sivuja (lukujen viimeisiä lukuun ottamatta) on 63, joista
   17 alle 40 %. Julkaistuissa vihkoissa niitä on 6. Uusi sääntö muuttaa hyväksyttyä ulkoasua (`pari-3-laatikko.jpg`), joten
   se tarvitsee opettajan hyväksynnän.
2. 13 sivua päättyy edelleen kaksoispisteeseen (julkaistuissa 73), esim. FY4 osa 4 s. 146: selain
   ei noudata "pidä yhdessä" -ohjetta pitkässä ketjussa.
3. 3 esimerkissä viimeinen vaihe on yksin sivulla (julkaistuissa 58), koska kaksi viimeistä vaihetta ovat yhdessä liian korkeat.
4. 3 sivua alkaa sanalla "Where": ne ovat englanninkielisiä otsikoita, eivät irronneita selityksiä.
5. Sivua matalampi laatikko katkeaa vain kahdessa kohdassa: fy5-14:n esimerkki (fi ja en) jakautuu vaiheiden välistä
   (mitattu yhtä versiota vanhemmasta rakennuksesta).
6. FY3:n suomen ja englannin osajako eroaa, koska suomen jako ei mahdu englanniksi 15 arkkiin.
7. Teorian lauseet, jotka viittaavat simulaatioon tai mittausohjelmaan (esim. fy3-9 ”Kokeile simulaatiossa”): paperilla lukija
   tarvitsee luvun alun QR-koodin. Sisältöä ei muutettu.
8. Verkon käsitekorttien kaavoja ei ole tarkistettu leikkautumisen varalta (kaavakortit on).
9. Lähdesisällöstä ei löytynyt korjattavaa. Tarkistus koski asettelua, ei fysiikkaa eikä kieltä.

## Kuvat ja näytteet

`aukeama-fy1.jpg` … `aukeama-fy8.jpg` (yksi aukeama kurssia kohti, suomi), `fy4-17-alku.jpg`, `pari-1` … `pari-4` sekä
näytteet `FY4-fi-osa2.pdf` (noste) ja `FY4-fi-osa4.pdf`.
