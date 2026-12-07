# Ennen/jälkeen-kuvat: PR #1156 (työjono 68.1, yöajon layout-virheet 2026-12-07)

Jokaisessa kuvassa vasemmalla **ennen** (`site.css` `main`:sta, `dd02cc48`) ja oikealla **jälkeen** (#1156); sama rakennettu sivu ja sama leveys, vain `site.css` vaihtuu. Kuva on rajattu kuvion kohdalle. Muutos: raster-kuvan reunan leikkaus siirtyi koko svg:ltä kuvan omalle elementille ja svg ei enää leikkaa (`overflow:visible`).

| Kuva | Leveys | Mitä muuttui |
|---|---|---|
| `fy3-15-360.png`, `fy3-15-640.png` | 360, 640 | Mittakaavan etiketti "= 100 MW" oli leikkautunut kuvion alareunasta; nyt se näkyy kokonaan. Muu kuva ennallaan. |
| `fy3-8-360.png` (particles) | 360 | Ei näkyvää eroa; kuvan pikselit siirtyvät alle pikselin (leikkaus lasketaan kuvan omasta laatikosta). |
| `fy9-tasavirta-s8-360.png`, `fy6-4-360.png` | 360 | Sama kuva (`fy6-4-siirto-mixed`): ei näkyvää eroa. |
| `fy4-5-360.png` | 360 | Pikselitarkasti sama. |
| `fy5-2-360.png` | 360 | Käytännössä sama (muutama pikseli etiketin "r" kohdalla: etiketti piirtyy nyt ehjänä). |
| `fy10-aanennopeus-640.png` | 640 | Ei näkyvää eroa. |
| `fy1-1-hero-1280.png` | 1280 | Hero-kuva pikselitarkasti sama (`.fig-hero` ei kuulu muutokseen). |

Näkyvä parannus on siis fy3-15:n etiketti; muut sivut kuuluvat korjaukseen siksi, että `check_layout.py` ei enää tulkitse kuvan lähteessä olevaa 3–10 yksikön ylitystä (jonka leikkaus poistaa) virheeksi. Kuvat: Playwright/Chromium, paikallinen rakennus.
