# FY2:n kalvojen koeajon korjaukset (23.12.2026)

Raportti: `docs/audits/2026-12-23-kalvojen-koeajo/FY1-3.md` (haara `claude/kalvojen-koeajo-fy1-3`). Korjattu FY2:n virheet
V12–V29 ja tuntia haittaavat H5–H9, fi ja en. Pienet (P10–P24) ovat ennallaan. Arkki: `koeajo-ennen-jalkeen.png`.

## Raportoitava erikseen: luvun sivun kuva (V23)

`lessons/FY2/fy2-7/figures.py`, `grid()`: johto `wire(f, 106, 160, 164, 124, 4)` kulkee voimalaitokselta suoraan kantaverkon
pylvääseen muuntajan ohi. Pitäisi päättyä muuntajaan: `wire(f, 106, 182, 118, 182, 2)`. Kalvoilla on korjattu oma versio
(`kalvo/grid`); **luvun sivun kuva on yhä väärin**, koska kalvotyö ei muuta lukuja.
