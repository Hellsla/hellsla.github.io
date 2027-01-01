"""Every answer in exercises.json for fy4-9, computed from the task data (python -I answers.py).
Momentum p = m v, impulse I = F Δt (the area under the (t, F) graph when the force varies), impulse principle
Δp = m v2 − m v1 = I; in one dimension the signs give the directions. Prints {id: number} as JSON on the last line;
the lint and the gate compare it with exercises.json."""
import json
import math


def mant(x): return x / 10 ** math.floor(math.log10(x))


def decade(x): n = math.floor(math.log10(x)); return n if mant(x) < 3 else n + 1


a = {}
# Level 1: one formula, values given
a["fy4-9-L1-01"] = 0.17 * 30                         # puck: p = m v = 5,1 kg·m/s
a["fy4-9-L1-02"] = 12 * 0.50                         # constant push: I = F Δt = 6,0 N·s
a["fy4-9-L1-03"] = 0.27 * 18 - 0.27 * 0              # volleyball from rest: I = Δp = m v2 − m v1 = 4,86 N·s
a["fy4-9-L1-04"] = 420 / 70                          # skier: v = p / m = 6,0 m/s
a["fy4-9-L1-05"] = 0.15 / 0.0010                     # shuttlecock: F = I / Δt = 150 N
# Level 1 additions (L1-06 is multiple choice: no number)
a["fy4-9-L1-07"] = 36 / 20                           # curling stone from rest: v = I / m = 1,8 m/s
a["fy4-9-L1-08"] = 1800 * (36 / 3.6)                 # van: 36 km/h = 10 m/s, p = m v = 18 000 kg·m/s
# L1-09 is multiple choice (magnitude): hailstone F = m v / Δt = 0,020 · 20 / 0,0010 = 400 N; no number
# Level 2: two steps, a conversion or a rearrangement
a["fy4-9-L2-01"] = 1200 * (54 / 3.6) / 3.0 / 1000    # car braking to rest: F = m v1 / Δt = 6000 N = 6,0 kN
a["fy4-9-L2-02"] = 0.046 * 70 / 0.50e-3 / 1000       # golf ball from rest: F = m v / Δt = 6440 N = 6,44 kN
m, v1, v2 = 0.060, 14.0, -11.0                       # ball against a wall: positive toward the wall
a["fy4-9-L2-03"] = abs(m * v2 - m * v1)              # |I| = |Δp| = 0,060 · 25 = 1,5 N·s
a["fy4-9-L2-04"] = 8.0 + 120 * 0.025 / 0.17          # puck hit along its motion: v2 = v1 + F Δt / m = 25,65 m/s
v_k = sum([21.4, 22.6, 20.9, 23.1, 22.0]) / 5      # football kicks: mean speed 22,0 m/s
t_ka = sum([9.8, 10.4, 10.0, 10.6, 10.2]) / 5 / 1000 # mean contact time 10,2 ms = 0,0102 s
a["fy4-9-L2-05"] = 0.43 * v_k / t_ka                # F_ka = m v_k / Δt_ka = 927 N
a["fy4-9-L2-06"] = 0.50 * 0.80 / 0.080               # foam bumper: F = m v / Δt = 5,0 N (metal 0,40 / 0,0060 = 67 N)
F_sisa = [11.0, 26.0, 36.5, 35.0, 25.5, 10.0]        # cart on air track: interior forces, ends are 0 N
a["fy4-9-L2-07"] = 0.010 * sum(F_sisa) / 0.50        # trapezoids: I = 0,010 s · 144,0 N = 1,44 N·s; Δv = I / m = 2,88 m/s
# Level 3: reasoning, two ideas, an unfamiliar context
I = 60 * (0.60 + 1.00) / 2                           # trapezoid (parallel sides 0,60 s and 1,00 s): rise 0,20 s, 60 N for 0,60 s, fall 0,20 s: 48 N·s
a["fy4-9-L3-01"] = 1.0 + I / 24                      # sled 24 kg at 1,0 m/s: v2 = v1 + I / m = 3,0 m/s
a["fy4-9-L3-02"] = 10e3 * 0.12 / 75 * 3.6            # seat belt at most 10 kN for 0,12 s: v = F Δt / m = 16 m/s = 57,6 km/h
m, v, vk, dt = 0.20, 8.0, 6.0, 0.020                 # clay ball sticks, rubber ball bounces back at 6,0 m/s
F_savi = m * v / dt                                  # 80 N
F_kumi = m * (v + vk) / dt                           # 140 N
a["fy4-9-L3-03"] = F_kumi - F_savi                   # 60 N = m vk / Δt
F_tyyny = [4.5, 9.8, 14.6, 17.4, 16.9, 14.2, 10.9, 6.8, 3.0]   # airbag test, kN, ends are 0
a["fy4-9-L3-04"] = 0.010 * sum(F_tyyny) * 1000 / 70 * 3.6   # I = 981 N·s, v0 = I / m = 14,01 m/s = 50,45 km/h
g = 9.81                                             # bouncing basketball, positive upward
v_in, v_out = -g * 0.500, g * 0.400                  # fall 0,500 s, rise 0,400 s: -4,905 and +3,924 m/s
a["fy4-9-L3-05"] = 0.60 * g + 0.60 * (v_out - v_in) / 0.020   # N_ka = m g + m Δv / Δt = 5,886 + 264,9 = 270,8 N
# Level 2 addition (figure task)
Fm, T = 900.0, 0.012                                 # kick graph: triangle, peak 900 N, contact 12 ms
a["fy4-9-L2-08"] = (0.5 * Fm * T) / T               # F_ka = I / Δt = 5,4 N·s / 0,012 s = 450 N
# Level 2 addition L2-09 (teacher's brief FY4-A3, data task on NASA's video of the mass measurement device SLAMMD):
# a written task, its answer is a string, so no number in a; every number of its model solution is computed here.
# The values are example values of the student's own method in part c), not measured data and not from the source.
F9, dt9, dv9 = 20.0, 0.50, 0.125                     # method 1: known constant push 20,0 N for 0,50 s, velocity change 0,125 m/s
I9 = F9 * dt9                                        # impulse I = F Δt = 10 N·s
m9 = I9 / dv9                                        # I = Δp = m Δv, so m = F Δt / Δv = 80 kg (two figures as 0,50 s)
a9 = dv9 / dt9                                       # the same with Newton II: a = Δv / Δt = 0,25 m/s², m = F / a = 80 kg
assert abs(m9 - 80) < 1e-9 and abs(F9 / a9 - m9) < 1e-9
m1, u1, u2 = 10.0, 0.40, 0.050                       # method 2: known 10,0 kg leaves at 0,40 m/s, the unknown body at 0,050 m/s
p1 = m1 * u1                                         # momentum of the known body: p1 = m1 v1 = 4,0 kg·m/s
m2 = p1 / u2                                         # equal and opposite impulses from rest: m1 v1 = m2 v2, m2 = 80 kg
assert abs(p1 - 4.0) < 1e-9 and abs(m2 - 80) < 1e-9
dv_err = 0.130                                       # part d): Δv read 0,130 m/s instead of 0,125 m/s (4 % too large)
m_err = I9 / dv_err                                  # m = 76,9 kg ≈ 77 kg
rel_dv, rel_m = dv_err / dv9 - 1, m_err / m9 - 1     # +4,0 % in Δv gives −3,8 % in m: about the same relative error
assert round(m_err) == 77 and round(rel_dv * 100) == 4 and round(rel_m * 100) == -4
# fy4-9-L2-10 (order of magnitude, multiple choice, reasons, no printed key): F = m sqrt(2 g h) / dt, m = 70 kg, h = 0,8...1,2 m, dt = 0,04...0,06 s (R1, R2)
ref = 70 * math.sqrt(2 * 9.81 * 1.0) / 0.05   # 6,2e3 N
lo = 70 * math.sqrt(2 * 9.81 * 0.8) / 0.06; hi = 70 * math.sqrt(2 * 9.81 * 1.2) / 0.04   # 4,6e3 ... 8,5e3 N
assert decade(lo) == decade(ref) == decade(hi) == 4 and not 2.5 <= mant(ref) < 3.5
# the wrong choices: dt = 5 s (62 N), dt = 0,5 s (620 N), dt = 5 ms (6,2e4 N)
p9 = 70 * math.sqrt(2 * 9.81 * 1.0)
assert [decade(x) for x in (p9 / 5, p9 / 0.5, p9 / 0.005)] == [2, 3, 5]
# Added exercise (work queue 115): the same momentum change in 2,0 ms and 80 ms
_p = 0.060 * 4.0                                                                # Δp = m v = 0,24 kg·m/s
a["fy4-9-L2-11"] = (_p / 2.0e-3) / (_p / 80e-3)                                 # F1/F2 = 120 N : 3,0 N = 40
print(json.dumps(a))
