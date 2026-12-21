# TSC:n visuaalisuus, vaihe 2: Voyager 1 ja Pale Blue Dot (työjono 92.2)

Opettaja 2026-12-18 "JOO" (aloitussana); kuvaluvat B 451 (OK, `docs/audits/2026-12-15-tsc-kuvalupien-tarkistus/TARKISTUS.md`). Brief: `docs/briefs/tsc-visuaalisuus-2026-12-14.md`.
Kuvat ja tekstit alla **opettajan hyväksyttäväksi** ennen yhdistämistä (B 443). Kuvakaappaukset: `voyager-photo-{1280,768,360}.png`, `pale-blue-dot-{1280,768,360}.png` (tässä kansiossa).

## Voyager 1 (etusivu, "Where this can take you" -osion yläpuolella)
- Tiedostot `voyager-1-interstellar.webp` 1600×900 (45 kB), `-800.webp`. Lähde: NASA Photojournal PIA17462, taiteilijan havainnekuva (lisätty 12.9.2013), Credit NASA/JPL-Caltech, NASA Media Usage Guidelines. Muutokset: pienennetty, WebP.
- Kuvateksti (opettajan ehdotus + "taiteilijan visualisointi" alkuun): *Artist's concept: Voyager 1 entering interstellar space. Built by engineers on Earth and launched in 1977, Voyager 1 became the first spacecraft to enter interstellar space. Every extraordinary mission begins with people asking questions.* Alt-teksti alkaa "Artist's illustration, not a photograph"; oranssi hehku = tähtienvälinen plasma (lähdesivun kuvaus).

## A Pale Blue Dot (etusivun loppuhuipennus, ennen "Where to start" -osiota)
Uusi jaettu lohko `kuvapiste` (`scripts/jaksot.py`, `templates/site.css`, `test_jaksot.py`): yksi kuva, jonka kohde on alle pikselin.
- **Kuva**: PIA23645 "Pale Blue Dot Revisited" (2020, NASA/JPL-Caltech), 5230×5175 → `pale-blue-dot.webp` 1600×1583 (31 kB) ja varianttikoot 960 ja 640 px. Kokonainen kuva, ei rajausta; tunnelma (hailea auringonsäde, laaja tyhjyys) säilyy. Kuva on lähteen mukaan väärävärinen (vihreä, sininen, violetti suodatin), kuten alkuperäinen 1990 (PIA00452).
- **Maa alle pikselin**: lähteen mukaan planeetta täyttää alle yhden pikselin eikä ole täysin erottuva. Käsittely: (1) kuva näytetään ilman terävöitystä; piste säilyy WebP-pakkauksessa (huippu 223 / tausta ~86 kokoisessa 1600, 210 kokoisessa 960 ja 171 kokoisessa 640 px); (2) **rengas ja nimi "Earth"** kuvan päällä, paikka prosentteina kuvasta (x 59,46 %, y 51,96 %), joten se pysyy oikeassa kohdassa jokaisella leveydellä (puhelimella piste itsessään on alle pikselin, rengas näkyy); (3) kuvan vasemmassa yläkulmassa pieni **suurennos** (120×120 px alkuperäisestä kuvasta, 480 px, "Zoomed in"). Kuvateksti kertoo selvästi, että Maa on alle pikselin, että rengas merkitsee sen ja että pieni kuva on suurennos. Renkaan ja suurennoksen lisääminen on mainittu krediitissä ("Changes").
- **Tekstit** (opettajan, sanatarkasti): *On 14 February 1990, Voyager 1 turned its camera towards Earth from about six billion kilometres away.* / *Our entire planet appeared as a tiny point of light.* / *Every person you know, every city, every discovery and every challenge we face belongs to that tiny world.* Kysymys: *What would you build to make life on that tiny planet better?* Sen alla on suoraan "Where to start" -osio ja Lesson 1 -kortti (From Space to Solutions -teema jatkuu siitä).
- **Kuvateksti**: *Earth, the Pale Blue Dot, photographed by Voyager 1 on 14 February 1990 and reprocessed by NASA in 2020. Earth is the speck inside the ring, in a streak of sunlight scattered inside the camera. It fills less than one pixel of the original image, so it is not fully resolved. The small picture shows the speck enlarged.* (faktat lähdesivulta).

## Opettajan päätettävää
1. Renkaan, nimen ja suurennoksen lisääminen kuvan päälle (muutos alkuperäiseen; mainittu krediitissä ja kuvatekstissä).
2. Voyager-kuvatekstin "Artist's concept: " -alku.
Ei tässä PR:ssä: Orlando-yökuva (ESA-lisenssi epäselvä), Orientalen siirto (92.3), oppitunnit (92.4+).
