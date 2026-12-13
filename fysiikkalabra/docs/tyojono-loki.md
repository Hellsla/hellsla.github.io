
Juurikopio `kiviruukki-classroom-screen.html` päivitetty samaksi kuin `fysiikkalabra/tyokalut/luokkanaytto.html` (76.4, tehty 76.5:n PR:ssä; CI ei koske sitä).

## 76.6 Onnenpyörä: Nimi + kysymys (2026-12-11)
Neljäs tila: kaksi listaa (nimet, kysymykset), yksi Pyöräytä: pyörä pyörii nimille, kysymys arvotaan erillisellä crypto-arvonnalla ja näytetään nimen alla (myös Näytä isona); nimet muunnetaan kuten Nimet-tilassa, kysymyksiä ei muuteta; "Poista arvottu listalta" koskee molempia, Nollaa palauttaa molemmat; ei kysymystä jäljellä → pelkkä nimi; ei tallennusta eikä verkkopyyntöjä. Testi `scripts/test_onnenpyora.py`, kuvat `docs/audits/2026-12-11-onnenpyora-nimi-kysymys-kuvat/`. Juurikopio päivitetty.

**76.3 (PR #1320):** Ruukkitaulun oma hero-kuva `tyokalut/kuvat/ruukkitaulu-hero.webp` (1200×630, 18 KB) ja og:image/twitter:image-metat (jakokuva PNG 1200×630) `luokkanaytto.html`:ssä ja juurikopiossa; käyttöliittymään ei bannerikaistaa (leikkautui, vei tilaa puhelimelta).

## 77.1 FY1:n teemarivit (2026-12-12)
Opettaja: kurssisivun teemarivit eivät saa jättää lähes tyhjiä rivejä. FY1:n "Oma tutkimus" (vain luku 8) poistettu teemoista (`curriculum.json`, `content/en|fi-easy/courses.json`); luku 8 kuuluu teemaan "Liike ja aine" (luvut 5–8). Muiden kurssien ehdotukset PR #1322:ssa.

## 77.2 FY5:n ja FY8:n teemarivit (2026-12-12)
Opettaja B 372: FY5 "Pyöriminen ja tasapaino" (luvut 1–2) yhdistetty teemaan "Ympyräliike ja gravitaatio" (nyt luvut 1–6) ja FY8 "Kvanttiteknologia" (luvut 6–7) teemaan "Kvantittuminen ja atomi" (nyt luvut 1–7); FY8 "Hiukkaset ja maailmankaikkeus" ennallaan. Muutos: `curriculum.json`, `content/en|fi-easy/courses.json`. Vihkot eivät muutu: teemat vaikuttavat vain `booklet_parts.module_starts`-suosintaan, ja nykyiset leikkaukset (FY5 ennen lukuja 6, 10, 14; FY8 ennen lukuja 5, 8, 12, 15) eivät ole poistuneilla rajoilla (FY5 luku 3, FY8 luku 6), joten sivumäärät, PDF-osat ja hakemisto ovat samat.

## 0g PR 4 ja 0h PR 3: mittaus (2026-12-13)
85 PR:ää (#1244–#1361): 0 muuttanut `site/`, `catalog.json`, `assessment/`, `coverage/` tai `palautus/`; mainin yhdistyskommitteja 0,71 / PR. Raportti `docs/audits/2026-12-13-0g-0h-mittaus.md`. Jäljellä: `.claude/commands/exam.md` ja `practice.md` neuvovat yhä commitoimaan `docs/coverage/`.
