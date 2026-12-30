"""Kokoaa OPETTAJALLE.md:n ja kuvat/ (yksi valmis esimerkkikortti per pohja, suomeksi, 360 px).
Aja fysiikkalabra/-kansiossa sen jälkeen, kun preview/FY7-rutiinit.html on rakennettu."""
import re, json, pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).parent
BASE = pathlib.Path("preview")
IDS = ["hiukkasvoima", "kiertoaika", "magneettivuo", "rajakulma", "kalvo", "brewster", "malus"]
TXT = """c => { const k = e => { const x = e.cloneNode(true);
    x.querySelectorAll('.katex').forEach(m => { const a = m.querySelector('annotation'); m.replaceWith('$' + (a ? a.textContent : m.textContent) + '$'); });
    return x.textContent.replace(/\\s+/g, ' ').trim(); };
  const host = c.querySelector('.rutiini-tehtava').cloneNode(true);
  host.querySelectorAll('form, details, button, output, img, figure, .rutiini-laskuri, [data-state]').forEach(e => e.remove());
  const d = c.querySelector('details'), vast = d ? [...d.querySelectorAll('p, li, div')].map(k).find(s => /^Vastaus\\./.test(s)) : null;
  return { nimi: c.querySelector('h2, h3').textContent, kysymys: [...host.children].map(k).filter(Boolean).join(' ') || k(host), vastaus: vast || '' }; }"""
page = BASE / "FY7-rutiinit.html"
html = page.read_text()
m = re.search(r'(rutiini-data" type="application/json">)(.*?)(</script>)', html, re.S)
d = json.loads(m.group(2))
for c in d["cards"]:
    for n, v in enumerate(c["varianttia"]): v["paino"] = 1 if n == 0 else 0
tmp = page.with_name("_op.html")
tmp.write_text(html[:m.start(2)] + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + html[m.end(2):])
(HERE / "kuvat").mkdir(exist_ok=True)
out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    pg = b.new_page(viewport={"width": 360, "height": 900}, device_scale_factor=1.5)
    pg.goto(tmp.resolve().as_uri()); pg.wait_for_timeout(1500)
    for c in pg.query_selector_all(".rutiini-kortti"):
        if c.get_attribute("data-id")[6:] not in IDS: continue
        f = c.query_selector("form")
        ans = f.get_attribute("data-answer")
        radio = c.query_selector(f'form input[type=radio][value="{ans}"]')
        if radio: radio.check()
        else: c.query_selector("form input:not([type=radio])").fill(ans.replace(".", ","))
        c.query_selector("form button").click()
        for x in c.query_selector_all("details"): x.evaluate("e => e.open = true")
    pg.wait_for_timeout(1500)
    for c in pg.query_selector_all(".rutiini-kortti"):
        cid = c.get_attribute("data-id")
        if cid[6:] not in IDS: continue
        c.screenshot(path=str(HERE / "kuvat" / f"{cid}.png"))
        state = c.evaluate("c => (c.querySelector('[data-state]')||{}).dataset?.state || ''")
        out[cid] = {**c.evaluate(TXT), "state": state}
    b.close()
tmp.unlink()
for k, v in out.items(): print(k, v["state"], v["vastaus"][:80])
head = (HERE / "opettajalle-alku-2.md").read_text()
body = []
for n, i in enumerate(IDS, 13):
    cid = f"fy7-r-{i}"
    if cid not in out: print("PUUTTUU", cid); continue
    v = out[cid]
    body.append(f"## {n}. {v['nimi']} (`{cid}`)\n\n**Tehtävä.** {re.sub(r'\.(?=[A-ZÄÖÅ])', '. ', v['kysymys'])}\n\n**Vastaus.** {v['vastaus'].removeprefix('Vastaus.').strip()}\n\n![{v['nimi']}](kuvat/{cid}.png)\n")
(HERE / "OPETTAJALLE-2.md").write_text(head + "\n" + "\n".join(body))
