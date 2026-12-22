VERDICT: FAIL
CONTENT-HASH: 414450f75a10f142

## Blocking
- content/fi/FY6/fy6-15/lesson.md:138 — B (unstated condition). The sentence on heating devices is correct. But the text now says that motors and electronics are not treated in this course, while the formula right above it is for all devices of the group, and the chapter applies it to a microwave oven (worked example, lesson.md:201; inquiry.json:115 and :137) and a refrigerator (inquiry.json:115). The old text covered these by assuming a power factor of about one; that assumption is gone. It matters for safety: the real current can be larger than P : U, so the group limit 2300 W is not exact for such devices — replace "Moottoreissa ja elektroniikassa lasku on mutkikkaampi, eikä sitä käsitellä tässä kurssissa." with "Moottoreissa ja elektroniikassa lasku on mutkikkaampi, ja todellinen virta voi olla suurempi kuin $P : U$. Tässä kurssissa niidenkin teho ja virta arvioidaan kaavalla $P = UI$." No AC term is needed.

## Polish

## Checked
- Delta only: earthing, residual-current device and mains-voltage paragraphs.
- "Suomessa tavallista maadoitustapaa; muualla … voi olla erilainen" keeps the condition of the old TN sentence.
- The fuse protects a person only with protective earthing, when the fault current returns along the protective conductor: right mechanism, same as in the misconception section.
- Recomputed: 230 V · 10 A = 2300 W; 230 V · 16 A = 3680 W; 4500 W : 230 V = 19,57 A; 3200 W : 230 V = 13,91 A.
- Hash the same at the start and at the end.
