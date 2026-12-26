"""Every answer in exercises.json for fy3-13, computed from the task data (python -I answers.py).
A gas in a closed rigid vessel: p = p0 + k θ; k = (p2 − p1)/(θ2 − θ1); zero pressure at θ0 = −p0/k.
Uncertainty of θ0 from the two extreme lines: Δθ0 = (θmax − θmin)/2. Prints {exercise id: number} as JSON on the last line."""
import json

a = {}
# Level 1: one formula, values given
a["fy3-13-L1-01"] = -98.0 / 0.360                       # line p = 98,0 kPa + 0,360 kPa/°C · θ: θ0 = −p0/k = −272,2 °C
a["fy3-13-L1-02"] = (127 - 105) / (80.0 - 20.0)         # k = Δp/Δθ = 22 kPa / 60 °C = 0,3667 kPa/°C
a["fy3-13-L1-03"] = abs(-267.9 - (-273.15))             # deviation from the accepted value: 5,25 °C (a difference, so K)
a["fy3-13-L1-04"] = (-258 - (-284)) / 2                 # Δθ0 = (θmax − θmin)/2 = (26 °C)/2 = 13 °C
a["fy3-13-L1-05"] = 1.0 / 112 * 100                     # relative uncertainty Δp/p = 1,0 kPa / 112 kPa = 0,893 %
# Level 2: two steps, one conversion or one rearrangement
k = (1.36 - 1.05) / (95.0 - 15.0)                       # slope in bar/°C: 0,31 bar / 80 °C = 0,003875 bar/°C
a["fy3-13-L2-01"] = 15.0 - 1.05 / k                     # θ0 = θ1 − p1/k (zero of p = p1 + k(θ − θ1)) = −255,9 °C
th_hi = -100.0 / 0.380                                  # steep line p = 100 + 0,380 θ: θ0 = −263,16 °C
th_lo = -102.0 / 0.350                                  # shallow line p = 102 + 0,350 θ: θ0 = −291,43 °C
a["fy3-13-L2-02"] = (th_hi - th_lo) / 2                 # Δθ0 = (−263,16 − (−291,43))/2 = 14,1 °C
p_a1, p_a2 = 101.0 + 9.0, 101.0 + 31.0                  # gauge + atmosphere = absolute pressure: 110,0 and 132,0 kPa
k2 = (p_a2 - p_a1) / (90.0 - 30.0)                      # k = 22,0 kPa / 60,0 °C = 0,3667 kPa/°C
a["fy3-13-L2-03"] = 30.0 - p_a1 / k2                    # θ0 = 30,0 − 110,0/0,3667 = −270,0 °C
a["L2-03-gauge-zero"] = 30.0 - 9.0 / k2                                    # gauge pressure zero at 5,45 °C
a["fy3-13-L2-04"] = 0.36 * 0.5 / 1.0 * 100              # temperature error in pressure: 0,36 · 0,5 = 0,18 kPa = 18 % of 1,0 kPa
# Level 3: reasoning or an unfamiliar context
k_s, p0_s = (138.0 - 105.0) / 80.0, 105.0 - (138.0 - 105.0) / 80.0 * 20.0   # steep end-point line: k = 0,4125, p0 = 96,75 kPa
k_l, p0_l = (136.0 - 107.0) / 80.0, 107.0 - (136.0 - 107.0) / 80.0 * 20.0   # shallow end-point line: k = 0,3625, p0 = 99,75 kPa
a["fy3-13-L3-01"] = (-p0_s / k_s - (-p0_l / k_l)) / 2  # θ0: −275,17 and −234,55 °C; Δθ0 = 20,3 °C
a["fy3-13-L3-02"] = 100.0 * 77 / 273.15                 # p proportional to T in kelvin: p(77 K) = 100 kPa · 77/273,15 = 28,2 kPa
a["fy3-13-L3-03"] = (273.15 - 262.0) / 6.0              # deviation 11,15 °C over uncertainty 6 °C = 1,86 times
# Exercise-bank additions
a["fy3-13-L1-07"] = round(-195.8 + 273.15 + 1e-9, 1)             # T = θ + 273,15 = 77,35 K, given to 0,1 K: 77,4 K
kb = (112.4 - 107.4) / (35.0 - 20.0)                    # group B slope from the two lowest points: 5,0 kPa / 15 °C = 0,3333 kPa/°C
a["fy3-13-L2-05"] = 50.0 - (588.9 / 5) / 0.363          # θ_ka = 250/5 = 50 °C, p_ka = 588,9/5 = 117,78 kPa; θ0 = θ_ka − p_ka/k = −274,46 °C
a["fy3-13-L2-06"] = 20.0 - 107.4 / kb                   # θ0 = θ1 − p1/k = 20 − 322,2 = −302,2 °C
kl_ = (120.0 - 104.0) / (80.0 - 20.0)                   # leaking vessel, end-point slope: 16,0 kPa / 60 °C = 0,2667 kPa/°C
a["fy3-13-L2-07"] = 20.0 - 104.0 / kl_                  # θ0 = 20 − 390 = −370 °C
def zero(th1, p1, th2, p2):                             # zero-pressure temperature of the line through two points
    kk = (p2 - p1) / (th2 - th1)
    return th1 - p1 / kk
a_max, a_min = zero(25, 107.0, 85, 131.0), zero(25, 109.0, 85, 129.0)      # series A: −242,5 and −302,0 °C
b_max, b_min = zero(25, 107.0, 225, 182.5), zero(25, 109.0, 225, 180.5)    # series B: −258,44 and −279,90 °C
a["fy3-13-L3-04"] = (b_max - b_min) / 2                 # Δθ0 of series B = 10,73 °C (series A: 29,75 °C)
best_a, best_b = zero(25, 108.0, 85, 130.0), zero(25, 108.0, 225, 181.5)  # best lines through the measured pressures: −269,5 and −268,9 °C
assert round(best_a, 1) == -269.5 and round(best_b, 1) == -268.9
kc = (137.0 - 100.4) / 100.0                            # calibration slope 0,366 kPa/°C from the end points
a["fy3-13-L3-05"] = 0.0 + (94.0 - 100.4) / kc           # θ = θ1 + (p − p1)/k = −17,49 °C (Δθ = 1,0/0,366 = 2,73 °C)
a["fy3-13-L1-09"] = 0.0 - 273.15                      # MAFY: 0 °C = 273,15 K; T = θ + 273,15 = 0 gives θ0 = −273,15 °C
n13_k = (102.5 - 75.0) / (100.0 - 0.0)                 # figure fy3-3/extrapolation-points: end points (0 °C; 75 kPa), (100 °C; 102,5 kPa) give k = 0,275 kPa/°C
a["fy3-13-L2-09"] = 0.0 - 75.0 / n13_k                    # θ0 = θ1 − p1/k = −272,7 °C
a["fy3-13-L2-10"] = 75.0 + n13_k * ((200.0 - 273.15) - 0.0)   # θ = 200 − 273,15 = −73,15 °C; p = 75 + 0,275 · (−73,15) = 54,88 kPa
print(json.dumps({key: round(v, 6) for key, v in a.items()}))
