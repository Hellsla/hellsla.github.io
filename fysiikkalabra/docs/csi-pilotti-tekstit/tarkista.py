#!/usr/bin/env python3
"""Kiviruukki CSI, pilotin luvut CSI.03, CSI.07 ja CSI.09: jokaisen numerovastauksen laskelma.
Aja: python3 tarkista.py. Kaikki aineistot ovat keksittyja esimerkkiaineistoja; tapauksen mittausaineistoa ei kayteta.
Vakiot: jaan ominaissulamislampo 334 kJ/kg (MAFY, Ruukkilabran kaytanto)."""
import math, statistics as st

def otsikko(s): print("\n== " + s + " ==")
def kello(h, m, minuutteja):
    x = h*60 + m + minuutteja
    return "%02d:%02d:%02d" % (x//60, int(x) % 60, round((x - int(x))*60) % 60)

# ---------------- CSI.03 ----------------
otsikko("CSI.03 Esimerkki 1: aikavakio linearisoidusta kuvaajasta")
t = [0, 4, 8, 12, 16, 20]                    # min
T = [58.0, 52.9, 48.3, 44.9, 41.6, 38.8]     # C, esimerkkiaineisto
def sovita(Ta):
    y = [math.log(v - Ta) for v in T]
    n = len(t); mx = sum(t)/n; my = sum(y)/n
    k = sum((a-mx)*(b-my) for a, b in zip(t, y)) / sum((a-mx)**2 for a in t)
    return k, my - k*mx, y
for Ta in (21.0, 22.0, 23.0):
    k, b, y = sovita(Ta)
    print("T_ymp=%.1f  ln-arvot %s  k=%.5f 1/min  b=%.3f  tau=%.2f min  T0-T_ymp=%.1f K" %
          (Ta, " ".join("%.3f" % v for v in y), k, b, -1/k, math.exp(b)))
k, b, y = sovita(22.0)
print("kahdesta suoran pisteesta (0; %.2f) ja (20; %.2f): k=%.5f" % (b, b+20*k, k))

otsikko("CSI.03 Esimerkki 2: maitotolkki, milloin lampeneminen alkoi")
def alku(Ta, T1=12.0, T2=15.6, T0=6.0, dt=10.0):
    tau = dt / math.log((Ta-T1)/(Ta-T2))
    return tau, tau*math.log((Ta-T0)/(Ta-T1))
for Ta in (21.0, 22.0, 23.0):
    tau, d = alku(Ta); print("T_ymp=%.1f: tau=%.2f min, lampeneminen alkoi %.2f min ennen 10:30 -> %s" % (Ta, tau, d, kello(10, 30, -d)))
ds = [alku(Ta, 12.0+a, 15.6+b)[1] for Ta in (21.0, 22.0, 23.0) for a in (-.1, .1) for b in (-.1, .1)]
print("lukematarkkuus +-0,1 C mukana: %.2f ... %.2f min -> %s ... %s" % (min(ds), max(ds), kello(10, 30, -max(ds)), kello(10, 30, -min(ds))))

otsikko("CSI.03 tehtavat")
print("T1 tau = 12/ln(34/20) = %.2f min" % (12/math.log(34/20)))
print("T2 T = 20 + 40 e^(-25/18) = %.2f C" % (20 + 40*math.exp(-25/18)))
print("T3 t = 18 ln(40/20) = %.2f min; 40->30: 18 ln(20/10) = %.2f min" % (18*math.log(2), 18*math.log(2)))
print("T4 tau = 1/0,0385 = %.2f min; T0-T_ymp = e^3,58 = %.1f K" % (1/0.0385, math.exp(3.58)))
for tau in (21, 24, 27):
    d = tau*math.log((60.0-21.0)/(43.5-21.0)); print("T5 tau=%d: dt=%.2f min -> %s" % (tau, d, kello(14, 5, -d)))
Q = 0.40*18*6.0*3600; print("T6 Q = 0,40*18*21600 = %.0f J = %.1f kJ; m = Q/s = %.3f kg" % (Q, Q/1000, Q/334e3))
print("Tarkistus-2: tau = 1/0,050 = %.1f min" % (1/0.050))
print("Sovella (inquiry): t = 20 ln(40/10) = %.2f min; Ta=20: %.2f; Ta=22: %.2f" %
      (20*math.log(40/10), 20*math.log(41/11), 20*math.log(39/9)))
print("Sovella kaakao, virhevastaukset: 20 ln(61/31) = %.1f; alun nopeus 40 K / 20 min = 2 K/min -> 30 K / 2 = %.1f min" % (20*math.log(61/31), 30/2))
print("Exit: 15 ln(2) = %.2f min" % (15*math.log(2)))

otsikko("CSI.03 kuvien arvot (KUVAT.md)")
for m in (0, 20, 40, 60, 80): print("csi03-kayra: t=%d min, T=%.1f C, ln(T-20)=%.3f" % (m, 20+40*math.exp(-m/20), math.log(40*math.exp(-m/20))))
print("csi03-esim1: suora y = %.3f %+.5f x; y(0)=%.2f, y(20)=%.2f" % (b, k, b, b+20*k))

# ---------------- CSI.07 ----------------
otsikko("CSI.07 Esimerkki 1: Rf ja lukutarkkuus")
da, dl, e = 23, 82, 1
print("Rf = %.4f; min %.4f; max %.4f" % (da/dl, (da-e)/(dl+e), (da+e)/(dl-e)))
otsikko("CSI.07 Esimerkki 2: kolme ajoa")
r = [0.28, 0.31, 0.26]; print("ka %.4f, puolet vaihteluvalista %.4f" % (sum(r)/3, (max(r)-min(r))/2))
def limittyy(a, ua, b, ub): return abs(a-b) <= ua+ub
print("X sin 0,28+-0,03 vs A 0,30+-0,03:", limittyy(.28, .03, .30, .03), "| X kelt 0,74 vs A 0,71:", limittyy(.74, .03, .71, .03),
      "| X sin vs B 0,29:", limittyy(.28, .03, .29, .03), "| X kelt 0,74+-0,03 vs B pun 0,52+-0,04:", limittyy(.74, .03, .52, .04))
otsikko("CSI.07 tehtavat")
print("T1 Rf = 31/74 = %.4f" % (31/74))
r = [0.52, 0.47, 0.50]; print("T3 ka %.4f, puolet vaihteluvalista %.4f" % (sum(r)/3, (max(r)-min(r))/2))
for a, l in ((20, 40), (45, 90)):
    print("T4 %d/%d: Rf %.3f, min %.3f, max %.3f, +-%.3f" % (a, l, a/l, (a-1)/(l+1), (a+1)/(l-1), ((a+1)/(l-1)-(a-1)/(l+1))/2))
for (n, v) in (("P 0,21 vs N 0,24", (.21, .03, .24, .03)), ("P 0,63 vs N 0,60", (.63, .03, .60, .03)), ("Q 0,22 vs N 0,24", (.22, .03, .24, .03)),
               ("Q 0,61 vs N 0,60", (.61, .03, .60, .03)), ("R 0,35 vs N 0,24", (.35, .03, .24, .03)), ("R 0,62 vs N 0,60", (.62, .03, .60, .03))):
    print("T5", n, limittyy(*v))
print("T6 d = 0,65*68 = %.1f mm; %.1f ... %.1f mm" % (.65*68, .62*68, .68*68))
print("Tarkistus-2: Rf = 27/60 = %.3f" % (27/60))
print("Sovella virhe-reuna: 31/74 = %.3f; alareunasta (+20 mm): 51/94 = %.3f; ero %.2f" % (31/74, 51/94, round(51/94, 2)-round(31/74, 2)))
print("Sovella (inquiry): Rf = 36/75 = %.3f; exit: 18/72 = %.3f" % (36/75, 18/72))

# ---------------- CSI.09 ----------------
otsikko("CSI.09 Esimerkki 1: kalibrointi ja yksi kuitu")
k = 0.10e3/50; print("k = 100 um / 50 jv = %.2f um/jv; kuitu 9,0 jv = %.1f um; +-0,5 jv = +-%.1f um" % (k, 9.0*k, .5*k))
print("suhteellinen epavarmuus 1/18 = %.1f %%; 18/100 = %.2f" % (100/18, 18/100))
otsikko("CSI.09 Esimerkki 2: kaksi jakaumaa")
A = [16, 18, 17, 19, 15, 18, 20, 17, 16, 18, 19, 17, 18, 16, 21, 17, 18, 19, 17, 18]
B = [24, 27, 22, 26, 25, 29, 23, 26, 24, 28, 25, 27, 23, 26, 25, 24, 30, 26, 25, 27]
for n, x in (("A", A), ("B", B)):
    print("%s: n=%d, summa %d, ka %.2f, s %.2f, min %d, max %d, ka-s %.1f, ka+s %.1f" %
          (n, len(x), sum(x), st.mean(x), st.stdev(x), min(x), max(x), st.mean(x)-st.stdev(x), st.mean(x)+st.stdev(x)))
    print("   luokat:", {c: sum(1 for v in x if c <= v < c+2) for c in range(14, 32, 2)})
otsikko("CSI.09 tehtavat")
print("T1 suurennus 10*40 = %d; 20 um * 400 = %.0f mm" % (10*40, 20e-3*400))
print("T2 k = 200/80 = %.2f um/jv; 6 jv = %.1f um" % (200/80, 6*200/80))
kp = 100/236; print("T3 k = 100/236 = %.4f um/px; 42 px = %.2f um; +-2 px = +-%.2f um" % (kp, 42*kp, 2*kp))
print("T4 nakokentta 4,5 mm * 4/40 = %.3f mm = %.0f um; 1/25 = %.0f um; 1/20 = %.1f; 1/30 = %.1f" % (4.5*4/40, 4.5*4/40*1000, 450/25, 450/20, 450/30))
x = [12, 14, 13, 15, 12, 13, 16, 13]; print("T5 summa %d, ka %.2f, nelioiden summa %.2f, s %.3f" % (sum(x), st.mean(x), sum((v-st.mean(x))**2 for v in x), st.stdev(x)))
print("Tarkistus-2: k = 250/100 = %.2f um/jv; 8 jv = %.1f um" % (250/100, 8*250/100))
print("Sovella (inquiry): 10x-objektiivi k = 1000/100 = %.1f um/jv; 3 jv = %.0f um; exit: 40 jv=0,10 mm -> %.2f um/jv, 7 jv = %.1f um" % (1000/100, 30, 100/40, 7*100/40))

# ---------------- CSI.03 vara-aineisto tunnille 2 (esimerkkiaineisto, laskettu mallista, ei mittaus) ----------------
otsikko("CSI.03 vara-aineisto: kaksi astiaa (kirjoittaa csi03-lampojaljet/vara-aineisto-tunti2.csv)")
import random, pathlib
r_ = random.Random(3)
Ta = 21.5
def sarja(T0, tau): return [round(Ta + (T0-Ta)*math.exp(-m/tau) + r_.gauss(0, 0.12), 1) for m in range(21)]
pieni, suuri = sarja(58.0, 17.0), sarja(59.0, 26.0)
def tau_sovitus(Ts, Ta):
    x = list(range(21)); y = [math.log(v-Ta) for v in Ts]; mx = sum(x)/21; my = sum(y)/21
    return -1/(sum((a-mx)*(b-my) for a, b in zip(x, y))/sum((a-mx)**2 for a in x))
for n, s in (("pieni vesimaara", pieni), ("suuri vesimaara", suuri)):
    print("%s: tau = %.1f min (T_ymp 21,5), %.1f (20,5), %.1f (22,5)" % (n, tau_sovitus(s, 21.5), tau_sovitus(s, 20.5), tau_sovitus(s, 22.5)))
rivit = ["aika_min;pieni_vesimaara_C;suuri_vesimaara_C"] + ["%d;%s;%s" % (m, ("%.1f" % a).replace(".", ","), ("%.1f" % b).replace(".", ",")) for m, (a, b) in enumerate(zip(pieni, suuri))]
pathlib.Path(__file__).with_name("csi03-lampojaljet").joinpath("vara-aineisto-tunti2.csv").write_text("\n".join(rivit) + "\n", encoding="utf-8")
print("rivit:", len(rivit) - 1, "| huoneen lampotila 21,5 +- 1,0 C")
