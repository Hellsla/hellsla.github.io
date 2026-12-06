# Kuvien taustat (työjono 64, 2026-12-06)

Opettaja: "fy5 on vielä paljon valkoisella taustalla olevia kuvia" → "tee omana työnä". Tavoite: kiinteä valkoinen tai sivusta poikkeava kuvan tausta saa sivun taustavärin (`--bg` #f7f3ec) tai läpinäkyvän; ei muita ulkoasumuutoksia.

## Löydökset

1. **Inline-SVG:t (`content/fi/*/*/lesson.md`, `lessons/*/*/figures.py`, `scripts/figlib.py`)**: ei yhtään koko kuvan kokoista valkoista tausta-rectiä (haettu lesson.md:stä ja figures.py:stä). `#fff`/`WHITE` esiintyy vain kohteissa (laatikot, pisteet, aallonharjat, lipun osat) ja etikettien laastarissa (`figlib` `bg`), jonka `site.css` jo vaihtaa sivun väriksi (`article svg .fig-tex span[style*="background"]`). `article svg` on jo läpinäkyvä (#1119, 2026-12-05). **Ei muutettavaa.** Generoitua lähdettä ei tarvitse muuttaa.
2. **Tiedostokuvat `assets/pics/**`** (webp, upotettu `<svg><image>`-kääreeseen): tässä ongelma. Kuvan reunan 3 px:n mediaaniväri (`#fefefe`) ei ole sivun kerma, joten kuva näkyy valkoisena laatikkona kermaisella sivulla (esim. fy5-1 `kulma`). Kuvia, joiden tausta on jo sivun kerma, ei tarvitse korjata; täysin kuvitetut avauskuvat (`*-hero`) ovat reunasta reunaan.
3. **Rajaus**: simulaatioiden canvas-taustat, valokuvat (`unit-photo`, ei muokata), kehykset (poistettu #1119:ssä) ja taulukot eivät kuulu tähän.
4. **Dark theme**: sivustolla ei ole (`site.css` ei sisällä `prefers-color-scheme`-sääntöä), joten kontrasti tarkistetaan vain vaalealla.

## Määrä kursseittain (`assets/pics/`, reunan 3 px:n mediaani)

| Kurssi | Kuvia | Valkoinen tausta | Sivun kerma | Muu (kerma-sävy, täysi reuna, valokuva) | Läpinäkyvä |
|---|---|---|---|---|---|
| FY1 | 44 | 15 | 4 | 25 | 0 |
| FY10 | 62 | 39 | 6 | 17 | 0 |
| FY14 | 43 | 15 | 2 | 26 | 0 |
| FY2 | 30 | 12 | 0 | 18 | 0 |
| FY3 | 85 | 0 | 11 | 74 | 0 |
| FY4 | 88 | 59 | 0 | 29 | 0 |
| FY5 | 103 | 69 | 2 | 32 | 0 |
| FY6 | 100 | 64 | 1 | 35 | 0 |
| FY7 | 116 | 61 | 4 | 51 | 0 |
| FY8 | 83 | 39 | 3 | 41 | 0 |
| FY9 | 30 | 18 | 0 | 12 | 0 |
| KILPAROBO | 4 | 0 | 0 | 4 | 0 |
| TVT | 7 | 3 | 0 | 4 | 0 |

Käytössä olevat (viitattu sisällöstä): FY5 78, joista valkoisella 48; FY4 31/60; FY6 40/76; FY7 52/106; FY8 39/83; FY1 11/26; FY2 11/29; FY9 18/30; FY10 39/62. FY3:ssa ei valkoisia (kuvat ovat jo kermalla). **FY5:llä on eniten valkoisia kuvatiedostoja (69; FY6 64, FY7 61, FY4 59): tärkein pilotti.**

FY5:n valkoiset (69 tiedostoa): fy5-1-kulma.webp, fy5-1-ruutu.webp, fy5-1-suunta.webp, fy5-1-varsi.webp, fy5-10-birth.webp, fy5-10-types.webp, fy5-11-diffraktio.webp, fy5-11-heijastuslaki.webp, fy5-11-huygens.webp, fy5-11-koysi.webp, fy5-11-rako-ruudukko.webp, fy5-11-rintamat.webp, fy5-12-kuvio.webp, fy5-12-matkaero.webp, fy5-12-pulssit.webp, fy5-12-ruudukko-tehtava.webp, fy5-13-kieli.webp, fy5-13-putket.webp, fy5-13-solmut.webp, fy5-14-doppler.webp, fy5-15-kartio.webp, fy5-16-control.webp, fy5-16-room.webp, fy5-16-transducers.webp, fy5-17-kaiku.webp, fy5-2-hirsi.webp, fy5-2-hylly.webp, fy5-2-kaatuu.webp, fy5-2-keinu-voimat.webp, fy5-2-komponentit.webp, fy5-2-kyltti.webp, fy5-2-lankku.webp, fy5-2-lauta.webp, fy5-2-pari.webp, fy5-2-virhe.webp, fy5-3-dv.webp, fy5-3-karuselli.webp, fy5-3-release.webp, fy5-3-tangent.webp, fy5-3-two-radii.webp, fy5-4-kaarre.webp, fy5-4-muutos.webp, fy5-4-nyppyla.webp, fy5-4-pick-alas.webp, fy5-4-pick-keskipako.webp, fy5-4-pick-nopeus.webp, fy5-4-pick-ylos.webp, fy5-4-valitse-a.webp, fy5-4-valitse-b.webp, fy5-4-valitse-c.webp, fy5-4-valitse-d.webp, fy5-4-virhe.webp, fy5-5-kaava.webp, fy5-5-kentta.webp, fy5-5-planeetat.webp, fy5-5-rakenteet.webp, fy5-5-vuorovaikutus.webp, fy5-6-cannon.webp, fy5-6-orbit.webp, fy5-6-paino.webp, fy5-6-radat.webp, fy5-8-pari.webp, fy5-8-virhe.webp, fy5-9-jousi.webp, fy5-koe-fy5-k2-board.webp, fy5-koe-fy5-k2-fbd.webp, fy5-koe-fy5-k3-fbd.webp, fy5-koe-fy5-k5-modes.webp, fy5-sovella-fy5-s1-crane.webp.

## Ratkaisu

Yksi jaettu sääntö `templates/site.css`:ssä, joten se koskee heti kaikkia kursseja (jaettu muutos kulkee yksin ja ensin; ei kurssikohtaisia kuvamuutoksia):

```css
article svg:has(> image):not(.fig-hero)>image{mix-blend-mode:darken}
```

- `darken` valitsee kanavakohtaisesti tummemman kuvan ja sivun `--bg`:n: valkoinen (#fff) → `--bg`; sivun kermalla oleva kuva pysyy ennallaan; kuvan tummemmat värit (viivat, täytöt, nuolet) eivät muutu. Vain kanavat, jotka ovat vaaleampia kuin sivu (esim. vaalean sinisen kaavion sininen kanava 250 → 236), tummenevat enintään 8 pistettä.
- Ei tiedostomuutoksia: kuvien sisältö-, tarkistussumma- ja katselmointihash ei muutu (`reviews.py`: mallipohjat ja `site.css` eivät vanhenna katselmointia). Ei etikettejä, ei fysiikkaa, ei käyttöliittymätekstiä.
- Väri ei kanna merkitystä yksin: muutos vaikuttaa vain taustaan.
- Avauskuvat (`.fig-hero`) jätetään: niiden kuvitus kattaa koko kuvan, ja vaalea taivas jne. säilyy.
- Vaihtoehto "kuvatiedostojen läpinäkyvöitys" hylättiin: kymmeniä binäärisiä webp-muutoksia (stale-hash kaikilla kursseilla, opettajan hyväksyntä), ja sama tulos saadaan CSS:llä.

## Jäljellä / kysyttävää opettajalta

- Valokuvat (`unit-photo`, `shared/pics`) jätetty ennalleen.
- Kuvat, joissa on valkoinen *sisäpaneeli* (esim. taulu tai paperi kuvassa), pysyvät valkoisina: se on kuvan sisältöä.

## Ennen / jälkeen (FY5, 6 kuvaa fy5-2, fy5-3, fy5-5; vasen = ennen, oikea = jälkeen)
`docs/audits/kuvien-taustat/fy5-ennen-jalkeen-360.png` ja `…-1280.png`. Kuvat ovat paikallisesta esikatselusta (`build.py`), säännön vaikutus mitattu injektoimalla sama CSS-sääntö. Viivat, nuolet, värit ja etiketit ennallaan; vain valkoinen tausta on sivun kerma. Täydellinen `screenshot.py`-ajo ja CI-tulos puuttuvat vielä.
