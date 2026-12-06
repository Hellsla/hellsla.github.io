# Hero-kuvan tausta (työjono 64.2, 2026-12-06)

Opettaja: "hero kuvan taustaväri väärä" (FY1 luku 1) ja "useammassa kuvassa sama ongelma". Sivun tausta `--bg` = #f7f3ec. Ratkaisu: jaettu `templates/site.css`, ei lähdemuutoksia (lesson.md, figures.py, webp ennallaan; katselmoinnit eivät vanhene).

## Löydökset

| Kohta | Lähde | Väri | Korjaustapa | Tila |
|---|---|---|---|---|
| Natiivi-hero-SVG:n koko kuvan paper-suorakaide (`<rect 0 0 1200 600>`): fy7-2, fy9-mittaaminen, -koe, -kokeellisuus, -harjoituskoe (fi, en, fi-easy) | `figlib.PAPER` | #f6f1e6 (hieman tummempi kuin `--bg`) | CSS: `svg.fig-hero>rect[width=1200][height=600][fill=#f6f1e6]{fill:var(--bg)}` | korjattu; mitattu fill muuttuu rgb(246,241,230) → rgb(247,243,236) |
| Rasteri-hero, jonka koko reuna on kermaa/valkoista (10 kpl): fy1-1 (opettajan kuva), fy3-9, fy8-1, fy8-6, fy8-9, fy8-10, fy8-12, fy10-hitausmomentti, fy10-taitekerroin, fy14-plasma | `assets/pics/*-hero.webp`, reunan väri esim. #f5efe6 / #fefefe | kerma 2–6 yksikköä tummempi tai valkoinen | CSS: sama `darken` + värisuodatin kuin muilla rasterikuvilla (#1140), kohdistettu tiedostonimellä (`image[href$=…-hero.webp]`) | korjattu |
| Rasteri-hero, jossa osa reunasta on kermaa (seinä/pöytä), osa kuvitusta (46 kpl, mm. fy10-*, fy6-*, fy2-1) | webp | kerma | **Ei korjattu**: `darken` sävyttäisi myös kuvan valkoiset (lumi, pilvet) kermaisiksi, ja reunan kuvitus peittää laatikkovaikutelman. Päätettävä: kuvakohtainen tarkistus opettajalta tai build-vaiheen luokka (`fig-hero-paper`, jonka build asettaa reunan värin mukaan) | koordinaattorille |
| Rasteri-heroit, jotka ovat täyskuvituksia (lumimaisema, taivas jne., 118 kpl) | webp | – | Ei kosketa (tarkoituksellinen tausta); fy5-4:ssä `darken` muuttaisi lumen ja pilvet kermaisiksi, joten sääntöä ei laajennettu | ei muutosta |
| Natiivit hero-SVG:t, joiden tausta on gradientti tai väri (taivas, seinä, yö, pöytä) | figures.py (`grad`, `SAND_LIGHT`, `INK` …) | – | Ei kosketa: tarkoituksellinen kuvitus. Gradientit, jotka päättyvät PAPER-väriin (fy6-2, fy6-9, fy6-10, fy6-14, fy9-kokeellisuus), tekevät reunaan <1 yksikön saumaa (#f6f1e6 vs #f7f3ec); ei näy | ei muutosta |
| Natiivi hero-SVG, jossa suorakaide on WHITE tai RULE_LIGHT (fy3-7, fy3-9) | figures.py | #fff / #e3dccb | Ei CSS:llä (väri voi olla sisältöä). Lähdemuutos, jos opettaja haluaa; kysytään koordinaattorilta | koordinaattorille |
| Kaaviot/figuurit (ei hero), tehtäväkuvat, tekstikortit, simulaatiokortit | – | – | Aiempi selvitys `docs/audits/2026-12-06-kuvien-taustat.md`: inline-SVG:ssä ei koko kuvan kokoista valkoista taustaa; #1140 kattaa webp-kuvat. Ei uusia löydöksiä tässä PR:ssä (laaja ruutukaappausten skannaus ei tehty) | – |
| `<img>`-tagilla upotetut PNG/JPG/SVG-tiedostot | build-tulosteet | – | `<image>`-kääre kaikissa `assets/pics`-kuvissa; PNG/JPG/`<img>`-kuvia ei löydetty lesson.md:stä | tarkistettu hakuna |

## Kuvat opettajalle
Kansio sisältää ennen/jälkeen-kuvat (1280 ja 360 px): fy1-1 (fi ja en, opettajan kuva), fy8-1 (kokonaan kermareunainen rasteri), fy9-kokeellisuus (natiivi paper-suorakaide), sekä fy3-6, fy5-4, fy7-1 ja fy3-6 fi-easy vertailuna: niissä kuva on täyskuvitus, eikä niihin kosketa (ennen = jälkeen). Kuvat on otettu paikallisesta esikatselusta, jälkeen-tila säännöt lisäämällä.

## Rajaus ja testit
- Vain `templates/site.css`: kaksi sääntöä. Ei uusia tekstejä, kontrasti ja kuvan elementit ennallaan.
- `test_figimage.py` ok. `ci_scope.py origin/main` vaatii valmiit site-rakennukset (ei ajettu täällä); CI ajaa laajan testin (jaettu muutos).
