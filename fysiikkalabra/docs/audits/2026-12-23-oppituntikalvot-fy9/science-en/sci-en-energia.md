VERDICT: PASS (no blocking findings; three optional polish items)

# Science review: fy9-energia English slide deck

## Blocking
None (no class A or B finding).

## Checked (recomputed)
- ennuste: 0.100 kW * 168 h = 16.8 -> 17 kWh; heater 6.0 kW * 1.0 h = 6.0 kWh; option B is the only correct one.
- lahteet: 1 kWh = 3.6 MJ; fuel values match the FY2 figure code.
- kuvaaja: 2000 W -> 120 kJ, 1000 W -> 60 kJ, 80 W -> 4.8 kJ at 60 s; slope triangle 40 kJ / 20 s = 2000 W.
- virhe-ketju: 0.90*0.45*0.98 = 0.3969 -> 0.40; 500 -> 450 -> 202.5 (203) -> 198.45 (198) MW.
- virhe-nimittaja: 600/800 = 75 %; band widths in the figure 75 % / 25 %.
- esim/ratk: 47.088 -> 47 kW; 38.612 -> 39 kW; 926.7 -> 930 kWh; note 38.6/2.4 = 16.1, "about sixteen". Band widths 82 % / 18 %.
- simulaatio: the title fits fy2-4 (six devices, efficiency, Po/Pa/Ph arrows with widths proportional to power).
- Fridge, losses, conservation wording: agree with the guardrails, the Finnish deck and the accepted English unit.
- Decimal points, units and all 14 screenshots: correct.

## Changes (all optional)
1. Polish, `simulaatio` notes, current: "Compare the arrows: useful output and losses together equal the input."
   Proposed: "Compare the widths of the arrows: useful output and losses together equal the input."
   Why: the Finnish says "nuolten paksuuksia"; only the widths are to scale.
2. Polish, `simulaatio` notes, current: "Choose a device and first ask for an estimate of the efficiency."
   Proposed: "Before choosing a device, ask for an estimate of its efficiency."
   Why: the simulation shows the efficiency as soon as a device is chosen. The Finnish note has the same order.
3. Polish, `tunnista` figure label (kalvot_figures.json, key "voima siirtää, nosto"), current: "a force moves, a lift"
   Proposed: "a force moves an object, lifting"
   Why: without an object the English says that the force itself moves.
