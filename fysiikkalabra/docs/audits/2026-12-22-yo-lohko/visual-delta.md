# YO-lohko, visuaalinen delta-arvio (FY6, fy6-2…fy6-15)

VERDICT: PASS

Arvioitu vain Testaa ja arvioi -vaiheen loppuun lisätty suljettu lohko. Luvun sisältöä ei arvioitu.

## Estävät
- Ei yhtään.

## Viimeisteltävät
- [Minor] `scripts/yo_index.py`, `lesson_block()`: linkin `aria-label` korvaa rivin sisällön, joten `lang="fi"` ei vaikuta ruudunlukijaan. En-sivuilla suomenkielinen aihe luetaan silloin englanninkielisellä äänellä (WCAG 3.1.2). Korjaus: poista `aria-label` ja lisää linkin sisään vain ruudunlukijalle näkyvä teksti `yo.open`. Näkyvät tekstit eivät muutu. (Todettu koodista, ei testattu ruudunlukijalla.)

## Tarkistettu
- Kuvat: fy6-4 390 px (kiinni, auki) ja 1280 px (kiinni), fy6-5 1280 px (auki).
- Omat kuvat: en/fy6-5 360 px, fi-easy/fy6-13 360 px, en/fy6-5 tulostusnäkymä (kiinni ja auki).
- Näppäimistö (en/fy6-5, fi-easy/fy6-13, fy6-12 360 px, en/fy6-13 1280 px): Enter avaa lohkon, sarkain siirtyy ensimmäiselle riville, fokuskehys 3 px näkyy. Ei vaakasuuntaista ylivuotoa. Rivit vähintään 66 px korkeita.
- Lohko on kerran jokaisella sivulla fy6-2…fy6-15 kaikilla kolmella kielellä, 1–6 riviä; fy6-1:ssä ja fy6-16:ssa sitä ei ole.
- Ulkoasu vastaa sivun muita suljettuja laatikoita. Kerta ja tehtävän numero erottuvat aiheesta, pitkät aiheet rivittyvät siististi, tulostuksessa lohko näkyy avattuna.

## Arvosanat
typografia 5 · suomi 5 · saavutettavuus 4 (kuvituksia lohkossa ei ole)
