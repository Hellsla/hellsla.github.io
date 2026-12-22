VERDICT: PASS
CONTENT-HASH: c840802304e46aaf

Mode: delta review of the one changed line. The rest of the exam was not reviewed again; it rests on the earlier PASS at e2e6029bdf0523d7.

## Blocking
None.

## Polish
Carried from the previous report, in text this delta does not touch:
- [Minor] fy2-k3 c): the `calculation` criterion names the fuel energies $76\,200\,\text{MJ}$ and $72\,000\,\text{MJ}$, which Sijoitus does not show.
- [Minor] fy2-k4: the uniform $\pm 20\,\text{kWh}$ on December's $15\,\text{kWh}$ allows a negative value; no effect on e).
- [Minor] fy2-k4 e): $\Delta E$ is a difference between two months here, elsewhere the energy in $P = \Delta E/\Delta t$.
- [Minor] fy2-k7 c): the `math` criterion says $400\,\text{Wh}$, which Sijoitus does not show. fy2-k2 a) has a number in its Kaava row.

## Checked
- Extent of the delta: the version at commit b1e4dc5f09 has the hash of the previous PASS (e2e6029bdf0523d7). Since then `git diff` shows one changed line, in tasks.json: fy2-k1 j), option 1. solutions.md, answers.py and figures.py are unchanged.
- The change: "lähes esteettä" became "suurelta osin" for the Sun's radiation. The new wording is right: greenhouse gases, mainly water vapour, absorb part of the Sun's near-infrared radiation, so "almost freely" was too strong for the whole solar spectrum. The second half (slower escape of the Earth's thermal radiation) is unchanged and correct.
- Assessment: option 1 (`correct`: 0) is still the only true option. Option 2 (the gases stop solar radiation reaching the ground) is still false, because "largely" says most of it passes; options 3 (warmer without the effect) and 4 (ozone thinning) are false.
- Consistency with the solution of j): it says "näkyvän valon lähes esteettä läpi". That is about visible light only, where the claim holds, so it does not contradict the option. tasks.json and solutions.md have no other statement on the greenhouse effect mechanism.
- The solution's effective temperature, recomputed with S = 1361 W/m² and albedo 0.30: -18.6 °C, against "about -18 °C". No number changed, so the other answers were not recomputed in this round.
- Scope: qualitative greenhouse effect, as the FY2 scope note states it. The three languages carry the same change.
- `practice.py check FY2/koe`: OK. Hash c840802304e46aaf at the start and at the end.
