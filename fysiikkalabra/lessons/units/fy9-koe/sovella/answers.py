"""fy9-koe Tehtävät: every number of the worked solutions, recomputed from the task data.
Prints {"<task>-<part>": value}; `python scripts/practice.py check units/fy9-koe` compares them with tasks.json."""
import json, math

g = 9.81
out = {}

# fy9-koe-s1: the cyclist climbing a hill road at constant speed
m, h, s, t, F_v, eta = 82.0, 45.0, 1.20e3, 4 * 60 + 30, 18.0, 0.22   # kg, m, m, s, N, -
dEp = m * g * h                       # J, a
P_lift = dEp / t                      # W, b
W_v = F_v * s                         # J, work against the resistive forces
W = dEp + W_v                         # J, the muscles' mechanical work (kinetic energy unchanged)
P = W / t                             # W, c
E_food = W / eta                      # J, d
share = E_food / 2200e3               # e: the share of a 2200 kJ chocolate bar (about 0.12, i.e. about 8 climbs)
out.update({"fy9-koe-s1-a": dEp, "fy9-koe-s1-b": P_lift, "fy9-koe-s1-c": P, "fy9-koe-s1-d": E_food / 1000})

# fy9-koe-s2: constantan wire, R against L; the slope k = rho/A
L = [0.200, 0.400, 0.600, 0.800, 1.000, 1.200]                # m, wire length
R = [0.91, 1.38, 1.93, 2.39, 2.92, 3.38]                       # ohm
d_w = 0.50e-3                                                  # m, micrometer
A_w = math.pi * d_w ** 2 / 4                                   # m^2, 1,96e-7


def fit(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    k = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return k, my - k * mx


k, b = fit(L, R)                                               # ohm/m, ohm (b about 0,41: contact resistances)
# the slope as read in the solution from two points of the drawn line at L = 0,200 m and 1,000 m
y1, y2 = b + k * 0.200, b + k * 1.000
k_read = round((round(y2, 2) - round(y1, 2)) / 0.800, 2)      # 2,49 ohm/m
rho = k_read * A_w                                             # c: about 4,9e-7 ohm m
rho_point = R[0] * A_w / L[0]                                  # d: rho from the first point alone (too large)
out["fy9-koe-s2-c"] = rho

# fy9-koe-s3: tea in a vacuum flask
c_w, m_t, dT, t_h = 4190.0, 0.50, 85.0 - 70.0, 6.0
Q = c_w * m_t * dT                                             # J
P_loss = Q / (t_h * 3600)                                      # W, c
out["fy9-koe-s3-c"] = P_loss

# fy9-koe-s4: kettle efficiency from one measurement
m_k, T1, T2k, E_kwh = 0.500, 15.0, 95.0, 0.054
Q_k = c_w * m_k * (T2k - T1)                                   # J
E_el = E_kwh * 3.6e6                                           # J
out["fy9-koe-s4-b"] = 100 * Q_k / E_el                        # %
res = 0.001 / E_kwh                                            # c: the energy meter's step as a share of the reading

if __name__ == "__main__":
    import sys
    if "-v" in sys.argv:
        print(dict(W_v=W_v, W=W, share=share, k=k, b=b, y1=y1, y2=y2, k_read=k_read, A_w=A_w, rho=rho, rho_point=rho_point,
                    Q=Q, Q_k=Q_k, E_el=E_el, res=res))
    print(json.dumps(out))
