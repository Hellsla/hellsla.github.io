# 75.C5a: linkkien kohdekoko 24 px TSC:n listoissa

Löytö 75.C5:n auditoinnissa (`scripts/check_tsc_audit.py`): TSC-sivujen linkkilistojen (Related pages, lähdeluettelot, "Lesson N · …" -viittaukset) linkit olivat 20 px korkeita; WCAG 2.2 SC 2.5.8 (AA) vaatii 24 px. Vika oli 17 eri linkillä kaikilla kahdeksalla leveydellä.

Korjaus: yksi sääntö `templates/site.css`:ssä, `.kr-en .kr-sec ul:not([class])>li>a:not([class])` { `display:inline-block; min-height:24px; padding-block:2px` }. Vain `.kr-en` (TSC:n englanninkielinen sisältö) saa sen; Ahjon, Kilparobotiikan ja LUMA-tutorin sivuilla ei ole `.kr-en`-elementtiä, joten niiden ulkoasu ei muutu. Valikko-, kortti- ja pager-linkit eivät kuulu valitsimeen (ne ovat jo ≥ 40 px).

Kuvat (lesson 10, lähdelista; 256 värin paletti): `lahdelista-<leveys>-ennen.png` ja `-jalkeen.png` (360 ja 1280 px). Rivit eivät hajoa; rivin korkeus kasvaa 4 px.
