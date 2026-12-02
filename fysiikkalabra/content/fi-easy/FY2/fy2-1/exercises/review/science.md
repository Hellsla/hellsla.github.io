VERDICT: FAIL
CONTENT-HASH: f691072fa880c66b

## Blocking
- content/fi-easy/FY2/fy2-1/exercises/solutions.md:226 (L3-02 Periaate) — A: "Jokaisessa pompussa pallon mekaaninen energia kasvaa tekijällä $0{,}80$" says that the energy grows, but every bounce makes it smaller ($E_n = 0{,}80\,E_{n-1}$, 5,00 → 4,00 → … J). This is the same error as in fi. — Write "Jokaisessa pompussa pallon mekaaninen energia pienenee: siitä jää $0{,}80$ eli neljä viidesosaa."

## Polish
- solutions.md L3-04 c), last paragraph: "vähintään $70\,\text{PJ}$ … eli yli $190\,\text{PJ}$" mixes "vähintään" and "yli". Part c) itself says "yli $70\,\text{PJ}$", so use "yli" in both places.
- solutions.md L3-01/L3-02 Periaate: "Systeemi on eristetty" is a condition the task never states. Name the system in the solution, as fi-easy's worked example does (C).

## Checked
- Hash f691072fa880c66b at the start and at the end.
- Parity with fi, checked by a script: all ids are the same. Answer, unit and tolerance are identical for every numeric task: L3-01 900 J, L3-02 3,36 J, L3-04 39,2 %, each with tolerance 0,02. The only difference is the wording of the L3-03 text answer ("kolmasosaa"/"muuttuu"), which is fine. The numbers in every task text and in the L3-04 table rows are identical to fi. The numbers in the solutions of L3-01, L3-02 and L3-04 are identical to fi.
- L3-01: my own model gives $E_\text{k,B} = 2400 - 1200 - 300 = 900\,\text{J}$. The equal-loss assumption and B at half height are stated in the task.
- L3-02: $5{,}00 \cdot 0{,}8^5 = 1{,}638\,\text{J}$, so $n = 5$ and $E_\text{lämpö} = 3{,}36\,\text{J}$. The Kaava, the Sijoitus and the Perustelu are correct.
- L3-04 c): the solution now presents the constant total as the task's assumption, and conservation only says that the replaced energy must come from another source. This fixes the audit finding. The Periaate agrees with it (unlike the en Principle). The limit is more than 70 PJ, and hydro and wind produce more than 190 PJ. Recomputed.
- Scope stays within FY2 (no work, force or heat-capacity formulas).
