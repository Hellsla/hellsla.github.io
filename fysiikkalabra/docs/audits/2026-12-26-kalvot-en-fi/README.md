# EN+FI-kalvot: pilotti (työjono 116.1)

Toimeksianto: `docs/briefs/kaksikieliset-kalvot-2026-12-26.md` (haara `claude/korjauslista-pohja`).
Pilotti: fy3-1 (massa ja paino), fy4-4 (Newtonin II laki) ja fy5-1 (momentti). Muihin lukuihin ei ole laajennettu (116.3).

## Mitä tehtiin

- Uusi esitystapa `kalvot/<luku>-en-fi.html`. Englanti on ensin, suomi alla pienempänä ja vaaleampana. Kaavat, kuvat ja
  simulaatiot näkyvät kerran. Molemmat kielet paljastuvat samalla napsautuksella.
- Avainsanat on korostettu keltaisella alaviivakaistalla, molemmissa kielissä samat käsitteet.
- Kalvoluettelossa (`/kalvot/`) linkit ovat `FI`, `EN` ja `EN+FI`. `EN+FI` näkyy vain pilottiluvuissa. Aiemmat
  "Suomi" ja "English" ovat nyt `FI` ja `EN`.
- Pilottilukujen kaikissa kolmessa esityksessä on alarivillä vaihto `FI · EN · EN+FI`. Se säilyttää dian,
  paljastusvaiheen ja lukutilan. Vanhojen esitysten osoitteet eivät muutu.
- fy4-4:ään lisättiin ennustedia `ennuste-voima` (dia 6) kaikkiin kolmeen esitykseen ja sille kuva `kalvo/two-carts`.
  Esityksessä on nyt 16 diaa. `#tunniste`-linkit toimivat ennallaan, numerolinkit (`#7`) siirtyvät yhdellä.

## Kuvat

- `vertailu-<luku>-<dia>.webp`: FI, EN ja EN+FI päällekkäin.
- `ennustedia-vaiheet.webp`: uusi ennustedia ennen paljastusta ja sen jälkeen.
- `kaikki-<luku>-<koko>.webp`: kaikki EN+FI-diat koossa 1920×1080, 1366×768 ja 1280×720.
- `lukutila-fy4-4.webp`, `puhelin-fy4-4.webp`, `luettelo-tietokone.webp`, `luettelo-puhelin.webp`.

## Ylläpito

- Esitys syntyy FI- ja EN-kalvojen `kalvot.json`-tiedostoista. Kolmatta tekstikokoelmaa ei ole.
  `scripts/kalvot_parit.py` parittaa diat tunnisteella ja lohkot rakenteen mukaan. Se keskeyttää, jos kaavat eroavat.
- Lukukohtaiset poikkeukset ovat tiedostossa `content/en/<kurssi>/<luku>/kalvot_enfi.json`: tekstin korvaus tai poisto
  (`en`, `fi`) ja sanallisen kaavan suomennos (`gloss`). Jos lähdeteksti muuttuu, korvaus pysäyttää koonnin, kunnes se
  on päivitetty.
- Avainsanat: `assets/shared/oppituntikalvot/avainsanat.json`. Korostus tulee olemassa olevaan `**lihavointiin**`,
  kun koko lihavoitu kohta on sanaston käsite.
- Uusi luku otetaan käyttöön lisäämällä se `BILINGUAL`-luetteloon (`scripts/oppituntikalvot.py`), kun esitys on katsottu.
- Tarkistukset: `python scripts/test_oppituntikalvot.py` (parit, avainsanat, paljastusvaiheet, kuvat, päällekkäisyydet,
  linkit, kielen vaihto, lukutila ja puhelin).

## Uudet näkyvät tekstit (hyväksyttävä ennen julkaisua)

Luettelo ja alarivi:

- Linkit `FI`, `EN`, `EN+FI`.
- Vihjetekstit: "Suomenkieliset kalvot", "Englanninkieliset kalvot", "Kaksikieliset kalvot: englanti ja suomi".
  Ruudunlukijalle lisätään luvun numero ja nimi.
- Vaihtoryhmän nimi ruudunlukijalle: "Kalvojen kieli" / "Language of the slides".

Uusi ennustedia:

| Suomi | English |
|---|---|
| Ennusta · Newtonin II laki | Predict · Newton's second law |
| Miten **kiihtyvyys** muuttuu, kun **kokonaisvoima** kaksinkertaistuu? | How does **acceleration** change when the **net force** doubles? |
| Perustele vastauksesi parillesi. Käytä käsitteitä **massa** ja **kokonaisvoima**. | Explain your answer to a partner. Use the terms **mass** and **net force**. |
| Kun massa on sama, kaksinkertainen kokonaisvoima antaa kaksinkertaisen kiihtyvyyden: $a$ on **suoraan verrannollinen** suureeseen $\Sigma F$. | With the same mass, twice the net force gives twice the acceleration: $a$ is **directly proportional** to $\Sigma F$. |
| Muistiinpano: Jokainen arvaa ensin yksin ja perustelee parille. Pystysuorat voimat kumoavat toisensa. Vasta sitten paljasta ratkaisu ja vaunun B kiihtyvyysnuoli. | Everyone guesses alone first and explains to a partner. The vertical forces cancel. Only then reveal the solution and the acceleration arrow of cart B. |
| Vaunu A, Vaunu B | Cart A, Cart B |
| Kuvan selite: Tilannekuva: kaksi samanmassaista vaunua radalla. Vaunua A vetää 4 newtonin ja vaunua B 8 newtonin kokonaisvoima, jonka nuoli on kaksi kertaa niin pitkä. | Situation picture: two carts of the same mass on tracks. A net force of 4 newtons pulls cart A and one of 8 newtons pulls cart B, whose arrow is twice as long. |

EN+FI-esityksen lyhennykset (vain suomen rivi, ettei lukuarvo toistu):

- fy4-4: kaavojen alla "taaksepäin" ja "on pienempi", vastauksessa "ylöspäin".
- fy5-1: "Se on alle 80 Nm, joten mutteri **ei aukea**." ja "Lauta alkaa kiertyä **myötäpäivään**, Eetun puoli alas."
- fy3-1: ratkaisun vastauksesta suomen rivi on jätetty pois ("On Earth 1.18 kN, on Mars 445 N").

## Avoimet kysymykset opettajalle

1. **Kiihtyvyyden väri.** Toimeksiannossa kiihtyvyys on vihreä, mutta sivustolla se on oranssi ja vihreä ontto nuoli on
   kokonaisvoima. Uudessa diassa käytettiin vihreää toimeksiannon tekstin mukaan. Vaihdetaanko oranssiksi?
2. **Avainsanojen korostus** on nyt vain EN+FI-esityksissä. Halutaanko se myös FI- ja EN-esityksiin?
3. **Koko näyttö** sulkeutuu kielen vaihdossa, koska vaihto avaa toisen sivun. Riittääkö tämä?
4. **Kuvien ja simulaatioiden tekstit** ovat EN+FI-esityksessä vain englanniksi. Tarvitaanko keskeisille käsitteille
   suomennos?
5. **fy3-1:n vastauksen suomen rivi**: jätetäänkö pois, vai näytetäänkö "Maassa …, Marsissa …" lukujen kanssa?

## Tunnetut puutteet

- fy5-1:n keinulautadiassa rivi voi katketa ennen sulkumerkkiä ("(25 kg" / ")"). Sama rivitys on mahdollinen FI- ja
  EN-esityksissä, eikä sitä korjattu tässä.
- Ruudunlukijaa ei ole kokeiltu oikealla laitteella, eikä tekstin luettavuutta luokan takaosasta.

## 128 luvun rakennevertailu

Koko vertailu: [rakenne.md](rakenne.md).

- Kaikissa 128 luvussa on suomi ja englanti. Diojen tunnisteet ja järjestys ovat samat.
- 115 luvusta EN+FI syntyisi sellaisenaan.
- 13 luvussa on kohtia (18 kpl), jotka pitää ratkaista ennen laajennusta: eri kaavat kielten välillä, eri kuvaviite
  tai eri lohkomäärä tai paljastusmerkintä.
- Avainsanat on lihavoitu eri tavalla 27 kohdassa. Ne tarkistetaan käsin laajennuksessa.
- Syntyminen sellaisenaan ei takaa, että diat mahtuvat. Jokainen laajennettu luku pitää testata ja katsoa.
