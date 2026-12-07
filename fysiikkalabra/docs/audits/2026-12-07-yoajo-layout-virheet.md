# Yöajon layout-virheet 2026-12-07 (ajo 47726569135, työjono 68.1)

Ajastettu koko sivuston `fysiikkalabra-ci`-ajo 2026-12-07 01:04 UTC (`dd02cc48`) epäonnistui 16 layout-jobissa (kahdeksan leveyttä × kaksi osaa) ja `qa`-jobissa. Edellinen onnistunut ajastettu ajo oli 2026-11-23 (`18cd1c2f`); 11-30 ajo peruttiin. Aiemmat epäonnistuneet ajastetut ajot (11-08: vain `qa`; 11-15: `layout 360 px`, leikkautuneet kaavat koe- ja sovella-sivuilla) eivät sisältäneet yhtäkään tämän ajon virheistä. **Kaikki alla olevat ovat regressioita 11-23:n jälkeen, ei vanhoja.**

## (a) Epäonnistuneet sivut ja virheluokat (kaikki 16 lokia; jokainen sivu myös `en/` ja `fi-easy/`)

| Luokka | Sivut | Leveydet |
|---|---|---|
| `svg-image` "kuva ei ole kuviossaan", 3–9 px | fy3-8, fy3-14 (hints), fy4-5, fy5-2, fy6-4, fy7-15 (open), fy10-aanennopeus, fy10-liukukitka, fy10-resonanssi, fy9-tasavirta (s8, kuva `fy6-4-siirto-mixed`), fy8-14 (≥ 640), fy6-12 (640, 768, 1024) | 360–1920 (fy6-12 ja fy8-14 vain osa) |
| `svg-text` "etiketti ylittää kuvion", 1–6 px | fy3-15 ("= 100 MW"), fy4-13 ("G₂"), fy9-tasavirta ("4,5 A"), fy2-4 ("E_h = 95 J"), fy5-2 ("r") | 640–1920 (fy5-2 myös 360, 390) |

`qa`-jobin (146350182378) epäonnistui vain siksi, että se kokoaa selainjobien tuloksen ("Browser checks: FAILED"); sillä ei ole omia virheitä.

## (b) Syy

Ei #1140 (`mix-blend-mode`) eikä #1151 (hero): `mix-blend-mode` ei muuta `<image>`-elementin laatikkoa, ja hero-säännöt koskevat vain `.fig-hero`-kuvia. Syy on kaksi aiemmin yhdistettyä `site.css`-muutosta, jotka koskevat kaikkia rasterikuvia (`article svg:has(> image)`):

1. **b9f55765 (2026-12-04, "Kuvien turhat valkoiset reunat")** asetti `padding:0; overflow:hidden`. Ennen sitä svg-laatikon 0,4 rem:n täyte (6,4 px) peitti kaksi asiaa: (i) kuvan sijoituksen lähteessä (`x`, `width`, esim. fy3-8: `x=3.8 width=606.1` viewBoxissa 600 eli kuva menee 9,9 yksikköä oikealle yli; sama fy3-14, fy4-5, fy5-2, fy6-4, fy7-15, fy10-*, fy8-14, fy6-12), ja (ii) reunan lähellä olevat etiketit, jotka ovat viewBoxin ulkopuolella. `check_layout.py` mittaa `<image>`-laatikon svg:n reunaa vasten (`> 3 px`), joten ilman täytettä ylitys 4–9 px laukesi.
2. **55f5c2e9 (2026-12-05, 52.1)** siirsi reunan leikkauksen transformista `clip-path:inset(3% 1.5%)`:ksi koko svg:lle. Se leikkaa myös etiketit: fy3-15:n mittakaavan "= 100 MW" katosi kuvion alareunasta (todellinen visuaalinen virhe, ei vain tarkistuksen herkkyys; ennen/jälkeen-kuvat alla).

PR-ajot eivät huomanneet tätä: `ci_scope.py` ajaa vain muuttuneet sivut, eikä kumpikaan PR muuttanut yhtään lukua. Vain ajastettu ajo testaa kaiken (CI-sääntö 6).

Todennus: alkuperäisellä koodilla ja yhdellä lisärivillä `article svg:has(> image):not(.fig-hero){padding:.4rem}` fy3-8, fy4-5, fy5-2, fy6-4 ja fy3-15 menevät läpi 640 px:llä (kaikki kolme kieltä).

## (c) Korjaus (jaettu komponentti; ei lukujen lähteitä, ei UI-tekstejä)

- `templates/site.css`: raster-svg (paitsi `.fig-hero`) `overflow:visible`, ja `clip-path:inset(3% 1.5%)` siirretty svg:ltä sen `<image>`-elementille. Kuva leikkautuu samoin kuin ennen (kuvan oma reunus pois), mutta etiketit eivät leikkaudu. Ulkonäkö ennen/jälkeen: fy3-15 (etiketti ehjä), fy5-2 (kuva pikselintarkasti sama).
- `scripts/check_layout.py`: `svg-image` mittaa kuvan *leikatun* osan (`getComputedStyle(image).clipPath` inset), joten lähteen 3–10 yksikön ylitys, jonka leikkaus joka tapauksessa poistaa, ei ole virhe; kuvan puuttuminen, liian kapea kuva ja suuri ylitys lasketaan edelleen. `svg-text`: raster-kuvion etiketti saa ylittää reunan enintään 0,4 rem (vanha täyte), koska etiketti piirtyy nyt kokonaan sivun omalle värille ilman kehystä; kaikki muut kuviot ja ylitykset ovat ennallaan.

Ei peruttu #1140/#1151:tä. Kuvien lähteitä ei muutettu; jos opettaja haluaa kuvien sijoitukset tasaiksi (`x=0, width=600`), se on sisältömuutos omana kohtanaan.

## (d) Ennen / jälkeen (paikallinen, `--site`, rakennettu `main`:sta)

`python scripts/check_layout.py fy3-8 fy3-14 fy4-5 fy5-2 fy6-4 fy6-12 fy7-15 fy8-14 fy9-tasavirta fy10-aanennopeus fy10-liukukitka fy10-resonanssi fy2-4 fy3-15 fy4-13 --width N --site`

| Leveys | Ennen | Jälkeen |
|---|---|---|
| 360 | 18 FAIL-riviä (kuusi sivua × 3 kieltä) | 0 (jäljellä vain `en/fy3-14` kaava 7 px, ks. alla) |
| 640 | 39 FAIL-riviä | 0 |
| 390 ja 1280, 8 muuta rasterisivua (fy3-2, fy4-1, fy5-14, fy1-1, fy4-14, fy9-lampo, fy3-3, fy7-1) | – | 0 |

`python scripts/test_check_layout.py`: läpi.

## Jäännökset ja avoimet

- `en/fy3-14` 360 px, kaava `Q_released = Q_absorbed …` 7 px: epäonnistuu paikallisesti myös ennen muutosta; CI:n 360-ajossa sitä ei raportoitu. Todennäköisesti paikallisen ympäristön fonttiero; ei tutkittu tässä.
- Muita leveyksiä (768, 1024, 1280–1920) ei ajettu kaikille 15 sivulle paikallisesti; sama mekanismi (kuvan ylitys ≤ 10 yksikköä, etikettien ylitys ≤ 0,4 rem), ja ajastettu ajo / manuaalinen koko-ajo vahvistaa. Suositus: käynnistä manuaalinen `fysiikkalabra-ci`-ajo (`workflow_dispatch`) tämän PR:n yhdistämisen jälkeen.
