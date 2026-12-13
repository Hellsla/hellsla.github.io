"""D0 v2 (85.2): static proposals of the front-page lake figure, two looks: "kesa" (kirkas kesäjärvi) and "syksy" (tyyni syyskuun järvi).
Docs only; the real generator (scripts/home_experiment.py) comes in PR D.
python3 lake.py  ->  lake-<look>-<wide|tall>-<h>.svg (h = 0, 10, 20 m) and sheet-<look>-<1280|360>.html"""
INK, WHITE, PAPER, HEAT, COPPER, GOOD = "#1f2933", "#ffffff", "#f6f1e6", "#e8590c", "#b8622d", "#2b8a3e"
IRON, ALU, SAND = "#6c757d", "#c4ccd4", "#d9b26a"
LOOKS = {
    "kesa":  dict(sky=("#a5d8ff", "#eef5f9"), hills=("#d3e4d6", "#b9d3bf", "#9fc0a6"), pine="#2b6b3f", pine2="#3f8a55", water=("#bcdcf3", "#2f74b5"), bank="#c9a25a", bed=SAND,
                  sun=True, birch=False, mirror=False, rays=.30),
    "syksy": dict(sky=("#dfe9ee", "#f6efe0"), hills=("#d9ddd0", "#c3cbb8", "#a9b69f"), pine="#2f5f45", pine2="#4a7a58", water=("#b5d1da", "#2d6285"), bank="#b98f52", bed="#cfa968",
                  sun=False, birch=True, mirror=True, rays=.20),
}
def kpa(h): return round((101000 + 4905 * round(2 * h)) / 1000)   # exact integer arithmetic, h in half metres
def fmt(h): return str(int(h)) if h == int(h) else str(h).replace(".", ",")

def cloud(x, y, s, c="#fff", o=1):
    return (f'<path d="M{x-90*s:.1f},{y+20*s:.1f} Q{x-92*s:.1f},{y-14*s:.1f} {x-52*s:.1f},{y-10*s:.1f} Q{x-36*s:.1f},{y-46*s:.1f} {x+4*s:.1f},{y-34*s:.1f} '
            f'Q{x+40*s:.1f},{y-54*s:.1f} {x+60*s:.1f},{y-16*s:.1f} Q{x+96*s:.1f},{y-12*s:.1f} {x+92*s:.1f},{y+20*s:.1f} Z" fill="{c}" fill-opacity="{o}"/>')

def pine(x, yb, h, c, c2):
    out = f'<rect x="{x-h*.03:.1f}" y="{yb-h*.14:.1f}" width="{h*.06:.1f}" height="{h*.14:.1f}" fill="{COPPER}"/>'
    for w, top in ((.34, .5), (.28, .74), (.21, 1.0)):
        yy = yb - h * (.1 + .24 * ((.34 - w) / .07))
        out += f'<path d="M{x-h*w:.1f},{yy:.1f} L{x:.1f},{yb-h*top:.1f} L{x+h*w:.1f},{yy:.1f} Z" fill="{c}"/><path d="M{x:.1f},{yb-h*top:.1f} L{x+h*w:.1f},{yy:.1f} H{x:.1f} Z" fill="{INK}" fill-opacity=".16"/>'
    return out

def birch(x, yb, h, leaf):
    return (f'<rect x="{x-1.6:.1f}" y="{yb-h*.6:.1f}" width="3.2" height="{h*.6:.1f}" fill="{PAPER}" stroke="{INK}" stroke-opacity=".35" stroke-width=".8"/>'
            f'<ellipse cx="{x:.1f}" cy="{yb-h*.72:.1f}" rx="{h*.26:.1f}" ry="{h*.34:.1f}" fill="{leaf}"/><ellipse cx="{x+h*.12:.1f}" cy="{yb-h*.62:.1f}" rx="{h*.16:.1f}" ry="{h*.22:.1f}" fill="{INK}" fill-opacity=".1"/>')

def svg(look, layout, h):
    L = LOOKS[look]; wide = layout == "wide"; u = f"{look[0]}{layout[0]}{h}"
    W, H = (740, 280) if wide else (360, 360)
    ys, k = (88, 8.4) if wide else (104, 11)
    sx, ax = (430, 668) if wide else (150, 294)
    fs = 17 if wide else 15
    sy = ys + k * h; p = kpa(h)
    bl = 36 if wide else 30; br = 58 if wide else 26   # width of the banks at the waterline
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Järven poikkileikkaus: paineanturi on {fmt(h)} m syvyydessä ja paine on {p} kPa." style="max-width:100%;height:auto;display:block" font-family="Plus Jakarta Sans, system-ui, sans-serif">']
    s.append(f'<style>.bob{{transform-origin:{sx}px {ys}px;animation:bob 8s ease-in-out infinite}}@keyframes bob{{0%,100%{{transform:translateY(-1.5px) rotate(-1.6deg)}}50%{{transform:translateY(1.5px) rotate(1.6deg)}}}}'
             f'.drift{{animation:drift 120s linear infinite}}@keyframes drift{{from{{transform:translateX(-120px)}}to{{transform:translateX({W+120}px)}}}}@media (prefers-reduced-motion:reduce){{.bob,.drift{{animation:none}}}}</style>')
    s.append(f'<defs><linearGradient id="sky{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{L["sky"][0]}"/><stop offset="1" stop-color="{L["sky"][1]}"/></linearGradient>'
             f'<linearGradient id="w{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{L["water"][0]}"/><stop offset="1" stop-color="{L["water"][1]}"/></linearGradient>'
             f'<linearGradient id="r{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{L["rays"]}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
             f'<clipPath id="c{u}"><rect width="{W}" height="{H}" rx="14"/></clipPath><clipPath id="wc{u}"><rect y="{ys}" width="{W}" height="{H-ys}"/></clipPath></defs><g clip-path="url(#c{u})">')
    s.append(f'<rect width="{W}" height="{ys}" fill="url(#sky{u})"/>')
    if L["sun"]: s.append(f'<circle cx="{W*.2:.0f}" cy="{ys*.3:.0f}" r="{12 if wide else 11}" fill="#fff6c9"/>')
    s.append(f'<g class="drift">{cloud(0, ys*.26, .5 if wide else .42)}</g><g class="drift" style="animation-delay:-55s">{cloud(0, ys*.5, .34, "#fff", .85)}</g><g class="drift" style="animation-delay:-95s">{cloud(0, ys*.18, .28, "#fff", .8)}</g>')
    # three layers of hills, far to near, with small far pines on the middle one
    hs = L["hills"]; amp = ys * .55
    s.append(f'<path d="M0,{ys-amp*.8:.0f} Q{W*.15:.0f},{ys-amp*1.15:.0f} {W*.32:.0f},{ys-amp*.75:.0f} T{W*.62:.0f},{ys-amp*.85:.0f} T{W},{ys-amp*.6:.0f} V{ys} H0 Z" fill="{hs[0]}"/>')
    s.append(f'<path d="M0,{ys-amp*.5:.0f} Q{W*.2:.0f},{ys-amp*.85:.0f} {W*.42:.0f},{ys-amp*.45:.0f} T{W*.8:.0f},{ys-amp*.5:.0f} T{W},{ys-amp*.35:.0f} V{ys} H0 Z" fill="{hs[1]}"/>')
    for x in range(int(W*.3), int(W*.72), 19 if wide else 15):
        s.append(pine(x, ys - amp*.42 - (x % 7) * .6, 14 + (x % 5) * 3, L["pine2"], L["pine2"]))
    s.append(f'<path d="M0,{ys-amp*.22:.0f} Q{W*.25:.0f},{ys-amp*.5:.0f} {W*.5:.0f},{ys-amp*.2:.0f} T{W},{ys-amp*.18:.0f} V{ys} H0 Z" fill="{hs[2]}"/>')
    # water, then the sloping banks over it
    s.append(f'<rect y="{ys}" width="{W}" height="{H-ys}" fill="url(#w{u})"/>')
    if L["mirror"]: s.append(f'<g clip-path="url(#wc{u})" opacity=".16" transform="translate(0 {2*ys}) scale(1 -1)"><path d="M0,{ys-amp*.22:.0f} Q{W*.25:.0f},{ys-amp*.5:.0f} {W*.5:.0f},{ys-amp*.2:.0f} T{W},{ys-amp*.18:.0f} V{ys} H0 Z" fill="{hs[2]}"/></g>')
    # light shafts
    s.append(f'<g clip-path="url(#wc{u})" fill="url(#r{u})">' + "".join(f'<path d="M{x},{ys} L{x+20},{ys} L{x+20+(H-ys)*.5:.0f},{H} L{x+(H-ys)*.5-14:.0f},{H} Z" transform="translate({-60 if wide else -30} 0)"/>' for x in ((120, 210, 300, 520) if wide else (100, 180, 250))) + '</g>')
    # faint depth lines (every 5 m) and surface ripples
    s.append(f'<g clip-path="url(#wc{u})" stroke="#fff" stroke-opacity=".5" stroke-width="1.4" fill="none" stroke-linecap="round"><path d="M{W*.1:.0f},{ys+8} q10,-3 20,0 t20,0 M{W*.55:.0f},{ys+12} q10,-3 20,0 t20,0 t20,0 M{W*.3:.0f},{ys+18} q8,-2 16,0 t16,0"/></g>')
    s.append(f'<path d="M0,{ys} H{W}" stroke="#fff" stroke-width="2" stroke-opacity=".85"/>')
    ground = L["bank"]
    s.append(f'<path d="M0,{ys-8} L{bl},{ys-4} Q{bl+10},{ys+54} {bl+44},{H*.86:.0f} L{bl+74},{H} L0,{H} Z" fill="{ground}" stroke="{INK}" stroke-opacity=".18" stroke-width="1.5"/><path d="M0,{ys-8} L{bl},{ys-4} Q{bl+8},{ys+2} {bl+4},{ys+8} L0,{ys+16} Z" fill="{L["pine"]}"/>')
    rx = ax - br
    s.append(f'<path d="M{ax},{ys-8} L{rx},{ys-4} Q{rx-10},{ys+54} {rx-44},{H*.86:.0f} L{rx-74},{H} L{ax},{H} Z" fill="{ground}" stroke="{INK}" stroke-opacity=".18" stroke-width="1.5"/>')
    # lake bed: sand, many rocks, many plants
    gb = H - 12
    s.append(f'<path d="M{bl+40},{H} V{gb+6} Q{W*.25:.0f},{gb-6} {W*.5:.0f},{gb+3} T{rx-40},{gb} V{H} Z" fill="{L["bed"]}"/>')
    rocks = ((.17, 11), (.24, 7), (.31, 9), (.69, 12), (.77, 8), (.5 if not wide else .83, 7)) if wide else ((.28, 11), (.4, 7), (.62, 12), (.72, 7))
    for f, r in rocks:
        x = W * f; s.append(f'<ellipse cx="{x:.0f}" cy="{gb+2}" rx="{r*1.4:.0f}" ry="{r:.0f}" fill="{IRON}"/><ellipse cx="{x-r*.3:.0f}" cy="{gb-r*.25+2:.0f}" rx="{r*.6:.0f}" ry="{r*.3:.0f}" fill="{ALU}"/>')
    for f, hh in (((.21, 26), (.225, 18), (.36, 22), (.6, 24), (.615, 16), (.66, 20), (.8, 18)) if wide else ((.3, 22), (.32, 16), (.5, 20), (.68, 22), (.7, 15))):
        x = W * f; s.append(f'<path d="M{x:.0f},{gb+4} q-6,{-hh*.5:.0f} 0,{-hh:.0f} M{x:.0f},{gb+4} q7,{-hh*.45:.0f} 3,{-hh*.8:.0f}" fill="none" stroke="{GOOD}" stroke-width="3" stroke-linecap="round"/>')
    # shore forest on the banks (above the waterline)
    pines = ((8, 54), (24, 44), (40, 60), (58, 42), (74, 50)) if wide else ((10, 46), (28, 38), (46, 50))
    for x, hh in pines: s.append(pine(x, ys - 2 + (x % 3), hh, L["pine"], L["pine"]))
    for x, hh in (((rx+8, 42), (rx+26, 52), (rx+44, 38), (rx+62, 46)) if wide else ((rx+6, 38), (rx+20, 46))): s.append(pine(x, ys - 3, hh, L["pine"], L["pine"]))
    if L["birch"]:
        for x, hh, c in ((bl+16, 40, "#d9a441"), (bl+34, 34, "#c98a3a"), (rx-20, 36, "#d9a441")) if wide else ((bl+10, 34, "#d9a441"), (rx-12, 30, "#c98a3a")): s.append(birch(x, ys - 3, hh, c))
    # depth scale
    s.append(f'<rect x="{ax-6}" y="{ys-2}" width="{W-ax+6}" height="{H-ys+2}" fill="{PAPER}" fill-opacity=".94"/>')
    s.append(f'<line x1="{ax}" y1="{ys}" x2="{ax}" y2="{ys+20*k:.1f}" stroke="{INK}" stroke-width="1.5"/>')
    for m in range(0, 21, 5):
        Ln = 9 if m % 10 == 0 else 5
        s.append(f'<line x1="{ax}" y1="{ys+m*k:.1f}" x2="{ax+Ln}" y2="{ys+m*k:.1f}" stroke="{INK}" stroke-width="1.5"/>')
        if m % 10 == 0: s.append(f'<text x="{ax+13}" y="{ys+m*k+5.5:.1f}" font-size="{fs}" fill="{INK}">{m} m</text>')
    # measuring line, cable, bigger buoy, sensor, reading
    s.append(f'<line x1="{sx+9}" y1="{sy:.1f}" x2="{ax}" y2="{sy:.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 5"/>')
    s.append(f'<line x1="{sx}" y1="{ys+6}" x2="{sx}" y2="{sy:.1f}" stroke="{INK}" stroke-width="2"/>')
    s.append(f'<g class="bob"><ellipse cx="{sx}" cy="{ys-4}" rx="17" ry="14" fill="{HEAT}" stroke="{INK}" stroke-width="2.2"/><rect x="{sx-16}" y="{ys-8}" width="32" height="5" fill="#fff"/><rect x="{sx-2.5}" y="{ys-26}" width="5" height="12" fill="{INK}"/><circle cx="{sx}" cy="{ys-28}" r="3.5" fill="{HEAT}" stroke="{INK}" stroke-width="1.6"/></g>')
    s.append(f'<circle cx="{sx}" cy="{sy:.1f}" r="9" fill="{HEAT}" stroke="{INK}" stroke-width="2"/>')
    pw, ph = (74, 28) if wide else (70, 26)
    py = max(sy, ys + ph / 2 + 16) - ph / 2
    s.append(f'<rect x="{sx-9-8-pw}" y="{py:.1f}" width="{pw}" height="{ph}" rx="6" fill="{INK}"/><text x="{sx-9-8-pw/2}" y="{py+ph/2+6:.1f}" font-size="{fs}" font-weight="700" fill="#fff" text-anchor="middle">{p} kPa</text>')
    s.append('</g></svg>')
    return "".join(s)

if __name__ == "__main__":
    assert [kpa(h) for h in (0, 5, 10, 15, 20)] == [101, 150, 199, 248, 297]
    css = "body{margin:0;padding:16px;background:#f7f3ec;font:14px sans-serif;color:#14171e}figure{margin:0 0 18px}figcaption{margin:4px 0}"
    for look in LOOKS:
        for lay in ("wide", "tall"):
            for h in (0, 10, 20): open(f"lake-{look}-{lay}-{h}.svg", "w").write(svg(look, lay, h))
        for name, lay, w in (("1280", "wide", 742), ("360", "tall", 328)):
            figs = "".join(f"<figure style='width:{w}px'><figcaption>{look}, {lay}, syvyys {h} m → {kpa(h)} kPa</figcaption>{svg(look, lay, h)}</figure>" for h in (0, 10, 20))
            open(f"sheet-{look}-{name}.html", "w").write(f"<!doctype html><meta charset=utf-8><style>{css}</style>{figs}")
