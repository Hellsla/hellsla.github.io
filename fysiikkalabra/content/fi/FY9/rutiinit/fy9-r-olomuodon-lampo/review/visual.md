VERDICT: FAIL
CONTENT-HASH: a1b4f32e567caebf

## Blocking
- [Major] fi-easy olomuodon-lampo all four variants step 7 heading "**Onko järkevä?.**" — double punctuation (other fi-easy templates use "**Onko järkevä?**") — fix: remove the dot.
- [Major] fi/en/fi-easy olomuoto-hoyrystyminen-mj step 7 — "noin ${{m}}$-kertaisen lämpömäärän" is a bare placeholder number mid-sentence and not a clean phrase (en "about ${{m}}$ times that") — fix: "joten ${{m}}\,\text{kg}$ vaatii noin ${{m}}\cdot2{,}26\,\text{MJ}$, eli ${{a}}\,\text{MJ}$" (en `2.26`).

## Polish
- [Minor] hoyrystyminen-q step 7 "noin 6,8 kertaa" is a hard-coded plain number; fine in fi, but put in `$6{,}8$` for consistency (en `$6.8$`).
- [Minor] sulaminen-q "lumi": "Jäätynyt lumipallo ... jäähän siirtyvä lämpömäärä": snowball is snow, not ice; say "jääpallo" or "kiinteä lumipallo ... lumeen".
- [Minor] sulaminen-m "jaahdytys"/"jaakaappi" id vs text ("Pakastimen jäähän" a freezer's ice melting 40–250 kJ) is odd; "jäätikkö 100–300 kJ" melts only 300–900 g, unrealistic scale: use "jäälohkare".
- [Minor] hoyrystyminen-mj "pyykki": dryer water does not vaporise at the boiling point; the stated assumption keeps it acceptable.
- [Minor] Step 4 sulaminen-q/hoyrystyminen-q omit the Δ-type remark; fine.

## Checked
All four variants: ranges, sn (r 4 sn, answer sn from m or Q), tests, constraints (<1000 kJ), error values vs feedback (8 errors, none gives the answer), units in LaTeX in situations/steps, seven steps in fi/en/fi-easy, decimal-comma/point per language, en glossary-like terms (specific heat of fusion/vaporisation), fi-easy cut. Packet read by head/summary; no render.
