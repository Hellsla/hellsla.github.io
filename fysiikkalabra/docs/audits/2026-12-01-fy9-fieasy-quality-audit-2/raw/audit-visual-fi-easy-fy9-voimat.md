VERDICT: PASS
CONTENT-HASH: 85343cad525f8a4a

(Audit, not a gate report. No Critical or Major findings.)

## Critical
- none

## Major
- none

## Minor
- [Minor] unit.md:14 — "Luettele sen vuorovaikutukset eli ne kappaleet, jotka vaikuttavat siihen" equates interaction with body; confusing for S2 (and loose). Fix: "Luettele ne kappaleet, jotka vaikuttavat siihen. Jokainen niistä on yksi vuorovaikutus."
- [Minor] unit.md:19 — "Kokeessa voimakuviosta menee pisteitä, jos…" is ambiguous for S2 (gain or lose points?). Fix: "Kokeessa menetät pisteitä, jos kuviosta puuttuu voima, …".
- [Minor] unit.md:92 — "vetoaisa" and "vierimisvastus" are not explained (NOTES §12 req. 3). Fix: "vetoaisa eli autoa ja kärryä yhdistävä tanko", "vierimisvastus eli renkaiden vierimisen aiheuttama vastus". Also unit.md:110 "Vinon voiman komponentit" -> "Vinosti vaikuttavan voiman komponentit".
- [Minor] unit.md:128 — "Joskus pintaa vastaan kohtisuorassa vaikuttavat vain paino ja tukivoima. Silloin N = …" reads as two unrelated sentences; use "Jos pintaa vastaan kohtisuorassa vaikuttavat vain paino ja tukivoima, niin $N = mg\cos\alpha$."
- [Minor] inquiry.json:81 and :280 — option "nopeus pienenee ylöspäin liikuttaessa" is clumsy (-> "koska nopeus pienenee, vaikka hissi liikkuu ylöspäin"); feedback "Tämä kuvaa nopeuden kasvua väärin" (lt suodatin) is wrong in kind, the option is about acceleration (-> "Tämä kuvaa kiihtyvyyden muutosta väärin").
- [Minor] figure `kalteva` (unit.md:130–143), capture selita-1280-3 — in the force diagram the F_mu arrow and G_x arrow touch the box outline and G_x's label sits on its arrowhead, so the friction direction (up the slope) is hard to read; same label/arrowhead touching on the hihna figure (N, F_mu; capture sovella-1280-1). Move labels ~10 px off the arrowheads, start F_mu at the contact surface.
- [Minor] teacher.md:1 — plain units in headings/lists ("75 min", "0–5 min", "noin 8 min" partly in math font): teacher 2026-11-01 rule, Minor in untouched text; use $75\,\text{min}$.

## Checked
Contact sheets 1–6; top/intro 390; selita 390-1/2/3 and 1280-2/3 (theory, kartta, kalteva figure, formula tables); sovella 1280-1 and -6 (hihna figure, error-finding tasks, worked solution with open Ratkaisu, SI units, aligned chains); contact views of ennusta, tutki (graph of two jumpers, hero), tarkista, teacher notes. Solutions WERE open in the stock captures ("every box open").

## Not seen
Exercises 3.2-1…3.2-8 (closed list, `fy9-voimat-stage-exercises`) and the figure `fy9-voimat-s3-graph` (sovella/solutions.md:182–248; the force-acceleration graph): Playwright's chromium is not installed here, so I could not render with ?ratkaisut=1. Only its alt text was read (axis labels, ticks and fit line are not judged). Hero and intro text at 1280 judged from contact sheet only.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
(Finnish vs NOTES §12: physics terms kept and mostly explained inline, key concepts clear and short, instructions ordered; the gaps are the few unexplained words above.)
