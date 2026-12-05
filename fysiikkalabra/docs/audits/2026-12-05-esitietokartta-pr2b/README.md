# Esitietokartta PR 2b: Pohjatiedot kiinni, hero-ruudukon leveys (2026-12-05)

Opettajan sanat (koordinaattorin chat 2026-12-05): Pohjatiedot oletuksena kiinni, ja valikko päättyy "Tällä tunnilla opit" -kortin linjaan.
Kuvat: `<luku>-<leveys>-ennen.png` (`main`) ja `-jalkeen.png`; luvut fy4-5 ja fy5-6 (satelliittisivu), leveydet 1280, 768, 360 px.

| Luku | Leveys | Oikea reuna ennen (lohko / kortti) | Oikea reuna jälkeen (lohko / kortti) | Korkeus ennen → jälkeen | Auki ladattaessa ennen → jälkeen |
|---|---|---|---|---|---|
| fy4-5 | 1280 | 1216 / 1064 | 1064 / 1064 | 120 → 46 px | kyllä → ei |
| fy4-5 | 768 | 688 / 688 | 688 / 688 | 132 → 46 px | kyllä → ei |
| fy4-5 | 360 | 344 / 344 | 344 / 344 | 58 → 58 px | ei → ei |
| fy5-6 | 1280 | 1216 / 1064 | 1064 / 1064 | 176 → 46 px | kyllä → ei |
| fy5-6 | 768 | 688 / 688 | 688 / 688 | 190 → 46 px | kyllä → ei |
| fy5-6 | 360 | 344 / 344 | 344 / 344 | 58 → 58 px | ei → ei |

- Lohko on suljettu oletuksena kaikilla leveyksillä (skripti, joka avasi sen leveällä ikkunalla, on poistettu). Avattuna lohko pysyy samassa leveydessä (1064 px, ei vaakavieritystä 1280 px:llä).
- Leveys: `.intro-more` on 1280 px:stä (säiliö ≥ 60 rem) ruudukon leveys `36rem + --gap + 24rem`, kuvattomalla sivulla `--measure`; kapeammilla leveyksillä ennallaan.
- `check_layout.py`: `prior`-tarkistus vaatii nyt suljetun lohkon kaikilla leveyksillä ja saman oikean reunan kuin kortilla, kun kuva ja kortti ovat vierekkäin. Ajettu leveyksillä 360, 768, 1280, 1440, 1920 sivuilla fy4-5 ja fy5-6: ei `prior`-löydöksiä.
- Ei uutta käyttöliittymätekstiä.
