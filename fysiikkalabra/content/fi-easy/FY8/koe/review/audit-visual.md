VERDICT: FAIL
CONTENT-HASH: f56bf6e35ec278fb

## Blocking
- [Major] lang/fi-easy.json line 3540 ("max"), shown in the "Kokeen osat" box at the top of the page (360 m01, 1280 m01) — "mutta kaikki tehtävät eivät lasketa" is ungrammatical — it is the exam's scoring rule, and a selkosuomi reader cannot parse it reliably — write "Kaikkia tehtäviä ei kuitenkaan lasketa mukaan." The file is shared, so the fix touches every fi-easy example exam.

## Polish
- [Minor] task 6c: after the parenthesis "(luku Ionisoiva säteily ja elimistö)", "Se kertoo…" has an unclear referent → "Vaimennuskerroin kertoo, kuinka voimakkaasti lyijy vaimentaa säteilyä."
- [Minor] graphs at 360 px (1b, 2a, 2c, 3a, 6b) render at about half size or less; labels are hard to read inline.
- [Minor] display boxes at 360 px (3c derivation, 4a and 4b KAAVA, PET substitution) shrink to very small type; break the lines.
- [Minor] task 5c rubric at 360 px: the full stop after "4,5·10⁻¹⁹ J" wraps alone onto its own line.
- [Minor] task 2a rubric: "Asteikon välit ovat yhtä pitkät." is not in the first-person voice → "Tein asteikoista tasaväliset."

## Checked
- Full. Packet (mode none, short).
- preview/fi-easy/FY8-koe.html (`?ratkaisut=1`, details in main opened): all seven tasks with options, rubrics and solutions, 360 px montages m01–m17 and 1280 px montages m01–m16, each opened.
- Script: no katex-error, page error or horizontal overflow. Only lang/fi-easy.json was searched for the failing sentence; other source files were not read.

## Scores
illustrations 4 · typography 4 · Finnish 3 · accessibility 4
