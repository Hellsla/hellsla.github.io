VERDICT: FAIL
CONTENT-HASH: 43b1603d99f982e8

## Blocking
- content/fi/FY2/fy2-1/exercises/solutions.md:226 (L3-02 Periaate) — A: "Jokaisessa pompussa pallon mekaaninen energia kasvaa tekijällä $0{,}80$" says that the energy grows. It decreases: each bounce multiplies it by 0,80, and the Kaava $E_n = 0{,}80\,E_{n-1}$ and the substitution show the decrease. The principle line contradicts its own calculation and the task. — Write "muuttuu jokaisessa pompussa $0{,}80$-kertaiseksi (pienenee viidesosalla)".

## Polish
- solutions.md L3-01 and L3-02 Periaate: "Systeemi on eristetty" is a condition the task text never states. The L3-01 task describes only friction turning mechanical energy into thermal energy. Name the system in the solution, e.g. "Pulkka, lapsi, mäki ja ilma muodostavat eristetyn systeemin", as the lesson's worked example does (C, not wrong).
- solutions.md L3-04 c) last paragraph: "vähintään $70\,\text{PJ}$ nykyistä enemmän eli yli … $190\,\text{PJ}$" mixes "vähintään" and "yli". Part c) itself says "yli $70\,\text{PJ}$". Write "yli $70\,\text{PJ}$ nykyistä enemmän" so the two agree.
- solutions.md L3-01 Vastaus: "$900\,\text{J}$, kahden merkitsevän numeron tarkkuudella" does not show two significant figures. Write $0{,}90\,\text{kJ}$ or $9{,}0 \cdot 10^{2}\,\text{J}$ if the figures matter.

## Checked
- Hash 43b1603d99f982e8 at the start and at the end.
- L3-01, from my own model: $W_\text{AC} = 2400 - 1800 = 600\,\text{J}$, so $W_\text{AB} = 300\,\text{J}$ and $E_\text{k,B} = 2400 - 1200 - 300 = 900\,\text{J}$. This matches answers.py and json (900, J, 0,02). The task states the assumption the method needs: equal friction loss on the two equal sections, and B at half height so that $E_\text{p,B} = E_\text{p,A}/2$. Both are consistent: equal lengths with equal drops mean equal slopes. The data are FY2-level (E_p proportional to height, no $mgh$ needed).
- L3-02: $E_n = 5{,}00 \cdot 0{,}8^n$ gives 4,00; 3,20; 2,56; 2,048; 1,638 J, so $n = 5$ and $E_\text{lämpö} = 3{,}3616 \approx 3{,}36\,\text{J}$. This matches answers.py (loop `>= 2.00` handles the boundary "alle" correctly) and json. The conservation argument in Perustelu is right. Treating the bounce losses as going into thermal energy only (no sound) is a fair simplification (C).
- L3-04 c): the solution now says the constant total is an assumption, not a consequence of conservation. That fixes the audit finding. Conservation is used only for "the replaced energy must come from another source". The task wording asks exactly this. Fossil energy must drop by more than $470 - 400 = 70\,\text{PJ}$, so hydro and wind produce more than $190\,\text{PJ}$. Recomputed.
- L3-04 a), b) unchanged: 39,17 % (json 39,2), 218 GJ per inhabitant.
- Scope: energy conservation with friction and bounce losses, no work, force or $Q = cm\Delta T$.
- One script recomputed all 17 answers.py values; the three changed ones agree with my own model.
