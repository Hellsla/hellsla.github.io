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
| fy1-4 | 2.66 → 2.26 | 6.93 → 4.91 | 8.08 → 5.14 | 8.0 → 8.3 | 803 → 810 |
| fy4-14 | 2.60 → 2.57 | 6.75 → 4.85 | 7.20 → 4.99 | 8.2 → 10.1 | 915 → 917 |
| fy6-12 | 2.66 → 2.38 | 6.76 → 5.71 | 7.34 → 5.82 | 7.8 → 8.4 | 815 → 817 |

- The page is usable sooner. A reader who stays gets the simulation in the background: scrolling to it 2 s after the load
  event it was ready in about 0.2 s, as before.
- A reader who jumps straight to the simulation waits 0.3–1.9 s longer than before.
- Total bytes do not change: the files still load, only later. Loading on approach only (no idle load) was also measured:
  about 270 kB less until the simulation is needed, but 2.8–4.2 s wait when it is; not chosen.
