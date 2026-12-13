VERDICT: FAIL
CONTENT-HASH: 5700e44c4753f361

## Blocking
- [Major] kl-isobaari-t/ilmapallo (all languages) — the range gives T2 up to 648 K (typical value about 490 K, roughly 220 °C) for a balloon, which is unrealistic. Fix: limit the volume ratio vb/va to about 1.05–1.20, or move the case to a cylinder.
- [Major] kl-isobaari-v/ruisku and kl-isoterminen-p/ruisku (all languages) — a syringe of 5–20 L (V2 up to 24.3 L) is unrealistic. Fix: use mL values, or change the context to a "pumppu"/"pullo" in litres.

## Polish
- [Minor] kl-isoterminen-p step 4 "Muunnokset" — "lämpötilat ovat jo kelvineinä" although no temperatures are given. Write "Ei tarvita: tilavuudet ovat samassa yksikössä, joten suhteessa ne supistuvat."
- [Minor] all six error feedbacks give the whole correct symbolic formula; consider keeping only "suhde on väärin päin".

## Checked
- Template, texts in three languages and packet ranges. Script checks: placeholders, LaTeX and decimal separators the same; fi-easy cut like fi.
- Error formulas (kaanteinen, erotus, suora) match the feedback; the other contexts are realistic.
