"""The script tag that loads a lesson page's simulation later (work queue 117.6, UX-14): templates/sim-load.js inline, with
the simulation's files in data-sim, in the order they run."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def rebase(html, up):
    """A page of another language lives one folder down (build.py rebase): the files in data-sim move with it."""
    if not up: return html
    return re.sub(r'\bdata-sim="([^"]*)"', lambda m: 'data-sim="' + " ".join(up + f for f in m.group(1).split()) + '"', html)


def reserve(files):
    """The style that keeps the simulation card's height while its files come (scripts/sim_heights.json, measured at 390 and
    1280 px by scripts/sim_heights.py; the last file names the simulation). "" for one not measured: site.css has a default."""
    table = ROOT / "scripts" / "sim_heights.json"
    got = json.loads(table.read_text()).get(files[-1]) if table.is_file() else None
    return f' style="--sim-h:{got[0]}px;--sim-hw:{got[1]}px"' if got else ""


def tag(files):
    code = re.sub(r"\A/\*.*?\*/\s*", "", (ROOT / "templates/sim-load.js").read_text(), flags=re.S)   # the header stays in the file
    return f'<script data-sim="{" ".join(files)}">{code}</script>'
