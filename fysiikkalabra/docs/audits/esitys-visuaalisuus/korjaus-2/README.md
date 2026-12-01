# Korjaus 2: logot reunan takana ja zoom-ilmiöt (2026-12-01)

Opettajan palaute: "the logos are behind the border and the zoom in / out effects have some weird effects on it".

Syyt ja korjaukset (vain `assets/shared/esitykset/kehitystyon-organisointi.html`, ei tekstimuutoksia):
- Zoomin korostusrengas (`.glow`) lisättiin kohtauksen viimeiseksi, joten sen paksu reunaviiva peitti roolikuvakkeen. Rengas lisätään nyt kohtauksen ensimmäiseksi (kuvakkeet jäävät sen päälle).
- Laatikoiden `drop-shadow`-suodatin rasteroitui uudelleen joka zoom-kuvassa (sumeutta, pikselöitymistä, venyviä varjoja). Suodatin pois zoomin ajaksi (`.zm`).
- Tarkistettu yläreuna: kortin vihreä raita ei peitä kuvakkeita millään kohtauksella.
- Ennallaan (ei korjattu): kun zoomataan laatikkoon, sen sisältö ilmestyy vasta zoomin jälkeen, joten loppuvaiheessa näkyy hetken tyhjä kerma. Korjaus muuttaisi animaation rakennetta; kysytty opettajalta.

Kuvat: `ennen/` ja `jalkeen/` (siirtymät 1→2, 3→4, 6→7; 1280 ja 390 px; vaalea ja tumma; 12 kuvaa jokaisesta siirtymästä, 90 ms välein).
Opettajan hyväksyntä kuville: kyllä (opettaja, tässä sessiossa, 2026-12-01: "hyväksyn").
