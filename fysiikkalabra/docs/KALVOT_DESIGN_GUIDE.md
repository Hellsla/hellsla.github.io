# Oppituntikalvojen suunnitteluohje

Toimeksianto: `docs/briefs/oppituntikalvojen-uudistus-2026-12-27.md` (työjono 118). Vanhemmat päätökset:
`docs/briefs/oppituntikalvot-2026-12-23.md` ja `docs/hyvaksynnat.md` (B 748–B 1120). Lähteet:
`content/<kieli>/<kurssi>/<luku>/kalvot.json`, kuvat `lessons/<kurssi>/<luku>/kalvot_figures.py` (tai luvun
`figures.py`), generaattori `scripts/oppituntikalvot.py`, tyylit `assets/shared/oppituntikalvot/oppitunti.css`.

## Periaatteet
- Kalvo tukee opettajan puhetta. Yksi fysikaalinen ajatus kalvolla; kysy, mitä opiskelija havaitsee, ennustaa,
  kirjoittaa vihkoon ja osaa sen jälkeen.
- Muutaman kalvon välein opiskelija tekee jotain (ennustaa, vertaa, tulkitsee, laskee, perustelee). Ei kolmea
  teoriakalvoa peräkkäin.
- Ensimmäinen näkymä on mielekäs: kuva ja kysymys näkyvät, vastaus ei.
- Tekstin karsiminen ei poista sisältöä: selitys siirtyy lukutilaan (`"read": true`), taustatieto, kysymykset,
  virhekäsitykset ja demot opettajan muistiinpanoihin (`"notes"`). Fontteja ei pienennetä.

## Näkyvä teksti (ohjearvot, sanoja)
Herättely ja ilmiö 5–15 · ennusta 10–20 · havainnoi 10–25 · teoria 20–35 · muistiinpano 20–40 · kooste 15–30 ·
esimerkit ja ratkaisut tarpeen mukaan. Kaavat, kuvien merkinnät, lukutilan teksti ja käyttöliittymä eivät kuulu
määrään. Englanti kirjoittaa erikseen sen, minkä suomi yhdistää, joten englannin raja on noin 1,4-kertainen.

## Kalvolajit (`type`)
| type | otsake | käyttö |
|---|---|---|
| `ilmio` | Ilmiö | yksi kysymys, suuri kuva, ei valmista vastausta |
| `ennusta`, `pohdi` | Ennusta, Pohdi | kysymys, 2–4 (kuvallista) vaihtoehtoa, paljastus klikkauksella |
| `havainnoi` | Havainnoi | suuri animaatio tai demokuva ja yksi havainnointikysymys |
| `oivalla` | Oivalla | suuri kuva ja yksi johtopäätös |
| `vertaa` | Vertaa | 2–3 rinnakkaista tilannetta samassa mittakaavassa |
| `tulkitse` | Tulkitse | kuvaaja tai aineisto hallitsee |
| `teoria`, `muistiinpano` | Teoria, Muistiinpano | määritelmä, kaava; kynä vain vihkoon kirjoitettavalle |
| `esimerkki`, `ratkaisu` | Esimerkki, Ratkaisu | vaiheittainen ratkaisu |
| `sovella` | Sovella | opittu uudessa tilanteessa |
| `kokeile`, `tilanne`, `title` | | simulaatio, tilanne, otsikko |

## Sommittelut (`layout`, valinnainen; ilman sitä kalvo on kuten ennen)
Esimerkit ovat pilotista FY1.3 (`content/fi/FY1/fy1-3/kalvot.json`).

- `hero`: lyhyt kysymys, yksi suuri kuva, teksti alla isommalla (vain tässä pohjassa ja `pick`issä). Esim. `herate` ja `karkea`.
- `pick`: kuvalliset vaihtoehdot täyttävät kalvon. Esim. `pysahdy-ka`:
  `{"type":"ennusta","layout":"pick","left":[{"p":"…","f":false},{"crop":"0 40 360 310","options":[{"fig":"kalvo/zero-a"},{"fig":"kalvo/zero-b","right":true},{"fig":"kalvo/zero-c"}]},{"p":"**B.** …","f":"g1"}]}`
- `compare`: `left` on [kuva, teksti, kuva, teksti] ja parit asettuvat vierekkäin. Esim. `virheet`.
- `side`: vähän sanoja suurella kuvan vieressä. Esim. `suhteellinen`, `lukema`.
- `graph`: kuvaaja saa kolme neljäsosaa, kysymys viereen (ei vielä pilotissa fy1-3).
  Kaksi tahdissa etenevää kuvaajaa: kaksi `fig`-lohkoa `right`-listassa päällekkäin; sama `data-f` (`g1`, `g2`) kummankin
  SVG:ssä paljastaa osat yhtä aikaa, `data-until="g1"` väistyy, ja taaksepäin selatessa kaikki palautuu (testi
  `graph_pair`, `test_oppituntikalvot.py`).
Tulosteessa ja ilman skriptiä `data-until`-osat ovat piilossa. Laita `data-until` omaan ryhmäänsä `.f`-ryhmän sisään, ei
samaan elementtiin.

## Vaiheittainen paljastaminen
- Lohko on oma vaiheensa; `"f": false` näkyy heti, `"f": "g1"` ryhmittää.
- SVG:ssä `<g class="f" data-f="g1">` on sama vaihe kuin tekstilohkot, joilla on `"f": "g1"`. Sama nimi kahdessa
  kuvassa etenee samanaikaisesti (kuvaajapari).
- `data-until="g2"` piilottaa kuvan osan, kun vaihe g2 alkaa: korostettu aikaväli vaihtuu seuraavaan. Toimii
  myös taaksepäin. Esim. `truth-steps` (oikea arvo väistyy epävarmuuden tieltä).
- Ennusteen oikea vaihtoehto (`"right": true`) korostuu, kun vastausteksti ilmestyy.
- Ei itsestään käynnistyvää liikettä.

## Lukutila, puhelin ja muistiinpanot
- `"read": true`: teksti näkyy vain lukutilassa (ja ilman JavaScriptiä); luokka ei näe sitä.
- `"narrow": "kalvo/x"` kuvalohkossa: puhelimessa näytetään toinen piirros (esim. neljä maalitaulua 2 × 2).
- Leveän kuvan merkinnät pidetään irti reunoista (puhelimessa ne suurennetaan).

## Kuvat
- Käytä ensin luvun omia kuvia ja valokuvia. Kuvan pitää auttaa havaitsemaan, vertaamaan tai ennustamaan.
- Kuva saa suurimman osan kalvosta; viewBoxissa ei turhaa marginaalia. Tausta on kalvon väri, ei valkoista.
- Merkinnät LaTeXina; alt-teksti `Fig`-kutsussa; käännös `content/en/…/kalvot_figures.json`.
- Luvut tulevat luvun datasta (`calc`, `lesson-answers.py`), eivät käsin keksittyinä.

## Värit
Voima punainen, nopeus sininen, kiihtyvyys oranssi ja nettovoima ontto vihreä nuoli (opettaja, B 1101; toimeksiannon
"kiihtyvyys vihreä" ei päde). Oikea tai vertailuarvo vihreä katkoviiva, mittaustulokset sinisiä, huomion korostus paksu
ruskea rengas (`#7a5200`, vastauksen korostusväri; ei punainen, joka on voiman väri). Väri ei ole koskaan ainoa tieto. Voimat piirretään kiinni kappaleeseen; työntö, paine ja ilmanvastus tulevat
ulkoa kärki kappaletta vasten. Litra on L.

## Puhelin
Uudistetussa esityksessä korttia pidempi kaavarivi vierii sivusuunnassa; tarkistin antaa virheen, jos rivi leikkautuu.

## Kalvomäärä
Raskaan kalvon saa jakaa kahdeksi (toimeksianto 2026-12-27). Uudistetussa esityksessä (käyttää `layout`ia) testi sallii
12–22 kalvoa, muissa 12–17.

## Vara
Jokaisen kalvon pitää mahtua 1920×1080:ssa vielä, kun sen korkeudesta otetaan 12 px (kone piirtää muutaman pikselin
eri tavalla), eikä mikään palstassa saa olla palstaa leveämpi. Tarkistin antaa näistä virheen.

## Kynä
Enintään viidellä kalvolla ja enintään joka kolmannella, ei kolmella peräkkäin, yhdessä ratkaisussa.

## Kieliversiot
FI ja EN samat kalvo-id:t, lohkot ja vaiheet; EN+FI syntyy niistä. `kalvot_enfi.json` vain, kun kaksikielinen
tarvitsee lyhyemmän rivin tai toisen sommittelun.

## Tarkistus
- `python scripts/oppituntikalvot_laatu.py <luku>` (noin minuutti): virheet (ylivuoto, leikkautuminen,
  päällekkäisyys, puuttuva tiedosto, puhelimen lukutila) ja varoitukset (tekstimäärä, pieni kuva, tyhjä alue,
  kuvaton kalvo, teoriajakso). `--root DIR` mittaa valmiiksi rakennetut kalvot (ennen–jälkeen).
- `python scripts/test_oppituntikalvot.py --deck <luku>`, ja ennen pysähdystä koko testi.
- Katso jokainen kalvo ja vaihe kuvana: 1920×1080, 1366×768, 1280×720, 1024×768 ja lukutila 390 px.
