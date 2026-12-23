"""The simulations on a phone (work queue 53.2; plan docs/audits/2026-12-05-sim-auditointi-toteutus-suunnitelma.md §3).

  python scripts/sim_mobile.py                       every page with a simulation (preview/, else site/), Finnish
  python scripts/sim_mobile.py fy6-6 fy4-13          the named pages
  python scripts/sim_mobile.py --langs fi,en,fi-easy --out docs/audits/<folder>    also mittaus.tsv and koonti.md
  python scripts/sim_mobile.py --canvas-hash h.json  M4: a hash of each picture at 1280×800 (compare two builds)

At 360×740 and 390×844, per page:
  M1  the picture's height at most 45 % of the window under the stage bar (templates/lesson.js STICK_SHARE);
  M2  each control the experiment varies (inquiry.json "vary"; without an experiment every control of the card),
      scrolled into view at the bottom of the window: the picture, that control and the readout's main row (its first
      bold text) are all whole in the window, none under the picture;
  M3  no horizontal scroll; every text of the picture (canvas and KaTeX labels) at least 11 px; every control at
      least 40 px in both directions.
Reports, never fails (exit 0) until work queue 53.8; --strict exits 1 when a page has a problem."""
import argparse, hashlib, json, os, pathlib, re, sys
from multiprocessing import Pool
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from _browser import launch
from courses import ROOT

SIZES = ((360, 740), (390, 844))
SHARE, MIN_TEXT, MIN_TOUCH = 0.45, 11, 40
# pages whose simulations wait for a student test before any work (work queue 53): listed apart
WAITING = {"fy5-1", "fy5-3", "fy2-4", "fy3-5", "fy3-9", "fy4-10", "fy8-7", "fy8-14"}

# the smallest text drawn on a canvas, in CSS px (font size × the transform × the canvas's shown width / backing width)
HOOK_JS = """(() => {
  window.__flSmall = [];
  const P = CanvasRenderingContext2D.prototype;
  for (const fn of ['fillText', 'strokeText']) {
    const own = P[fn];
    P[fn] = function (s, ...r) {
      const c = this.canvas, m = /([\\d.]+)px/.exec(this.font);
      if (m && c.isConnected && c.width && String(s).trim()) {
        const t = this.getTransform(), px = parseFloat(m[1]) * Math.hypot(t.a, t.b) * c.getBoundingClientRect().width / c.width;
        if (px > 0 && c.closest('#sim-root') && window.__flSmall.length < 4000) window.__flSmall.push([px, String(s).slice(0, 24)]);
      }
      return own.call(this, s, ...r);
    };
  }
})();"""

FACTS_JS = """() => {
  const root = document.getElementById('sim-root'), bar = document.querySelector('nav.toc');
  const box = root.querySelector(':scope > .sim-canvas') || root.querySelector('canvas');
  const cv = box && (box.matches('canvas') ? box : box.querySelector('canvas') || box);
  const seen = (e) => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden'; };
  const text = (e) => (window.simText ? window.simText(e) : e.textContent);
  const name = (e) => (e.getAttribute('aria-label') || text(e.closest('label') || e) || e.type || e.tagName).trim().replace(/\\s+/g, ' ').slice(0, 30);
  const small = [];
  for (const e of root.querySelectorAll('button, select, input, [role="button"]')) {
    if (!seen(e) || e.type === 'hidden') continue;
    const t = (e.type === 'checkbox' || e.type === 'radio') && e.closest('label') ? e.closest('label') : e, r = t.getBoundingClientRect();
    if (r.width < %(touch)s - 0.5 || r.height < %(touch)s - 0.5) small.push(`${name(e)} ${Math.round(r.width)}×${Math.round(r.height)}`);
  }
  const texts = (window.__flSmall || []).concat([...root.querySelectorAll('.sim-tex')].filter(seen).map((e) => [parseFloat(getComputedStyle(e).fontSize), String(e.__s || e.textContent || '').trim().slice(0, 24)]));
  texts.sort((a, b) => a[0] - b[0]);
  return {
    h: cv ? cv.getBoundingClientRect().height : 0, room: innerHeight - (bar ? bar.getBoundingClientRect().height : 0),
    stick: !!(cv && cv.closest('.sim-stick')), scroll: document.scrollingElement.scrollWidth - innerWidth,
    text: texts.length ? texts[0] : null, small,
  };
}""" % {"touch": MIN_TOUCH}

# M2: for each control, scroll it to the bottom of the window and look whether picture, readout row and control show
M2_JS = """async (vary) => {
  const root = document.getElementById('sim-root'), bar = document.querySelector('nav.toc');
  const box = root.querySelector(':scope > .sim-canvas') || root.querySelector('canvas');
  if (!box) return [];
  const frames = () => new Promise((f) => requestAnimationFrame(() => requestAnimationFrame(f)));
  const seen = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const param = (n) => { const p = window.simAdapter && window.simAdapter.params && window.simAdapter.params[n];
    if (p && p.input) return typeof p.input === 'string' ? document.querySelector(p.input) : p.input;
    try { return document.querySelector(n); } catch (e) { return null; } };
  let list = vary.map(param).filter((e) => e && e.nodeType === 1 && seen(e));
  if (!list.length) list = [...root.querySelectorAll('button, select, input')].filter((e) => seen(e) && e.type !== 'hidden' && !e.disabled && !e.matches('.sim-expand, .sim-panel-swap'));
  const bad = [];
  for (const el of list) {
    const ro = root.querySelector('.readout'), main = ro && (ro.querySelector('b, strong') || ro);
    const mainBottom = () => { const r = main.getBoundingClientRect(); return Math.min(r.bottom, r.top + 2 * (parseFloat(getComputedStyle(main).lineHeight) || 24)); };
    el.scrollIntoView({block: 'end', behavior: 'instant'}); await frames();
    // the readout may stand under the controls: the lower of the two goes to the bottom of the window
    if (main && mainBottom() > innerHeight) { window.scrollBy({top: mainBottom() - innerHeight, behavior: 'instant'}); await frames(); }
    const top = bar ? Math.max(0, bar.getBoundingClientRect().bottom) : 0;
    const pic = box.getBoundingClientRect(), c = el.getBoundingClientRect(), stuck = getComputedStyle(box).position === 'sticky';
    const picOk = pic.top >= top - 1.5 && pic.bottom <= innerHeight + 1;
    const under = (r) => r.top >= (stuck && picOk ? pic.bottom - 1 : top - 1) && r.bottom <= innerHeight + 1;
    let why = '';
    if (!picOk) why = 'kuva ei näy kokonaan';
    else if (!under(c)) why = 'säädin jää kuvan alle';
    else if (main && !under({top: main.getBoundingClientRect().top, bottom: mainBottom()})) why = 'lukemarivi ja säädin eivät mahdu samaan näkymään kuvan alle';
    if (why) bad.push([(el.getAttribute('aria-label') || (window.simText ? window.simText(el.closest('label') || el) : el.textContent) || el.tagName).trim().replace(/\\s+/g, ' ').slice(0, 30), why]);
  }
  window.scrollTo({top: 0, behavior: 'instant'});
  return bad;
}"""


def open_page(b, path, w, h):
    pg = b.new_page(viewport={"width": w, "height": h})
    pg.add_init_script(HOOK_JS)
    pg.goto(pathlib.Path(path).resolve().as_uri())
    pg.evaluate("document.getElementById('sim') && document.getElementById('sim').scrollIntoView()")   # sim-embed draws a picture in view
    try: pg.wait_for_function("window.simState !== undefined", timeout=8000)
    except Exception: pass
    pg.wait_for_timeout(500)          # fonts, KaTeX labels and lesson.js's sim-fits
    return pg


def measure_page(b, path, w, h, vary):
    """{share, stick, text, problems[]} of one page at one window size. vary: simAdapter parameter names (or selectors)."""
    pg = open_page(b, path, w, h)
    try:
        f = pg.evaluate(FACTS_JS)
        m2 = pg.evaluate(M2_JS, list(vary))
    finally:
        pg.close()
    share = f["h"] / f["room"] if f["room"] else 0
    out = []
    if share > SHARE + 0.0005: out.append(f"M1: kuva {round(f['h'])} px, {round(100 * share)} % ikkunasta vaihepalkin alla")
    if m2:
        by = {}
        for who, why in m2: by.setdefault(why, []).append(who)
        for why, who in by.items():
            out.append(f"M2: {why} ({'kokeen säädin' if vary else 'säädin'}: {who[0]}{f' +{len(who) - 1}' if len(who) > 1 else ''})")
    if f["scroll"] > 1: out.append(f"M3: vaakavieritys {round(f['scroll'])} px")
    if f["text"] and f["text"][0] < MIN_TEXT - 0.05: out.append(f"M3: kuvan teksti {f['text'][0]:.1f} px (\"{f['text'][1]}\")")
    if f["small"]: out.append(f"M3: kosketuskohde alle {MIN_TOUCH} px: {f['small'][0]}" + (f" +{len(f['small']) - 1}" if len(f["small"]) > 1 else ""))
    return {"share": share, "height": round(f["h"]), "stick": f["stick"], "text": f["text"][0] if f["text"] else None, "problems": out}


def vary_of(lid):
    """The parameters the page's experiments vary (inquiry.json), [] without one."""
    found = []

    def walk(x):
        if isinstance(x, dict):
            if x.get("type") == "experiment" and x.get("vary"):
                v = x["vary"]
                found.extend(v if isinstance(v, list) else [v])
            for y in x.values(): walk(y)
        elif isinstance(x, list):
            for y in x: walk(y)

    for f in (ROOT / "content/fi").glob(f"*/{lid}/inquiry.json"):
        walk(json.loads(f.read_text()))
    return list(dict.fromkeys(found))


def pages(out, only, langs):
    """[(language, page id, file)] of the built pages that have a simulation."""
    found = []
    for lang in langs:
        d = out if lang == "fi" else out / lang
        for f in sorted(d.glob("*.html")):
            if only and f.stem not in only: continue
            if 'id="sim-root"' in f.read_text(errors="replace"): found.append((lang, f.stem, f))
    return found


def course(lid):
    m = re.match(r"(fy\d+)(?:-|$)", lid)
    return m.group(1).upper() if m else "muut sivut"


_PW = _BROWSER = None


def _browser():
    global _PW, _BROWSER
    if _BROWSER is None:
        _PW = sync_playwright().start()
        _BROWSER = launch(_PW)
    return _BROWSER


def _job(job):
    lang, lid, f, w, h, vary = job
    try:
        r = measure_page(_browser(), f, w, h, vary)
    except Exception as e:
        r = {"share": 0, "height": 0, "stick": False, "text": None, "problems": [f"mittaus epäonnistui: {str(e).splitlines()[0][:120]}"]}
    return dict(r, lang=lang, page=lid, size=f"{w}×{h}")


def _hash(job):
    lang, lid, f = job
    pg = open_page(_browser(), f, 1280, 800)
    try:
        data = pg.evaluate("(() => { const c = document.querySelector('#sim-root canvas'); return c ? c.toDataURL() : ''; })()")
    finally:
        pg.close()
    return f"{lang}/{lid}", hashlib.sha256(data.encode()).hexdigest()


def key(lid):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", lid)]


def summary(rows, total):
    """koonti.md: per course the pages with a problem; one line per page, its problems of every size and language."""
    by = {}
    for r in rows:
        for p in r["problems"]:
            by.setdefault(r["page"], {}).setdefault(p, []).append(f"{r['lang']} {r['size'].split('×')[0]}")
    lines = ["# Simulaatiot puhelimella: jäljellä olevat ongelmat", "",
             f"`scripts/sim_mobile.py`, {total} sivua, joissa on simulaatio; ongelmia {len(by)} sivulla. Mittarit M1–M3: "
             "suunnitelman §3. Suluissa kieli ja leveys, joilla ongelma näkyy (ensimmäisen mittauksen luvut). "
             "Raportti ei kaada CI:tä (53.8).", "", "| kurssi | sivuja ongelmin | M1 | M2 | M3 |", "|---|---|---|---|---|"]
    courses = sorted({course(p) for p in by}, key=key)
    for c in courses:
        ps = [p for p in by if course(p) == c]
        lines.append(f"| {c} | {len(ps)} | " + " | ".join(str(sum(any(m.startswith(n) for m in by[p]) for p in ps)) for n in ("M1", "M2", "M3")) + " |")
    for c in courses:
        lines += ["", f"## {c}", ""]
        for p in sorted((p for p in by if course(p) == c), key=key):
            lines.append(f"- **{p}**" + (" (odottaa opiskelijatestiä, ei työtä)" if p in WAITING else ""))
            kinds = {}                                        # one row per kind of problem, whatever its numbers
            for msg, where in by[p].items():
                k = re.sub(r"\d+([.,]\d+)?", "#", msg.split(" (")[0])
                kinds.setdefault(k, [msg, []])[1].extend(where)
            for msg, where in kinds.values():
                lines.append(f"  - {msg} ({', '.join(dict.fromkeys(where))})")
    return "\n".join(lines) + "\n"


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("pages", nargs="*")
    a.add_argument("--langs", default="fi")
    a.add_argument("--jobs", type=int, default=os.cpu_count() or 2)
    a.add_argument("--out", help="folder for mittaus.tsv and koonti.md")
    a.add_argument("--canvas-hash", help="M4: write a hash of every picture at 1280×800 and nothing else")
    a.add_argument("--strict", action="store_true", help="exit 1 when a page has a problem (work queue 53.8)")
    args = a.parse_args()
    root = ROOT / "preview" if (ROOT / "preview" / "index.html").exists() else ROOT / "site"
    found = pages(root, set(args.pages), args.langs.split(","))
    if not found: sys.exit(f"no page with a simulation in {root} (build first: python scripts/build.py --all)")
    if args.canvas_hash:
        with Pool(args.jobs) as pool: got = dict(pool.map(_hash, found, chunksize=1))
        pathlib.Path(args.canvas_hash).write_text(json.dumps(got, indent=0, sort_keys=True))
        print(f"{len(got)} pictures hashed -> {args.canvas_hash}")
        return 0
    jobs = [(lang, lid, str(f), w, h, vary_of(lid)) for lang, lid, f in found for w, h in SIZES]
    with Pool(args.jobs) as pool: rows = pool.map(_job, jobs, chunksize=1)
    rows.sort(key=lambda r: (key(r["page"]), r["lang"], r["size"]))
    bad = sorted({r["page"] for r in rows if r["problems"]}, key=key)
    for r in rows:
        for p in r["problems"]: print(f"{r['lang']:7} {r['page']:24} {r['size']:8} {p}")
    total = len({r["page"] for r in rows})
    print(f"{len(rows)} measurements of {total} pages; a problem on {len(bad)} pages (report only)")
    if args.out:
        out = pathlib.Path(args.out); out.mkdir(parents=True, exist_ok=True)
        head = "sivu\tkieli\tikkuna\tkuva_px\tkuvan_osuus\tsim_stick\tpienin_teksti_px\tongelmat"
        body = [f"{r['page']}\t{r['lang']}\t{r['size']}\t{r['height']}\t{r['share']:.2f}\t{int(r['stick'])}\t"
                f"{'' if r['text'] is None else format(r['text'], '.1f')}\t{' | '.join(r['problems'])}" for r in rows]
        (out / "mittaus.tsv").write_text("\n".join([head] + body) + "\n")
        (out / "koonti.md").write_text(summary(rows, total))
    return 1 if args.strict and bad else 0


if __name__ == "__main__":
    sys.exit(main())
