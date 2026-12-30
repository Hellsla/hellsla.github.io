"""Every answer in exercises.json for fy4-6, computed from the task data (python -I answers.py).
Each solution starts from the force diagram: on a slope x points down the slope (or along the motion) and y away from
the surface; on level ground x along the motion and y up; g = 9,81 m/s² (on the Moon 1,62 m/s²).
Prints {id: number} as JSON on the last line; the lint and the gate compare it with exercises.json."""
import json, math


def mant(x): return x / 10 ** math.floor(math.log10(x))


def decade(x): n = math.floor(math.log10(x)); return n if mant(x) < 3 else n + 1


g, gK = 9.81, 1.62


def sf(x, n):
    """x rounded to n significant figures (the answer a student gets by rounding to the data's precision)."""
    return float(f"{x:.{n - 1}e}")


r = math.radians
a = {}
# Level 1: one equation from the diagram
a["fy4-6-L1-01"] = sf(160 * gK, 3)                                # weight on the Moon: G = m g_Kuu = 259,2 N
a["fy4-6-L1-02"] = sf(0.12 * 30 * g, 2)                           # sled on level snow: N = mg, F_mu = mu N = 35,3 N
a["fy4-6-L1-03"] = sf(120 / (40 * g), 2)                          # constant velocity: F − F_mu = 0, N = mg → mu = F/(mg) = 0,306
a["fy4-6-L1-04"] = sf(0.80 * g * math.cos(r(20)), 2)              # book on a 20° lid: y: N − mg cos α = 0 → N = 7,37 N
a["fy4-6-L1-05"] = sf(12 * g * math.sin(r(30)), 2)                # component along the slope: G_x = mg sin α = 58,9 N
# Level 2: two steps
a["fy4-6-L2-01"] = (g * math.sin(r(20)) - 8.0 / 4.0) / (g * math.cos(r(20)))   # sled from rest, v = 8,0 m/s after 4,0 s (a = 2,0 m/s²): mu = (g sin α − a)/(g cos α) = 0,147 (with N = mg 0,138)
a["fy4-6-L2-02"] = sf((150 - 0.30 * 40 * g) / 40, 2)              # pallet pulled by a level rope: x: T − mu mg = ma → a = 0,807 m/s²
pts = [(5.0, 1.1), (10.0, 2.1), (15.0, 3.3), (20.0, 4.2), (25.0, 5.4)]   # graph: (N, F_mu) of the figure "mittaus"
a["fy4-6-L2-03"] = sf(sum(n * f for n, f in pts) / sum(n * n for n, f in pts), 2)   # slope of the line through the origin = 0,213
a["fy4-6-L2-04"] = sf(10 * g * math.sin(r(35)) - 0.60 * 10 * g * math.cos(r(35)), 2)   # G_x − mu0 mg cos α = 56,3 − 48,2 = 8,1 N > 0: it slides
# Level 3: reasoning, two ideas
a["fy4-6-L3-01"] = sf(3.5 / g, 2)                                 # box on a truck bed: F_mu0 = ma ≤ mu0 mg → mu0 ≥ a/g = 0,357
aup = g * (math.sin(r(20)) + 0.25 * math.cos(r(20)))       # sliding up a 20° slope: both G_x and F_mu point down the slope, 5,66 m/s²
a["fy4-6-L3-02"] = sf(3.0 ** 2 / (2 * aup), 2)                    # v² = v0² − 2as, v = 0 → s = v0²/(2a) = 0,795 m
muE = math.tan(r(30)) - 2.0 / (g * math.cos(r(30)))      # friction coefficient implied by a = 2,0 m/s² on Earth (0,342)
a["fy4-6-L3-03"] = sf(gK * (math.sin(r(30)) - muE * math.cos(r(30))), 2)   # Moon: a = 2,0·g_Kuu/g = 0,33 m/s²
# Level 1 additions
a["fy4-6-L1-07"] = math.ceil(0.450 * 50.0 * g)                  # box at rest: F = mu0 N = mu0 mg = 220,7 N; an "at least" value rounds up to three figures: 221 N (P7c)
# Level 2 additions
fs = [0.85, 1.62, 2.50, 3.31, 4.02]; Ns = [m * g for m in (0.20, 0.40, 0.60, 0.80, 1.00)]   # friction against N = mg (data table)
a["fy4-6-L2-05"] = sf(sum(n * f for n, f in zip(Ns, fs)) / sum(n * n for n in Ns), 2)   # slope of the line through the origin = 0,416
a["fy4-6-L2-06"] = sf(((2.2 + 2.1 + 2.2) / 3) / (0.75 * g), 2)   # steady pull 2,17 N = mu N, N = mg = 7,36 N → mu = 0,295 (mu0 = 3,3/7,36 = 0,449)
a["fy4-6-L2-07"] = sf(math.tan(r((24 + 26 + 25 + 27 + 25) / 5)), 2)   # mu0 = tan(mean angle 25,4°) = 0,4748
# Level 3 additions
v0 = 80 / 3.6                                                      # 22,2 m/s
acs = g * (0.45 * math.cos(r(6)) - math.sin(r(6)))                 # wet road, 6° downhill: x: mu mg cos α − mg sin α = ma → 3,36 m/s²
a["fy4-6-L3-04"] = sf(v0 ** 2 / (2 * acs), 2)                      # s = v0²/(2a) = 73 m (laskettu 73,4 m; level dry 33,6 m, level wet 55,9 m)
a5 = g * (math.sin(r(30)) - 0.35 * math.cos(r(30)))                # N = mg cos α, not mg: a = 1,93 m/s²
a["fy4-6-L3-05"] = sf(0.5 * a5 * 3.0 ** 2, 2)                      # from rest: s = a t²/2 = 8,69 m
# Added exercises
a["fy4-6-L1-09"] = 0.014 * 45 * g                                  # MAFY steel–ice mu = 0,014; constant velocity: F = mu m g = 6,18 N
a["fy4-6-L2-09"] = sf(0.2145 * (0.80 * g) / 0.80, 2)                 # fitted line slope 0,2145 at N = mg = 7,85 N → F = 1,68 N; a = F/m = 2,10 m/s²
# fy4-6-L1-10 (order of magnitude, multiple choice, no printed key): F = mu0 m g, m = 100 kg, mu0 = 0,4...0,6 (R1, R2)
ref = 0.5 * 100 * 9.81; lo = 0.4 * 100 * 9.81; hi = 0.6 * 100 * 9.81   # 490 N; 392...589 N
assert decade(lo) == decade(ref) == decade(hi) == 3 and not 2.5 <= mant(ref) < 3.5
# the wrong choices: steel-ice mu 0,014 (14 N), g left out (50 N), g twice (4,8e3 N)
assert [decade(x) for x in (0.014 * 100 * 9.81, 0.5 * 100, 0.5 * 100 * 9.81 ** 2)] == [1, 2, 4]
print(json.dumps(a))
