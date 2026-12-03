# Science audit: fy10-hissi (quality audit 3, 2026-12-02)

VERDICT: PASS (no Critical or Major findings; two Minor)
CONTENT-HASH: 61fb826064c6ce4b (`python3 scripts/investigations.py hash fy10-hissi`, same at start and end)

Scope: `content/fi/tutkimukset/fy10-hissi/{investigation.json,investigation.md,teacher.md}`, figures from the inline SVG
source and `review/shots/fig-1`, `fig-2`. Judged against `docs/physics-guardrails.md`. (`.claude/agents/science-reviewer.md` is not in this checkout,
so I used the reviewer brief from the session prompt.)

## Findings

### Critical
None.

### Major
None.

### Minor
1. **B, missing condition: the sign of a downward trip.** `investigation.md` l. 50 suggests trips "ylös ja takaisin alas",
   and l. 84 sets up as positive. On a downward trip, then, $v$ is negative throughout and the last value of the
   $s$ column is negative. L. 98 says "Matkasarakkeen viimeinen arvo on hissin kulkema matka", and l. 191 uses
   $v_\text{loppu}$ as if it were positive. L. 36 covers only the direction ("koko ajan samaan suuntaan"), not the sign.
   Proposed fix: on l. 98 add "(alaspäin kulkiessa arvo on negatiivinen: matka on sen itseisarvo)", and on l. 191 write
   $\tfrac12 |v_\text{loppu}|\, t_\text{loppu}$.
2. **Ambiguous direction test.** On l. 59 a quick lift ("nosta puhelinta … nopeasti ylöspäin") speeds up and then
   stops, so the signed reading first rises and then falls, or the other way round. The student is not told which
   change to read. Proposed fix: "katso, kasvaako vai pieneneekö lukema **ensin**, kun puhelin lähtee liikkeelle".

## What held
- Theory (l. 34–38) is correct. $\Delta v$ is the area of the $(t,a)$ graph, with the area below the axis taken as negative,
  and $v = \Delta v$ only from rest. Displacement is the area of the $(t,v)$ graph, and it equals the distance only for
  one-way motion. The "vaaka" analogy is a fair level C picture of what the sensor measures. The app-dependent rest
  reading ($\approx g$ or $\approx 0$, never exactly 0) is right, and so is the conversion from $g$ units with
  $9{,}81\,\text{m/s}^2$.
- The trapezoid formulas (l. 89, 95) are correct.
- The drift model: velocity error $\delta a\,t$, distance error $\tfrac12\delta a\,t^2 = \tfrac12 v_\text{loppu} t_\text{loppu}$.
  I checked it in my own simulation of a 3-floor trip (10,5 m, 22 s, trapezoid integration):
  - $\delta a = 0{,}002\,\text{m/s}^2$: $v_\text{loppu} = 0{,}044\,\text{m/s}$; the computed error is $0{,}484\,\text{m}$ and the formula also gives $0{,}484\,\text{m}$.
  - $\delta a = 0{,}01\,\text{m/s}^2$: the error is $2{,}42\,\text{m}$ (23 %). This bears out "pieni virhe kasvaa".
  - Including $g$: about $2{,}4\,\text{km}$. This bears out teacher.md's "täysin mahdoton".
  - The extension's correction $\delta a = v_\text{loppu}/t_\text{loppu}$ brings $v$ back to 0 and gives exactly 10,500 m.
- The extension's condition (the start and end rest readings must agree) is stated. The slope of the distance-against-floors
  graph is the floor height when all floors are equal. The overlap sentence follows the guardrail ("sopusoinnussa, ei todistettu samoiksi").
- Figures:
  - `malli`: the $a$ bump and dip are equal and opposite (both 50 px). $v$ ramps up, holds and ramps down over the same
    phase borders, and the slope of $s$ matches $\int v$ (125 px rise against 126 px recomputed).
  - `ryominta`: the gap in $v$ grows linearly (≈ 0,099 px/px), and the gap in $s$ grows quadratically (31 px at
    $t$ = 380 px, 7,5 px at half that time).
  - `vaiheet`: $v$ points up in every phase; $a$ points up, is zero, then points down. All correct.
- Measurement terms: half the range is offered "esimerkiksi" as an estimate. teacher.md l. 12 says correctly that
  repeats do not remove the systematic zero error. $\Delta s$ to one significant figure. Floor height means floor to
  floor, including the slab (teacher.md l. 11), and is found as steps × rise.
- Scope: FY1 and FY4 kinematics only; no later-course physics. Safety items are sensible.
- Not verified (outside physics): that Graphical Analysis Pro has `integral("a","t")` and that it uses the trapezoid rule.

## Scores
- Dim 1, physics correctness: 9/10 (one missing sign condition)
- Dim 6, internal consistency: 9/10 (the page, the figures and teacher.md agree; only the sign of a downward trip is left open)
