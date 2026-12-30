# Simulaatioiden esikatselukuvat (työjono 86.6, B 409): katsottavaksi

Koosteet: [FY1–FY3](FY1-FY3.webp), [FY4–FY5](FY4-FY5.webp), [FY6–FY8](FY6-FY8.webp). 97 kuvaa, kukin simulaation alkutilasta (fi), paitsi alla luetellut kolme.
Opettaja hyväksyi 97 kuvan sarjan (B 562, commit e4ab1ed0). Myöhemmin muuttuneiden simulaatioiden kuvat on otettu uudelleen: `../2026-12-24-jaetut-hyvaksytyt/`.

## Ajon keskeltä otetut kuvat

Alkutilassa näistä ei näkynyt ilmiötä. Ne otetaan simulaation omalla painikkeella ja pysäytetyllä kellolla (`SCENES`), joten
kuva on joka kerta sama. Simulaatioita ei ole muutettu.

| Kuva | Luku | Mitä tehdään | Mitä näkyy |
|---|---|---|---|
| fy5-10 | Aaltojen synty ja eteneminen | Käynnistä, 3 s | aalto narussa, aallonpituus ja kohdan P kuvaaja |
| fy8-4 | Valo ja elektroni aaltoina ja hiukkasina | Lisää 1000 | interferenssikuvio varjostimella |
| fy8-12 | Ionisoiva säteily ja elimistö | Mittaa, 5 s | säteily matkalla GM-putkeen, N = 309 |

## Rajatapaukset: koejärjestely näkyy, kuvaaja on tyhjä

fy3-2, fy3-11, fy4-2, fy4-9, fy7-5, fy7-6.

Nämä ovat alkutilassa. Ne saa tarvittaessa ajon keskeltä lisäämällä rivin `SCENES`-listaan.
