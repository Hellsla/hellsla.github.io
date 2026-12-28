"""Pictures of the model slide deck of TSC Lesson 2 (work queue 120): the lesson page's own drawings from the unit's kuvat/
and its NASA photograph, read as they are, and one new drawing: the page's comparison table (block "compare") as bars."""
import base64, html, json, pathlib, re

UNIT = pathlib.Path(__file__).resolve().parents[2]
LESSON = {b["id"]: b for b in json.loads((UNIT / "lessons/lesson-02.json").read_text(encoding="utf-8"))["blocks"] if "id" in b}


def page(block):
    """A drawing of the lesson page with the page's own alternative text."""
    def draw():
        svg = (UNIT / "kuvat" / LESSON[block]["file"]).read_text(encoding="utf-8")
        svg = re.sub(r"<title>.*?</title>", "", svg, flags=re.S).strip()
        return re.sub(r'<svg([^>]*?) role="presentation"', lambda m: f'<svg{m[1]} role="img" aria-label="{html.escape(LESSON[block]["alt"])}"', svg, count=1)
    return draw


def orientale():
    b = LESSON["moon-photo"]
    data = base64.b64encode((UNIT / "kuvat" / b["file"]).read_bytes()).decode()
    return (f'<svg viewBox="0 0 {b["width"]} {b["height"]}" role="img" aria-label="{html.escape(b["alt"])}">'
            f'<image href="data:image/webp;base64,{data}" x="0" y="0" width="{b["width"]}" height="{b["height"]}"/></svg>')


# where a long cell of the table turns to a second line: before these words (the slide's type is too large to wrap by itself)
BREAKS = (" $21", " (a vacuum)", " $0.16", " to $117", " (all sources)", " at the surface", " (sunrise")


def lines(s):
    for b in BREAKS:
        cut = s.find(b)
        if cut >= 0: return [s[:cut], s[cut + 1:]]
    return [s]


def compare():
    """The rows of the page's comparison table, the same words and values; a bar where the page draws one ("rel")."""
    t = LESSON["compare"]
    colours = ("#2f74b5", "#7b8087", "#c96a3a")
    W, left, col, row = 1500, 360, 380, 108
    out = []
    def tex(x, y, w, s, size=30, h=72):
        parts = lines(s)
        top = y + (h - 36 * len(parts)) / 2
        for i, part in enumerate(parts):
            out.append(f'<foreignObject x="{x}" y="{top + 36 * i:.0f}" width="{w - 20}" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
                       f'style="font-size:{size}px;line-height:36px;white-space:nowrap">{html.escape(part, quote=False)}</div></foreignObject>')
    for i, name in enumerate(t["head"]): tex(left + i * col, 0, col, rf"$\textbf{{{name}}}$", 34, 46)
    y = 54
    for r in t["rows"]:
        tex(0, y, left, r["label"])
        for i, c in enumerate(r["cells"]):
            text, rel = (c["t"], c.get("rel")) if isinstance(c, dict) else (c, None)
            tex(left + i * col, y, col, text)
            if rel is not None:
                out.append(f'<rect x="{left + i * col}" y="{y + 78}" width="{max(3, rel * 300):.0f}" height="14" rx="3" fill="{colours[i]}"/>')
        y += row
        out.append(f'<line x1="0" y1="{y - 5}" x2="{W}" y2="{y - 5}" stroke="#d8d0bc" stroke-width="2"/>')
    label = "Table comparing Earth, the Moon and Mars: " + ", ".join(r["label"].lower() for r in t["rows"]) + "."
    return f'<svg viewBox="0 0 {W} {y}" role="img" aria-label="{html.escape(label)}">{"".join(out)}</svg>'


FIGURES = {"worlds": page("worlds"), "weight": page("fig-weight"), "dome": page("fig-pressure"), "heat": page("fig-heat"),
           "cooling": page("fig-cooling"), "orientale": orientale, "compare": compare}
