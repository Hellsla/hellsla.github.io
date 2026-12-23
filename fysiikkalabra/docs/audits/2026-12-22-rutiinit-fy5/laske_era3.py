"""Computes the answers of AIHEET-ERA3.md. Usage: python docs/audits/2026-12-22-rutiinit-fy5/laske_era3.py"""
from math import sin, radians, sqrt, pi, log

G, GAMMA = 9.81, 6.674e-11
print("1 k", 0.350 * G / 0.0840, "N/m")
print("2 x", 6.50 * sin(radians(360 * 0.370 / 2.40)), "cm")
print("3 v", sqrt(0.450 * G * 65.0), "m/s", sqrt(0.450 * G * 65.0) * 3.6, "km/h")
print("4 M", 4 * pi**2 * 4.22e8**3 / (GAMMA * (1.77 * 86400)**2), "kg")
print("5 n", (3.90 - 2.55) / 0.900, (4.95 - 3.15) / 0.720)
print("6 t", 8 / 2**((94.0 - 85) / 3), "h", 8 * 60 / 2**((96.5 - 85) / 3), "min")
print("7 d", 24.5 / (1 / 3.50 - 1 / 6.00), "km")
print("8 M", 85.0 * 0.320 * sin(radians(55.0)), "N m")
