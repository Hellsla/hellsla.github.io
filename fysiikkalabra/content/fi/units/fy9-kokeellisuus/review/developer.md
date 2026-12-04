VERDICT: DONE

Unit fy9-kokeellisuus, 44.3 b (skill path and drawings), round 0. Minutes 75 -> 90.

## Files changed (fi, then the same in fi-easy and en)
- `unit.md`: `## Taitopolku: tutkimuksesta luotettavaan johtopäätökseen` (instrument choice, conclusion, reliability, improvement; worked example "Malliesimerkki: veden ominaislämpökapasiteetti", invented data, 7 labelled steps) and `## Taitopolku: fysikaaliset piirrokset` (table of 6 drawings, checklist, example "Malliesimerkki: laatikko vedettävänä"), both before `## Yleisiä virheitä`.
- `inquiry.json`: `learn` (3 goals), contribution, theory sections; new sovella activities `lampotilan-nousu` (guided numeric), `virhe-ja-muutos` (choice, no guidance), `parannus-kappale` (explain), placed before `tehtavat`.
- `sovella/tasks.json`, `solutions.md`: s9 (battery internal resistance, FY6, 15 p) and s10 (refractive index, FY7, 15 p).
- `unit.json`, `teacher.md`, `figures.json` (en, fi-easy).
- `lessons/units/fy9-kokeellisuus/figures.py` (new figures `asetelma`, `voimakuvio` via fbd.py), `sovella/figures.py` (`fy9ko-s9-kaavio`, `fy9ko-s10-kuvio`), `sovella/answers.py`.

## New student-visible texts
Headings: the two Taitopolku headings above; `###` Malliesimerkki x2. Table headers: Virhelähde · Laji · Suunta ja suuruus; Piirros · Mitä siinä pitää näkyä · Yleinen puute · Harjoittele luvussa; Mittaus · $T_2$ · $\Delta T$ · $c$. Figure ids: `asetelma`, `voimakuvio`, `fy9ko-s9-kaavio`, `fy9ko-s10-kuvio`. Activity titles: Lämpötilan nousun valinta; Mikä virhe ja mikä muutos?; Kirjoita parannuskappale. Tasks: Vanhan pariston sisäinen resistanssi; Akryylilevyn taitekerroin.

## Numbers computed (figures.py, sovella/answers.py)
$P = 60{,}0\,\text{W}$, $E = 18{,}0\,\text{kJ}$, $\Delta T = 18{,}9; 19{,}3; 18{,}6\,\text{K}$, $c = 4760; 4660; 4840$, $\bar{c} = 4750$, $\Delta c = 90$, $\varepsilon = 1{,}9\,\%$, $+13\,\%$ over $4190$, loss $2{,}2\,\text{kJ}$ ($12\,\%$), improved $\Delta T = 21{,}4\,\text{K}$, $c = 4200$; $G = 196$, $N = 156$, $F_\mu = 69{,}3\,\text{N}$; s9 $R = 2{,}30\,\Omega$, $E = 4{,}52\,\text{V}$, $R_\text{s} = 1{,}80\,\Omega$, $28\,\%$; s10 $n = 1{,}45$, $30{,}9^\circ$, $\varepsilon = 2{,}4\,\%$ and $0{,}32\,\%$, corrected $n = 1{,}48$; inquiry $210\,\text{s}$.

## Decisions
- The example is not staged with `<!-- vaihe -->`: build.py stages only `## Esimerkki`, which needs an entry in the root `example-names.json` (not mine); the PR #1079 model also used labelled paragraphs.
- Formulas in the unit text are inline or `$$` aligned, not ```latex fences, because a new fence needs a row in `docs/fy9/kaavanimet.tsv` (`kaavat.py write --check`).
- Chapters of the drawing table without a drawing task (fy6-2, fy6-11, fy8-3 have figure reading, not drawing): fy6-2 left out; the others kept as the brief names them.
