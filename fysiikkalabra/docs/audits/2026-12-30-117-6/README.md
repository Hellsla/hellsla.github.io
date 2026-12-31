# 117.6: KOE-10 and UX-14 (B 1098)

## Captures (`ennen` = before, `jalkeen` = after; 390 and 1280 px)
- `koe-*`: FY1 example exam, task 1, items a (right) and b (wrong), model answer open. After: under the wrong item
  "Harjoittele lisää:" and the chapter's name. No new text. The chapter per item is in `scripts/koe_kertaus.json`.
- `sim-*`: the simulation card of fy4-14. It looks the same.

## Loading, before and after
Median of 5 runs. Chromium, 390×844, 150 ms latency, 1.6 Mbit/s down, CPU ×4, cold cache, no service worker, gzip from a
local server; pages built in the session (`preview/`). A simulated phone, not a real device.

| Page | First paint (s) | Page usable, DOMContentLoaded (s) | Load event (s) | Sim ready after jumping to it at once (s) | kB transferred |
|---|---|---|---|---|---|
| fy1-4 | 2.64 → 2.16 | 6.24 → 4.47 | 7.14 → 4.68 | 7.4 → 7.1 | 803 → 810 |
| fy4-14 | 2.58 → 2.53 | 6.56 → 4.57 | 6.95 → 4.68 | 8.1 → 7.6 | 915 → 917 |
| fy6-12 | 2.58 → 2.34 | 6.40 → 4.52 | 6.83 → 4.63 | 7.3 → 7.4 | 815 → 817 |

- Before and after were measured one after the other on the final code. The page is usable about 2 s sooner.
- The time to a working simulation after jumping straight to it is about the same (-0.5 to +0.1 s). An earlier series,
  before the height was reserved, gave 0.3–1.9 s slower, so read this as "no clear change", not as a gain.
- A reader who stays gets the simulation in the background: scrolling to it 2 s after the load event it was ready in about
  0.2 s, as before.
- Total bytes do not change: the files still load, only later. Loading on approach only (no idle load) was also measured:
  about 270 kB less until the simulation is needed, but 2.8–4.2 s wait when it is; not chosen.

## Layout, deep link, keyboard, failed load
- The simulation's place is reserved before it loads (`scripts/sim_heights.json`, measured by `scripts/sim_heights.py` at
  phone and laptop width; 97 simulations). The simulation card was as tall at DOMContentLoaded as after loading on fy1-4,
  fy4-14 and fy6-12, and opening the pages with `#sim` or `#tutki` gave no layout shift (CLS 0).
- If a file fails to load, the reserved space is released and the existing message about the simulation not starting is
  shown. `scripts/test_sim_load.py` covers this and keyboard focus.

## Delta after the failed CI plan job (run 52832840989)

The shared text "20 s:n kohdalla" and the new setup of the jumped-cube test made fy4-14 (fi) and fy4-17 (fi, en, fi-easy)
drafts. `main` and #2251 (dd1a8db1) were merged in first, then the reviews that `scope` asked for were run:

| lesson | reviews | result |
|---|---|---|
| fy4-14 fi | science and pedagogy full, visual delta | PASS |
| fy4-17 fi, en | science full (pedagogy and visual carried) | PASS |
| fy4-17 fi-easy | science full | FAIL: inquiry.json, retrieval choice "Yläpintaan", feedback |
| fy4-17 fi-easy, round 2 | science full, pedagogy and visual delta | PASS |

The one text change (easy Finnish), found by the science review:

- NYT: "Yläpinnan päällä on vettä, mutta alapinnan päällä on enemmän vettä. Alapinta on kuution korkeuden verran syvemmällä, joten sen päällä on korkeampi vesipatsas. Paine riippuu syvyydestä. Alapinta on syvemmällä, joten siellä paine on suurempi."
- UUSI: "Yläpinnan päällä on vettä, mutta paine riippuu syvyydestä eikä siitä, mitä suoraan pinnan päällä on. Alapinta on kuution korkeuden verran syvemmällä, joten siellä paine on suurempi."

The optional polish notes of the reports were not applied.
