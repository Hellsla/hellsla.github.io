"""The numbers of uudet-tehtavat.md: python uudet-tehtavat-luvut.py"""
# fy4-2: acceleration with its sign (positive east)
v1, v2, t = -6.0, -2.0, 4.0
print("2B  a =", (v2 - v1) / t, "m/s2")
# fy4-2: free-fall acceleration from three drop times
h, times = 1.20, [0.497, 0.492, 0.493]
tm = sum(times) / 3    # rounded only when printed: every result comes from the exact values
print("2C  t_ka =", round(tm, 4), "s; g =", round(2 * h / tm**2, 3), "m/s2; difference from 9.81:", round((2 * h / tm**2 / 9.81 - 1) * 100, 2), "%; without the 2:", round(h / tm**2, 3))
# fy4-7: friction along two paths
F, s1, s2 = 12, 3.0, 5.0
print("7C  W1 =", F * s1, "J; W2 =", F * s2, "J; difference", F * (s2 - s1), "J")
# fy4-9: the same momentum change in a short and a long time
m, v, t1, t2 = 0.060, 4.0, 2.0e-3, 80e-3
print("9B  dp =", m * v, "kg m/s; F1 =", m * v / t1, "N; F2 =", m * v / t2, "N; ratio", (m * v / t1) / (m * v / t2))
