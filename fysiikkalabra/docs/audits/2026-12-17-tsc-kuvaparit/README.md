# TSC:n visuaalisuus, vaihe 1: kuvaparikomponentti ja kaksi etusivun paria (työjono 92.1)

Opettaja 2026-12-17 "Aloita kaikki" (B 480); kuvaluvat B 451 (OK-verdictit, `docs/audits/2026-12-15-tsc-kuvalupien-tarkistus/TARKISTUS.md`). Brief: `docs/briefs/tsc-visuaalisuus-2026-12-14.md`.
Kuvat ja tekstit alla **opettajan hyväksyttäväksi** ennen yhdistämistä (B 450 (4), B 451). Ennen/jälkeen: `rover-photo-{1280,360}-ennen|jalkeen.png`, `shared-problem-{1280,360}-jalkeen.png` (uusi lohko).

## Komponentti `kuvapari` (jaettu: `scripts/jaksot.py`, `templates/site.css`)
Kaksi rasterikuvaa yhdessä osiossa (otsikko, valinnainen johtolause, valinnainen huomautus kuvien alla, valinnainen kysymys). Tietokoneella (≥ 44 rem) vierekkäin **samalla korkeudella, kumpikin omissa mittasuhteissaan** (sarakkeet `minmax(0, leveys/korkeus fr)`, ei rajausta); puhelimessa allekkain; tulosteessa vierekkäin. Kuvilla `width`/`height`, `loading="lazy"`, `srcset`+`sizes` (`variants`: pienempi kopio), oma kuvateksti, oma krediittirivi ja suljettu "Source and licence" (sama kuin `kuva`). Validointi vaatii kahdelle kuvalle alt-tekstin, kuvatekstin ja krediitin. Testit: `test_jaksot.py` (markup, mittasuhdesarakkeet, 3 virhetapausta). Tarkistettu: ei vaakavieritystä 360/390/768/1280 px:ssä; `test_jaksot`, `test_tsc_missioncontrol`, `test_tsc_flightplan`, `test_tsc_missionlog`, `test_tsc_projects` läpi. (`check_layout.py` ei käsittele TSC-sivuja: tulostaa tyhjää.)

## Uudet kuvat ja tekstit (sanatarkasti; kaikki WebP laatu 82, kaksi kokoa)
### Pari 1: "One planet, shared challenges" (etusivu, "Two workshops, one course" -osion jälkeen)
Johtolause: *The same natural event, an algal bloom, seen from space in Finland and in Florida in the summer of 2023.*
Huomautus: *The scales differ: the Florida picture shows a whole lake, the Finnish one only the western part of the Gulf of Finland.*
Kysymys (opettajan sanat): *How could two teams, thousands of kilometres apart, use space technology to solve the same problem?*

| | Suomi | Florida |
|---|---|---|
| Otsikko | Finland · Gulf of Finland | Florida · Lake Okeechobee |
| Tiedostot | `gulf-of-finland-bloom.webp` 1200×1055 (249 kB), `-640.webp` | `lake-okeechobee-bloom.webp` 960×1200 (244 kB), `-520.webp` |
| Alt | Satellite image of dark sea with swirling, thread-like bright green streaks and eddies of algae. Helsinki and green land are at the top left, a patch of white cloud at the bottom left and the brown and green Estonian coast along the bottom. | Satellite image of a large, dark, rounded lake. Thin bright green streaks and tendrils of algae curl across its southern and central parts. White clouds, green farm fields and a straight dike line the shore. |
| Kuvateksti | Green swirls of algae in the Gulf of Finland, seen by the Copernicus Sentinel-2 satellite on 13 July 2023. Helsinki is the pale area at the top left. The satellite's 13 spectral channels let scientists measure the chlorophyll that tints the water. | Blue-green algae covered about half of Lake Okeechobee, Florida's largest freshwater lake, when Landsat 9 took this image on 12 June 2023. Parts of a marina were closed and health warnings were issued nearby. |
| Lyhyt krediitti | ESA, Copernicus Sentinel data (2023) | NASA Earth Observatory, USGS |
| Lähde | https://www.esa.int/ESA_Multimedia/Images/2023/09/Earth_from_Space_Blooms_in_the_Gulf_of_Finland | https://science.nasa.gov/earth/earth-observatory/algae-bloom-in-lake-okeechobee-151581/ |
| Tekijä, lisenssi | "contains modified Copernicus Sentinel data (2023), processed by ESA"; "CC BY-SA 3.0 IGO or ESA Standard Licence" (kuvasivu). Käytetään ESA Standard Licence -reitillä (opetuskäyttö, ©ESA); ei SA-ehtoa. | "NASA Earth Observatory image by Wanmei Liang, using Landsat data from the U.S. Geological Survey. Story by Emily Cassidy." NASA Media Usage Guidelines: opetus- ja tietokäyttö, NASA mainitaan lähteenä. |
| Muutokset | pienennetty, WebP, koko kuva, värit muuttamatta | pienennetty, WebP, koko kuva |

Faktat (Helsinki vasemmalla ylhäällä, 13 spektrikanavaa, klorofylli; levä peitti noin puolet järvestä, satama suljettu osin, terveysvaroitukset) ovat lähdesivujen. Vertailun mittakaavaero kirjoitettu näkyviin (toimeksianto: "kuvien mittakaavat ovat erilaiset"). Lähdesivu ei anna Suomenlahden kuvalle pituusmittaa, joten sellaista ei ole keksitty.

### Pari 2: "Before Mars, there was a test track" (korvaa yksittäisen `rover-photo`-kuvan lohkossa "What you do and what you will make")
Kysymys (opettajan sanat): *How would you test a robot before sending it to another planet?*

| | Maa | Mars |
|---|---|---|
| Otsikko | Earth · Mars Yard | Mars · Perseverance |
| Tiedostot | `optimism-mars-yard.webp` 1200×800 (143 kB), `-640.webp` | `perseverance-selfie.webp` (nykyinen, 1400×1189, ei muutettu) |
| Alt | A white six-wheeled rover with a tall camera mast stands on sandy orange ground in front of a tan metal garage. A person in a white coat and face mask bends over cables beside the left wheels. The sky is overcast. | (nykyinen alt, ennallaan) |
| Kuvateksti | OPTIMISM, a full-scale engineering twin of Perseverance, in September 2020, when it first drove onto the Mars Yard: a dirt field with rocks and other obstacles at NASA's Jet Propulsion Laboratory in California. | The real Perseverance took this self-portrait on Mars by combining 61 pictures. A rover is a robot that does fieldwork where people cannot go yet. *(nykyinen teksti, järjestys ja "The real" lisätty)* |
| Lyhyt krediitti | NASA/JPL-Caltech | NASA/JPL-Caltech/MSSS (nykyinen krediittiteksti ennallaan) |
| Lähde | https://science.nasa.gov/photojournal/perseverance-twin-drives-into-the-mars-yard/ (PIA23966, lisätty 14.9.2020) | https://www.nasa.gov/image-article/perseverance-stuns-in-new-selfie/ |
| Lisenssi | Credit: NASA/JPL-Caltech; NASA Media Usage Guidelines. JPL Image Use Policy ei ollut luettavissa (www.jpl.nasa.gov antaa 403), joten nojataan NASA:n yleiseen ohjeeseen ja sivun krediittiriviin. | (nykyinen) |
| Muutokset | pienennetty, WebP, koko kuva | – |

## Opettajan päätettävää (Never-lista)
1. **OPTIMISM-kuvassa on kaksi ihmistä**: vasemmalla kumartunut henkilö valkoisessa takissa ja kasvomaskissa (kasvot eivät näy, ei nimeä), taustalla pieni istuva hahmo. Kuvaa ei voi rajata ilman että vasen pyörä katoaa. Ehdotus: pidetään ("etäällä pienet hahmot ok mutta mainittava"); vaihtoehto: kuva pois, pari 2 palautuu yksittäiseksi kuvaksi.
2. **NASA-logo** (pieni "madonreikä"-tunnus) näkyy roverin kyljessä; kuva on opetuskäytössä, ei mainonnassa (NASA Media Usage Guidelines), mutta logo on kuvassa.
3. **Selfie-tekstin** järjestys ja sana "The real" ovat muutos hyväksyttyyn tekstiin.
4. Rajaukset: Suomenlahti ja Okeechobee näytetään kokonaisina; mittasuhteet säilyvät.

## Ei tässä PR:ssä
Orlando-yökuva (EHDOLLA: ESA:n kuvasivun lisenssi lukematta), Voyager 1 -taiteilijakuva, Pale Blue Dot (Maa on alle pikselin: vaatii oman käsittelyn, merkintä ja pakkaustesti), Orientalen siirto Lesson 2:een (tehdään kun Orlando-kuva ratkeaa), oppitunnit ja alasivut: seuraavat PR:t (rivi 92).
