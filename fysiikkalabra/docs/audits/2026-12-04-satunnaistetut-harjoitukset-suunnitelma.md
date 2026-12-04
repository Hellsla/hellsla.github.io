# Satunnaistetut rutiiniharjoitukset — suunnitelma

Tila: **opettaja on päättänyt kohdat 1–14 ja tekstit T1–T7 (osa 11b, B 230–231).** Tämä PR on vain suunnitelma: ei koodia, sisältöä, käyttöliittymätekstiä eikä sääntötiedostojen muutoksia. `docs/tyojono.md`:ää ei muokata tässä PR:ssä; koordinaattori vie jonokohdan (osa 13, numero 46) jonoon.
Laatija: suunnittelija-istunto, 2026-12-04. Luettu: juuren ja `fysiikkalabra/CLAUDE.md`, `docs/exercise-types.md`, `docs/tyojono.md`, `NOTES.md` §2, README "Exercise schema", `templates/virhe.js`, `templates/inquiry.js` (numeeristen tehtävien tarkistus), `templates/kaikki.js`, FY1:n `exercises.json` ja `lessons/FY1/fy1-1/answers.py`, `docs/audits/2026-11-30-0h-suunnitelma.md` (muoto).

## 0. Tiivistelmä: viisi tärkeintä kohtaa

1. **Pohja on kielineutraali JSON, jonka lukuarvot, kaavat, virhemallit ja testit ovat yhdessä tiedostossa; kielitiedostoissa on vain teksti paikkamerkein** (`{{v:q}}`). Käännös ei kopioi laskentaa (osa 3).
2. **Suositus: vastaus lasketaan vain Pythonissa, ei selaimessa.** Python luo jokaisesta pohjasta ennalta rajatun, ehtojen läpäisseen ilmentymätaulukon (noin 200–300 riviä per variantti), ja selain arpoo siitä rivin. Silloin kaava ei ole kahdessa paikassa, ja "kaikki pohjan tuottamat tehtävät ovat oikein" on täysin todennettavissa, koska tehtäväjoukko on äärellinen ja katselmoija näkee sen kokonaan. Opettajan lähtöoletus (laskenta selaimessa) on vaihtoehto A; sen yhtäpitävyys varmistetaan yhteisellä lausekekielellä ja Python–Node-vertailulla (osa 5).
3. **Palaute rakentuu olemassa olevan `virhe.js`:n päälle** (`flJudge`, `flParse`, `flMistake`): se tunnistaa jo etumerkin, kymmenpotenssivirheen ja kertoimet 3,6, 60 ja 3600. Pohja lisää vain sen, mitä yleinen tunnistin ei voi tietää (unohtunut neliö/kuutio, väärä etuliite, käänteinen suhde), ilmentymäkohtaisina virhearvoina (osa 6).
4. **Näkymä: kurssin oma sivu "Rutiiniharjoitukset"** (malli: `FY9-valmentaja.html`) yhdellä laatalla kurssisivulla; lukuihin vain automaattinen linkki. Lukusivujen "N/M tehty" -laskurit, palautustiedosto ja FY9-valmentajan loki eivät koske näitä tehtäviä (osa 7).
5. **Pilotti: FY1, viisi pohjaa** (yksikönmuunnokset; etuliitteet ja kymmenpotenssit; merkitsevät numerot; kaavan ratkaiseminen; suora sijoitus), kukin 2–4 varianttia. Pohja julkaistaan vasta, kun sen kolme katselmointia (fysiikka, pedagogiikka, ulkoasu) ovat PASS sen sisältösormenjäljelle (osat 8–9).

Päätettäviä oli 14 kohtaa (osa 11); opettaja hyväksyi kaikki suositukset (osa 11b).

## 1. Lähtötilanne (luettu tiedostoista; ei kysymyksiä koordinaattorille)

- **Tarkistus on jo selaimessa.** Numeerinen tehtävä on `form.check`; `virhe.js` `flJudge(text, answer, tol, unit, step, exact)` hyväksyy ±2 % tai puolen viimeisen näytetyn numeron (kumpi on suurempi), antaa "Lähellä" 2–5 %:n päässä ja `exact`-lipulla vain yhtäsuuruuden. `flParse` lukee desimaalipilkun ja -pisteen, `9,99e17`, `9,99 · 10^17`, `3,73 × 10⁻¹⁹`, tuhaterottimen ja perässä olevan yksikön. Tehtävän oma `mistakes` (`data-mistakes`, `[{value, feedback}]`) ohittaa yleisen tunnistimen (`inquiry.js` kohta 4). **Uutta tarkistuskoodia ei tarvita; rutiinisivu täyttää saman rajapinnan.**
- **Vastaukset lasketaan Pythonissa** (`lessons/<kurssi>/<luku>/answers.py`, lint ja portti vertaavat niitä `exercises.json`:iin). Tehtävien data on staattista: yksi tehtävä, yksi vastaus.
- **Tallennus**: `localStorage`-avaimet `ruukkilabra:…`; `kaikki.js` poimii moduulin avaimet nimen `fyN-…` perusteella (kuten FY9:n `ruukkilabra:fy9-polku`), joten avain `ruukkilabra:fy1-rutiinit` kulkee "Tallenna kaikki työni" -tiedostossa ilman muutosta (varmistetaan PR 2:ssa). Tietosuoja-sivu luettelee avaimet ("Mitä selaimeesi tallentuu?").
- **Luvut ja merkintä**: desimaalipilkku fi/fi-easy, piste en; luku ja yksikkö LaTeXina ohuella välillä `$12{,}0\,\text{m/s}$`; tieteellinen muoto `3{,}2\cdot10^{4}`; kerroin ei `×`. Taulukkodatassa luvut ovat merkkijonoja pisteellä, sivu näyttää kielen desimaalimerkin (README "data").
- **Katselmointisääntö**: sivulle pääsee vain sisältö, jonka kolme katselmointia ovat PASS nykyiselle sormenjäljelle (`reviews.py`); tehtäväsarjalla on jo oma sormenjälki ja kolme katselmointia (`exercises/review/`). Rutiinipohja laajentaa saman mallin (osa 9).
- **CI**: Node 22 on käytössä (`setup-node`), joten Python–Node-vertailu on mahdollinen. Ajon `main` oli vihreä (viimeisin valmis ajo 2026-12-04 14:08Z); avoimet PR:t (#1079, #1088) eivät koske tätä aluetta.
- **Aiempi suunta**: `docs/exercise-types.md` (monivalintatyypit), kohta 25 (oppimispolku; pohjataidot), kohta 44 (FY9-taidot). Tämä ehdotus ei tee oppimispolkua eikä valmentajaa; se tuottaa vain toistettavaa harjoitusta.

## 2. Rajaukset ("Never" ja opettajan reunaehdot)

Ei palvelinta, ei kirjautumista, ei opiskelijatietojen keruuta; selain ei lähetä mitään. Tallentuu vain laskurit selaimen `localStorage`:en (ei kirjoitettuja vastauksia, ei ilmentymän tunnistetta). Ei seurantaa: sivu ei lähetä `fl:attempt`-tapahtumaa (FY9-valmentajan loki ei saa rutiineja). Ei YTL-tehtävien eikä oppikirjatehtävien kopiointia: kaikki tilanteet ja luvut ovat alkuperäisiä. Vakioarvot vain MAFY:sta (`docs/mafy-arvot.tsv`; g = 9,81 m/s²). Ei uutta näkyvää tekstiä ilman opettajan lupaa: osa 10 luettelee jokaisen erikseen. Ei kuvia, ei animaatiota, ei ääntä pilotissa.

## 3. Pohjan tietomuoto

### 3.1 Tiedostot

| Tiedosto | Sisältö | Kieli |
|---|---|---|
| `rutiinit/<kurssi>/<pohja>.json` | kaikki laskenta: muuttujat, alueet, kaava, virhemallit, rajoitteet, testit | kielineutraali |
| `content/<kieli>/<kurssi>/rutiinit/<pohja>.json` | tehtävä-, palaute- ja ratkaisutekstit paikkamerkein | fi, en, fi-easy |
| `rutiinit/yksikot.json` | yksikkötaulukko: tunnus, SI-dimensio, tarkka kerroin (merkkijono), etuliitteet MAOL:n mukaan | kielineutraali, yksi, katselmoidaan kerran |
| (ei repossa) ilmentymätaulukko | generoidaan buildissa (`scripts/rutiini.py`), CI ja `build.py` samalla siemenellä; katselmointipaketissa kokonaisena | – |

Nimet `rutiinit/` ja `content/<kieli>/<kurssi>/rutiinit/` seuraavat `koe/`- ja `sovella/`-kansioiden mallia; kansion ei tarvitse olla `lessons/<kurssi>/`, jota `courses.py` lukee lukukansioina. Pohjan tunniste: `<kurssi>-r-<taito>` (esim. `fy1-r-yksikot`).

### 3.2 Periaatteet

- **Luku on ruudukkoarvo**: muuttuja on "luku, jossa on `sn` merkitsevää numeroa, väliltä [min, max]". Ruudukko on äärellinen ja lueteltavissa (3 merkitsevää väliltä 5,00–250: 1 551 arvoa). Ei vapaasti arvottuja liukulukuja.
- **Desimaaliaritmetiikka** (`Decimal`, tarkkuus 28) ja luvut merkkijonoina koko ketjussa. Liukulukuja ei käytetä vastauksiin; pyöristys on ROUND_HALF_UP (päätös 5), ja tasapelit pudotetaan (osa 4).
- **Yksikkötietoinen laskenta**: `vastaus.kaava` lasketaan yksiköineen, ja tulos muunnetaan vastausyksikköön yksikkötaulukon kertoimella. Muunnoskertoimet (3,6; 10⁻⁴ ym.) eivät ole pohjissa vaan yhdessä katselmoidussa taulukossa; väärä dimensio (`m/s` vs `m²`) kaataa generoinnin.
- **Virheet ovat paljaita lukuja**: `virheet[].kaava` lasketaan oppilaan näkemillä luvuilla ilman muunnosta, koska se mallintaa juuri unohtunutta tai väärää muunnosta.
- **Konteksti sitoo alueen**: tilannesana (juoksija, auto, juna) tuo oman arvoalueensa, jottei juoksija etene $250\,\text{km/h}$.
- **Ratkaisu rakentuu pohjasta**: kielitiedoston ratkaisu on seitsemän vaihetta (Kysytty · Periaate · Kaava symbolein · Muunnokset · Sijoitus · Vastaus ja sn · Järkevyys) paikkamerkein; sijoitusluvut tulevat ilmentymästä. Täysi ratkaisu on sääntö 7:n mukainen jokaiselle ilmentymälle.

### 3.3 Kokonainen esimerkki: `fy1-r-yksikot`

Kielineutraali `rutiinit/FY1/fy1-r-yksikot.json` (lyhennetty vain toistuvilta riveiltä):

```json
{
  "v": 1,
  "id": "fy1-r-yksikot",
  "kurssi": "FY1",
  "luvut": ["fy1-2"],
  "taito": "yksikonmuunnos",
  "siemen": 20261204,
  "n": 240,
  "varianttia": [
    {
      "id": "kmh-ms",
      "tyyppi": "numero",
      "paino": 1,
      "muuttujat": { "v": { "yksikko": "km/h", "sn": 3 } },
      "kontekstit": [
        { "id": "juoksija",   "alue": { "v": ["5.00", "30.0"] } },
        { "id": "pyorailija", "alue": { "v": ["10.0", "60.0"] } },
        { "id": "auto",       "alue": { "v": ["20.0", "150"] } },
        { "id": "juna",       "alue": { "v": ["40.0", "250"] } }
      ],
      "vastaus": { "kaava": "v", "yksikko": "m/s", "sn": "v", "tarkistus": "tavallinen" },
      "rajoitteet": ["vastaus >= 1.00"],
      "virheet": [
        { "id": "ei-muunnosta", "kaava": "v" },
        { "id": "kerrottu",     "kaava": "v * 3.6" },
        { "id": "jaettu-1000",  "kaava": "v / 1000" }
      ]
    },
    {
      "id": "cm2-m2",
      "tyyppi": "numero",
      "paino": 1,
      "muuttujat": { "A": { "yksikko": "cm^2", "sn": 3, "alue": ["10.0", "999"] } },
      "kontekstit": [ { "id": "laatta" }, { "id": "kortti" }, { "id": "ikkuna" } ],
      "vastaus": { "kaava": "A", "yksikko": "m^2", "sn": "A", "tarkistus": "tarkka" },
      "virheet": [
        { "id": "ei-muunnosta",        "kaava": "A" },
        { "id": "lineaarinen-kerroin", "kaava": "A / 100" },
        { "id": "kuutiokerroin",       "kaava": "A / 1000000" },
        { "id": "kaanteinen",          "kaava": "A * 10000" }
      ]
    }
  ],
  "testit": [
    { "variantti": "kmh-ms", "syote": { "v": "72.0" }, "vastaus": "20.0" },
    { "variantti": "kmh-ms", "syote": { "v": "85.3" }, "vastaus": "23.7" },
    { "variantti": "cm2-m2", "syote": { "A": "25.0" }, "vastaus": "0.00250" },
    { "variantti": "cm2-m2", "syote": { "A": "999" },  "vastaus": "0.0999" }
  ]
}
```

Kenttien merkitys: `sn` (merkitsevät numerot; `"v"` = sama kuin muuttujalla `v`, pienin muuttujien `sn` jos useita; tarkat vakiot ja muunnoskertoimet eivät rajoita, `NOTES.md` §2); `tarkistus` `tavallinen` = `flJudge` (±2 % tai puoli yksikköä, Lähellä 2–5 %), `tarkka` = `exact`-lippu (arvo yhtä suuri kuin pyöristetty vastaus; $0{,}0025$ ja $0{,}00250$ ovat sama luku ja kelpaavat); `rajoitteet` ovat lausekkeita, jotka ilmentymän pitää täyttää; `testit` ovat **käsin laskettuja** tapauksia, joihin generoinnin tulos verrataan.

Kielitiedosto `content/fi/FY1/rutiinit/fy1-r-yksikot.json` (ehdotuksia, eivät hyväksyttyjä; en ja fi-easy samalla rakenteella ja samoilla paikkamerkeillä):

```json
{
  "v": 1,
  "otsikko": "Yksikönmuunnokset",
  "variantit": {
    "kmh-ms": {
      "tehtava": {
        "juoksija":   "Juoksija etenee nopeudella {{v:q}}.",
        "pyorailija": "Pyöräilijä etenee nopeudella {{v:q}}.",
        "auto":       "Auto ajaa nopeudella {{v:q}}.",
        "juna":       "Juna kulkee nopeudella {{v:q}}."
      },
      "kysymys": "Ilmoita nopeus yksikössä $\\text{m/s}$.",
      "virheet": {
        "ei-muunnosta": "Vastauksessa on sama luku kuin tehtävässä. Muunna nopeus yksiköstä $\\text{km/h}$ yksikköön $\\text{m/s}$.",
        "kerrottu": "Muunnos meni väärään suuntaan. Yksikkö $\\text{m/s}$ on suurempi kuin $\\text{km/h}$, joten luvun pitää pienentyä.",
        "jaettu-1000": "Kilometrit on muutettu metreiksi, mutta tunnit ovat vielä mukana. Muunna myös tunnit sekunneiksi: $1\\,\\text{h} = 3600\\,\\text{s}$."
      },
      "ratkaisu": {
        "kysytty": "Annettu: $v = {{v:q}}$. Kysytty: $v$ yksikössä $\\text{m/s}$.",
        "periaate": "Yksikkö vaihdetaan kertomalla luku yksiköiden suhteella: $1\\,\\text{km} = 1000\\,\\text{m}$ ja $1\\,\\text{h} = 3600\\,\\text{s}$.",
        "kaava": "$1\\,\\dfrac{\\text{km}}{\\text{h}} = \\dfrac{1000\\,\\text{m}}{3600\\,\\text{s}} = \\dfrac{1}{3{,}6}\\,\\dfrac{\\text{m}}{\\text{s}}$",
        "sijoitus": "$v = {{v}}\\,\\dfrac{\\text{km}}{\\text{h}} = \\dfrac{ {{v}} }{3{,}6}\\,\\dfrac{\\text{m}}{\\text{s}}$",
        "vastaus": "$v = {{vastaus:q}}$. Lähtöarvossa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.",
        "jarkevyys": "Yksikössä $\\text{m/s}$ luku on noin kolmasosa luvusta yksikössä $\\text{km/h}$, ja {{vastaus:q}} on {{v:q}}:n kolmasosa."
      }
    }
  }
}
```

Paikkamerkit: `{{v}}` luku LaTeX-muodossa ilman yksikköä (`72{,}0`, en `72.0`); `{{v:q}}` koko `$72{,}0\,\text{km/h}$`; `{{vastaus}}`, `{{vastaus:q}}`, `{{sn}}` samoin. Muotoilija on yksi funktio, ja sama funktio muotoilee desimaalimerkin, ohuen välin ja `\cdot10^{n}`:n kaikille kielille (`test_notation.py` tarkistaa tulokset). `check_i18n.py` laajennetaan vertaamaan jokaisen tekstin paikkamerkkijoukkoa kielten välillä ja kontekstilistojen pituuksia; kääntäjä ei voi muuttaa lukuja, koska luvut eivät ole tekstissä.

Generoitu ilmentymä (selaimen saama rivi; luvut merkkijonoina pisteellä):

```json
{ "id": "fy1-r-yksikot#kmh-ms#0017", "k": "auto", "p": { "v": "85.3" }, "a": "23.7", "sn": 3,
  "m": [ {"id":"ei-muunnosta","a":"85.3"}, {"id":"kerrottu","a":"307"}, {"id":"jaettu-1000","a":"0.0853"} ] }
{ "id": "fy1-r-yksikot#cm2-m2#0121", "k": "kortti", "p": { "A": "25.0" }, "a": "0.00250", "sn": 3,
  "m": [ {"id":"ei-muunnosta","a":"25.0"}, {"id":"lineaarinen-kerroin","a":"0.250"},
         {"id":"kuutiokerroin","a":"0.0000250"}, {"id":"kaanteinen","a":"250000"} ] }
```

(Luvut tarkistettu prototyypillä: $85{,}3/3{,}6 = 23{,}69 \to 23{,}7$; $85{,}3\cdot3{,}6 = 307{,}1 \to 307$; $25{,}0\,\text{cm}^2 = 25{,}0\cdot10^{-4}\,\text{m}^2 = 0{,}00250\,\text{m}^2$.)

Muut variantit samassa pohjassa (pilotin sisältö, osa 8): `ms-kmh`, `gcm3-kgm3`, `min-s`, `cm3-l`; ne lisätään samalla rakenteella.

### 3.4 Muut tyypit

`"tyyppi": "numero"` (yksi luku) ja `"tyyppi": "valinta"`: oikea vaihtoehto ja 2–3 virhevaihtoehtoa, jotka ovat kielineutraaleja LaTeX-merkkijonoja (kaavan ratkaiseminen symbolein: `m = \rho V` vs `m = \rho/V`); virhevaihtoehdon `id` viittaa samaan palauteluetteloon. Valintojen järjestys sekoitetaan arvonnassa; oikeus ratkeaa lipusta, ei sijainnista. Muita tyyppejä (järjestäminen, tosi/epätosi) ei pilotissa; `docs/exercise-types.md` kattaa ne staattisina.

## 4. Oikeellisuuden takuu ("kerran tarkistettava pohja")

Takuu on rakenteellinen: ei yksittäisten ilmentymien katselmointi vaan sääntöjen, ruudukon ja koko lueteltavan joukon tarkistus.

**4.1 Arvoalueet.** Jokaisella muuttujalla on `sn` ja alue; ruudukko luetellaan. Realistisuus tulee kontekstin alueista (osa 3.2). Pohja ei hyväksy alueen ulkopuolista arvoa, eikä satunnaisgeneraattori voi tuottaa sellaista, koska arvot valitaan vain luetellusta joukosta.

**4.2 Mahdottomat ja kelvottomat arvot estetään rajoitteilla ja kiinteillä säännöillä** (jokainen pudotettu ilmentymä lasketaan raporttiin):
- nolla, negatiivinen suure tai jakaja nolla (massa, aika, tilavuus > 0);
- vastaus `vastaus >= lo` ja `<= hi` (ei lukua, jonka joutuu kirjoittamaan yli kuudella nollalla; $0{,}0000250$ sallitaan vain, jos pohja nimenomaan harjoittelee sitä);
- lähtöarvo ei ole sama kuin vastaus (muunnos ei jää tekemättä; `ei-muunnosta` ei osu oikeaan);
- fysikaalinen ylärajaa rikkova arvo (nopeus < $c$, mutta käytännössä kontekstin alue).

**4.3 Pyöristys ja merkitsevät numerot.** Sääntö `NOTES.md` §2:n mukaan: vastauksen `sn` on pienin mitattujen lähtöarvojen `sn`; tarkat muunnoskertoimet ja pohjan sanomat tarkat arvot (`10 min`) eivät rajoita. ROUND_HALF_UP `Decimal`:lla. **Tasapelit ja lähes-tasapelit pudotetaan** (pudotettavan osan etäisyys tasapelistä alle $10^{-6}$ ulottuvuudesta), joten pyöristyssääntö ei voi tuottaa kahta oikeaa vastausta, eikä liukuluku–desimaalieroa (esim. $1{,}005 \to 1{,}00$ vs. $1{,}01$) ole. Prototyypissä 64 / 1 551 kolmen merkitsevän nopeusarvoa väliltä 5,00–250 putoaa tämän vuoksi, 1 487 jää (muunnos $\text{km/h} \to \text{m/s}$).
**Kaksoisselitteiset merkitsevät numerot estetään**: kokonaisluku, joka päättyy nollaan ilman desimaalipilkkua (`1200`), ei esiinny luvussa, jonka merkitsevien määrä kysytään tai jonka pyöristys on tehtävä; tällaista lukua ei myöskään anneta vastaukseksi, jonka `sn` on tarkka (vastaus esim. $2700$ ei tuota ensimmäisten nollien kysymystä; pohja merkitsee `sn`:n ja tehtävä sanoo sen, "kolmella merkitsevällä numerolla").

**4.4 Kolme itsenäistä tarkistusta jokaiselle ilmentymälle** (`scripts/rutiini.py check`, CI):
1. *Toinen laskutapa*: vastaus lasketaan `Fraction`-tarkalla rationaaliaritmetiikalla ja pyöristetään erikseen; tuloksen pitää täsmätä `Decimal`-tulokseen.
2. *Dimensiotarkistus*: kaavan dimensio (SI-kantayksiköiden eksponenttivektori) täsmää vastausyksikön kanssa; muunnoksen paluumuunnos antaa lähtöarvon.
3. *Virheiden erottuvuus*: jokainen virhearvo poikkeaa oikeasta yli $2{,}5\times$ tarkistuksen hyväksymisleveyden (`flJudge`:n `accept`) eikä ole yhtä suuri kuin toinen virhearvo (muuten kaksi eri palautetta osuisi samaan arvoon); samoin virhearvo ei sivua "Lähellä"-aluetta. Törmäävä ilmentymä pudotetaan.

**4.5 Käsin lasketut testit.** Pohjan `testit` (vähintään 4 per variantti: tyypillinen, alaraja, yläraja, pyöristysraja) laskee **kehittäjä käsin erillään generaattorista**; fysiikan katselmoija laskee ne uudestaan. Generaattori pysähtyy, jos yksikin ei täsmää.

**4.6 Jokainen ilmentymä on katselmoitavissa.** Rakennus tuottaa katselmointipaketin taulukon (`rutiini.py review <pohja>`): kaikki rivit (id, syötteet, vastaus, `sn`, virhearvot, kontekstisana), minimi/maksimi/jakaumat, pudotettujen lukumäärät syittäin, ratkaisun ensimmäinen ja viimeinen ilmentymä täysin renderöitynä jokaisella kielellä. N ≈ 200–300 per variantti on lukukelpoinen; paketti ei sisällä muuta kuin tämän ja pohjan.

**4.7 Determinismi.** Satunnaisosaa generoinnissa (otanta, kun ruudukko ylittää N:n) ohjaa pohjan `siemen` omalla kokonaislukupohjaisella generaattorilla (ei `random`-moduulia, jonka versioero voisi vaihtaa otosta); otos kattaa aina kaikki kontekstit ja reunapisteet (alaraja, yläraja, pyöristysrajat). `test_rutiini.py` vertaa kahta rakennusta tavu tavulta.

**4.8 Ratkaisutekstin oikeellisuus jokaiselle ilmentymälle.** Sijoitus- ja vastausrivit ovat paikkamerkkejä samoista merkkijonoista kuin vastaus, joten ratkaisu ja vastaus eivät voi erota. Tekstin kieliopilliset erot (yksikkö/monikko, "yksi" vs. "1,00") varmistetaan ilmentymien renderöinnillä jokaisella kielellä ja `test_notation.py`:llä.

**4.9 Julkaisuportti.** Vain katselmoitu pohja: sormenjälki = pohjan JSON + kolme kielitiedostoa + `yksikot.json` + generaattorin versio (osa 9).

## 5. Python ja selain: miten kaava pidetään yhtenä

Kolme vaihtoehtoa (päätös 1):

**A. Selaimessa lasketaan; yhteinen lausekekieli ja vertailutesti.** Pohjan lausekkeet (`v / 3.6`, `m / V`) ovat rajoitettu kieli (luvut, `+ − * /`, `^`, sulut, `pyoristaSn()`, `pot10()`, vertailut), jonka tulkki on kirjoitettu kerran Pythoniin ja kerran JavaScriptiin (noin 150 riviä kumpikin). `test_rutiini_pariteetti.py` ajaa **samat siemenet ja syötteet** (≥ 2 000 per variantti, mukana kaikki reunapisteet) Pythonissa ja Node 22:ssa ja vertaa tuloksia merkkijonoina; CI epäonnistuu pienimmästäkin erosta. Lisäehto: JS-puolella ei käytetä `Number`-aritmetiikkaa vastauksiin vaan kiinteän pisteen BigInt-desimaalia, ja generointi pudottaa tasapelit kuten edellä. Etu: rajaton vaihtelu (jatkuvat alueet, monta parametria), ei äärellistä listaa. Haitta: kaksi tulkkia ylläpidettäväksi; "kaikki ilmentymät oikein" ei ole lueteltavissa, vaan todistetaan alueilla ja pistokokein.

**B. Python laskee kaiken; selain arpoo ilmentymätaulukosta (suositus).** Selain ei laske fysiikkaa. Tiedostokoko: noin 60–100 tavua rivi, 300 riviä per variantti ≈ 20–30 kt (gzip ≈ 6–10 kt) pohjaa kohti; kielineutraali, joten kolmen kielen sivu ei kasva. Arvonta ilman toistoa (sekoitettu pussi, kunnes tyhjenee; sitten uusi sekoitus), joten oppilas kohtaa saman rivin aikaisintaan 200–300 tehtävän jälkeen. Etu: yksi laskentapaikka, `answers.py`-käytäntö säilyy; täysi lueteltavuus (osa 4.6); selaimen puolella vain muotoilu ja arvonta. Haitta: vaihtelu on äärellinen, ja jatkuvia alueita ei voi käyttää. **Pilotin kaikki viisi pohjaa mahtuvat tähän.** Jos myöhempi pohja tarvitsee vapaata vaihtelua, siihen lisätään A:n tulkki samalla lausekekielellä (ei uudelleenkirjoitusta); pohjan muoto on jo sama.

**C. Kaksi käsin kirjoitettua toteutusta ja jaetut testivektorit.** Ei suositella: ei estä lausekkeiden eroamista tuntemattomalla alueella, eikä tarjoa rakenteellista takuuta.

Muotoilu (desimaalimerkki, `\cdot10^{n}`, ohut väli) on molemmissa vaihtoehdoissa selaimessa, ja se on yksi funktio, jota `test_rutiini_selain.py` ajaa golden-merkkijonoja vastaan (luvut → LaTeX) kolmella kielellä.

## 6. Vastauksen tarkistus ja palaute väärästä vastauksesta

**6.1 Tarkistus.** Selain täyttää `form.check`:n tiedot arvotusta ilmentymästä: `data-answer` = `a`, `data-tol`, `data-step` (viimeisen näytetyn numeron yksikkö), `data-exact` (jos `tarkka`), `data-mistakes` = ilmentymän virheet `[{value, feedback}]` (palaute haetaan kielitiedoston `virheet[id]`:stä). `flJudge` tekee loput; näin hyväksymisleveys on identtinen kaikkien muiden tehtävien kanssa. Hyväksymispolitiikasta päätös 3.

**6.2 Palautteen järjestys** (olemassa oleva järjestys, `inquiry.js`: tehtävän oma `mistakes` ensin, sitten `flMistake`):
1. oikein → "Oikein" (olemassa oleva teksti);
2. ilmentymän oma virhearvo osuu → pohjan palaute (esim. unohtunut muunnos, väärä suunta, väärä kerroin);
3. `flMistake`: etumerkki; kymmenpotenssivirhe $10^{\pm k}$ (k = 1…9); kertoimet 3,6, 60 ja 3600 aikayksiköllisessä vastauksessa; kelvin ↔ celsius;
4. 2–5 % → "Lähellä. Tarkista pyöristys ja yksikkö.";
5. muuten yleinen "ei oikein" -palaute, vihjeet avautuvat kuten nykyisissä tehtävissä.
Palaute **kertoo, mitä todennäköisesti tehtiin ja mikä sääntö koskee, mutta ei kerro vastausta**. Ratkaisu avautuu, kun oppilas on tarkistanut oman vastauksensa kerran ("Yritä ensin" -malli, nykyinen toiminta).

**6.3 Virhemallien luettelo pilottia varten** (kielineutraali `id` → teksti jokaisella kielellä; teksti vain kerran per virhetyyppi, ei per ilmentymä):

| Pohja | Virhe-id | Arvo | Palautteen idea (fi, luonnos) |
|---|---|---|---|
| yksikot | `ei-muunnosta` | lähtöluku sellaisenaan | "Vastauksessa on sama luku kuin tehtävässä. Muunna …" |
| yksikot | `kerrottu` / `kaanteinen` | väärä suunta | "Muunnos meni väärään suuntaan. Yksikkö m/s on suurempi kuin km/h, joten luvun pitää pienentyä." |
| yksikot | `lineaarinen-kerroin` | pinta-alalle pituuden kerroin 100 | "Pinta-ala on pituuden neliö: $1\,\text{cm}^2 = (10^{-2}\,\text{m})^2 = 10^{-4}\,\text{m}^2$." |
| yksikot | `kuutiokerroin` | pinta-alalle tilavuuden kerroin | samoin, kolmas potenssi liikaa |
| yksikot | `jaettu-1000` | vain km → m | "Tunnit ovat vielä mukana …" |
| etuliitteet | `vaara-etuliite` | kilo ↔ milli vaihtunut | "Etuliite $\text{m}$ on $10^{-3}$, ei $10^{3}$." |
| etuliitteet | `etumerkki` | eksponentin etumerkki | `flMistake`:n etumerkki- ja kymmenpotenssisäännöt kattavat osan |
| merkitsevät | `liikaa-numeroita` | pyöristämätön vastaus | "Anna vastaus $n$ merkitsevällä numerolla." |
| merkitsevät | `katkaistu` | pyöristetty alas | "Pyöristä lähimpään: …" |
| merkitsevät | `nollat` | etunollat laskettu mukaan | "Alussa olevat nollat eivät ole merkitseviä." |
| ratkaiseminen | `kaanteisluku` | suhde väärin päin ($\rho$ ↔ $1/\rho$) | "Tulos on oikean käänteisluku. Ratkaise kaava ensin symbolein …" |
| ratkaiseminen | `vaara-operaatio` | kerrottu jaettavan sijaan | |
| sijoitus | `ei-SI` | g tai cm³ sijoitettu sellaisenaan | "Sijoita kaavaan SI-yksiköt: …" |
| sijoitus | `kaava-vaihtui` | $v = gt$ vs. $s = \tfrac12 gt^2$ ym. | valinnaisesti |

Yleinen "$10^{\pm k}$-ratkaisu" tulee `flMistake`:lta ilman pohjakohtaista työtä; pohjakohtainen malli kuitenkin ohittaa sen ja antaa täsmällisemmän syyn (esim. neliö ≠ lineaarinen).

**6.4 Merkitsevien numeroiden ilmoitus** (päätös 3): jos arvo on oikein mutta oppilas kirjoitti eri määrän merkitseviä numeroita kuin pohja vaatii (`0,0025` vs. `0,00250`), voi näkyä lyhyt huomautus; pilotissa vain pohjissa, joiden taito on merkitsevät numerot. Ehdotus: muutoin arvo oikein riittää (sama kuin muissa tehtävissä).

**6.5 Saavutettavuus.** Syöte ja yksikkö ovat samat `form.check`-komponentit (nimiö, 40 px:n kohteet, polite-status); uuden tehtävän jälkeen fokus siirtyy tehtävätekstiin. Ei ajastinta, ei pisteitä, ei äänimerkkiä.

## 7. Missä harjoitukset näkyvät

Vaihtoehdot (päätös 2): **(a)** luvun sisällä uutena osiona; **(b)** kurssin oma sivu "Rutiiniharjoitukset" laatalla kurssisivulla; **(c)** kurssirajat ylittävä oma työkalu; **(d)** uusi "kertaussivu" (FY1–FY8:lla ei ole; `kertaus/` on vain FY9:n valmentajan indeksi).

**Suositus: (b), jonka pohjat on kirjoitettu taidoiksi niin, että (c) on myöhemmin pelkkä hakemisto.** Perustelut:
- Luku on jo täynnä: seitsemän vaihetta, "Tehtävät" jaettu tasoihin ja "N/M tehty" -laskuriin. Yleislinja ("ei uutta tekstiä; poistetaan, kun voi") ja Tehtävät-vaiheen lyhennys (kohta 40) puhuvat osiota vastaan. Arvottu tehtävä ei kuulu "N/M tehty" -laskuriin eikä `palautus_tasks.py`:n luettelemiin tehtäviin (ne ovat staattisia ja numeroituja).
- Taito ei kuulu yhteen lukuun: yksikönmuunnos ja kymmenpotenssit tarvitaan fy1-2:ssa ja jokaisessa myöhemmässä kurssissa; sivu "FY1 rutiinit" voidaan toistaa FY2–FY8:lle kunkin kurssin omilla pohjilla samalla rakenteella.
- Malli on jo olemassa: `FY9-valmentaja.html` (oma sivu, yksi laatta ja yksi rivi kurssisivulla, ei muutosta lukusivuihin). Sama kehys, ilman FY9-valmentajan lokia.
- Lukusivuille tulee vain **automaattinen linkki** (kuten muut automaattiset luvun osat), jonka tekee `build.py` pohjan `luvut`-kentästä ja joka ei muuta lukutekstiä eikä stalea katselmointeja. Linkin teksti on uutta käyttöliittymätekstiä (osa 10).

**Sivun rakenne (360 px, yksi lukusarake 38 rem)**: yksi kortti kerrallaan: tilanne, kysymys omana lauseenaan, syöte ja yksikkö, Tarkista, palaute, Näytä ratkaisu (avautuu yrityksen jälkeen), Uusi tehtävä. Pohjan valitsin: lista (taidot) tai yksi valinta; päätöksen jälkeen ei sivupalkkia. Kaikki pohjat ovat omissa korteissaan lyhyen otsikon alla, ja jokaisessa on oma laskuri. Ei neljää korttia vierekkäin; ratkaisu avautuu kortin sisällä ja kortti kasvaa (`check_layout.py` tarkistaa auki olevat tilat 360–1920 px).

**Tallennus**: yksi avain `ruukkilabra:fy1-rutiinit`, `{v: 1, t: {<pohja>: {n: yritetty, ok: ensimmäisellä oikein, viimeiset: [0|1 × enintään 20]}}}`. Ei oppilaan syötettä, ei ilmentymän tunnistetta, ei aikaa. `localStorage` voi puuttua: sivu toimii ilman (`try/catch`). Mukaan "Tallenna kaikki työni" -tiedostoon (nimen `fy1-` kautta) ja Tietosuoja-sivun luetteloon sekä sen tyhjennyspainikkeeseen (uusi rivi: osa 10). Näytetään vain yksi rivi, esim. "Heti oikein: 7/9" viimeiseltä 20:ltä; ei tasoja, tähtiä eikä "hallitset"-tiloja (FY9-valmentajan tilasanat eivät siirry tänne). Päätös 6.

## 8. Pilotti: FY1, viisi pohjaa

Kaikki FY1:n scope-rajojen sisällä (tarkistetaan PR 4:ssä `curriculum.json` `scope_notes`:ta vasten; fy1-1…fy1-7 kattavat jo yksiköt, kymmenpotenssit, merkitsevät numerot ja kaavat $v = s/t$, $v = g\,t$, $\rho = m/V$).

| # | Pohja | Taito (opettajan lista) | Variantit (alku) | Luku | Tarkistus |
|---|---|---|---|---|---|
| 1 | `fy1-r-yksikot` | yksikönmuunnokset | km/h ↔ m/s; cm² → m²; g/cm³ → kg/m³; min → s; cm³ ↔ l | fy1-2 | tavallinen / tarkka |
| 2 | `fy1-r-etuliitteet` | kymmenpotenssit ja etuliitteet | nm, µm, mm, km, Mm, Gm ↔ m; luvun $a\cdot10^{n}$ eksponentti $n$; tulo ja osamäärä potensseina; suuruusluokka | fy1-1, fy1-2 | tarkka |
| 3 | `fy1-r-sn` | merkitsevät numerot | montako merkitsevää; pyöristä $n$:ään; tulon tulos oikealla $\text{sn}$:llä | fy1-2, fy1-3 | tarkka |
| 4 | `fy1-r-ratkaise` | kaavan ratkaiseminen suureen suhteen | valitse oikein ratkaistu kaava ($m=\rho V$, $t=s/v$); laske ratkaistu suure | fy1-5, fy1-7 | valinta / tavallinen |
| 5 | `fy1-r-sijoitus` | suora sijoitus yhteen kaavaan | $v = s/t$, $v = g\,t$, $\rho = m/V$, $m = \rho V$ SI-arvoin ja yksi muunnos | fy1-5, fy1-6, fy1-7 | tavallinen |

Pilotin vaihtelu: noin 12 varianttia, 200–300 ilmentymää kussakin ≈ 3 000 riviä, ≈ 100 kt raakana. Arvot keksittyjä mitta-arvoja ja MAFY:n vakioita (g); aineiden tiheydet vain `docs/mafy-arvot.tsv`:stä lähteineen, muuten kuvitteellinen "kappale" tai "liuos".

Tunnetut reunatapaukset (kirjataan pohjiin eikä jätetä kehittäjän arvailtavaksi): suuruusluokan raja (päätös 4: $a<3$ vs. $a<\sqrt{10}\approx3{,}16$; pohja jättää väliltä $2{,}5\ldots3{,}5$ pois); etuliite $\mu$ merkitään kuten nykyisessä sisällössä (`\mu\text{m}`), tarkistetaan PR 4:ssä; nollalla päättyvät kokonaisluvut (osa 4.3); `tarkka`-pohjassa `0,0025` ja `0,00250` ovat sama luku.

Pilotin jälkeen arvioidaan: opettaja kokeilee puhelimella (360 px) ja tietokoneella; tuloksesta päätetään, siirretäänkö rakenne FY2:een (sama työ, uusi kurssi).

## 9. Katselmointi

**Portti.** Pohjan sormenjälki = `rutiinit/<kurssi>/<pohja>.json` + kolme kielitiedostoa + `yksikot.json` + generaattorin versio. Kolme katselmointia kuten sarjalla (`reviews.py --rutiinit`, `review/` pohjan vieressä): **fysiikan tarkastaja** (science-reviewer), **pedagogiikan tarkastaja** (pedagogy-reviewer) ja ulkoasun katselmoija (visual-editorial-reviewer, sivun 360 px:n kaappaukset kolmella kielellä). Vain kaikki kolme PASS → pohja pääsee `site/`-rakennukseen; muuten rakennus jättää sen pois WARNINGilla kuten viallisen luvun. Sivu ja linkit eivät rakennu, jos yhdelläkään pohjalla ei ole katselmointia.

**Katselmointipaketti** (`rutiini.py review`, generoitu, ei committoitu): pohjan JSON, kielitiedostot, kaikki ilmentymät taulukkona (osa 4.6), pudotukset syittäin, käsin lasketut testit, virhemallien luettelo kaikilla palautteilla, yksikkötaulukon käytetyt rivit.

**Fysiikan tarkastaja katsoo:**
1. Käsin lasketut testit: laskee itse; jokainen täsmää.
2. Yksikkötaulukon käytetyt rivit ja kertoimet (MAOL/SI; 3,6; $10^{-4}$) sekä etuliitteiden merkintä.
3. Arvoalueet ja kontekstit: ei fysikaalisesti mahdottomia tai järjettömiä arvoja missään taulukon rivissä (juoksija ei $250\,\text{km/h}$; tiheys, massa ja tilavuus yhteensopivia); minimi- ja maksimiriveistä pistokoe.
4. Pyöristys ja merkitsevät numerot: sääntö `NOTES.md` §2:n mukaan; reunatapaukset (nollalla päättyvä luku, tasapelit, kymmenpotenssin raja); `sn`-kaava `"v"` oikea jokaisessa variantissa.
5. Virheiden mallit: jokainen virhearvo vastaa kuvattua virhettä (kuvattu syy on se, mikä arvon tuottaa); palaute ei sano mitään väärää (esim. "kilometrit on muutettu metreiksi" vain jos arvo todella syntyy niin).
6. Kaavojen nimet ja merkinnät: MAFY-nimet (`docs/fy1/kaavanimet.tsv`), vektorit/ merkinnät, g = 9,81 m/s², ei `liikekitka`-tyyppisiä sanoja (`physics_phrases.py` ajetaan paketin tekstille).
7. Ratkaisu: seitsemän vaihetta, symbolit ensin, sijoitus yksiköin, järkevyys oikein jokaisessa renderöidyssä ilmentymässä (ensimmäinen, viimeinen, kaksi satunnaista).

**Pedagogiikan tarkastaja katsoo:**
1. Taito ja tavoite: pohja harjoittelee yhtä taitoa (yksi asia per kortti), ja se palvelee luvun tavoitetta (`curriculum.json`) eikä kasvata kuormitusta.
2. Vaikeus ja vaihtelu: arvoalue ei ole liian leveä; vaihtelu on pinnallista (luvut, konteksti), rakenne pysyy samana; ei satunnaista "monimutkaisuutta" (vaikeaa arvoa ei tule vahingossa).
3. Lukukokemus: tilanne ensin, kysymys viimeisenä omana lauseenaan; fi-easy selkeä ja lyhyt, vaikeat sanat selitetty ensimmäisellä kerralla (`NOTES.md` §12); en vastaa fi:tä.
4. Palaute: kertoo, mitä todennäköisesti tehtiin ja mikä sääntö koskee, ei kerro vastausta, ei syyttävää sävyä; ei vihjettä ennen yritystä; "Yritä ensin" säilyy.
5. Ratkaisu: sääntö 7; ratkaisun tulee opettaa taito eikä vain näyttää numeroa.
6. Ei painetta: ei ajastinta, ei pistettä, ei vertailua; laskuri neutraali; ei ylikorostettu "hallitset".
7. Toisto: ilmentymät eivät toistu lähekkäin (pussiarvonta); pohjien määrä sopii taidon laajuuteen.
8. Pedagoginen kehys `docs/pedagogiikka.md` §13–20: apuna katselmoijan kysymykset, ei uusia FAIL-perusteita.

**Ulkoasun katselmoija**: 360/390/640/768/1024/1280 px, desimaalimerkki ja ohut väli, LaTeX-leikkautumat auki olevalla ratkaisulla, painikkeiden koko, focus, kontrasti. Deterministiset tarkistukset ajetaan ennen katselmointia (`test_rutiini.py`, `check_i18n.py`, `test_notation.py`, `check_layout.py`).

**Mikä pohja saa uuden katselmoinnin.** Muutos pohjan lausekkeeseen, alueeseen, virheeseen tai yksikkötaulukkoon (jokaisen sitä käyttävän pohjan fysiikka); tekstimuutos kielitiedostossa (fysiikka ja pedagogiikka); pelkkä esitystapa (ulkoasu). Pienen yksikkötaulukkomuutoksen vaikutus kaikkiin pohjiin näkyy raportissa (`reviews.py impact`-tyyppinen luettelo).

## 10. Uudet näkyvät tekstit (kaikki hyväksyttäväksi: fi / en / fi-easy)

T1–T7 on hyväksytty sellaisinaan (opettaja 2026-12-04, B 231); viedään `lang/`-tiedostoihin PR 2:ssa. Käännökset (en, fi-easy) kuuluvat pysyvään hyväksyntään A1, kun suomi on hyväksytty ja `check_i18n.py` menee läpi. Nykyiset tekstit "Tarkista", "Näytä ratkaisu", "Oikein", "Lähellä…" ja yleinen virheteksti **käytetään sellaisenaan** (avaimet tarkistetaan `lang/fi.json`:sta PR 2:ssa).

| # | Paikka | fi | en | fi-easy |
|---|---|---|---|---|
| T1 | sivun otsikko ja kurssisivun laatta | Rutiiniharjoitukset | Routine practice | Harjoittele laskemista |
| T2 | painike | Uusi tehtävä | New task | Uusi tehtävä |
| T3 | laskuri (`{{ok}}`, `{{n}}`; viimeiset 20) | Heti oikein: {{ok}}/{{n}} | Correct first time: {{ok}}/{{n}} | Heti oikein: {{ok}}/{{n}} |
| T4 | automaattinen linkki lukusivulla | Harjoittele lisää: yksikönmuunnokset ym. (taidon nimi pohjasta) | Practise more: unit conversions etc. | Harjoittele lisää |
| T5 | Tietosuoja-sivun rivi | Rutiiniharjoitusten laskurit (oikein ja yritetty, ei vastauksia) | Routine practice counters (right and tried, no answers) | Harjoitusten laskurit (montako oikein, ei vastauksia) |
| T6 | tyhjennyspainike | Tyhjennä rutiiniharjoitusten tiedot | Clear routine practice data | Poista harjoitusten tiedot |
| T7 | sn-huomautus (päätös 3) | Arvo on oikein. Vastauksessa pitää olla {{n}} merkitsevää numeroa. | The value is right. The answer needs {{n}} significant figures. | Luku on oikein. Vastauksessa pitää olla {{n}} merkitsevää numeroa. |
| T8 | pohjan nimi ja kysymys (kunkin pohjan oma teksti) | pohjan kielitiedostossa | – | – |
| T9 | virhepalautteet | pohjan kielitiedostossa, ehdotukset osassa 6.3 | – | – |

T8 ja T9 hyväksytään pohjakohtaisesti pohjan katselmoinnin yhteydessä (koottu hyväksyntä B, `docs/hyvaksynnat.md`); suomenkielinen teksti kuuluu opettajan hyväksyttäväksi ennen käännöksiä. T4 on mahdollinen pois jätettävä (päätös 10).

## 11. Päätettävät asiat

1. **Missä vastaus lasketaan?** (A) selaimessa, yhteinen lausekekieli ja Python–Node-vertailu; (B) vain Pythonissa, selain arpoo ennalta generoidusta, ehdot täyttävästä ilmentymätaulukosta; (C) kaksi käsin kirjoitettua toteutusta. **Suositus B** (osa 5): yksi laskentapaikka, täysi lueteltavuus. A voidaan lisätä myöhemmin samaan pohjamuotoon.
2. **Missä harjoitukset näkyvät?** (a) luvun sisällä; (b) kurssin oma sivu + laatta + automaattinen linkki luvuista; (c) kurssirajat ylittävä työkalu; (d) uusi kertaussivu. **Suositus (b)**, pohjat taitoina, jotta (c) on myöhemmin mahdollinen.
3. **Hyväksymispolitiikka ja merkitsevät numerot.** (a) sama kuin muissa tehtävissä (±2 % tai puoli yksikköä; arvo oikein riittää, `sn`-huomautus vain `sn`-pohjassa); (b) `sn` vaaditaan aina ja virheestä huomautus (T7) kaikissa; (c) `tarkka` kaikkialla. **Suositus (a)**.
4. **Suuruusluokan raja:** 3 (kuten `answers.py`:n kommentti) vai $\sqrt{10}$; jätetäänkö väli $2{,}5\ldots3{,}5$ pois pohjasta. **Suositus: väli pois, ja FY1-tekstin sääntö (opettaja vahvistaa).**
5. **Pyöristyssääntö:** puoliksi ylöspäin (suomalainen koulukäytäntö) ja tasapelit pois, vai parillisiin. **Suositus: ylöspäin, tasapelit pois.**
6. **Edistymisen tallennus:** (a) ei lainkaan; (b) vain laskurit per pohja (viimeiset 20: oikein/yritetty), ei syötteitä; (c) osaamistilat FY9-valmentajan tapaan. **Suositus (b)** (opettajan reunaehto sallii; tyhjennys ja Tietosuoja-rivi mukana).
7. **Uudet tekstit (osa 10)**: hyväksytäänkö T1–T7 sellaisinaan vai muutoksin? Jos T3 jää pois, laskuria ei näytetä, vaikka laskuri tallentuu.
8. **Pilotin laajuus:** viisi pohjaa FY1:lle (osa 8), vai ensin kolme (yksikot, etuliitteet, sn) ja kaksi myöhemmin. **Suositus: viisi, mutta toimitus kahdessa sisältö-PR:ssä** (osa 12).
9. **Vaikeustasot:** yksi sekoitettu taso (suositus) vai valittava taso (helppo/keskitaso; uusi teksti).
10. **Linkit luvuista (T4):** automaattinen linkki vain fy1-2:een ja fy1-5…7:ään vai ei linkkiä lainkaan (vain kurssisivun laatta). **Suositus: linkki, koska muuten sivu jää löytymättä.**
11. **Julkaisuportti:** kolme katselmointia per pohja (suositus; sormenjälki per pohja) vai yksi katselmointi koko pilotille.
12. **Kuka kirjoittaa:** kehittäjä (työtapa ja mallit kuten `/exercises`; uusi komento `/rutiinit` vai nykyisen `/exercises`-tapa), opettaja hyväksyy palautetekstit koottuina (B). **Suositus: uusi lyhyt komento `/rutiinit`, vain vaiheet 3.3–4.6 ja 9; PR 5 tekee sen.**
13. **Ilmentymien määrä N per variantti:** 200 / 300 (suositus) / koko ruudukko (kun ≤ 2 000).
14. **Generoitu tiedosto:** CI generoi ja build käyttää (suositus, 0g/0h-linja: ei committoitua generoitua tiedostoa) vai committoidaan ilmentymätaulukko.

## 11b. Päätökset (opettaja 2026-12-04, B 230–231)

Opettaja: "Mennään suositusten mukaan." Kirjaus `docs/hyvaksynnat.md` (koordinaattorin PR #1092, B 230 päätökset 1–14, B 231 tekstit T1–T7). Kaikki osan 11 kohdat ovat ratkaistu:

| # | Päätös | Ratkaisu |
|---|---|---|
| 1 | Laskentapaikka | **B**: vain Python; Python generoi ilmentymätaulukon, selain arpoo ja muotoilee |
| 2 | Näkymä | **(b)** kurssin oma sivu, laatta ja automaattinen linkki luvuista |
| 3 | Hyväksymispolitiikka | **(a)** kuten muissa tehtävissä; `sn`-huomautus (T7) vain `sn`-pohjassa |
| 4 | Suuruusluokan raja | väli $2{,}5\ldots3{,}5$ pois pohjasta; FY1-tekstin sääntö pysyy |
| 5 | Pyöristys | puoliksi ylöspäin, tasapelit pois |
| 6 | Edistyminen | **(b)** vain laskurit per pohja (viimeiset 20) |
| 7 | Tekstit | T1–T7 hyväksytty sellaisinaan (en, fi-easy: pysyvä hyväksyntä A1) |
| 8 | Pilotin laajuus | viisi pohjaa kahdessa sisältö-PR:ssä (PR 4 ja PR 5) |
| 9 | Vaikeustasot | yksi sekoitettu taso |
| 10 | Linkit luvuista | linkki fy1-2:een ja fy1-5…7:ään (T4) |
| 11 | Julkaisuportti | kolme katselmointia per pohja |
| 12 | Kirjoittaja | uusi lyhyt komento `/rutiinit` (PR 5) |
| 13 | Ilmentymiä per variantti | N = 300 |
| 14 | Generoitu tiedosto | CI generoi; ilmentymätaulukkoa ei committoida |

Toteutus voidaan aloittaa osan 12 mukaan (PR 1 ensin) ja jonokohdasta 46 (osa 13).

## 12. Toteutus pull requesteina (järjestys)

Jaettujen tiedostojen muutokset yksin ja ensin (`CLAUDE.md` sääntö 3); sisältö-PR:t vasta niiden jälkeen. Jokainen PR on oma haaransa ja luonnos-PR heti.

| PR | Sisältö | Jaettu? | Tekstit? | Riippuu |
|---|---|---|---|---|
| **0** | tämä suunnitelma | ei | ei | – |
| **1** Generaattori ja tarkistukset | `scripts/rutiini.py` (muoto, ruudukko, `Decimal`/`Fraction`, rajoitteet, dimensiotarkistus, tasapelien pudotus, determinismi, virheiden erottuvuus, `review`-paketti), `rutiinit/yksikot.json`, kaavio ja kirjoittajan ohje `docs/rutiinit.md`, `test_rutiini.py` (kolme vääräksi tarkoitettua testipohjaa, jotka generaattorin pitää hylätä), yksi testipohja (ei julkaistu), `ci_scope.py`-rivi | **kyllä** (scripts/) | ei | päätökset 1, 4, 5, 13, 14 |
| **2** Selain ja sivu | `templates/rutiini.js` (arvonta, muotoilu, `form.check`-täyttö, tallennus), kurssin sivu ja laatta (`build.py`), `kaikki.js`-tarkistus, Tietosuoja-rivi ja tyhjennys, `test_rutiini_selain.py` (golden-muotoilu kolmella kielellä, 360 px), `check_layout.py` -rivi, tekstit T1–T7 `lang/`:iin | **kyllä** (templates/, lang/) | **T1–T7** | PR 1, päätökset 2, 3, 6, 7 |
| **3** Katselmointiportti | `reviews.py`: rutiinisarjan sormenjälki ja kolme katselmointia, `check_i18n.py` (paikkamerkit ja kontekstilistat), `build.py`: vain PASS-pohjat, `docs/QUALITY.md`-rivi, CLAUDE-tiedoston lyhyt rivi opettajan luvalla | **kyllä** | ei | PR 1; päätös 11 |
| **4** FY1 pohjat 1–2 | `fy1-r-yksikot`, `fy1-r-etuliitteet`: JSON, fi/en/fi-easy, `testit` käsin, katselmoinnit, katselmointipaketit | ei (vain kurssin omat tiedostot) | T8, T9 (pohjat 1–2) | PR 1–3 |
| **5** FY1 pohjat 3–5 | `fy1-r-sn`, `fy1-r-ratkaise`, `fy1-r-sijoitus` (sama rakenne); myös `/rutiinit`-komento | `.claude/`-osa jaettu: omana PR:nään ennen sisältöä | T8, T9 | PR 4 |
| **6** Linkit luvuista | automaattinen linkki fy1-2, fy1-5…7 (T4), kurssisivun laatta käyttöön | ei | T4 | PR 4–5, päätös 10 |
| **7** Pilotin mittaus | opettajan kokeilu (360 px, tietokone), löydösten kirjaus `tyojono-loki.md`:hen; päätös FY2:een siirrosta | ei | ei | PR 6 |

Yhdistämisjärjestys: 1 → 2 → 3 (jaetut, yksi kerrallaan, kuten sääntö 3 ja 4), sen jälkeen 4 → 5 → 6 (saman kurssin tiedostot, peräkkäin; sisältö-PR saa yhdistyä mainin takana poikkeuksen B 194 mukaan, kun se koskee vain kurssin omia tiedostoja eikä jaettuja tai muiden kurssien käyttämiä generoituja). Jokaisen yhdistyksen jälkeen katsotaan `main`in ajo (sääntö 6). Viimeinen ajo, jossa kaikki pohjat testataan koko sivustolla, on viikoittainen.

## 13. Työjonokohta (koordinaattori vie `docs/tyojono.md`:ään; ei muokata tässä PR:ssä)

```markdown
## 46. Satunnaistetut rutiiniharjoitukset, pilotti FY1 (opettaja 2026-12-04, B 230–231; suunnitelma `docs/audits/2026-12-04-satunnaistetut-harjoitukset-suunnitelma.md`)
Satunnaistetut tehtäväpohjat (yksikönmuunnokset, etuliitteet ja kymmenpotenssit, merkitsevät numerot, kaavan ratkaiseminen, suora sijoitus), joiden lukuarvot arvotaan selaimessa ennalta generoidusta ilmentymätaulukosta: samasta taidosta uusi tehtävä niin monta kertaa kuin haluaa. Ei palvelinta, ei kirjautumista, ei opiskelijatietojen keruuta; edistyminen vain selaimen `localStorage`:ssa (laskurit). Päätökset 1–14 ja tekstit T1–T7 hyväksytty (B 230–231, `docs/hyvaksynnat.md`; suunnitelman osa 11b): vastaus lasketaan vain Pythonissa (`scripts/rutiini.py`, N = 300 per variantti, CI generoi taulukon), kurssin oma sivu, yksi taso, kolme katselmointia per pohja, `/rutiinit`-komento. Jaetut muutokset (scripts/, templates/, lang/, reviews.py) yksin ja ensin; sisältö vasta niiden jälkeen; kurssikohtaiset tiedostot erillään.
- PR 1 (jaettu): `scripts/rutiini.py` + `rutiinit/yksikot.json` + `docs/rutiinit.md` + `test_rutiini.py` + `ci_scope.py`-rivi. Ei sisältöä, ei tekstiä.
- PR 2 (jaettu; tekstit T1–T7 hyväksytty B 231): `templates/rutiini.js`, kurssin sivu ja laatta, `kaikki.js`- ja Tietosuoja-tarkistus, `test_rutiini_selain.py`, `check_layout.py`.
- PR 3 (jaettu): `reviews.py` rutiinisarjan sormenjälki ja kolme katselmointia, `check_i18n.py`, `build.py` julkaisee vain PASS-pohjat.
- PR 4: `fy1-r-yksikot`, `fy1-r-etuliitteet` kolmella kielellä, käsin lasketut testit, katselmoinnit (fysiikka, pedagogiikka, ulkoasu); pohjakohtaiset palautetekstit (T8, T9) koottuun hyväksyntään B.
- PR 5: `fy1-r-sn`, `fy1-r-ratkaise`, `fy1-r-sijoitus` samoin; `/rutiinit`-komento omana PR:nään ennen sisältöä.
- PR 6: automaattinen linkki lukuihin fy1-2 ja fy1-5…7 ja laatta käyttöön (T4).
- PR 7: opettajan kokeilu puhelimella 360 px ja tietokoneella; päätös FY2:een siirrosta.
Ei YTL-tehtävien kopiointia; arvot vain keksittyjä tai `docs/mafy-arvot.tsv`:stä. Valmis PR poistaa oman rivinsä tästä ja kirjaa yhteenvedon `tyojono-loki.md`:hen.
```

## 14. Riskit ja avoimet kohdat

- **Äärellinen vaihtelu (B)**: 200–300 ilmentymää per variantti riittää pilotille; jos oppilaat toistavat satoja tehtäviä, pussin uusiutuminen voi huomata saman luvun. Lievennys: useampi konteksti ja variantti; vaihtoehto A myöhemmin.
- **Uudelleenalustus**: `lesson.js`/`inquiry.js` sitovat `form.check`-kuuntelijat latauksessa; uusi tehtävä samalla lomakkeella vaatii nollauksen. PR 2 ratkaisee joko jakamalla tarkistuksen funktioksi, jota sekä lukusivu että rutiinisivu kutsuvat, tai luomalla lomakkeen uudestaan; vaikutus lukusivuihin pitää olla nolla (`ci_scope.py`).
- **Tarkkuuden tulkinta**: oppilas, joka kirjoittaa kaksi merkitsevää numeroa kolmen sijaan, saa nykysäännöllä "oikein". Opettajan päätös 3.
- **Yksikkötaulukko on yksi virhelähde**: virheellinen kerroin rikkoo kaikki pohjat; siksi se katselmoidaan erikseen ja jokainen siihen kohdistuva muutos stalettaa kaikkien käyttävien pohjien fysiikkakatselmoinnin.
- **Kirjoittajan työ**: virhemallit ja käsin lasketut testit ovat työtä; ilmentymien lukumäärää ei saa laskea "kuinka monta tehtävää syntyy" -mittarilla vaan taitona kattavalla katselmoinnilla. Kustannus pysyy hallinnassa, koska paketti on generoitu ja katselmoija ei lue ilmentymiä yksitellen vaan taulukkona ja rajoina.
- **`kaikki.js`:n avainvalinta ja Tietosuoja-sivun teksti** nojaavat oletukseen (avain `ruukkilabra:fy1-rutiinit`); PR 2 tarkistaa koodista, eikä tämä suunnitelma ole sen todiste.
- **Ei tehty tässä PR:ssä**: ei prototyyppiä repoon; osan 3.3 luvut on laskettu irrallisella lyhyellä Python-prototyypillä (`Decimal`), joka ei kuulu PR:ään.
