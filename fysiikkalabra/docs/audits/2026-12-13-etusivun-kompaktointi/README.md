# Etusivun kompaktointi (työjono 85.1, opettaja 2026-12-13, B 392)

Muutos: `templates/site.css`, uusi lohko "85.1 compact front page" (vain leveydet ≥ 1100 px; 360–1099 px asettelu ennallaan), ja `scripts/test_home.py` (5 saraketta ja 32 px kuvake ≥ 1100 px). Korttien sisältö ja kuvakkeet säilyvät, ei uusia tekstejä.
Keinot: 5 saraketta, kortin padding pienemmäksi, kuvake 32 px (oli 48), otsikko kuvakkeen vieressä koodin alla, kysymysteksti 13 px (oli 14–15), pienempi hero ja Aloita-laatikko, tiiviimpi ryhmäotsikko ja alatunniste. Pienin fontti 13 px.

Mittaus (Chromium, sivun korkeus − näkymän korkeus; Kiviruukin ryhmässä nyt 9 laattaa, 10. mahtuu samalle riville 5 sarakkeella, ei lisää korkeutta):

| Näkymä | ennen | jälkeen |
|---|---|---|
| 1920×1080 fi / en / fi-easy | +606 / +431 / +405 px | 0 / 0 / 0 |
| 1440×900 fi / en / fi-easy | +594 / +443 / +415 px | 0 / 0 / 0 |
| 1440×800 fi | +694 px | +100 px (ei mahdu) |

1440×800: ei mahdu ilman luettavuuden heikennystä (alle 13 px tai kuvakkeiden poisto); jätetty vierittäväksi. Kuvakaappaukset: `ennen-*` ja `jalkeen-*` (fi 1920×1080, 1440×900, 1440×800, 360; en ja fi-easy 1440×900).
Katselmoinnit (kolme agenttia) eivät ole ajettu tässä istunnossa; visuaalisen tarkistuksen teki tekijä kuvakaappauksista. Ei merkitty hyväksytyksi eikä valmiiksi.
