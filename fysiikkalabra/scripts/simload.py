"""The script tag that loads a lesson page's simulation later (work queue 117.6, UX-14): templates/sim-load.js inline, with
the simulation's files in data-sim, in the order they run."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def rebase(html, up):
    """A page of another language lives one folder down (build.py rebase): the files in data-sim move with it."""
    if not up: return html
    return re.sub(r'\bdata-sim="([^"]*)"', lambda m: 'data-sim="' + " ".join(up + f for f in m.group(1).split()) + '"', html)


def tag(files):
    code = re.sub(r"\A/\*.*?\*/\s*", "", (ROOT / "templates/sim-load.js").read_text(), flags=re.S)   # the header stays in the file
    return f'<script data-sim="{" ".join(files)}">{code}</script>'
