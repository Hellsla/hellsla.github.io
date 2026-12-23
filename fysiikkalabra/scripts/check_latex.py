"""Find LaTeX fragments that KaTeX cannot parse. Usage: python scripts/check_latex.py content/fi/FY3/fy3-2
Checks the .md files (```latex fences, $$...$$, $...$) and every string in the .json files of the folder and of its
exercise set (exercises/: exercise texts; exit-ticket questions and answers), because the page renders $...$ in those
too, and the .md files of the lesson's language-neutral half (lessons/FY3/fy3-2/sim-spec.md).
Uses the vendored templates/vendor/katex/katex.min.js, so no npm install is needed. Exit code 1 if anything is bad."""
import re, sys, pathlib, subprocess, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import kaavat
ROOT = pathlib.Path(__file__).resolve().parents[1]
folder = pathlib.Path(sys.argv[1])

def fragments(text):
    text = kaavat.as_display(text)                                  # ```kaavat: the names (inline maths) and the formulas
    text = re.sub(r"```latex\n(.*?)```", lambda m: "$$" + m.group(1) + "$$", text, flags=re.S)
    display = [m.strip() for m in re.findall(r"\$\$(.*?)\$\$", text, re.S)]
    rest = re.sub(r"\$\$.*?\$\$", "", text, flags=re.S)
    return display + re.findall(r"(?<!\$)\$([^$\n]+?)\$(?!\$)", rest)

def strings(node):
    if isinstance(node, str): yield node
    elif isinstance(node, dict):
        for v in node.values(): yield from strings(v)
    elif isinstance(node, list):
        for v in node: yield from strings(v)

code = ROOT / "lessons" / folder.resolve().parent.name / folder.resolve().name
# the colour macros of the lesson slides (oppituntikalvot.py KATEX_CONFIG), known in kalvot.json only
SLIDE_MACROS = {chr(92) + n: chr(92) + "htmlClass{" + n + "}{#1}" for n in ("qv", "qa", "qf", "qn")}
frags, slide_frags = [], []
for f in sorted(folder.glob("*.md")) + sorted(folder.glob("exercises/*.md")) + (sorted(code.glob("*.md")) if code.is_dir() else []):
    frags += fragments(f.read_text())
for f in sorted(folder.glob("*.json")) + sorted(folder.glob("exercises/*.json")):
    for s in strings(json.loads(f.read_text())): (slide_frags if f.name == "kalvot.json" else frags).extend(fragments(s))
katex = (ROOT / "templates/vendor/katex/katex.min.js").resolve()
js = ("const k=require(%s);let bad=0;"
      "const check=(list,o)=>{for(const s of list){try{k.renderToString(s,o())}catch(e){bad++;console.log('BAD:',s,'->',e.message.split('\\n')[0])}}};"
      "check(%s,()=>({throwOnError:true}));"
      "check(%s,()=>({throwOnError:true,trust:true,strict:'ignore',macros:%s}));"
      "console.log(bad?bad+' bad':'all LaTeX ok ('+%d+' fragments)')") % (json.dumps(str(katex)), json.dumps(frags), json.dumps(slide_frags), json.dumps(SLIDE_MACROS), len(frags) + len(slide_frags))
r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
print(r.stdout.strip() or r.stderr.strip())
sys.exit(1 if "BAD:" in r.stdout else 0)
