import subprocess, shutil, pathlib
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path('/home/user/hellsla.github.io/fysiikkalabra/docs/audits/2026-12-20-sim-grafiikka-fy4'); D.mkdir(parents=True, exist_ok=True)
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
FS = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 12)
NAMES = {'alku': 'alku', 'kosketus': 'kimmoisa, kosketus', 'kimmoisa-jalkeen': 'kimmoisa, jälkeen', 'kimmoton-kosketus': 'kimmoton, kosketus',
         'kimmoton-jalkeen': 'kimmoton, jälkeen', 'tarra-jalkeen': 'tarranauha, jälkeen', 'rajahdys-alku': 'räjähdys, alku', 'rajahdys': 'räjähdys'}
def cell(it, colw):
    st, w = it.rsplit('-', 1)
    a = Image.open(f'shots/ennen/{it}.png').convert('RGB'); b = Image.open(f'shots/jalkeen/{it}.png').convert('RGB')
    k = colw / a.width; a = a.resize((colw, round(a.height * k)), Image.LANCZOS); b = b.resize((colw, round(b.height * k)), Image.LANCZOS)
    c = Image.new('RGB', (2 * colw + 12, a.height + 30), 'white'); d = ImageDraw.Draw(c)
    d.text((2, 6), f'{NAMES[st]} · {w} px · ennen', fill=(31, 41, 51), font=F if colw > 400 else FS); d.text((colw + 14, 6), 'jälkeen', fill=(20, 110, 60), font=F)
    c.paste(a, (0, 30)); c.paste(b, (colw + 12, 30)); return c
rows = [[cell(i, 270) for i in r] for r in (['kosketus-360', 'kimmoisa-jalkeen-360'], ['alku-390', 'kimmoton-kosketus-390'], ['kimmoton-jalkeen-390', 'tarra-jalkeen-390'], ['rajahdys-alku-390', 'rajahdys-390'])]
rows += [[cell(i, 552)] for i in ('alku-1280', 'kosketus-1280', 'tarra-jalkeen-1280', 'rajahdys-1280')]
W = max(sum(c.width for c in r) + 24 * (len(r) - 1) for r in rows) + 32; H = sum(max(c.height for c in r) + 18 for r in rows) + 20
im = Image.new('RGB', (W, H), 'white'); y = 14
for r in rows:
    x = 16
    for c in r: im.paste(c, (x, y)); x += c.width + 24
    y += max(c.height for c in r) + 18
im.save(D / 'fy4-10-ennen-jalkeen.png', optimize=True)
a = Image.open('shots/ennen/kimmoton-kosketus-390.png').convert('RGB'); b = Image.open('shots/jalkeen/kimmoton-kosketus-390.png').convert('RGB')
F2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
p = Image.new('RGB', (a.width + b.width + 60, max(a.height, b.height) + 60), 'white'); d = ImageDraw.Draw(p)
d.text((20, 14), 'kimmoton, kosketus · 390 px · ennen', fill=(31, 41, 51), font=F2); d.text((a.width + 40, 14), 'jälkeen', fill=(20, 110, 60), font=F2)
p.paste(a, (20, 54)); p.paste(b, (a.width + 40, 54)); p.save(D / 'fy4-10-pari-390.png', optimize=True)
for src, dst in (('koko-360', 'fy4-10-koko-360'), ('koko-1280', 'fy4-10-koko-1280'), ('en-390', 'fy4-10-en-390')):
    Image.open(f'shots/jalkeen/{src}.png').convert('RGB').save(D / f'{dst}.png', optimize=True)
for f in sorted(D.glob('fy4-10-*')): print(f.name, Image.open(f).size, f.stat().st_size // 1024, 'kB')
