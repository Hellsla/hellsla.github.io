# 83 --shard: shardien tasapainotus (2026-12-15)

PR #1460. Lähde: `RAPORTTI.md` §4, B 437 järjestys (83.9 → 83.4b → `--shard` + kestopohjainen jako).

## Mitä tehtiin
- `scripts/ci_shard.py`: `--shard i/n` -jako LPT-säännöllä (pisin yksikkö ensin kevyimpään osaan) painoilla `scripts/ci_durations.json`; osa on aina osajoukko ja kaikki yksiköt ovat täsmälleen yhdessä osassa. Ilman painoja jako on entinen (joka n:s lajitelluista).
- `scripts/ci_durations.py <raporttikansio> [--write]`: päivittää tiedoston ajon `ci-report/*.json`-raporteista (yksikön sekunnit jaettuna oman jobin mediaanilla, kerrottuna mediaanien mediaanilla: ajajan nopeus pois).
- `--shard`: `rutiini.py check` (tiedostoittain), `test_rutiini.py` (tiedostot + `_rest`), `test_tarkka.py` (data, fy8-8, fy7-13), `test_inquiry.py` (kehyssarjan osat classic, main, predict; `defs` ajetaan joka osassa hiljaa). `ci_parallel.py` jakaa sims/layout/inquiry-yksiköt painoilla.
- Workflow: checks-8, -9, -11, -12 kahteen osaan, figrow 2 → 3 osaa; ajon inquiry-jobit yksi per 2 yksikköä, enintään 20 (oli 4 / 8).
- Vartijat: `test_ci_jobs.py` (shard-matriisi 0/k…k-1/k, komento kerran, entinen lista ennallaan), `test_ci_parallel.py` (osat kattavat jokaisen yksikön kerran 1–6 osalla, kaikki rutiinipohjat, testiosat ja inquiry-yksiköt; ci_durations). `ci_ran.py`-vartijat ennallaan. Ei välimuistia.

## Kestopainojen aineisto (täysi main-ajo 49512622926)
- inquiry: 114 yksikköä, `[N s]` lokista. Yksiköt eroavat toisistaan vain ±10 %, **ajajat 2×** (255–307 s / 488–556 s yksikköä kohti samassa ajossa): `inquiry N/8` 39–72 min johtui ajajasta, ei yksiköiden sisällöstä. LPT ei siksi korjaa inquirya; korjaus on enemmän jobeja (8 → enintään 20, 6 yksikköä ≈ 3 kierrosta ≈ 22 min).
- sims (101) ja layout (346 sivua): kesto rekonstruoitu lokin valmistumisajoista (kaksi työntekijää). LPT-osan kuorma (suhteellinen) vs entinen: layout 2 osaa 1503/1502 vs 1632/1373; sims 8 osaa 923/897 vs 1035/779 (suurin −8…−11 %).
- rutiini: oma mittaus (test_rutiini.py 971 s; 21 pohjaa 2–91 s): 2 osaa 486/486 s vs 925 s yhdessä. tarkka ja kehyssarja: arviot (data/rakennus 990 s ja 915 s), korvataan raportilla.
- Seed on lokeista, ei raporteista (artefaktit eivät aukea tästä istunnosta); `ci_durations.py --write` päivittää tiedoston ensimmäisen oikean ajon raporteista.

## Ennen / jälkeen (jaetun muutoksen PR-ajo, SMOKE)
| | ennen (49283139561) | jälkeen (49537447966) |
|---|---|---|
| seinäaika (mode → qa) | 44,2 min | 36,5 min |
| runner-min | 532,8 | 373,3 (35 jobia) |
| pisin job | 37,1 (checks-10) | 20,6 (figure units 1/2) |
| checks-8 / -9 / -11 / -12 | 27,6 / 17,0 / 26,5 / 19,7 | 10,5 / 15,0 / 11,6 / 11,6 (pisimmät osat) |

Ei vain tämän PR:n ansio: erona ovat myös 83.4b (rakennus kerran) ja 83.6. Tämän PR:n osuus on checks-8/9/11/12 ja inquiry. Normaalin ajon kriittinen polku on nyt plan (13 min) + pisin selainta/rakennusta lukeva job (figrow 20,6, checks-16 17,7 = yksi komento `test_unit_i18n.py` 13 min, layout 17) + qa: tavoite 22–24 min ei täyty pelkällä jaolla; figrow 3 osaan ja plan-job (13 min) ovat jäljellä; checks-16:n jako vaatii skriptimuutoksen.
