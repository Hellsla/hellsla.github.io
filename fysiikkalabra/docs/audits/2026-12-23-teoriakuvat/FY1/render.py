"""Writes the SVGs and the preview pages of FY1–FY3's draft figures, then capture.js takes the PNGs: `python render.py`."""
import html, importlib.util, pathlib, re
import json, subprocess, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[4]; BASE = pathlib.Path(__file__).resolve().parents[1]
CSS = (ROOT / "templates/site.css").resolve().as_uri(); K = (ROOT / "templates/vendor/katex").resolve().as_uri()

def page_html(body):
    return (f'<!DOCTYPE html><html lang="fi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<link rel="stylesheet" href="{K}/katex.min.css"><link rel="stylesheet" href="{CSS}"></head><body><main><article>{body}</article></main>'
            f'<script src="{K}/katex.min.js"></script><script src="{K}/contrib/auto-render.min.js"></script>'
            '<script>renderMathInElement(document.body,{delimiters:[{left:"$",right:"$",display:false}]});</script></body></html>')

CHECK = """() => { const out=[]; document.querySelectorAll('figure svg').forEach(s=>{ const sb=s.getBoundingClientRect();
 const bs=[...s.querySelectorAll('.fig-tex')].map(d=>{const k=[...d.querySelectorAll('.katex-html .base')].map(e=>e.getBoundingClientRect());
  return {t:d.querySelector('.katex-mathml annotation')?.textContent, l:Math.min(...k.map(r=>r.left)),r:Math.max(...k.map(r=>r.right)),t0:Math.min(...k.map(r=>r.top)),b:Math.max(...k.map(r=>r.bottom))}});
 const id=s.closest('figure').id;
 bs.forEach((a,i)=>{ if(a.l<sb.left-1||a.r>sb.right+1||a.t0<sb.top-1||a.b>sb.bottom+1) out.push(id+' outside '+a.t);
  bs.slice(i+1).forEach(c=>{ const x=Math.min(a.r,c.r)-Math.max(a.l,c.l), y=Math.min(a.b,c.b)-Math.max(a.t0,c.t0); if(x>1&&y>2) out.push(id+' overlap '+a.t+' | '+c.t+' '+x.toFixed(0)+'x'+y.toFixed(0))})})});
 return out; }"""

jobs = []
tmpdir = pathlib.Path(tempfile.mkdtemp())
for course in ("FY1", "FY2", "FY3"):
    d = BASE / course
    spec = importlib.util.spec_from_file_location("draw_" + course, d / "draw.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    figs = []
    for name, (fn, title, where, intro) in m.META.items():
        svg = fn(); (d / f"{name}.svg").write_text(svg + "\n"); figs.append((name, title, where, intro, svg))
    tmp = tmpdir / f"{course}.html"; tmp.write_text(page_html("".join(f'<figure id="{n}">{s}</figure>' for n, _, _, _, s in figs)))
    body = f"<h1>{course}: teoriakuvien luonnokset (ei vielä sivuilla)</h1>"
    fmt = lambda t: re.sub(r"`([^`]*)`", r"<code>\1</code>", html.escape(t, quote=False))
    for i, (name, title, where, intro, svg) in enumerate(figs, 1):
        alt = re.search(r'aria-label="([^"]*)"', svg).group(1)
        body += (f"<h2>{i}. {title}</h2><figure id='{name}'>{svg}</figure><p><strong>Paikka:</strong> {fmt(where)}</p>"
                 + (f"<p><strong>Johdantolause:</strong> {fmt(intro)}</p>" if intro else "<p><strong>Johdantolause:</strong> ei tarvita.</p>")
                 + f"<p><strong>Vaihtoteksti:</strong> {alt}</p>")
    sheet = tmpdir / f"{course}-sheet.html"; sheet.write_text(page_html(body))
    jobs.append({"course": course, "dir": str(d), "page": tmp.as_uri(), "sheet": sheet.as_uri(), "names": [f[0] for f in figs], "check": CHECK})
(tmpdir / "jobs.json").write_text(json.dumps(jobs))
subprocess.run(["node", str(pathlib.Path(__file__).parent / "capture.js"), str(tmpdir / "jobs.json")], check=True)
