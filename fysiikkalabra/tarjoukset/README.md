# Tarjousapuri (työjono 62)

Opettajan oma sivu `https://ruukkilab.fi/tarjoukset/` (opettaja 2026-12-06). Ei oppimateriaalia: sivu ei ole valikoissa
eikä sivukartassa, ja siinä on `noindex`. Osoitteen tietävä voi silti avata sen, ja tämä kansio on julkisessa repossa.

## Miten se toimii
- `.github/workflows/tarjoukset.yml` ajaa `hae.py aja` kerran päivässä (noin klo 5.23 Suomen aikaa talvella) ja
  käsin (Actions → tarjoukset → Run workflow). Tulos (`index.html` ja `data.json`) viedään suoraan julkaisurepon
  kansioon `tarjoukset/`; `scripts/deploy_site.py` jättää kansion paikalleen, kun muu sivusto julkaistaan.
- Sivu ei kulje `build.py`:n, `site/`:n eikä katselmointien kautta. Hintahistoria on julkaisurepon `data.json`:ssa.
- Hinnat luetaan sivujen rakenteisesta datasta (schema.org `Product`/`Offer` JSON-LD:nä, `product:price`-metatiedot,
  Shopify-kaupan `products.json`). Kauppakohtaisia kaapimia ei ole: kauppa, jonka sivulla tätä dataa ei ole, näkyy
  sivulla syyn kanssa ("sivulta ei löytynyt hintaa").
- Kohteliaisuus: `robots.txt`:ää noudatetaan, saman kaupan hakujen välissä odotetaan vähintään 3 s, ajossa on enintään
  80 hakua ja jokainen sivu haetaan kerran. Kauppa, joka torjuu haun, jätetään rauhaan.

## Toivelista: `toivelista.json`
```json
{
  "alennus_vahintaan": 15,
  "tuotteet": [
    { "nimi": "Tuotteen nimi", "tavoitehinta": 80,
      "linkit": ["https://kauppa-a.fi/tuote/123", "https://kauppa-b.fi/p/abc"] }
  ],
  "aihepiirit": [
    { "nimi": "Lautapelit ja pulmat", "sanat": [], "lahteet": ["https://kauppa-a.fi/tarjoukset/lautapelit"] }
  ]
}
```
- `tuotteet`: saman tuotteen sivut eri kaupoissa. Sivu näyttää halvimman, jokaisen kaupan hinnan, seurannan alimman
  hinnan ja merkin, kun `tavoitehinta` alittuu.
- `aihepiirit`: kauppojen tarjous- tai kategoriasivuja. Löydöksi nousee tuote, jonka alennus on vähintään
  `alennus_vahintaan` prosenttia. Vertailuhinta on kaupan ilmoittama alkuperäinen hinta tai, jos sitä ei ole, oman
  seurannan korkein hinta 30 päivältä (silloin löytöjä alkaa tulla vasta, kun hinta on ehtinyt muuttua). `sanat` rajaa
  sivun tuotteet niihin, joiden nimessä on jokin sanoista.
- Tuotesivu voi olla minkä tahansa EU-maan kaupasta. Muun valuutan hinta (SEK, DKK, PLN …) muunnetaan euroiksi EKP:n
  päivän viitekurssilla; toimituskulut, pistoke ja takuuehdot eivät näy hinnassa.
- `haut`: tallennetut hakusanat (esim. `"Makita DHP486"`) painikkeina sivun hakukentän alla. Hakukenttä suodattaa sivun sisällön ja näyttää linkit, jotka avaavat hintavertailujen
  (Geizhals, idealo, Hintaopas, Amazon.de, Google Shopping) oman hakusivun uuteen välilehteen. Apuri ei itse hae
  hintavertailuista: niiden käyttöehdot eivät salli sitä ilman sopimusta.
- `syotteet`: tarjousfoorumien ja -sivujen RSS- tai Atom-syötteet (`{"nimi": "…", "url": "https://…", "sanat": []}`).
  Sivun kohta *Vinkit foorumeilta* näyttää 14 päivän viesteistä ne, joiden otsikossa on jokin `haut`-hakusana,
  toivelistan tuotteen nimi tai syötteen oma `sanat`-sana; loput saa esiin valinnalla *Näytä kaikki vinkit* tai haulla. Vain syötteitä luetaan, ei
  foorumin sivuja: syöte on tehty koneen luettavaksi.
- `kaupat`: etusivut, joita pull requestin koehaku tutkii (`hae.py tutki`): mitä dataa sivulla on ja mitkä linkit
  näyttävät tarjous- tai kategoriasivuilta.

Muutos tähän kansioon pull requestina: työnkulku ajaa testit (`test_hae.py`) ja koehaun julkaisematta mitään; tulos on
ajon yhteenvedossa ja artefaktissa `tarjoukset-esikatselu`.
