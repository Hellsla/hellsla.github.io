# Simulation spec: thermal insulation (draft for PR 2.5b; nothing is built yet)

Status: spec only. A jaksot page has no interactive block type (`scripts/jaksot.py`), so the simulation waits for one shared block `simulaatio` (proposed to the coordinator; shared change, runs alone, merges first). PR 2.5a (this PR) has the experiment, so the lesson works without it. The blueprint (section 10) lists "thermal insulation" as one of the six core simulations.

## Purpose
After the real experiment, let the student change what could not be changed on the table: the thickness, the material and the outside temperature, and see the effect on $P=kA\Delta T/d$ and on the cooling curve. It must teach what the cups cannot: thickness (the cups use one layer) and a very cold outside (the Moon at night). It is not decoration (CLAUDE.md "a simulation is there for what it teaches").

## Model (honest and small)
- One flat wall, area $A$, thickness $d$, conductivity $k$ of the chosen material; inside at $T_\text{in}$, outside surface at $T_\text{out}$. Steady heat power $P=kA(T_\text{in}-T_\text{out})/d$.
- Second panel: a lidded cup of $200\,\text{mL}$ water cooling in a room at $21\,{}^\circ\text{C}$ with Newton's law $T(t)=T_\text{room}+(T_0-T_\text{room})e^{-t/\tau}$, where $\tau$ grows with the wrapping's thermal resistance $d/k$: $\tau=\tau_0(1+R/R_0)$ with the bare cup $\tau_0$ and a reference $R_0$; a model for the graph only, stated in "Mallin oletukset" (the example values of Figure 5 give $\tau\approx24\,\text{min}$ bare and $50\,\text{min}$ wrapped).
- Materials (conductivity, indicative, from a table with its source to be read before the build; MAFY first): air, wool felt, expanded polystyrene, glass wool, aluminium. Values are not invented in this spec.

## Controls (physics only)
Material (choice), thickness $d$ ($0$ to $0.5\,\text{m}$ for the wall; $0$ to $10\,\text{mm}$ for the cup), outside temperature (Moon night $-100\,{}^\circ\text{C}$, room, custom), area. Speed control hidas · normaali · nopea for the cooling animation (CLAUDE.md rule).

## Picture
Cross-section of the wall with the heat arrow whose thickness follows $P$, a temperature gradient colour (colour never alone: also numbers and a pattern), a cup with a colour-and-number thermometer, and a live graph of $T(t)$ with the student's last runs kept as thin lines. Every label and readout in LaTeX; only labels and values on the canvas; the explanations in closed boxes (Käyttöohje, Mallin oletukset, Laskennan selitys).

## Files and tests (when built)
`assets/sims/transatlantic/thermal-insulation/` (`sim.js` with `window.simState` and `defineSimAdapter()`), strings in `lang/` under `sims.thermal-insulation`, listed in `STATIC` only if it has no motion (it has: the cooling runs), a test in `test_sims.py` (readout equals $kA\Delta T/d$ for three set-ups; the speed control exists; no literal text in sim.js), `lessons/`-style `sim-spec.md` kept here until then. No tracking, nothing stored, nothing sent.
