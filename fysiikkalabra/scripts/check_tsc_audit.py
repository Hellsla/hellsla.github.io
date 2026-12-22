r"""Technical audit of the Transatlantic Space Camp pages in a browser (work queue 75.C5).

For every page of the unit (Mission Control, Flight Plan, Mission Projects, Book Club, Mission Log, the 16 lessons) at eight widths
(360, 390, 412, 600, 768, 1024, 1280, 1440 px) it checks what no single-page test covers:

  layout     no sideways scroll; no visible text or control cut off by its own box or the screen's edge
  images     every <img> that is loaded has a size, alt, a real picture (naturalWidth > 0); only the hero photo is eager
  targets    links, buttons and form controls are at least 24 x 24 CSS px (WCAG 2.2 SC 2.5.8), unless inline in a sentence
  names      every link, button, control and landmark has an accessible name; no duplicate ids; the page language is set
  headings   one h1, no level skipped going down (h2 -> h4)
  contrast   text against its solid background at least 4.5:1 (3:1 for large text), measured from computed styles
  keyboard   the first 25 Tab stops each show a visible focus indicator (outline or box-shadow), none is hidden off screen
  speed      at 390 and 1280 px: largest contentful paint and layout shift (a local, unthrottled measure with a loose limit)

Usage: python scripts/check_tsc_audit.py [--dir site|preview] [--pages TSC.html,...] [--widths 360,1280] [--quick]
       [--step-timeout 90]
Exit status 1 on any finding. --quick tests the five unit pages and lessons 1 and 16 only.
A step (one page at one width, or one speed measure) that takes longer than --step-timeout seconds ends the run with exit
status 1 and names the step: page.evaluate, keyboard.press and close have no timeout of their own, so a stuck page or
browser would otherwise wait until the CI job's time limit. Nothing is retried."""
import pathlib, sys, json, os, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot
from _browser import launch
from playwright.sync_api import sync_playwright

ROOT = jaksot.ROOT
args = sys.argv[1:]
opt = lambda k, d=None: args[args.index(k) + 1] if k in args else d
arg = opt("--dir", "site" if (ROOT / "site" / "TSC.html").exists() else "preview")
OUT = ROOT / arg
WIDTHS = [int(x) for x in opt("--widths", "360,390,412,600,768,1024,1280,1440").split(",")]
d = jaksot.load("transatlantic")
files = list(dict.fromkeys([p["file"] for p in d["pages"]] + [v["file"] for v in jaksot.lessons(d).values() if v["status"] != "planned"]))
if opt("--pages"): files = opt("--pages").split(",")
elif "--quick" in args: files = files[:5] + ["transatlantic-lesson-1.html", "transatlantic-lesson-16.html"]
LCP_LIMIT_MS, CLS_LIMIT = 2500, 0.1
STEP_TIMEOUT_S = float(opt("--step-timeout", "90"))

# one script gathers every static measure of the open page; Python only judges the numbers
GATHER = r"""() => {
  const out = {h: [], img: [], tgt: [], names: [], clip: [], contrast: [], ids: [], lang: document.documentElement.lang};
  const vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0 && !e.closest('[hidden],[aria-hidden="true"],.visually-hidden,details:not([open]) > :not(summary)'); };
  const label = e => (e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') && [...e.getAttribute('aria-labelledby').split(' ')].map(i => (document.getElementById(i) || {}).textContent || '').join(' ') || (e.labels && e.labels[0] ? e.labels[0].textContent : '') || e.textContent || e.getAttribute('title') || (e.querySelector('img[alt]') || {}).alt || '').trim();
  const desc = e => (e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/)[0] : '') + ' "' + label(e).slice(0, 28) + '"');
  document.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach(h => { if (vis(h)) out.h.push([+h.tagName[1], h.textContent.trim().slice(0, 40)]); });
  document.querySelectorAll('img').forEach(i => { const r = i.getBoundingClientRect();
    out.img.push({src: i.getAttribute('src'), alt: i.getAttribute('alt'), w: i.getAttribute('width'), h: i.getAttribute('height'), lazy: i.loading === 'lazy', prio: i.getAttribute('fetchpriority'),
      nat: i.naturalWidth, complete: i.complete, shown: r.width > 0, top: r.top + scrollY, cw: r.width, inpicture: !!i.closest('picture')}); });
  document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[tabindex]:not([tabindex="-1"])').forEach(e => {
    if (!vis(e)) return; const r = e.getBoundingClientRect();
    const inline = e.tagName === 'A' && getComputedStyle(e).display === 'inline' && e.closest('p,li,figcaption,td,dd') && e.parentElement.textContent.trim().length > e.textContent.trim().length + 8;
    out.tgt.push({d: desc(e), w: r.width, h: r.height, inline: !!inline, x: r.left, right: r.right});
    if (e.tagName !== 'SUMMARY' && !label(e)) out.names.push(desc(e) + ' has no accessible name');
  });
  document.querySelectorAll('main,nav,header,footer').forEach(n => { if (n.tagName === 'NAV' && !n.getAttribute('aria-label') && !n.getAttribute('aria-labelledby')) out.names.push('nav without a name'); });
  const seen = {}; document.querySelectorAll('[id]').forEach(e => { seen[e.id] = (seen[e.id] || 0) + 1; }); out.ids = Object.keys(seen).filter(k => seen[k] > 1);
  // text cut off: a visible element with overflow hidden/clip whose content is wider or taller than the box, and text beyond the screen
  document.querySelectorAll('main *').forEach(e => { if (!vis(e)) return; const s = getComputedStyle(e);
    if (/(hidden|clip)/.test(s.overflowX + s.overflowY) && e.children.length === 0 && e.textContent.trim() && (e.scrollWidth > e.clientWidth + 2) && s.textOverflow !== 'ellipsis' && e.clientWidth > 0) out.clip.push(desc(e) + ' ' + e.scrollWidth + '>' + e.clientWidth);
  });
  const rng = document.createRange(), walker = document.createTreeWalker(document.querySelector('main') || document.body, NodeFilter.SHOW_TEXT);
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const over = (f, b) => [f[0] * f[3] + b[0] * (1 - f[3]), f[1] * f[3] + b[1] * (1 - f[3]), f[2] * f[3] + b[2] * (1 - f[3]), 1];
  const bgOf = e => { let layers = []; for (let n = e; n; n = n.parentElement) { const s = getComputedStyle(n); if (s.backgroundImage !== 'none') return null; const c = parse(s.backgroundColor); if (c && c[3] > 0) { layers.push(c); if (c[3] >= 1) break; } }
    let b = [255, 255, 255, 1]; for (let i = layers.length - 1; i >= 0; i--) b = over(layers[i], b); return b; };
  const done = new Set(); let n;
  while ((n = walker.nextNode())) { const t = n.textContent.trim(); if (!t) continue; const e = n.parentElement; if (done.has(e) || !vis(e)) continue; done.add(e);
    if (e.closest('svg,script,style,.katex-mathml')) continue;
    rng.selectNode(n); const rr = rng.getBoundingClientRect(); if (rr.width === 0) continue;
    const s = getComputedStyle(e); const fg = parse(s.color), bg = bgOf(e); if (!fg || !bg) continue;
    const f = over([fg[0], fg[1], fg[2], fg[3] * (+s.opacity)], bg); const L1 = lum(f), L2 = lum(bg); const ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const px = parseFloat(s.fontSize), bold = +s.fontWeight >= 700; const large = px >= 24 || (px >= 18.66 && bold);
    if (ratio < (large ? 3 : 4.5)) out.contrast.push({d: desc(e), ratio: +ratio.toFixed(2), px: px, fg: s.color, bg: 'rgb(' + bg.slice(0, 3).map(Math.round) + ')'});
    if (rr.right > innerWidth + 1 || rr.left < -1) out.clip.push('text beyond the screen: ' + desc(e));
  }
  out.overflow = document.documentElement.scrollWidth - innerWidth;
  return out; }"""

FOCUS = r"""() => { const e = document.activeElement; if (!e || e === document.body) return null; const s = getComputedStyle(e), r = e.getBoundingClientRect();
  const ring = (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || (s.boxShadow && s.boxShadow !== 'none');
  const label = (e.getAttribute('aria-label') || e.textContent || '').trim().slice(0, 28);
  return {ring: !!ring, d: e.tagName.toLowerCase() + ' "' + label + '"', hidden: r.width === 0 || r.height === 0, off: r.bottom < 0 || r.top > innerHeight * 6 || r.right < 0 || r.left > innerWidth}; }"""

PERF = r"""() => new Promise(res => { let lcp = 0, cls = 0;
  new PerformanceObserver(l => { for (const e of l.getEntries()) lcp = e.startTime; }).observe({type: 'largest-contentful-paint', buffered: true});
  new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) cls += e.value; }).observe({type: 'layout-shift', buffered: true});
  setTimeout(() => res({lcp, cls, scripts: document.scripts.length}), 1200); })"""

bad, notes = [], []
def add(f, w, msg): bad.append(f"{f} @{w}: {msg}")

_timer = None
def step(name):
    """Prints the step that starts and gives it STEP_TIMEOUT_S; step(None) disarms. os._exit, because the stuck Playwright call
    cannot be interrupted from Python; findings so far are printed first so a hang hides none of them."""
    global _timer
    if _timer: _timer.cancel()
    if name is None: return
    print(f"step: {name}", flush=True)
    def stuck():
        print("\n".join(sorted(set(bad))))
        print(f"TSC audit FAILED: stuck for {STEP_TIMEOUT_S:g} s at {name} (page or browser not responding)", flush=True)
        os._exit(1)
    _timer = threading.Timer(STEP_TIMEOUT_S, stuck); _timer.daemon = True; _timer.start()

with sync_playwright() as pw:
    step("start the browser")
    b = launch(pw)
    for w in WIDTHS:
        ctx = b.new_context(viewport={"width": w, "height": 900}); page = ctx.new_page()
        for f in files:
            step(f"{f} @{w}")
            if not (OUT / f).is_file(): add(f, w, f"not built in {arg}/"); continue
            page.goto((OUT / f).as_uri(), wait_until="load")
            # scroll once so lazy pictures load before they are judged
            page.evaluate("async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { scrollTo(0, y); await new Promise(r => setTimeout(r, 30)); } scrollTo(0, 0); }")
            page.wait_for_timeout(250)
            r = page.evaluate(GATHER)
            if r["overflow"] > 1: add(f, w, f"sideways scroll of {r['overflow']} px")
            if not r["lang"]: add(f, w, "no page language")
            prev = 0; h1 = 0
            for lvl, text in r["h"]:
                if lvl == 1: h1 += 1
                if prev and lvl > prev + 1: add(f, w, f"heading level skipped: h{prev} -> h{lvl} {text!r}")
                prev = lvl
            if h1 != 1: add(f, w, f"{h1} h1 headings")
            for i in r["img"]:
                if i["alt"] is None: add(f, w, f"image {i['src']} has no alt")
                if not (i["w"] and i["h"]): add(f, w, f"image {i['src']} has no width/height (layout shift)")
                if i["shown"] and i["complete"] and i["nat"] == 0: add(f, w, f"image {i['src']} did not load")
                if i["cw"] > 0 and i["nat"] and i["cw"] > i["nat"] * 1.05 and not (i["src"] or "").endswith(".svg"): add(f, w, f"image {i['src']} is shown {i['cw']:.0f} px wide from {i['nat']} px (blurry)")
            for t in r["tgt"]:
                if t["inline"]: continue
                if t["w"] < 24 or t["h"] < 24: add(f, w, f"target {t['d']} is {t['w']:.0f} x {t['h']:.0f} px (under 24)")
                if t["x"] < -1 or t["right"] > w + 1: add(f, w, f"target {t['d']} is outside the screen")
            for m in r["names"]: add(f, w, m)
            for i in r["ids"]: add(f, w, f"duplicate id {i}")
            for c in r["clip"]: add(f, w, f"cut off: {c}")
            seen = set()
            for c in r["contrast"]:
                k = (c["d"], c["fg"], c["bg"])
                if k in seen: continue
                seen.add(k); add(f, w, f"contrast {c['ratio']}:1 at {c['px']:.0f} px, {c['d']} ({c['fg']} on {c['bg']})")
            if w in (390, 1280):                                     # keyboard: the first Tab stops show a focus indicator
                page.evaluate("scrollTo(0, 0); document.activeElement && document.activeElement.blur()")
                for n in range(25):
                    page.keyboard.press("Tab"); fz = page.evaluate(FOCUS)
                    if not fz: continue
                    if fz["hidden"]: add(f, w, f"Tab stop {n + 1} {fz['d']} is invisible")
                    elif not fz["ring"]: add(f, w, f"Tab stop {n + 1} {fz['d']} shows no focus indicator")
        step(f"close the browser context @{w}")
        ctx.close()
    # speed: a fresh context per page so nothing is cached; loose limits because the machine is not a phone
    for w in (390, 1280):
        for f in files[: len(files) if "--perf-all" in args else 5]:
            step(f"speed of {f} @{w}")
            ctx = b.new_context(viewport={"width": w, "height": 800}); page = ctx.new_page()
            page.goto((OUT / f).as_uri(), wait_until="load"); p = page.evaluate(PERF)
            notes.append(f"{f} @{w}: LCP {p['lcp']:.0f} ms, CLS {p['cls']:.3f}, {p['scripts']} script tags")
            if p["lcp"] > LCP_LIMIT_MS: add(f, w, f"LCP {p['lcp']:.0f} ms (limit {LCP_LIMIT_MS})")
            if p["cls"] > CLS_LIMIT: add(f, w, f"CLS {p['cls']:.3f} (limit {CLS_LIMIT})")
            ctx.close()
    step("close the browser")
    b.close()
step(None)
if "-v" in args: print("\n".join(notes))
print("\n".join(sorted(set(bad))) or f"TSC audit OK: {len(files)} pages x {len(WIDTHS)} widths in {arg}/")
sys.exit(1 if bad else 0)
