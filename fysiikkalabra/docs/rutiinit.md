# Rutiinipohjien kirjoittajan ohje

Työjono 46, PR 1 (suunnitelma `docs/audits/2026-12-04-satunnaistetut-harjoitukset-suunnitelma.md`, osat 3–5; päätökset B 230). Tämä ohje kuvaa pohjan muodon ja generaattorin (`scripts/rutiini.py`). Selain ja sivu ovat PR 2:ssa (alla "Sivu ja tekstit"); katselmointiportti tulee PR 3:ssa, sisältöpohjat PR 4:stä. Ei opiskelijatietojen keruuta: generaattori on käännösaikainen työkalu, eikä se lähetä mitään.

## Kulku

```
rutiinit/<kurssi>/<pohja>.json ──┐                       ┌─> validate: muoto, yksiköt, dimensiot
rutiinit/yksikot.json ───────────┴─> scripts/rutiini.py ─┼─> ruudukko (sn merkitsevää, alue per konteksti)
                                                         ├─> kaksi laskutapaa: Fraction ja Decimal, pyöristys puoliksi ylöspäin
                                                         ├─> pudotus: tasapeli, monitulkintainen sn, rajoite, virheet eivät erotu
                                                         ├─> käsin lasketut testit (pysäyttää, jos yksikin eroaa)
                                                         └─> ilmentymätaulukko (N = 300 per variantti, siemenestä; ei committoida)
```

Vain Python laskee vastauksen (päätös 1). Selain arpoo taulukosta rivin eikä laske fysiikkaa.

## Komennot

| Komento | Tekee |
|---|---|
| `python scripts/rutiini.py check [tiedosto …]` | tarkistaa kaikki pohjat (`rutiinit/**.json`, myös `_testi/`), rakentaa ne kahdesti ja vertaa tavu tavulta; virhe → koodi 1 |
| `python scripts/rutiini.py build <pohja> [-o tiedosto]` | tulostaa ilmentymätaulukon JSON:ina |
| `python scripts/rutiini.py review <pohja>` | katselmointipaketti: kaikki rivit, pienin/suurin/mediaani, kontekstien määrät, pudotetut syittäin |
| `python scripts/test_rutiini.py` | generaattorin testit (CI) |

## Pohjan kentät (`rutiinit/<kurssi>/<kurssi>-r-<taito>.json`)

| Kenttä | Sisältö |
|---|---|
| `v` | 1 |
| `id` | `<kurssi>-r-<taito>`, esim. `fy1-r-yksikot` |
| `kurssi`, `luvut`, `taito` | kurssi, luvut joihin linkitetään (PR 6), taidon tunnus |
| `siemen` | kokonaisluku; ohjaa otantaa omalla generaattorilla (ei `random`-moduulia) |
| `n` | ilmentymiä per variantti, oletus 300 (päätös 13) |
| `varianttia[]` | `id`, `tyyppi` (`numero` tai `valinta`, katso alla), `paino` ≥ 1, valinnainen `kuva` |
| `muuttujat` | `{nimi: {yksikko, sn, alue?}}`; luku on ruudukon arvo, jossa on `sn` merkitsevää numeroa |
| `kontekstit[]` | `id` ja valinnainen `alue: {muuttuja: [min, max]}`; konteksti sitoo arvoalueen (juoksija ei kulje 250 km/h) |
| `vastaus` | `kaava`, `yksikko`, `sn` (kokonaisluku, muuttujan nimi tai nimien luettelo = pienin), `tarkistus` (`tavallinen` = ±2 % tai puoli yksikköä, `tarkka` = vain yhtäsuuruus) |
| `rajoitteet[]` | vertailuja, jotka ilmentymän pitää täyttää: `"vastaus >= 1.00"`; nimet ovat muuttujat ja `vastaus` |
| `virheet[]` | `id`, `kaava`: oppilaan näkemillä luvuilla ilman muunnosta laskettu vääräksi tarkoitettu arvo |
| `testit[]` | `variantti`, `syote`, `vastaus`: **käsin lasketut**, vähintään 4 per variantti (tyypillinen, alaraja, yläraja, pyöristysraja) |

**Kemian lisät** (työjono 125.3, KE1): yksiköt `l` ja `ml` (generaattorin omia; `yksikot.json` ei muutu); variantin `vakiot` `{nimi: yksikko}` ja kontekstin `vakiot` `{nimi: "desimaaliluku"}` ovat kaavan ja tekstien `{{…}}` käytössä, ja variantti voi olla muuttujaton; `vastaus.sn` `"tarkka-luku"` näyttää vastauksen pyöristämättä (lukumäärät ja moolimassat); variantin `nappaimisto` `"teksti"` antaa tavallisen näppäimistön (e-muotoinen luku puhelimella); testirivi nimeää `konteksti`n, kun vakiot riippuvat siitä. Sivulla `kysymys` ja `ratkaisu` voivat olla `{konteksti tai "*": teksti}`, `$$…$$` on valmiiksi tasattu lohko ja `\ce{…}` toimii. Kemian moduulin tiedekatselmoija on `chemistry-reviewer` (raportti `science.md`).

Lausekkeissa: luvut (piste desimaalimerkkinä), nimet, `+ - * /`, `^` kokonaislukupotenssilla, sulut ja `sqrt(…)` (dimension potenssit parillisia; negatiivinen juurrettava pudottaa ilmentymän syyllä `juuri-negatiivisesta`). Funktiot `sin cos tan arcsin arccos arctan` (kulmat asteina), `lg ln exp` ja `10^x` (argumentti yksikötön; määrittelyjoukon ulkopuolinen ilmentymä pudotetaan syyllä `maarittelyjoukko`). Yksikötön muuttuja tai vastaus: `yksikko` `"1"`. Näyttöyksiköt `°`, `°C` (celsiusluku K:n dimensiolla; absoluuttiseen lämpötilaan kaavassa + 273,15 K), `dB`, `€`, `snt` (0,01 €), `Mpc`. Variantti, jossa on `"kymmenpotenssit": true`, näyttää luvun, jonka itseisarvo on vähintään 10⁶ tai alle 10⁻³, kymmenpotenssina eikä pudota miljoonaa suurempaa lukua monitulkintaisena (fysiikan vakiot, atomien mittakaava). Ilman sitä luvut näkyvät kuten ennen. Yksiköt: `m g t s min h d A K mol L Hz N Pa J W C V` ja etuliitteet `p n µ m c d h k M G T`; generaattorin omina myös `Ω F T Wb Bq Gy Sv eV Ah` samoilla etuliitteillä (101.1b; eV = 1,602176634e-19 J; `T` yksinään on tesla); lisäksi wattitunti `Wh`, `kWh`, `MWh` ym. (3600 J kertaa etuliite) ja `%` yksinään (dimensioton, kerroin 0,01; ei yksikkötaulukossa; tekstissä `{{a}}\,\%`) (`kg/m^3`, `cm^2`, `km/h`, `kg*m/s^2`; vasemmalta oikealle, ei sulkuja).

## Mitä generaattori takaa

- **Yksikkötietoinen laskenta.** Kaava lasketaan SI-suureilla ja tulos jaetaan vastausyksikön kertoimella (`rutiinit/yksikot.json`, tarkat merkkijonot). Väärä dimensio (esim. vastaus `m`, kaava `m^2`) kaataa rakennuksen ja nimeää molemmat dimensiot. Muunnoskertoimia ei kirjoiteta pohjaan; yksikkötaulukko katselmoidaan kerran, ja jokainen muutos siihen staletaa kaikkien käyttävien pohjien fysiikkakatselmoinnin.
- **Kaksi itsenäistä laskutapaa** (`Fraction` ja `Decimal`) pyöristettyinä erikseen; ero keskeyttää rakennuksen.
- **Pyöristys** puoliksi ylöspäin (päätös 5). **Tasapelit ja alle $10^{-6}$ päässä olevat pudotetaan** (päätös 4: myös suuruusluokan väli 2,5…3,5 jätetään pois pohjassa, kun sellainen tehdään).
- **Monitulkintaiset merkitsevät numerot pudotetaan**: kokonaisluku, jonka viimeinen merkitsevä numero on kymmenien tai suuremman paikalla (`1200` kolmella), ei esiinny lähtöarvona eikä vastauksena.
- **Pudotetaan myös**: ei-positiivinen vastaus, vastaus joka on sama kuin lähtöarvo, rajoitteen rikkova ilmentymä, virhearvo joka ei ole selvästi (yli 2,5 × hyväksymisleveys) oikeasta vastauksesta tai jonka erottaa toisesta virhearvosta alle hyväksymisleveys. Jos variantista jää alle 50 ilmentymää (tai kontekstista alle 5), pohja hylätään.
- **Käsin lasketut testit** verrataan generaattorin tulokseen; yksikin ero pysäyttää rakennuksen. Fysiikan katselmoija laskee ne uudestaan.
- **Determinismi**: sama pohja antaa saman taulukon tavu tavulta; otos kattaa jokaisen kontekstin sekä jokaisen muuttujan ja vastauksen ala- ja ylärajan sekä lähimmän pyöristysrajan.

## `valinta`-vastaus ja variantin kuva (work queue 46.8)

**`valinta`** on monivalinta: oppilas valitsee yhden vaihtoehdon (radiopainikkeet, vaihtoehdot sekoitetaan joka tehtävään; Tarkista odottaa valintaa, uutta käyttöliittymätekstiä ei ole). Variantilla ei ole `vastaus`- eikä `virheet`-kenttää, vaan:
- `vaihtoehdot[]`: `id`, valinnainen `virhe` (virhetunnus, jonka palautteen väärä valinta saa tiedoston `virheet`-kentästä; ilman sitä yleinen "yritä uudelleen") ja `kun` (ehto). Vaihtoehtoja 2–6; vaihtoehtojen tekstit ovat kielitiedoston `vaihtoehdot: {id: teksti}` (paikkamerkit `{{muuttuja}}` sallittu).
- Oikea vaihtoehto on joko variantin `oikea: "<id>"` (sama kaikille riveille, esim. suunta km→m: "kerrotaan luvulla 1000") tai se vaihtoehto, jonka `kun`-ehto toteutuu (täsmälleen yksi; muuten rivi pudotetaan). Ehdon nimet: muuttujat ja `sn_<muuttuja>` = merkitsevien numeroiden määrä, jonka merkkijono näyttää (`0.00250` → 3; `1200` on monitulkintainen ja pudotetaan). Esim. "montako merkitsevää numeroa": `{"id": "n3", "kun": "sn_l == 3"}`.
- Muuttujan `sn` saa olla luettelo (`[2, 3, 4]`): ruudukko on niiden yhdiste. Valinnassa oikeat vaihtoehdot tasataan (jokainen yhtä usein), joten suuri 4 numeron ruudukko ei hallitse.
- Muuttujaton valinta-variantti on sallittu (`muuttujat` tyhjä): yksi rivi per konteksti, vähintään yksi käsin laskettu testi. `{{a}}` kielitiedostossa on oikean vaihtoehdon teksti.
- Testin `vastaus` on oikean vaihtoehdon tunnus.

**`kuva`** (variantin kenttä, valinnainen, kaikille tyypeille): staattinen kuva, sama kaikille variantin riveille: `"kuva": "pics/fy1/rutiini-sn.png"` (tiedosto `assets/pics/<kurssi>/`; build kopioi sen sivulle). Generaattori hylkää: puuttuvan tiedoston, yli 150 kt, muun kuin PNG:n (vain 256 värin paletti) tai WebP:n, toisen kurssin kansion. Sivun `<img>` saa `width`- ja `height`-attribuutit tiedostosta (ei asettelun hyppyä), `max-width: 100%`. Kuva, jossa on sanoja, saa englanninkielisen version samaan kansioon nimellä `<nimi>.en.png` (101.1a); vain englanninkielinen sivu käyttää sitä. **Alt-teksti on pakollinen jokaisella kielellä**: kielitiedoston variantin `kuva_alt` (`rutiini_sivu.py check` ja `check_i18n.py` vaativat sen; `kuva_alt` ilman kuvaa on virhe). Kuva sijoitetaan tilanteen ja kysymyksen väliin; sen tulee olla pieni, koska sivu lataa sen jokaisella arvonnalla.

Pohjakansio `rutiinit/_testi/` on generaattorin oma testipohja (ei julkaista, ei kielitiedostoja; `testi-r-valinta.json` valinnalle).

## Sivu ja tekstit (PR 2)

Kurssin sivu `<KURSSI>-rutiinit.html` syntyy vain, kun kurssilla on pohjia (`rutiinit/<KURSSI>/*.json`) ja kielellä on niiden tekstit; kurssisivulle tulee laatta Rutiiniharjoitukset. `scripts/build.py` generoi ilmentymätaulukon (ei committoida), `scripts/rutiini_sivu.py` kokoaa sivun ja `templates/rutiini.js` arpoo rivin (sekoitettu pussi: sama rivi ei toistu, ennen kuin pussi on tyhjä), muotoilee luvut kielen mukaan ja täyttää tarkistuksen. Selain ei laske fysiikkaa. Vastauksen hyväksymisleveys on sama kuin muissa tehtävissä (`virhe.js`); ratkaisu aukeaa ensimmäisen tarkistuksen jälkeen.

Pohjan tekstit kielelle: `content/<kieli>/<KURSSI>/rutiinit/<pohjan id>.json`

```json
{ "v": 1, "nimi": "Yksikönmuunnokset",
  "variantit": { "<variantin id>": {
      "tilanne": "…" | { "<kontekstin id>": "…", "*": "…" },
      "kysymys": "…",
      "ratkaisu": ["vaihe 1", "…", "vaihe 7"],
      "sn_huomautus": true } },
  "virheet": { "<virheen id>": "palaute" } }
```

- Paikkamerkki `{{v}}` on muuttujan (tai `{{a}}` vastauksen, `{{sn}}` sen merkitsevien numeroiden määrän) luku kielen muodossa (fi, fi-easy: desimaalipilkku `{,}`; en: piste; `25\,000`, `1{,}5\cdot10^{4}`); kirjoittaja panee ympärille dollarimerkit ja yksikön: `$ {{v}}\,\text{km/h}$`.
- Jokaisella variantilla on `tilanne` (konteksti kerrallaan tai `*`), `kysymys` ja seitsemän ratkaisuvaihetta (sääntö 7); jokaisella pohjan `virheet`-kaavalla on palaute. `**…**` on lihavointi.
- `sn_huomautus: true` näyttää tekstin T7, kun vastaus on oikein mutta merkitseviä numeroita on eri määrä kuin pohja vaatii (vain merkitsevät numerot -taidon pohjissa).
- `python scripts/rutiini_sivu.py check` tarkistaa, että jokaisella variantilla, kontekstilla ja virheellä on teksti eikä paikkamerkki nimeä tyhjää. Puuttuva kieli ei riko rakennusta: kieli ei saa sivua.
- Tallennus: yksi avain `ruukkilabra:<kurssi>-rutiinit` (`{v: 1, t: {<pohja>: {n, ok, viimeiset[≤20]}}}`; vain laskurit), kulkee kurssin muiden avainten mukana "Tallenna kaikki työni" -tiedostossa; sivun painike Tyhjennä rutiiniharjoitusten tiedot poistaa sen. Testi: `python scripts/test_rutiini_selain.py` (CI).
