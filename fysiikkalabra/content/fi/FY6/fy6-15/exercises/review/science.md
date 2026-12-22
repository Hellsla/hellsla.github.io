VERDICT: PASS
CONTENT-HASH: 8297b7fcb30b7981

## Blocking

## Polish
- solutions.md:269 — part c) asks whether the 16 A fuse is enough to protect the cord ("riittääkö … suojaamaan"), and the answer now says it "sopii tälle johdolle". Answer in the task's own terms, for example "riittää, koska sen nimellisvirta on johdon sallimaa virtaa pienempi". Optional.

## Checked
- Delta only: fy6-15-L3-04 c), the reason for the 16 A fuse.
- Recomputed with my own script: k = 0,2974 K/W, I_max = 20,50 A (21 A), ΔT(16 A) = 30,4 K, ΔT(25 A) = 74,3 K.
- The new reason compares the rated current with the cord's allowed current (16 A < 21 A). This is the right selection rule and matches the lesson ("johto määrää, kuinka suuren virran sulake saa päästää läpi").
- It no longer implies that a 16 A fuse trips just above 16 A, which agrees with the lesson's worked example.
- The 25 A conclusion is right: 25 A > 21 A, so the cord could overheat without the fuse acting.
- Rounding (50 K, two figures), the answer and its tolerance are unchanged and fit.
- Hash the same at the start and at the end.
