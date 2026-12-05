# Mittausdatan muotokoe: aukeaako CSV Graphical Analysis Prossa?

Päiväys 2026-12-05. Työjono 52.0. Suunnitelma: `docs/audits/2026-12-05-mittausdatan-vienti-suunnitelma.md` (luvut 3, 4 ja 8 PR 0).
Tämä on pelkkä koe: sivustolla ei ole vielä mitään vientiä, eikä tähän kansioon tule koodia.

## Mitä koe selvittää

Suunnitelman tiedot Vernierin tiedostomuodosta ovat oletuksia, joita ei ole voitu tarkistaa. Koe kertoo, millaisen CSV-tiedoston
Graphical Analysis Pro (GA Pro) avaa, jotta sivun lataama tiedosto voidaan tehdä oikeanlaiseksi ennen kuin yhtään koodia kirjoitetaan.

## Erä 1: tulos (opettaja 2026-12-05, selainversio, suomenkielinen käyttöliittymä)

Tiedostot `ruukkilabra-fy3-4-koe3-simuloitu-hajonta.csv` (otsikko `Data Set 1: h(m),Data Set 1: p(kPa)`) ja metarivillinen
`…-metarivi-…` olivat erä 1. Tulos kuvakaappauksesta (sarakkeen ominaisuudet):

- Tiedosto **aukeaa**.
- Sarakkeen **Nimi**-kenttä on kirjaimellisesti `Data Set 1: p(kPa)` ja **Yksiköt**-kenttä on tyhjä: muoto `Data Set 1: Nimi(yksikkö)` ei jäsenny
  nimeksi ja yksiköksi tässä versiossa. Opettaja: "nimi on turhan erikoinen".
- Metarivin (`#`) tulosta ei ole kerrottu; sitä ei lisätä ennen kuin opettaja kertoo, että se toimii.

Seuraus: otsikon muotoa `Data Set 1: …` ei käytetä. Erä 1:n tiedostot ovat kansiossa vertailua varten.

## Erä 2: tulos (opettaja 2026-12-05, Graphical Analysis Pro)

Opettaja kokeili tiedoston **a** (otsikko `h (m),p (kPa)`) ja sanoi sanatarkasti: **"a toimii"**: nimi ja yksikkö jäsentyvät.
Variantteja b, c ja d sekä metarivillistä tiedostoa (erä 1) ei kokeiltu tai tuloksia ei kerrottu; ne jäävät tuntemattomiksi.

**Päätös viennin muodosta:** otsikko `<muuttuja> (<yksikkö>)`, esim. `h (m),p (kPa)`; ei `Data Set 1:` -etuliitettä; **ei metariviä**
(metarivin toimivuus on tuntematon, joten sitä ei lisätä vientiin, ennen kuin opettaja kertoo sen toimivan, B 261); tiedostonimi `…-simuloitu-hajonta.csv` säilyy.
Suunnitelman luku 4.1 ja PR 1:n kuvaus on päivitetty tämän mukaan. PR 1:n tekstit U1–U5 ovat taulukkona tiedostossa `tekstit-U1-U5.md` hyväksyttäväksi.

## Erä 2: neljä otsikkovarianttia samasta datasta (kokeiltu: a)

Sama data kuin erässä 1: fy3-4:n Kuolleenmeren veden tiheys -koe, $\rho = 1240\,\text{kg/m}^3$, syvyydet $4$–$20\,\text{m}$, paine kPa, sisäänrakennettu
simuloitu hajonta (σ = 1,0 kPa, rajaus ±2σ, deterministinen). Odotettu sovitus: kulmakerroin $12{,}165\,\text{kPa/m}$,
vakiotermi $101{,}34\,\text{kPa}$, jäännöskeskihajonta $1{,}57\,\text{kPa}$. Ei metariviä. UTF-8 ilman BOM:ia, LF, erotin pilkku,
desimaalierotin piste.

| Tiedosto | Ensimmäiset rivit | Idea |
|---|---|---|
| `…-koe3-a-simuloitu-hajonta.csv` | `h (m),p (kPa)` | nimi ja yksikkö samassa solussa, välilyönti ennen sulkua, ei `Data Set 1:` -etuliitettä |
| `…-koe3-b-simuloitu-hajonta.csv` | `h,p` ja toisena rivinä `m,kPa`, sitten data | yksiköt omalla rivillään |
| `…-koe3-c-simuloitu-hajonta.csv` | `Syvyys h (m),Paine p (kPa)` | pitkä nimi suureen sanalla |
| `…-koe3-d-simuloitu-hajonta.csv` | `h,p` | ei yksiköitä (käyttäjä kirjoittaa ne itse) |

Kaikissa on 5 datariviä: `4,151.7`, `8,196.8`, `12,246.6`, `16,296.2`, `20,345.3`.

### Tee näin (jokaiselle a–d, samalla laitteella ja ohjelmalla kuin erässä 1)

1. Avaa tiedosto Graphical Analysis Prossa samaa reittiä kuin erässä 1.
2. Avaa sarakkeen ominaisuudet ja katso **Nimi**- ja **Yksiköt**-kentät kummallekin sarakkeelle.
3. Katso kuvaajan akselien nimet (näkyykö nimi ja yksikkö, esim. `p (kPa)`).
4. Katso, onko rivejä 5 (ei 6 eikä 4). Varianttia b varten: onko `m,kPa` luettu yksiköiksi vai datariviksi (tai tekstiksi) ja tuliko sarakkeista lukuja.
5. Katso desimaalit: onko `151.7` luettu lukuna 151,7.
6. Sovita suora: **Käyrän sovitus** → **Lineaarinen**. Odotus: kulmakerroin noin $12{,}165$ ja vakiotermi noin $101{,}34$.

### Lomake tuloksille (kopioi vastaukseksi)

```
Laite ja ohjelma:
Variantti a  (h (m),p (kPa)):
  aukesi (kyllä / ei / virhe):
  Nimi-kenttä (h, p):       Yksiköt-kenttä (m, kPa):
  akselien nimet kuvaajassa:
  rivejä / luvut lukuina (kyllä / ei):
  sovitus: kulmakerroin = , vakiotermi = 
Variantti b  (h,p + rivi m,kPa):
  aukesi:
  Nimi-kenttä:              Yksiköt-kenttä:
  luettiinko m,kPa yksiköiksi (kyllä / datariviksi / tekstiksi / muuten):
  akselien nimet:
  rivejä / luvut lukuina:
  sovitus: kulmakerroin = , vakiotermi = 
Variantti c  (Syvyys h (m),Paine p (kPa)):
  aukesi:
  Nimi-kenttä:              Yksiköt-kenttä:
  akselien nimet:
  rivejä / luvut lukuina:
  sovitus: kulmakerroin = , vakiotermi = 
Variantti d  (h,p):
  aukesi:
  Nimi-kenttä:              Yksiköt-kenttä:
  akselien nimet:
  rivejä / luvut lukuina:
  sovitus: kulmakerroin = , vakiotermi = 
Paras variantti (mikä antaa Nimi- ja Yksiköt-kentät oikein tai tarpeeksi hyvin):
Metarivi `# …`: toimiiko? (ei kokeiltu ennen kuin opettaja pyytää):
Muuta huomattavaa:
```

### Mitä tuloksella tehdään

- Jokin variantti antaa Nimi = `p` ja Yksiköt = `kPa` (tai kuvaajan akselin `p (kPa)`): siitä tulee viennin muoto (`EXPORT_FORMAT`).
- Vain a tai c näyttää yksikön akselilla, vaikka Yksiköt-kenttä jää tyhjäksi: valitaan se, jossa nimi on opiskelijalle selvin.
- Vain d toimii: tiedostossa ei ole yksiköitä, ja tehtävän teksti kertoo yksiköt (h metreinä, p kilopascaleina).
- Kumpikaan ei jäsenny: kokeillaan erotin `;` ja desimaalipilkku tai TSV (suunnitelman luku 4.2, V3 ja V4) tai leikepöytäreitti.
- Metarivi lisätään vain, jos opettaja kertoo sen toimivan (B 261).
- Tulos kirjataan tähän kansioon tiedostoon `tulos.md` (koordinaattori).
