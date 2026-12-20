"""cap.py <tag>  -> shots/<tag>/<state>-<w>.png (canvas), koko-<w>.png (#sim), en-390.png"""
import sys, pathlib
sys.path.insert(0, '/home/user/hellsla.github.io/fysiikkalabra/scripts')
from playwright.sync_api import sync_playwright
import _browser
tag = sys.argv[1]; only = sys.argv[2:] 
P = pathlib.Path('/home/user/hellsla.github.io/fysiikkalabra/preview'); OUT = pathlib.Path(__file__).parent / 'shots' / tag; OUT.mkdir(parents=True, exist_ok=True)
# state: (controls, stop condition JS on simState or None)
STATES = {
 'alku': (dict(tyyppi='kimmoisa', m1='0.4', m2='0.4', v1=0.6, v2=0), None),
 'kosketus': (dict(tyyppi='kimmoisa', m1='0.4', m2='0.4', v1=0.6, v2=0), 's.contact && s.w1 < 0.32'),
 'kimmoisa-jalkeen': (dict(tyyppi='kimmoisa', m1='0.6', m2='0.2', v1=0.8, v2=-0.4), 's.u1 !== null && !s.contact && s.x2 - s.x1 > 0.42'),
 'kimmoton-kosketus': (dict(tyyppi='kimmoton', m1='0.4', m2='0.6', v1=1.0, v2=-0.5), 's.contact && s.Esis > 0.03'),
 'kimmoton-jalkeen': (dict(tyyppi='kimmoton', m1='0.4', m2='0.6', v1=1.0, v2=-0.5), 's.u1 !== null && !s.contact && s.x2 - s.x1 > 0.36'),
 'tarra-jalkeen': (dict(tyyppi='tarra', m1='0.4', m2='0.2', v1=0.9, v2=0), 's.stuck && s.u1 !== null && s.t > s.tStop'),
 'rajahdys-alku': (dict(tyyppi='rajahdys', m1='0.2', m2='0.6', v1=0, v2=0), None),
 'rajahdys': (dict(tyyppi='rajahdys', m1='0.2', m2='0.6', v1=0, v2=0), 's.u1 !== null && s.x2 - s.x1 > 0.5'),
}
SET = """(c) => { const q = (s) => document.querySelector('#sim-root ' + s); const sels = document.querySelectorAll('#sim-root .controls select'), sl = document.querySelectorAll('#sim-root .controls input[type=range]');
  const set = (e, v) => { e.value = String(v); e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true})); };
  set(sels[0], c.tyyppi); set(sels[1], c.m1); set(sels[2], c.m2); set(sl[0], c.v1); set(sl[1], c.v2); set(sels[3], '0.4'); }"""
def run(pg, name, w):
    ctl, cond = STATES[name]
    pg.evaluate(SET, ctl); pg.wait_for_timeout(150)
    if cond:
        cond2 = cond.replace('s.t > s.tStop', 's.t > 1.9')
        pg.locator('#sim-root .controls button').first.click()
        pg.evaluate("""(cond) => new Promise((res) => { const f = new Function('s', 'return ' + cond); const b = document.querySelector('#sim-root .controls button');
          const tick = () => { const s = window.simState; if (!s.running && s.t > 0) return res(1); if (f(s)) { b.click(); return res(0); } requestAnimationFrame(tick); }; tick(); })""", cond2)
        pg.wait_for_timeout(250)
    pg.locator('#sim-root canvas').screenshot(path=str(OUT / f'{name}-{w}.png'))
with sync_playwright() as pw:
    b = _browser.launch(pw) if hasattr(_browser, 'launch') else None
    for w, h in ((360, 740), (390, 844), (1280, 900)):
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2)
        pg = ctx.new_page(); pg.goto((P / 'fy4-10.html').as_uri() + '?ratkaisut=1'); pg.wait_for_timeout(900)
        pg.evaluate("() => { const c = document.querySelector('#sim-root canvas'); window.scrollTo(0, c.getBoundingClientRect().top + window.scrollY - 150); }"); pg.wait_for_timeout(500)
        for name in STATES:
            if only and name not in only: continue
            run(pg, name, w); print(tag, name, w, pg.evaluate("JSON.stringify((({t,w1,w2,x1,x2,F,Esis,Ep})=>({t,w1,w2,x1,x2,F,Esis,Ep}))(window.simState))"), flush=True)
        if w in (360, 1280) and not only:
            run(pg, 'kosketus', w); pg.locator('#sim').first.screenshot(path=str(OUT / f'koko-{w}.png')); pg.evaluate("() => { const c = document.querySelector('#sim-root canvas'); window.scrollTo(0, c.getBoundingClientRect().top + window.scrollY - 150); }")
        ctx.close()
    if not only:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        pg = ctx.new_page(); pg.goto((P / 'en' / 'fy4-10.html').as_uri()); pg.wait_for_timeout(900)
        pg.evaluate("() => { const c = document.querySelector('#sim-root canvas'); window.scrollTo(0, c.getBoundingClientRect().top + window.scrollY - 150); }"); pg.wait_for_timeout(500)
        STATES['en-tmp'] = STATES['kimmoton-kosketus']; run(pg, 'en-tmp', 390); pg.locator('#sim').first.screenshot(path=str(OUT / 'en-390.png'))
    b.close()
