"""Ennen/jälkeen-kaappaukset (360 ja 1280 px), SVG:t, nimiöiden päällekkäisyystarkistus ja kontaktiarkit.

    python3 capture.py <rakennettu alkuperäinen fysiikkalabra> <rakennettu korjattu kopio (apply.py)>

Kirjoittaa tämän kansion alle kuvat/, svg/, kuvatiedostot/ (korjatut webp:t ja kortin svg), tarkistus.txt ja
kontaktiarkki-*.png. Molemmissa kopioissa pitää olla preview/<luku>.html (scripts/build.py <luku>)."""
import base64, html, io, json, pathlib, re, shutil, sys
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOTS = dict(ennen=pathlib.Path(sys.argv[1]).resolve(), jalkeen=pathlib.Path(sys.argv[2]).resolve())
ONLY = sys.argv[3].split(",") if len(sys.argv) > 3 else None
CHROME = next((str(p) for p in sorted(pathlib.Path("/opt/pw-browsers").glob("chromium-*/chrome-linux*/chrome"))), None)


def F(name, n=0): return f'svg[data-fig="{name}"] >> nth={n}'
def T(task, n=0): return f'xpath=(//*[@id="{task}-q"]/following::div[contains(@class,"fbd")]/*[local-name()="svg"])[{n + 1}]'


CH = {"fy3-4": "Paine ja hydrostaattinen paine", "fy3-6": None}
# avain, sivu, arkki, paikka, ennen-valitsimet, jälkeen-valitsimet, sarakkeita yhdistelmässä
ITEMS = [
    ("01-fy4-17-ydin", "fy4-17", "FY4", "Teoria, Ydinajatus: uppoaa, kelluu, nousee (KUVA 2)", [F("ydin")], None, 1),
    ("02-fy4-13-vaunut", "fy4-13", "FY4", "Tehtävä 7-21, ratkaisun voimakuviot (KUVAT 31–32)", [T("fy4-13-L3-04", i) for i in range(3)], [F("fy4-13/vaunut")], 1),
    ("03-fy4-3-karry-hevonen", "fy4-3", "FY4", "Tehtävä 4-22, ratkaisu: kärryn ja hevosen voimakuviot (KUVAT 29–30)", [T("fy4-3-L3-04", 0), T("fy4-3-L3-04", 1)], [F("fy4-3/karry-hevonen")], 1),
    ("05-fy4-6-valitse", "fy4-6", "FY4", "Esimerkki 3, valitse oikea voimakuvio: neljä vaihtoehtoa (KUVAT 14–17)", [F(f"fy4-6/valitse-{k}") for k in "abcd"], None, 2),
    ("06-fy4-2-avaus", "fy4-2", "FY4", "Avauskuva: kivi putoaa sillalta (KUVA 1)", [F("hero")], None, 1),
    ("07-fy4-3-kone", "fy4-3", "FY4", "Esimerkki matkustajakoneesta, voimakuvio (KUVA 13)", [F("kone")], None, 1),
    ("08-fy3-4-vesipatsas", "fy3-4", "FY3", "Teoria, Mistä paine syntyy? (KUVA 3)", [F("water-column")], None, 1),
    ("09-fy3-4-sim", "fy3-4", "FY3", "Tutki, simulaatio syvyydellä 20 m", "sim", None, 1),
    ("10-fy3-6-kalorimetri", "fy3-6", "FY3", "Teoria, kalorimetri ennen ja jälkeen (KUVA 4)", [F("calorimeter")], None, 1),
    ("11-fy3-7-lampenemiskayra", "fy3-7", "FY3", "Teoria, veden lämpenemiskäyrä (KUVA 11)", [F("heating-curve")], None, 1),
    ("12-fy3-9-tilanmuutokset", "fy3-9", "FY3", "Teoria, isobaarinen ja isokoorinen (KUVA 3)", [F("iso-processes")], None, 1),
    ("13-fy3-10-avaus", "fy3-10", "FY3", "Avauskuva: heliumpallo katossa (KUVA 1)", [F("hero")], None, 1),
    ("14-fy3-11-manta", "fy3-11", "FY3", "Teoria, Ydinajatus: kaasu työntää mäntää (KUVA 2)", [F("piston-work")], None, 1),
    ("15-fy3-12-seina", "fy3-12", "FY3", "Tehtävä 15-8, oikea vaihtoehto (KUVA 9)", [F("fy3-12/pick-wall-net")], None, 1),
    ("16-fy3-13-avaus", "fy3-13", "FY3", "Avauskuva: jäävesi, haude ja kiehuva vesi (KUVA 1)", [F("hero")], None, 1),
    ("17-fy3-14-energiatase", "fy3-14", "FY3", "Teoria, energiataseen palkit (KUVA 3)", [F("energy-balance")], None, 1),
    ("18-fy3-14-sim", "fy3-14", "FY3", "Tutki, simulaatio: vesi 0 °C ja jää 0 °C, Sekoita", "sim", None, 1),
    ("19-fy4-3-systeemit", "fy4-3", "FY4", "Teoria, kaksi tapaa rajata systeemi (KUVA 11)", [F("systeemit")], None, 1),
    ("20-fy4-4-sim", "fy4-4", "FY4", "Tutki, simulaatio: 3,0 N ja 0,50 kg levosta, radan lopussa", "sim", None, 1),
    ("21-fy4-6-kortti", "fy4-6", "FY4", "Kertauskortti ”Kalteva taso” (KUVA 19)", "card", None, 1),
    ("22-fy4-12-sim", "fy4-12", "FY4", "Tutki, simulaatio: tapaus 1, alkutila", "sim", None, 1),
    ("23-fy4-13-sim", "fy4-13", "FY4", "Tutki, simulaatio: kärry ja punnus liikkeessä", "sim", None, 1),
    ("24-fy4-16-pulkka", "fy4-16", "FY4", "Tehtävä 17-21 (pulkkamäki), ratkaisun voimakuvio (KUVA 28)", [T("fy4-16-L3-04")], [F("fy4-16/kitka-tosi")], 1),
    ("25-fy4-14-L1-08", "fy4-14", "VARJO", "Tehtävä 10-8 (laskuvarjo aukeaa), ratkaisun voimakuvio (KUVA 23)", [T("fy4-14-L1-08")], None, 1),
    ("26-fy4-14-L3-04", "fy4-14", "VARJO", "Tehtävä 10-21 (nopeus laskuvarjon auettua), voimakuvio (KUVA 35)", [T("fy4-14-L3-04")], None, 1),
]
TITLES = {}
for _k, lesson, *_ in ITEMS:
    meta = ROOTS["ennen"] / "content/fi" / lesson[:3].upper() / lesson / "meta.json"
    TITLES[lesson] = json.loads(meta.read_text())["title"]
    TITLES[lesson] = TITLES[lesson].replace("\\Delta ", "Δ").replace("$", "")

SIM_JS = """(a)=>{const r=document.getElementById('sim-root'); const els=[...r.querySelectorAll('input[type=range],select')];
  for(const [i,v] of a){const e=els[i]; e.value=v; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true}));}}"""


def sim(pg, lesson):
    root = pg.locator("#sim-root"); root.scroll_into_view_if_needed(); pg.wait_for_timeout(800)
    go = root.locator("button").first
    if lesson == "fy3-4": pg.evaluate(SIM_JS, [[0, 20]])
    if lesson == "fy3-14":
        pg.evaluate(SIM_JS, [[1, 0], [3, 0]]); go.click(); pg.wait_for_timeout(1500)
    if lesson == "fy4-4":
        pg.evaluate(SIM_JS, [[0, 3], [1, 0.5], [2, "levosta"], [3, "oikea"], [4, 1]]); go.click()
        root.scroll_into_view_if_needed(); pg.wait_for_timeout(6000)
    if lesson == "fy4-13":
        go.click(); pg.wait_for_function("window.simState && window.simState.t >= 0.6", timeout=15000)
        go.click()
    pg.wait_for_timeout(700)
    print("   simState", lesson, pg.evaluate("JSON.stringify(window.simState||{}, (k,v)=>k==='labels'?undefined:v)")[:400])
    pg.evaluate("()=>{const r=document.getElementById('sim-root'); document.querySelectorAll('body *').forEach(e=>{const p=getComputedStyle(e).position; if((p==='fixed'||p==='sticky')&&!e.contains(r)&&!r.contains(e)) e.style.visibility='hidden'})}")
    cv = root.locator("canvas").first
    cv.scroll_into_view_if_needed(); pg.wait_for_timeout(200)
    return cv.screenshot()


CHECK = """(svg)=>{const box=svg.getBoundingClientRect(), k=box.width/(svg.viewBox.baseVal.width||box.width);
  const L=[...svg.querySelectorAll('.fig-tex')].map(d=>{const e=d.querySelector('.katex'); if(!e) return null;
    return {t:(e.querySelector('annotation')||e).textContent, r:e.getBoundingClientRect(), px:parseFloat(getComputedStyle(e).fontSize)*k}}).filter(Boolean);
  const out=[]; L.forEach((a,i)=>{ if(a.r.left<box.left-1||a.r.right>box.right+1||a.r.top<box.top-1||a.r.bottom>box.bottom+1) out.push('ulkona: '+a.t);
    L.slice(i+1).forEach(b=>{const w=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left), h=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top);
      if(w>1&&h>3) out.push('päällekkäin: '+a.t+' / '+b.t)})});
  const raw=[...svg.querySelectorAll('.fig-tex')].filter(d=>!d.querySelector('.katex')&&d.textContent.includes('$')).length;
  return {n:L.length, px:L.length?Math.min(...L.map(a=>a.px)).toFixed(1):'-', width:Math.round(box.width), out, raw}}"""


def compose(shots, cols):
    ims = [Image.open(io.BytesIO(s)).convert("RGB") for s in shots]
    if len(ims) == 1: return ims[0]
    w, gap = max(i.width for i in ims), 16
    rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    out = Image.new("RGB", (w * cols + gap * (cols - 1), sum(max(i.height for i in r) for r in rows) + gap * (len(rows) - 1)), "white")
    y = 0
    for r in rows:
        for c, i in enumerate(r): out.paste(i, (c * (w + gap), y))
        y += max(i.height for i in r) + gap
    return out


def save_svg(el, key, i, many):
    s = el.evaluate("e=>{const c=e.cloneNode(true); c.querySelectorAll('.fig-tex').forEach(d=>{const a=[...d.querySelectorAll('annotation')]; "
                    "if(a.length) d.textContent='$'+a.map(x=>x.textContent).join(' ')+'$'}); return new XMLSerializer().serializeToString(c)}")
    for m in re.findall(r'href="((?:\.\./)?pics/(fy\d+/[^"?]+))[^"]*"', s):
        shutil.copy(ROOTS["jalkeen"] / "assets/pics" / m[1], HERE / "kuvatiedostot" / m[1].split("/")[1])
        s = re.sub(r'href="' + re.escape(m[0]) + r'[^"]*"', f'href="../kuvatiedostot/{m[1].split("/")[1]}"', s)
    (HERE / "svg" / f"{key}{'-' + str(i + 1) if many else ''}.svg").write_text(s, encoding="utf-8")


def main():
    for d in ("kuvat", "svg", "kuvatiedostot"): (HERE / d).mkdir(exist_ok=True)
    report = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        for key, lesson, sheet, place, sel_b, sel_a, cols in ITEMS:
            if ONLY and ONLY != ["sheets"] and key[:2] not in ONLY: continue
            if ONLY == ["sheets"]: break
            for when in ("ennen", "jalkeen"):
                sel = sel_b if when == "ennen" or sel_a is None else sel_a
                for width in (360, 1280):
                    pg = b.new_page(viewport={"width": width, "height": 900}, device_scale_factor=2 if width == 360 else 1,
                                    reduced_motion="reduce" if sel != "sim" else "no-preference")
                    out = HERE / "kuvat" / f"{key}-{when}-{width}.png"
                    if sel == "card":
                        f = ROOTS[when] / "kortit/kuvat/fy4-kalteva-taso.svg"
                        pg.set_content(f"<body style='margin:16px;background:#fff'><div style='max-width:420px'>{f.read_text()}</div><style>svg{{width:100%}}</style>")
                        pg.locator("svg").screenshot(path=str(out))
                        if when == "jalkeen": shutil.copy(f, HERE / "kuvatiedostot" / f.name)
                        pg.close(); continue
                    pg.goto((ROOTS[when] / f"preview/{lesson}.html").as_uri() + "?ratkaisut=1")
                    pg.wait_for_timeout(1200)
                    if sel == "sim":
                        out.write_bytes(sim(pg, lesson)); pg.close(); continue
                    shots = []
                    for i, s in enumerate(sel):
                        el = pg.locator(s)
                        el.evaluate("e=>{for(let n=e;n&&n!==document.body;n=n.parentElement){if(n.tagName==='DETAILS')n.open=true; if(n.hidden)n.hidden=false; const c=getComputedStyle(n); if(c.display==='none')n.style.display='block'}}")
                        el.scroll_into_view_if_needed(); pg.wait_for_timeout(350)
                        pg.wait_for_function("e=>[...e.querySelectorAll('image')].every(i=>i.getBBox().width>0)", arg=el.element_handle())
                        r = el.evaluate(CHECK)
                        report.append(f"{key} {when} {width}px #{i + 1}: leveys {r['width']} px, nimiöitä {r['n']}, pienin {r['px']} px, ongelmat: {r['out'] or 'ei'}{', LaTeX piirtämättä: %d' % r['raw'] if r['raw'] else ''}")
                        # pois näkyvistä sivun tarttuvat palkit kuvan päältä
                        pg.add_style_tag(content="header,.stage-nav,.stagebar,.topbar,nav{position:static!important}")
                        shots.append(el.screenshot())
                        if when == "jalkeen" and width == 1280: save_svg(el, key, i, len(sel) > 1)
                    compose(shots, cols).save(out)
                    pg.close()
            print(key, "ok", flush=True)
        if not ONLY:
            (HERE / "tarkistus.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
            sheets(b)
        elif ONLY == ["sheets"]:
            sheets(b)
        else:
            print("\n".join(report))
        b.close()


def data(f): return "data:image/png;base64," + base64.b64encode(f.read_bytes()).decode()


def sheets(b):
    for name, title, heads in (("FY3", "FY3: kuvakorjausluonnokset (ei vielä sivuilla)", ("ennen", "jälkeen")),
                               ("FY4", "FY4: kuvakorjausluonnokset (ei vielä sivuilla)", ("ennen", "jälkeen")),
                               ("VARJO", "FY4, luku ”%s”: kumpi tapa, A vai B?" % TITLES["fy4-14"], ("A: laskuvarjo vetää hyppääjää yläpinnasta", "B: ilma painaa alapintaan (nykyinen)"))):
        rows = []
        for key, lesson, sheet, place, *_ in ITEMS:
            if sheet != name: continue
            left, right = (("jalkeen", "ennen") if name == "VARJO" else ("ennen", "jalkeen"))
            rows.append(f"<h2>Luku ”{TITLES[lesson]}” ({lesson}). {html.escape(place)}</h2><div class=g>"
                        + "".join(f"<figure><figcaption>{h}</figcaption><img src='{data(HERE / 'kuvat' / f'{key}-{w}-1280.png')}'></figure>" for h, w in zip(heads, (left, right))) + "</div>")
        pg = b.new_page(viewport={"width": 1400, "height": 900})
        pg.set_content("<body style='font:18px/1.4 sans-serif;margin:24px;background:#fff'><style>.g{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:start}"
                       "figure{margin:0;text-align:center}img{max-width:100%;border:1px solid #ccc}figcaption{font-weight:bold;margin-bottom:6px}h2{font-size:21px;margin:30px 0 10px;border-top:2px solid #333;padding-top:10px}</style>"
                       f"<h1>{title}</h1>" + "".join(rows), wait_until="load")
        pg.screenshot(path=str(HERE / f"kontaktiarkki-{name}.png"), full_page=True); pg.close()


main()
