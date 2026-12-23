# Avauskuvat fy4-9 ja fy7-13 (2026-12-23)

Käsin kirjoitettu piirtokoodi (`hero()` luvun `figures.py`:ssä), renderöity Chromiumilla (`renderoi.py`); ei kuvageneraattoria
eikä ladattua kuvitusta. Vertailu: `ennen-jalkeen.png`, fy4-9 isona `fy4-9.png`. fy4-9 1600 × 806, 69 kB; fy7-13 1600 × 805, 37 kB; ei tekstiä.

## Alt-tekstit
Ne ovat `figures.py`:ssä (fi), `content/{en,fi-easy}/…/figures.json`:ssa ja `lesson.md`:ssä.

### fy4-9
- fi: Kuvitus: korkeushyppy ulkostadionilla kesäpäivänä. Hyppääjä ylittää riman selkä rimaan päin: vartalo on kaarella riman yläpuolella, pää ja hartiat ovat jo ylittäneet riman ja jalat tulevat perässä. Katkoviiva näyttää hyppääjän radan, joka kaartuu riman yli alas paksulle siniselle alastulopatjalle. Taustalla on katsomo ja juoksurata.
- en: Illustration: a high jump at an outdoor stadium on a summer day. The jumper crosses the bar with their back towards it: the body is arched above the bar, the head and shoulders are already past it and the legs follow. A dashed line shows the path of the jumper, curving over the bar and down onto a thick blue landing mat. In the background are the stands and the running track.
- fi-easy: Kuvitus: korkeushyppy ulkostadionilla kesäpäivänä. Hyppääjä ylittää riman selkä rimaan päin. Vartalo on kaarella riman yläpuolella. Pää ja hartiat ovat jo riman toisella puolella, ja jalat tulevat perässä. Katkoviiva näyttää hyppääjän radan: se kaartuu riman yli alas paksulle siniselle alastulopatjalle. Taustalla on katsomo ja juoksurata.

### fy7-13
- fi: Kuvitus: pimeä luokkahuone. Pöydällä vasemmalla on laserosoitin pienellä telineellä, ja sen edessä diakehykseen kiinnitetty ohut läpinäkyvä kalvo. Laserin säde kulkee kalvoon, ja kalvosta lähtee viuhkana säteitä valkoiselle varjostimelle. Keskimmäinen säde jatkaa suoraan, ja muut taipuvat symmetrisesti sen molemmille puolille. Varjostimella on vaakasuora rivi punaisia valopisteitä; keskimmäinen on kirkkain, ja reunoja kohti pisteet himmenevät.
- en: Illustration: a dark classroom. On the table on the left there is a laser pointer on a small stand, and in front of it a thin transparent film mounted in a slide frame. The laser beam goes to the film, and from the film rays fan out to a white screen. The middle ray continues straight on, and the others are bent symmetrically to both sides of it. On the screen there is a horizontal row of red dots of light; the middle one is the brightest, and the dots become dimmer towards the edges.
- fi-easy: Kuvitus: pimeä luokkahuone. Pöydällä vasemmalla on laserosoitin pienellä telineellä. Sen edessä on diakehykseen kiinnitetty ohut läpinäkyvä kalvo. Laserin säde kulkee kalvoon. Kalvosta lähtee viuhkana säteitä valkoiselle varjostimelle. Keskimmäinen säde jatkaa suoraan. Muut säteet taipuvat symmetrisesti sen molemmille puolille. Varjostimella on vaakasuora rivi punaisia valopisteitä. Keskimmäinen piste on kirkkain, ja reunoja kohti pisteet himmenevät.

## Valinnat
- fy4-9: luvun teksti ei kerro, missä massakeskipiste on, eikä kuva väitä sitä merkinnällä. Katkoviiva on paraabeli,
  jonka laki on riman yläpuolella ja joka kulkee suunnilleen massakeskipisteen kautta. Rima on viistossa, koska se
  suuntautuu kuvan syvyyteen; hyppääjä liikkuu vasemmalta oikealle. Rima lepää tuella kummassakin päässä; taempi teline
  jää patjan vasemman reunan taakse, joten patja peittää sen juuren. Jaloissa on polvi ja pohje, lähempi käsi on
  kokonaan vartalon edessä, ja taempi käsi jää selän taakse piiloon.
- fy7-13: oikea perspektiiviprojektio, joten suorat säteet pysyvät suorina. Varjostin on kohtisuorassa sädettä vastaan,
  kertaluvut 0, ±1, ±2, ±3 symmetriset (sin θ = 0,13 k, paikka L tan θ). Vierekkäisten pisteiden välit kasvavat
  hieman reunoille, joten alt ei enää sano ”tasavälisiä”. Laser on kurssin laserväriä (#e64980), yksivärinen.

## Laatuarvio
- fy7-13: samaa tasoa kuin muut avauskuvat ja selvästi parempi kuin entinen. 360 px:n leveydellä uloimmat pisteet ja
  säteet ovat heikkoja mutta erottuvat.
- fy4-9: flop-asento tunnistuu heti, myös 360 px:n leveydellä, ja syvyysjärjestys on oikea. Hyppääjä on silti kuvan
  heikoin osa: muodot ovat yksinkertaisia, ja taempi jalka näkyy vain kapeana varjona lähemmän takana. Tausta on hieman
  muita avauskuvia pelkistetympi. Arvioni: kelpaa, mutta ei aivan yllä parhaiden (fy4-8, fy4-12) viimeistelyyn;
  opettajan kannattaa katsoa se ennen yhdistämistä.

## Tila
Katselmukset (`reviews.py status`): sekä fy4-9 että fy7-13 ovat nyt `draft` (science, pedagogy, visual = stale), koska
`lesson.md`:n alt muuttui; tehtäväsarjat pysyvät `reviewed`.
