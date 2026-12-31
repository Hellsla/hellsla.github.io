"""Draft force diagrams for 13A and 14A (B 815, B 820): python uudet-tehtavat-kuvat.py → kuva-13a.png, kuva-14a.png.
Arrows of weight, support, tension, friction and pull start on the body; air resistance comes from outside to its surface."""
import pathlib
from playwright.sync_api import sync_playwright

INK, COL = '#1a1a1a', {'G': '#8a2f2f', 'N': '#1f5f99', 'Fμ': '#8a5a00', 'T': '#2f6b3a', 'F': '#5b3f8c', 'vast': '#8a5a00'}


def arrow(x1, y1, x2, y2, label, col, lx, ly):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    head = ' '.join(f'{x:.1f},{y:.1f}' for x, y in [(x2, y2)] + [(x2 - 11 * math.cos(a + d), y2 - 11 * math.sin(a + d)) for d in (0.4, -0.4)])
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - 7 * math.cos(a)}" y2="{y2 - 7 * math.sin(a)}" stroke="{col}" stroke-width="3"/>'
            f'<polygon points="{head}" fill="{col}"/><text x="{lx}" y="{ly}" fill="{col}">{label}</text>')


def bar(s):
    return f'<tspan text-decoration="overline">{s}</tspan>'


def box(extra):
    base = [arrow(150, 90, 150, 165, bar('G'), COL['G'], 158, 165), arrow(150, 90, 150, 25, bar('N'), COL['N'], 158, 35),
            arrow(125, 108, 55, 108, bar('F') + '<tspan dy="4" font-size="13">μ</tspan>', COL['Fμ'], 55, 98)]
    return f'<rect x="115" y="70" width="70" height="40" fill="#e9e3d8" stroke="{INK}"/><line x1="30" y1="111" x2="270" y2="111" stroke="{INK}"/>' + ''.join(base + extra)


T = arrow(185, 82, 240, 82, bar('T'), COL['T'], 232, 72)
F = arrow(185, 98, 270, 98, bar('F'), COL['F'], 264, 90)
G2 = arrow(168, 90, 168, 145, bar('G') + '<tspan dy="4" font-size="13">2</tspan>', COL['F'], 176, 140)
P13 = [box([T]), box([F]), box([T, F]), box([G2])]

ball = f'<circle cx="150" cy="80" r="18" fill="#e9e3d8" stroke="{INK}"/>'
G = arrow(150, 80, 150, 155, bar('G'), COL['G'], 160, 155)
up = arrow(137, 150, 137, 96, bar('F') + '<tspan dy="4" font-size="13">v</tspan>', COL['vast'], 108, 145)
down = arrow(150, 12, 150, 62, bar('F') + '<tspan dy="4" font-size="13">v</tspan>', COL['vast'], 160, 30)
P14 = [ball + G, ball + G + up, ball + G + down, ball]

with sync_playwright() as pw:
    p = pathlib.Path('/opt/pw-browsers/chromium')
    br = pw.chromium.launch(**({'executable_path': str(p)} if p.is_file() else {})); page = br.new_page(viewport={'width': 640, 'height': 500}, device_scale_factor=2)
    for name, panels in (('kuva-13a', P13), ('kuva-14a', P14)):
        svg = ''.join(f'<g transform="translate({(i % 2) * 300},{(i // 2) * 200})"><rect x="4" y="4" width="292" height="192" fill="none" stroke="#ccc"/>'
                      f'<text x="14" y="28" font-weight="bold">{c}</text>{p}</g>' for i, (c, p) in enumerate(zip('ABCD', panels)))
        page.set_content(f'<body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="600" height="400" font-family="sans-serif" font-size="18">{svg}</svg>')
        page.locator('svg').screenshot(path=str(pathlib.Path(__file__).parent / f'{name}.png'))
    br.close()
