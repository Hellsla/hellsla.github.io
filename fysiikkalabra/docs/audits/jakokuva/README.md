# Jakokuva (Open Graph) – 2026-12-02

Opettajan huomio: ruukkilab.fi-linkin esikatselu WhatsAppissa näytti vain "ruukkilab.fi". Sivuilla oli og:title ja og:description,
mutta ei og:imagea, ja etusivun og:url oli `.../index.html`.

Tiedostot (opettaja hyväksyy kuvan ennen yhdistämistä):
- `ruukkilabra-jakokuva-fi.png` – 1200×630 px, 14 kB: Ruukkilabra-logo (nimi + "Lukion fysiikka") ja etusivun iskulause "Lukion fysiikkaa tutkimalla." sivuston väreillä (#f7f3ec, #1a4b2e, #b85f2a).
- `ruukkilabra-jakokuva-en.png` – sama englanniksi ("Upper secondary physics through investigation."), käytössä `/en/`-sivuilla.
- `esikatselu.html` / `esikatselu.png` – simuloitu WhatsApp-tyylinen mallikortti (otsikko ja kuvaus ovat sivun omat og-tekstit; oikea esikatselu voi näyttää hieman toisin).

Ei uusia tekstejä: kaikki merkkijonot ovat `lang/*.json`:n `site.home_title` ja logon omasta tekstistä.

Muutokset (julkaistu sivusto): kuvat julkaistaan osoitteessa `https://ruukkilab.fi/brand/ruukkilabra-jakokuva-<fi|en>.png`; kaikille sivuille
`og:image` (absoluuttinen), `og:image:type/width/height/alt` (alt = "Ruukkilabra: <iskulause>") ja `twitter:card = summary_large_image`;
etusivujen (`/`, `/en/`, `/fi-easy/`) `og:url` ja canonical ovat kansio-osoite. Selkeä suomi käyttää suomenkielistä kuvaa.
Lisäys tehdään `scripts/build.py`:n loppuvaiheessa (`share_meta`), joten kaikki sivutyypit saavat sen.

Kuvat tehdään uudelleen vain logon tai iskulauseen muuttuessa: `python scripts/jakokuva.py`.
Testi: `python scripts/test_share.py` (jokaisella sivulla og:image, kuva on olemassa, 1200×630 PNG, < 300 kB, twitter:card, etusivun og:url).

Huom.: viestisovellusten välimuisti pitää vanhan esikatselun; uuden saa näkyviin esim. Facebookin Sharing Debuggerilla tai uudella linkillä (`?v=2`).
