# Kirja- ja podcast-linkit sekä Kuun säteilyarvo: ehdotus (2026-12-22)

Työjono: rivit ”20/26/43” (Finna- ja YouTube-linkit, opettaja 2026-11-27 ”muutetaan”) ja 71 (71.1 PR 2.5).
Vain ehdotus: yhtään sivua, skriptiä tai tekstiä ei ole muutettu.

## Yhteenveto ja päätettävät asiat

| | Avattu ja varmistettu | Ei varmistettu |
|---|---|---|
| Nykyiset kirjalinkit (20) | 0 | 20 (14 Finna, 6 verkkoraja) |
| Nykyiset podcast- ja videolinkit (47) | 47 | 0 |
| Uudet YouTube-linkit | 7 | 2 ehdokasta (en 5 ja en 10: avautuvat, mutta vastaavuus epävarma) |
| Uudet Finna-teoslinkit | 0 | 3 (kirjoille 4, 5 ja 19 ei löytynyt) |

1. **YouTube:** vaihdetaanko seitsemän englanninkielisen kohteen linkki YouTubeen? *Suositus: kyllä.* Muutos on silloin vain
   `content/en/podcastit.json`-tiedostossa. Jos sekä nykyinen että YouTube-linkki halutaan näkyviin, tarvitaan jaettu PR
   (`media_tips.py`). En tarkistanut, toistuvatko nykyiset PBS-sivut tai YouTube-videot Suomessa.
2. **NASA Sciencen video (en 5):** *Suositus: pidä nykyinen*, koska otsikko ei täsmää.
3. **Ylen ohjelmat (24):** *Suositus: pidä Areena- ja yle.fi-linkit.* Virallisilta kanavilta ei löytynyt samoja jaksoja.
4. **Finna:** *Suositus: opettaja avaa kolme ehdokasta selaimessa ennen vaihtoa.* Kirjoille 4, 5 ja 19 jätetään nykyinen
   hakulinkki, kunnes opettaja toimittaa tietueen osoitteen.
5. **Säteilyarvo:** *Suositus: ”indicative only” jää* (B 338 pysyy voimassa). Alkuperäistä artikkelia ei saatu luettua.

## Miten tarkistettiin

- Nykyiset podcast- ja videolinkit avattiin `curl`-haulla: HTTP 200 ja sivun otsikko vastaa kohdetta. Ääntä tai videota ei toistettu.
- Finna vastaa koneelliseen hakuun bottitarkistussivulla (403). Sitä ei yritetty kiertää.
- Kustantajien sivut (hachette.co.uk, kakalios.com, penguinrandomhouse.com, wiley-vch.de, search.worldcat.org) ovat
  ympäristön verkkorajan ulkopuolella.
- YouTube: hyväksytty vain ohjelman tai julkaisijan kanava. Videot ja kanavat tarkistettiin YouTuben oEmbed-rajapinnasta.
- Uudet Finna-osoitteet ovat hakukoneen tuloksista, eivät arvattuja. Tietueiden sivuja ei avattu.
- Hylätty: NASA:n sivulle upotettu video `cfXzwh3KadE` (epävirallinen kanava), BBC:n video fuusiojaksolle (eri ohjelma) ja
  SciFrin lyhyt pullovideo `7br2DtZU55E` (pelkkä klippi, ei ohjelma).

## Kirjavinkit (`content/fi/lukuvinkit.json`, linkit yhteiset kaikille kielille)

| # | Kirja | Nykyinen linkki | Nykyisen tila | Ehdotettu uusi |
|---|---|---|---|---|
| B1 | Entäs jos… / What If? | <https://www.finna.fi/Record/helmet.2230488> | ei varmistettu (Finnan bottitarkistus) | ei muutosta (suora teoslinkki jo) |
| B2 | What If? 2: Additional Serious Scientific Answers to Absurd Hypothetical Questions | <https://www.hachette.co.uk/titles/randall-munroe/what-if2/9781473680623/> | ei varmistettu (verkkoraja) | ei muutosta |
| B3 | Laskette varmaankin leikkiä, Mr Feynman! | <https://www.finna.fi/Record/vaski.3360977> | ei varmistettu (Finnan bottitarkistus) | ei muutosta (suora teoslinkki jo) |
| B4 | Tiede – luovaa leikkiä | <https://www.finna.fi/Search/Results?lookfor=Tiede+luovaa+leikki%C3%A4&type=Title> | ei varmistettu (Finnan bottitarkistus) | ei löytynyt (kaksi hakua) |
| B5 | Miksi paahtoleipä putoaa voipuoli alaspäin | <https://www.finna.fi/Search/Results?lookfor=Miksi+paahtoleip%C3%A4+putoaa+voipuoli+alasp%C3%A4in&type=Title> | ei varmistettu (Finnan bottitarkistus) | ei löytynyt |
| B6 | Herra Tompkins fysiikan ihmemaassa | <https://www.finna.fi/Record/kirkes.214299> | ei varmistettu (Finnan bottitarkistus) | ei muutosta (suora teoslinkki jo) |
| B7 | Seitsemän lyhyttä luentoa fysiikasta | <https://www.finna.fi/Record/eepos.1335662> | ei varmistettu (Finnan bottitarkistus) | ei muutosta (suora teoslinkki jo) |
| B8 | The Physics of Superheroes | <https://kakalios.com/books/the-physics-of-superheroes/> | ei varmistettu (verkkoraja) | ei muutosta |
| B9 | Storm in a Teacup: The Physics of Everyday Life | <https://www.penguinrandomhouse.com/books/552014/storm-in-a-teacup-by-helen-czerski/> | ei varmistettu (verkkoraja) | ei muutosta |
| B10 | Oleta pyöreä lehmä | <https://www.finna.fi/Search/Results?lookfor=Oleta+py%C3%B6re%C3%A4+lehm%C3%A4&type=Title> | ei varmistettu (Finnan bottitarkistus) | <https://vaski.finna.fi/Record/vaski.254305> (Art House 1994): **ei varmistettu** |
| B11 | Stephen Hawking vasta-alkaville ja edistyville | <https://www.finna.fi/Search/Results?lookfor=Stephen+Hawking+vasta-alkaville+ja+edistyville&type=Title> | ei varmistettu (Finnan bottitarkistus) | <https://finna.fi/Record/tiekko.259990> (Jalava 1997): **ei varmistettu** |
| B12 | Fysiikan sankareita viideltä vuosisadalta | <https://www.finna.fi/Record/eepos.3235878> | ei varmistettu (Finnan bottitarkistus) | ei muutosta (suora teoslinkki jo) |
| B13 | Kuolleiden kanssa kassajonossa – Tieteellistä aikamatkailua | <https://www.finna.fi/Record/piki.380141> | ei varmistettu (Finnan bottitarkistus) | ei muutosta (suora teoslinkki jo) |
| B14 | The Ten Most Beautiful Experiments | <https://www.penguinrandomhouse.com/books/87792/the-ten-most-beautiful-experiments-by-george-johnson/> | ei varmistettu (verkkoraja) | ei muutosta |
| B15 | The Flying Circus of Physics | <https://www.wiley-vch.de/en/areas-interest/natural-sciences/the-flying-circus-of-physics-978-0-471-76273-7> | ei varmistettu (verkkoraja) | ei muutosta |
| B16 | Pimeän aineen arvoitus | <https://kansalliskirjasto.finna.fi/Record/vaari.2126029> | ei varmistettu (Finnan bottitarkistus) | ei muutosta (suora teoslinkki jo) |
| B17 | Maailmankaikkeuden mittaaminen | <https://www.finna.fi/Search/Results?lookfor=Maailmankaikkeuden+mittaaminen&type=Title> | ei varmistettu (Finnan bottitarkistus) | <https://oula.finna.fi/yliopisto/Record/vaari.1681241> (Otava 2001): **ei varmistettu** |
| B18 | Ajan lyhyt historia | <https://www.finna.fi/Record/vaari.2641475> | ei varmistettu (Finnan bottitarkistus) | ei muutosta (suora teoslinkki jo) |
| B19 | Sattuma ja kaaos | <https://www.finna.fi/Search/Results?lookfor=Sattuma+ja+kaaos&type=Title> | ei varmistettu (Finnan bottitarkistus) | ei löytynyt |
| B20 | Thirty Years That Shook Physics: The Story of Quantum Theory | <https://search.worldcat.org/title/Thirty-years-that-shook-physics-the-story-of-quantum-theory/oclc/594695859> | ei varmistettu (verkkoraja) | ei muutosta |

Kirjalle 10 löytyi myös <https://www.finna.fi/Record/uef.992337173705966> (ei varmistettu).

## Podcastit ja videot, suomi (`content/fi/podcastit.json`)

| # | Ohjelma | Nykyinen linkki (avattu, HTTP 200) | Ehdotettu YouTube-linkki (avattu, kanava tarkistettu) |
|---|---|---|---|
| fi 1 | Onko maailmassa sattumaa – vai onko kaikki vain kaaosta? | <https://areena.yle.fi/1-77994425> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 2 | Tuulivoimalabuumi on käynnissä, mutta riittävätkö metallit ja saadaanko tuuli talteen? | <https://areena.yle.fi/1-65305544> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 3 | Pyörremyrskyt sikiävät lämpötilaerosta ja saavat suunnan Coriolis-ilmiöstä | <https://areena.yle.fi/1-50213762> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 4 | Fuusioenergia on edelleen läpimurron kynnyksellä – onko sittenkin pienempien laitosten aika? | <https://areena.yle.fi/1-70933248> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 5 | Ihmiskunta nousi avaruuteen natsi-Saksan avulla – nyt luotaimet lentävät jo tähtienvälisessä avaruudessa | <https://areena.yle.fi/1-4488048> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 6 | Asteroiditörmäytys, avaruusteleskooppi Webb sekä kvanttimekaniikan kokeet vuoden 2022 fysiikan läpimurtoja | <https://areena.yle.fi/1-64595000> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 7 | Musiikin ja matematiikan pitkä historia | <https://areena.yle.fi/1-4606056> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 8 | Voiko musiikki muuttaa makuaistia? | <https://areena.yle.fi/1-50299630> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 9 | Suomen sähköverkko on tehty kestämään häiriöitä | <https://areena.yle.fi/1-64132334> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 10 | Magnetismi | <https://areena.yle.fi/1-50995469> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 11 | Mitä vaadittaisiin siihen, että esineestä tai ihmisestä tulisi näkymätön? | <https://areena.yle.fi/1-78331444> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 12 | Kohti uutta sekuntia – Suomessa kehitetään maailman tarkimpia atomikelloja | <https://areena.yle.fi/1-74915396> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 13 | Radium-tyttöjen tragedia | <https://areena.yle.fi/1-66824486> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 14 | Tšernobylin mystinen musta sieni | <https://areena.yle.fi/1-74531380> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 15 | Nykyajan alkemia | <https://areena.yle.fi/1-78133607> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 16 | CERNin suomalaistutkijat kertovat, mitä pitäisi tietää alkeishiukkasista – ja miksi | <https://areena.yle.fi/1-72413465> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 17 | Kuinka hiukkanen voi päästä seinän läpi? Tunneloituminen on kvanttimekaniikan outo ilmiö | <https://areena.yle.fi/1-76900724> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 18 | Ydinenergia auttaa ilmastoa – mutta ei oo riskiä vailla | <https://areena.yle.fi/1-63356109> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 19 | Kuinka iso maailmankaikkeus on? | <https://areena.yle.fi/1-4373269> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 20 | Mikä on maailmankaikkeuden kohtalo? | <https://areena.yle.fi/1-4373256> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 21 | Mitä on pimeä aine? | <https://areena.yle.fi/1-4373254> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 22 | Voiko musta aukko imaista meidät? | <https://areena.yle.fi/1-4373258> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 23 | Maailmankaikkeus | <https://areena.yle.fi/1-50981373> | ei muutosta (virallista vastinetta ei löytynyt) |
| fi 24 | Fysiikan mp3-kurssi | <https://yle.fi/a/20-149212> | ei muutosta (virallista vastinetta ei löytynyt) |

Ylen YouTube-kanavalta löytyi Kosmos-sarjasta vain eri jakso (”Tulostetaan Linnunrata”). Haku ei ole kattava.

## Podcasts and videos, englanti (`content/en/podcastit.json`)

| # | Ohjelma | Nykyinen linkki (avattu, HTTP 200) | Ehdotettu YouTube-linkki (avattu, kanava tarkistettu) |
|---|---|---|---|
| en 1 | Rocket Assembly Required | <https://www.nasa.gov/podcasts/curious-universe/rocket-assembly-required/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 2 | Defending the Planet from Asteroids | <https://www.nasa.gov/podcasts/curious-universe/defending-the-planet-from-asteroids/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 3 | An Asteroid by Any Other Name | <https://www.nasa.gov/podcasts/curious-universe/an-asteroid-by-any-other-name-with-latif-nasser/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 4 | Sun Series: What Is Space Weather? | <https://www.nasa.gov/podcasts/curious-universe/sun-series-space-weather/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 5 | Introduction to the Electromagnetic Spectrum | <https://science.nasa.gov/learn/heat/resource/introduction-to-the-electromagnetic-spectrum/> | vain ehdokas, eri otsikko: <https://www.youtube.com/watch?v=lwfJPc-rSXw> (NASA Science, ”Tour of the EMS 01 - Introduction”) |
| en 6 | Welcome to the Dark Side | <https://www.nasa.gov/podcasts/curious-universe/roman-dark-side-encore/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 7 | Inside a Black Hole | <https://www.nasa.gov/podcasts/curious-universe/inside-a-black-hole/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 8 | Webb Space Telescope: Into the Unknown | <https://www.nasa.gov/podcasts/curious-universe/webb-space-telescope-into-the-unknown/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 9 | Decoding the Universe: Cosmos | <https://www.pbs.org/video/decoding-the-universe-cosmos-pqnkre/> | <https://www.youtube.com/watch?v=5BNPeFHU7QQ> (NOVA PBS Official (@novapbs)) |
| en 10 | How Much Information Is in the Universe? | <https://www.pbs.org/video/how-much-information-is-in-the-universe-mit8rr/> | vain ehdokas, eri kesto (YouTube 16:12, PBS 9:28): <https://www.youtube.com/watch?v=XxVlGAFX7vA> |
| en 11 | Are We Facing Electrical Gridlock? | <https://www.sciencefriday.com/segments/are-we-facing-electrical-gridlock/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 12 | New Fusion Reactor Doubles Energy Record From Fusing Atoms | <https://www.sciencefriday.com/segments/fusion-energy-breakthrough/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 13 | The Physics That Makes Swing-Top Bottles 'Pop' | <https://www.sciencefriday.com/segments/physics-bottles-pop/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 14 | Visualizing The Beauty Of Vibrato | <https://www.sciencefriday.com/segments/visualizing-the-beauty-of-vibrato/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 15 | Heavy Metal: The Physics of DIY Instruments | <https://www.sciencefriday.com/videos/heavy-metal-the-physics-of-diy-instruments-2/> | <https://www.youtube.com/watch?v=8540kyNA0F8> (SciFri; sama video upotettu nykyiselle sivulle) |
| en 16 | Sound: Crash Course Physics #18 | <https://thecrashcourse.com/courses/sound-crash-course-physics-18/> | <https://www.youtube.com/watch?v=qV4lR9EWGlY> (CrashCourse; upotettu nykyiselle sivulle) |
| en 17 | The Physics of Music: Crash Course Physics #19 | <https://thecrashcourse.com/courses/the-physics-of-music-crash-course-physics-19/> | <https://www.youtube.com/watch?v=XDsk6tZX55g> (CrashCourse; upotettu nykyiselle sivulle) |
| en 18 | How Power Gets to Your Home: Crash Course Physics #35 | <https://thecrashcourse.com/courses/how-power-gets-to-your-home-crash-course-physics-35/> | <https://www.youtube.com/watch?v=9kgzA0Vd8S8> (CrashCourse; upotettu nykyiselle sivulle) |
| en 19 | Magnetism: Crash Course Physics #32 | <https://thecrashcourse.com/courses/magnetism-crash-course-physics-32/> | <https://www.youtube.com/watch?v=s94suB5uLWw> (CrashCourse; upotettu nykyiselle sivulle) |
| en 20 | An Element of Mystery – The Radium Girls | <https://www.pbs.org/video/element-mystery-z3rmuk/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 21 | What Radioactive Animals Teach Us About Nuclear Fallout | <https://www.sciencefriday.com/segments/animals-indicators-nuclear-fallout/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 22 | Chernobyl And The Disastrous Days Of April 1986 | <https://www.sciencefriday.com/segments/the-disastrous-days-of-april-1986/> | ei muutosta (virallista vastinetta ei löytynyt) |
| en 23 | Will the Universe Expand Forever? | <https://www.pbs.org/video/will-the-universe-expand-forever-qm4ogs/> | <https://www.youtube.com/watch?v=xZTb6sfHEX8> (PBS Space Time) |

## Kuun säteilyarvo (`jaksot/transatlantic/lessons/lesson-02.json`)

### Mitä saatiin selville

Artikkeli: S. Zhang, R. F. Wimmer-Schweingruber ym., ”First measurements of the radiation dose on the lunar surface”,
*Science Advances* 6 (2020), eaaz1334, <https://www.science.org/doi/10.1126/sciadv.aaz1334>.

**Artikkelia ei luettu.** science.org, dlr.de ja elib.dlr.de ovat verkkorajan ulkopuolella, PMC vastasi reCAPTCHA-sivulla ja
Europe PMC bottitarkistuksella (403). Alla olevat luvut ovat **toissijaisia**: ne ovat hakukoneen tiivistelmiä artikkelista
ja siitä kertovista uutisista.

| Suure | Arvo hakutuloksissa | Lähde |
|---|---|---|
| Annosekvivalentti | 1369 µSv/vrk | [sci.news](https://www.sci.news/space/radiation-dose-rates-lunar-surface-08893.html) |
| Annosekvivalenttinopeus, varatut hiukkaset (GCR) | 57,1 ± 10,6 µSv/h | artikkelin hakutiivistelmä |
| Absorboitunut annosnopeus piissä, kokonais | 13,2 ± 1 µGy/h | sama |
| Absorboitunut annosnopeus, neutraalit hiukkaset | 3,1 ± 0,5 µGy/h | sama |

- Yksikkö: sivun ”mSv/day” sopii annosekvivalenttiin. 57,1 µSv/h × 24 h = 1,37 mSv/vrk, ja samasta luvusta laskettu
  epävarmuus on ± 0,25 mSv/vrk (oma laskelma).
- Suure: 1,4 mSv/vrk näyttää koskevan **vain varattuja hiukkasia**. Neutronit ja gammasäteily eivät sisälly siihen. Tämä on
  tarkistettava artikkelista.
- Olosuhteet: mittaus laskeutujan sisältä (osittain suojattuna) Kuun etäpuolella, lähellä auringonpilkkuminimiä
  ([IFLScience](https://www.iflscience.com/environment/radiation-levels-on-the-moon-200-times-higher-than-on-earth-for-visiting-astronauts/)).
  Mittausjaksoa ja sitä, sisältyikö siihen aurinkomyrskyjä, ei varmistettu.
- Aiemman auditoinnin (`docs/audits/transatlantic-space-camp/pr25/`) DOI `10.1126/sciadv.aaz1950` näyttää väärältä:
  hakutulokset antavat artikkelille `aaz1334`. Tämä selittää mahdollisesti osan silloisesta hausta.

### Vertailu sivun tekstiin

- Taulukko (”about 1.4 mSv/day”) ja leipäteksti (”the Moon's surface gets about 1.4 mSv/day”): luku on sama kuin
  toissijaisissa lähteissä. Teksti ei kerro, että kyse on todennäköisesti vain varatuista hiukkasista.
- Taulukon huomautus: ”The dose rates are indicative only” koskee **kaikkia kolmea** arvoa. Perustelut (eri laitteet ja
  vuodet, Maan arvo on ihmisen kokonaisannos Suomessa) pitävät, vaikka Kuun arvo vahvistuisi. Siksi merkintää ei kannata
  poistaa silloinkaan.
- Lähteiden johdanto (”Zhang and others, Science Advances, 2020”) on oikein, mutta linkki vie vain DLR:n uutiseen.
- Marsin arvoa (0,64 mSv/day) ei tarkistettu tässä työssä.

### Sivun teksti

**Nyt: ei muutosta.**

**Vasta kun artikkeli on luettu ja yllä olevat kohdat vahvistuvat** (tarvitaan joko sallitut osoitteet science.org tai
elib.dlr.de tai PDF repositorioon): leipätekstin virke

> Radiation dose is measured in sieverts, and the table shows millisieverts per day: the Moon's surface gets about $1.4\,\text{mSv/day}$ and Mars about $0.64\,\text{mSv/day}$.

muutetaan muotoon

> Radiation dose is measured in sieverts, and the table shows millisieverts per day. On the Moon's far side, the Chang'e-4 lander measured about $1.4\,\text{mSv/day}$ from charged particles alone, so the total dose is higher. The table gives about $0.64\,\text{mSv/day}$ for Mars.

Lähdeluetteloon lisätään samalla linkki `https://www.science.org/doi/10.1126/sciadv.aaz1334`. Taulukko ja sen huomautus
pysyvät ennallaan. Tekstimuutos kulkee tavallisen katselmoinnin kautta.
