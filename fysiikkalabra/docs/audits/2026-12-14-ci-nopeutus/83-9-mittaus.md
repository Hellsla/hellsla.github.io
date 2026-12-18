# 83.9 Checkoutin mittaus (2026-12-15)

Lähde: RAPORTTI.md kohta "Checkout". Toteutus kokeiltiin PR:ssä #1455 (draft, ei yhdistetä, jätetty viitteeksi).

## Päätös
Ei oteta käyttöön: checkout nopeutuu mitatusti, mutta runner-minuutit eivät pienene (521 → 530), ja blobless-checkout aiheutti aikakatkaisun checks-13:ssa.

## 1. Checkoutin kesto (actions/checkout, sekunteina)
Kaksi jobityyppiä (tavallinen runner, Playwright-kontti), kumpaakin kaksi ajoa; ajo 49476632071.

| variantti | tavallinen | Playwright-kontti |
|---|---|---|
| `fetch-depth: 0` (nykyinen) | 143 / 138 | 108 / 183 |
| `fetch-depth: 1` | 31 / 32 | 32 / 73 |
| `fetch-depth: 1` + harva (`fysiikkalabra/`) | 41 / 41 | 39 / 58 |
| `filter: blob:none`, `fetch-depth: 0` | 24 / 24 | 23 / 39 |
| `blob:none` + harva | 21 / 21 | 20 / 27 |

- Harva checkout ei auta: juurikansio on vain 186 M ja alustus hidastaa. Koko työpuu 995 M, harvana 817 M.
- `.git`: koko historia 4,6 GB, depth 1 0,8 GB, blobless 0,84 GB.
- Historian luku (150 tiedoston `git log` + `git show`): täysi 5 s, blobless 36 s, koska sisällöt haetaan tarvittaessa yksitellen.

## 2. Täysi PR-ajo blobless-muutoksella
Ajo 49486874766 (vihreä) verrattuna viimeiseen main-ajoon 49467752327 (push; eri laajuus: 27 vs 29 jobia, joten ei suoraan vertailukelpoinen).

| | main-ajo | PR-ajo |
|---|---|---|
| checkout yhteensä, runner-min | 76,2 | 16,2 |
| runner-min yhteensä | 521,3 | 529,7 |
| seinäkello, min | 95,8 (sis. jonon) | 40,4 |

Jobikohtaiset muutokset −10…+10,5 min (layout +10,5, checks-2 +9,3, checks-6/7/8 +6…7; checks-3 −10,8, checks-13 −10, checks-15 −10): runnerien vaihtelua tai blobless-sisältöjen hakua rakennuksen aikana; syytä ei eroteltu.

## 3. Epäonnistunut ensimmäinen yritys
Ajo 49477868418: `blob:none` myös checks-13:lla (`reviews.py verify` lukee tuhansia vanhoja tiedostoja) → 60 min aikakatkaisu. Korjattu pitämällä checks-13 koko historialla (ajo 49486874766).

## 4. Mitä selvisi koodista
Lähes jokainen job rakentaa omassa checkoutissaan (`build.py`) tai kutsuu `reviews`-moduulia (`lint_lesson.py`, `rutiini_sivu.py` jne.), joten historiaa tarvitsemattomia jobeja on vain checks-9 ja checks-17. `fetch-depth: 1` ei siis kata kuin ne.

## 5. Jos aihe avataan uudelleen
- Toista mittaus useammalla ajolla ja vertaa saman laajuuden ajoihin (PR-ajo vs PR-ajo).
- Älä käytä blobless-checkoutia jobeilla, jotka lukevat paljon historiaa (checks-13).
- Rakennuksen ja checkoutin yhteinen välimuisti kuuluu riviin 83.5, ei tähän.
