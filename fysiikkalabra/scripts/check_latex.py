"""Find LaTeX fragments that KaTeX cannot parse. Usage: python scripts/check_latex.py content/fi/FY3/fy3-2 [more folders ...]
Checks the .md files (```latex fences, $$...$$, $...$) and every string in the .json files of each folder and of its
exercise set (exercises/: exercise texts; exit-ticket questions and answers), because the page renders $...$ in those
too, and the .md files of the lesson's language-neutral half (lessons/FY3/fy3-2/sim-spec.md). A JSON document embedded
in a text (<script type="application/json">, the components of the units) is decoded first and its own strings are
judged; one that does not parse is an error. The folders are divided between one node process per core (work queue
103.8: CI gives every content folder of every language in one call). Uses the vendored
templates/vendor/katex/katex.min.js, so no npm install is needed. A chemistry folder (content/fi/KE1/ke1-7) is judged with
contrib/mhchem.min.js too, as its page loads it. Exit code 1 if anything is bad."""
import re, sys, os, pathlib, subprocess, json, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import kaavat
ROOT = pathlib.Path(__file__).resolve().parents[1]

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

CHEMISTRY = re.compile(r"/KE\d+(/|$)")                    # content/fi/KE1/ke1-7, lessons/KE1/…
EMBEDDED = re.compile(r'<script type="application/json">(.*?)</script>', re.S)
# the colour macros of the lesson slides (oppituntikalvot.py KATEX_CONFIG), known in kalvot.json only
SLIDE_MACROS = {chr(92) + n: chr(92) + "htmlClass{" + n + "}{#1}" for n in ("qv", "qa", "qf", "qn")}
# one node process: reads [[folder, fragments, slide fragments]] and the macros, prints a BAD: line per fragment KaTeX rejects
NODE = ("const path=%s;const k=require(path);const {jobs,macros}=JSON.parse(require('fs').readFileSync(0,'utf8'));"
        # a chemistry folder gets a KaTeX of its own with mhchem (\\ce, \\pu), as its pages do; physics pages do not load it
        "delete require.cache[require.resolve(path)];const c=require(path);const m={exports:{}};"
        "new Function('module','exports','require',require('fs').readFileSync(%s,'utf8'))(m,m.exports,()=>c);"
        "for(const [name,frags,slides,chem] of jobs){const k_=chem?c:k;"
        "const check=(list,o)=>{for(const s of list){try{k_.renderToString(s,o())}catch(e){console.log('BAD: '+name+': '+s+' -> '+e.message.split('\\n')[0])}}};"
        "check(frags,()=>({throwOnError:true}));"
        "check(slides,()=>({throwOnError:true,trust:true,strict:'ignore',macros:Object.assign({},macros)}));}")


def texts(text, errors, where):
    """`text` with every embedded JSON document taken out, then every string of those documents (decoded)."""
    inner = []
    def take(m):
        try: inner.extend(strings(json.loads(m.group(1))))
        except ValueError as e: errors.append(f"BAD: {where}: embedded JSON does not parse -> {e}")
        return " "
    yield EMBEDDED.sub(take, text)
    for t in inner: yield from texts(t, errors, where)


def collect(folder, name):
    """(fragments, slide fragments, errors) of one content folder."""
    frags, slide_frags, errors = [], [], []
    code = ROOT / "lessons" / folder.resolve().parent.name / folder.resolve().name
    for f in sorted(folder.glob("*.md")) + sorted(folder.glob("exercises/*.md")) + (sorted(code.glob("*.md")) if code.is_dir() else []):
        for t in texts(f.read_text(), errors, f"{name}/{f.name}"): frags += fragments(t)
    for f in sorted(folder.glob("*.json")) + sorted(folder.glob("exercises/*.json")):
        for s in strings(json.loads(f.read_text())):
            for t in texts(s, errors, f"{name}/{f.name}"): (slide_frags if f.name in ("kalvot.json", "kalvot_enfi.json") else frags).extend(fragments(t))
    return frags, slide_frags, errors


def main(args):
    if not args: sys.exit(__doc__)
    folders = [pathlib.Path(a) for a in args]
    missing = [str(f) for f in folders if not f.is_dir()]
    if missing: sys.exit("check_latex: no such folder: " + ", ".join(missing))
    jobs, out, count = [], [], 0
    for folder in folders:
        r = folder.resolve()
        name = r.relative_to(ROOT).as_posix() if r.is_relative_to(ROOT) else str(folder)
        frags, slides, errors = collect(folder, name)
        out += errors; jobs.append((name, frags, slides, bool(CHEMISTRY.search(folder.resolve().as_posix())))); count += len(frags) + len(slides)
    n = min(os.cpu_count() or 1, 8, len(jobs))
    katex = (ROOT / "templates/vendor/katex/katex.min.js").resolve()
    js = NODE % (json.dumps(str(katex)), json.dumps(str(katex.parent / "contrib/mhchem.min.js")))
    results = [None] * n
    def run(i):                                            # one thread per process: none waits on another's full pipe
        results[i] = subprocess.run(["node", "-e", js], input=json.dumps({"jobs": jobs[i::n], "macros": SLIDE_MACROS}), capture_output=True, text=True)
    threads = [threading.Thread(target=run, args=(i,)) for i in range(n)]
    for t in threads: t.start()
    for t in threads: t.join()
    failed = any(r is None or r.returncode for r in results)
    for r in results:
        if r is not None: out += r.stdout.splitlines() + (r.stderr.splitlines() if r.returncode else [])
    bad = sum(l.startswith("BAD:") for l in out)
    if bad: out.append(f"{bad} bad")
    elif not failed: out.append(f"all LaTeX ok ({count} fragments)")
    print("\n".join(out))
    return 1 if bad or failed else 0


sys.exit(main(sys.argv[1:]))
