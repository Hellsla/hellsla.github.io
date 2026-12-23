"""Writes FY*/TEKSTIT.md (place, lead sentence, alt text, labels) from each course's draw.py: `python texts.py`."""
import importlib.util, pathlib, re
BASE = pathlib.Path(__file__).resolve().parents[1]
for course in ("FY1", "FY2", "FY3"):
    spec = importlib.util.spec_from_file_location("draw_" + course, BASE / course / "draw.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out = [f"# {course}: teoriakuvien luonnokset (odottavat opettajan hyväksyntää, ei sivuilla)\n",
           f"Kontaktiarkki: `arkki-{course}.png`. Kaappaukset: `<nimi>-360.png` ja `<nimi>-1280.png`.\n"]
    for i, (name, (fn, title, where, intro)) in enumerate(m.META.items(), 1):
        svg = fn()
        labels = [t.replace("$", "") for t in re.findall(r'class="fig-tex"[^>]*>(?:<span[^>]*>)?\$(.*?)\$(?:</span>)?</div>', svg)]
        out.append(f"## {i}. {title} (`{name}`)\n\n**Paikka:** {where}\n\n**Johdantolause:** {intro or 'ei tarvita.'}\n\n"
                   f"**Vaihtoteksti:** {re.search('aria-label=\"([^\"]*)\"', svg).group(1)}\n\n"
                   f"**Nimiöt:** " + " · ".join(f"${t}$" for t in dict.fromkeys(labels)) + "\n")
    (BASE / course / "TEKSTIT.md").write_text("\n".join(out))
