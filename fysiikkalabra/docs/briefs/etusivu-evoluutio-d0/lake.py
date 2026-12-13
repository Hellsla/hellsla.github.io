"""D0 (85.2): static proposal of the front-page lake figure. Docs only; the real generator (scripts/home_experiment.py) comes in PR D.
python3 lake.py  ->  lake-wide-<h>.svg, lake-tall-<h>.svg (h = 0, 10, 20 m) and sheet-1280.html / sheet-360.html"""
import math
INK, MUTED, RULE_LIGHT, WHITE, WL, WA, HEAT, COPPER, GOOD, PAPER = "#1f2933", "#6b7480", "#e3dccb", "#ffffff", "#a9d1f0", "#2f74b5", "#e8590c", "#b8622d", "#2b8a3e", "#f6f1e6"
SAND, IRON, ALU = "#d9b26a", "#6c757d", "#c4ccd4"
P0, RHO, G = 101, 1000, 9.81
def kpa(h): return round((101000 + 4905 * round(2 * h)) / 1000)   # exact integer arithmetic, h in half metres
def fmt(h, dec=","): return (str(int(h)) if h == int(h) else str(h).replace(".", dec))

def cloud(x, y, s):
    return (f'<path d="M{x-90*s:.1f},{y+20*s:.1f} Q{x-92*s:.1f},{y-14*s:.1f} {x-52*s:.1f},{y-10*s:.1f} Q{x-36*s:.1f},{y-46*s:.1f} {x+4*s:.1f},{y-34*s:.1f} '
            f'Q{x+40*s:.1f},{y-54*s:.1f} {x+60*s:.1f},{y-16*s:.1f} Q{x+96*s:.1f},{y-12*s:.1f} {x+92*s:.1f},{y+20*s:.1f} Z" fill="#fff"/>')

def pine(x, yb, h):
    out = f'<rect x="{x-1.5:.1f}" y="{yb-h*.14:.1f}" width="3" height="{h*.14:.1f}" fill="{COPPER}"/>'
    for w, top in ((.34, .55), (.27, .78), (.2, 1.0)):
        yy = yb - h * (.1 + .24 * ((.34 - w) / .07))
        out += f'<path d="M{x-h*w:.1f},{yy:.1f} L{x:.1f},{yb-h*top:.1f} L{x+h*w:.1f},{yy:.1f} Z" fill="#2b6b3f"/>'
    return out

def svg(layout, h):
    wide = layout == "wide"
    W, H = (740, 280) if wide else (360, 360)
    ys, k = (84, 8.5) if wide else (100, 11)
    sx, ax = (430, 668) if wide else (150, 294)
    fs = 17 if wide else 15
    sy = ys + k * h; p = kpa(h)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Järven poikkileikkaus: paineanturi on {fmt(h)} m syvyydessä ja paine on {p} kPa." style="max-width:100%;height:auto;display:block" font-family="Plus Jakarta Sans, system-ui, sans-serif">']
    s.append(f'''<style>
.bob{{transform-origin:{sx}px {ys}px;animation:bob 8s ease-in-out infinite}}
@keyframes bob{{0%,100%{{transform:translateY(-1.5px) rotate(-1.6deg)}}50%{{transform:translateY(1.5px) rotate(1.6deg)}}}}
.drift{{animation:drift 120s linear infinite}}
@keyframes drift{{from{{transform:translateX(-120px)}}to{{transform:translateX({W+120}px)}}}}
@media (prefers-reduced-motion:reduce){{.bob,.drift{{animation:none}}}}
</style>''')
    s.append(f'<defs><linearGradient id="sky-{layout}{h}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a5d8ff"/><stop offset="1" stop-color="#eef5f9"/></linearGradient>'
             f'<linearGradient id="w-{layout}{h}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WL}"/><stop offset="1" stop-color="{WA}"/></linearGradient>'
             f'<clipPath id="c-{layout}{h}"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#c-{layout}{h})">')
    s.append(f'<rect width="{W}" height="{ys}" fill="url(#sky-{layout}{h})"/>')
    # clouds (slow drift; the group is clipped by the card)
    s.append(f'<g class="drift">{cloud(0, ys*.28, .45)}</g><g class="drift" style="animation-delay:-60s">{cloud(0, ys*.5, .32)}</g>')
    # layered hills and pines along the far shore
    s.append(f'<path d="M0,{ys-30} Q{W*.18},{ys-62} {W*.36},{ys-34} T{W*.7},{ys-40} T{W},{ys-28} V{ys} H0 Z" fill="#cfe0d2"/>')
    s.append(f'<path d="M0,{ys-14} Q{W*.22},{ys-40} {W*.45},{ys-16} T{W},{ys-20} V{ys} H0 Z" fill="#b6cfba"/>')
    for x, hh in ((22, 34), (44, 28), (66, 38), (92, 30), (W-30, 36), (W-56, 28), (W-82, 34), (W-108, 26)):
        if wide and abs(x - ax) < 70: continue
        s.append(pine(x, ys + 1, hh))
    # water
    s.append(f'<rect y="{ys}" width="{W}" height="{H-ys}" fill="url(#w-{layout}{h})"/>')
    s.append(f'<path d="M0,{ys} H{W}" stroke="#fff" stroke-width="2" stroke-opacity=".8"/>')
    # lake bed: sand, rocks, plants
    gb = H - 13
    s.append(f'<path d="M0,{H} V{gb+6} Q{W*.25},{gb-6} {W*.5},{gb+4} T{W},{gb} V{H} Z" fill="{SAND}"/>')
    for x, r in ((W*.12, 12), (W*.28, 8), (W*.74, 13), (W*.5 if not wide else W*.84, 8)):
        s.append(f'<ellipse cx="{x:.0f}" cy="{gb+2}" rx="{r*1.4:.0f}" ry="{r:.0f}" fill="{IRON}"/><ellipse cx="{x-r*.3:.0f}" cy="{gb-r*.25+2:.0f}" rx="{r*.6:.0f}" ry="{r*.3:.0f}" fill="{ALU}"/>')
    for x in (W*.2, W*.22, W*.66, W*.68, W*.38):
        s.append(f'<path d="M{x:.0f},{gb+4} q-6,-14 0,-26 M{x:.0f},{gb+4} q6,-12 2,-20" fill="none" stroke="{GOOD}" stroke-width="3" stroke-linecap="round"/>')
    # depth scale
    s.append(f'<rect x="{ax-6}" y="{ys-2}" width="{W-ax+6}" height="{H-ys+2}" fill="{PAPER}" fill-opacity=".92"/>')
    s.append(f'<line x1="{ax}" y1="{ys}" x2="{ax}" y2="{ys+20*k}" stroke="{INK}" stroke-width="1.5"/>')
    for m in range(0, 21, 5):
        L = 9 if m % 10 == 0 else 5
        s.append(f'<line x1="{ax}" y1="{ys+m*k}" x2="{ax+L}" y2="{ys+m*k}" stroke="{INK}" stroke-width="1.5"/>')
        if m % 10 == 0: s.append(f'<text x="{ax+13}" y="{ys+m*k+5.5}" font-size="{fs}" fill="{INK}">{m} m</text>')
    # measuring line, cable, buoy, sensor, reading
    s.append(f'<line x1="{sx+9}" y1="{sy}" x2="{ax}" y2="{sy}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 5"/>')
    s.append(f'<line x1="{sx}" y1="{ys+4}" x2="{sx}" y2="{sy}" stroke="{INK}" stroke-width="2"/>')
    s.append(f'<g class="bob"><ellipse cx="{sx}" cy="{ys-3}" rx="12" ry="10" fill="{HEAT}" stroke="{INK}" stroke-width="2"/><rect x="{sx-12}" y="{ys-6}" width="24" height="4" fill="#fff"/><line x1="{sx}" y1="{ys-13}" x2="{sx}" y2="{ys-24}" stroke="{INK}" stroke-width="2"/></g>')
    s.append(f'<circle cx="{sx}" cy="{sy}" r="9" fill="{HEAT}" stroke="{INK}" stroke-width="2"/>')
    pw, ph = (74, 28) if wide else (70, 26)
    py = max(sy, ys + ph/2 + 10) - ph/2
    s.append(f'<rect x="{sx-9-8-pw}" y="{py:.1f}" width="{pw}" height="{ph}" rx="6" fill="{INK}"/><text x="{sx-9-8-pw/2}" y="{py+ph/2+6:.1f}" font-size="{fs}" font-weight="700" fill="#fff" text-anchor="middle">{p} kPa</text>')
    s.append('</g></svg>')
    return "".join(s)

if __name__ == "__main__":
    assert [kpa(h) for h in (0, 5, 10, 15, 20)] == [101, 150, 199, 248, 297]
    for lay in ("wide", "tall"):
        for h in (0, 10, 20): open(f"lake-{lay}-{h}.svg", "w").write(svg(lay, h))
    css = "body{margin:0;padding:16px;background:#f7f3ec;font:14px sans-serif;color:#14171e}figure{margin:0 0 18px}figcaption{margin:4px 0}"
    for name, lay, w in (("1280", "wide", 742), ("360", "tall", 328)):
        figs = "".join(f"<figure style='width:{w}px'><figcaption>{lay}, syvyys {h} m → {kpa(h)} kPa</figcaption>{svg(lay, h)}</figure>" for h in (0, 10, 20))
        open(f"sheet-{name}.html", "w").write(f"<!doctype html><meta charset=utf-8><style>{css}</style>{figs}")
