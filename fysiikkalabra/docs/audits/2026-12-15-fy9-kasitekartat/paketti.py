"""python3 paketti.py <folder>   writes <folder>/fy9-kasitekartat.zip, the package the teacher downloads, and tests it.

The package is made of the files of this folder as they are (run render.py --all, arkki.py --all and pdf.py first):

    fy9-kasitekartat/fy9-kasitekartat.pdf      every map on its own A4 page
                     levea/                    the wide maps
                     puhelin/                  the phone maps
                     kuva-arkit/               each map's pictures on one sheet
                     ennen-jalkeen/            the before and after pictures
                     lahteet/                  the sources the pictures and the layouts are drawn from
                     README.md, kuvamuutokset.md, poikkeamat.md

The links of the three Markdown files are rewritten to the package's folders. Then the zip is unpacked into a
temporary folder and every relative link of its Markdown files is followed there: exit code 1 if one leads nowhere."""
import glob, os, re, shutil, sys, tempfile, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); NAME = "fy9-kasitekartat"
FOLDERS = (("-levea.png", "levea"), ("-puhelin.png", "puhelin"), ("-kuvat.png", "kuva-arkit"))
SOURCES = ("*.py", "render.js")
LINK = re.compile(r"\]\(([^)\s]+)\)")


def place(name):
    """Where a file of kuvat/ goes in the package."""
    if name == NAME + ".pdf": return name
    if name.startswith("ennen-jalkeen"): return "ennen-jalkeen/" + name
    for end, folder in FOLDERS:
        if name.endswith(end): return f"{folder}/{name}"
    return None


def relink(text):
    """The Markdown text with its links (and the paths it names in code spans) pointing into the package."""
    def new(m):
        to = place(m.group(1)); return to if to else m.group(0)
    text = re.sub(r"kuvat/([A-Za-z0-9_.-]+\.(?:png|pdf))", new, text)
    for pattern in SOURCES:                               # a source named in a code span: it is in lahteet/
        for path in glob.glob(os.path.join(HERE, pattern)):
            f = os.path.basename(path); text = re.sub(rf"(?<![\w/-])`{re.escape(f)}`", f"`lahteet/{f}`", text)
    return text


def build(out):
    root = os.path.join(tempfile.mkdtemp(prefix="kk-paketti-"), NAME); os.makedirs(root)
    for path in sorted(glob.glob(os.path.join(HERE, "kuvat", "*"))):
        to = place(os.path.basename(path))
        if to: os.makedirs(os.path.dirname(os.path.join(root, to)), exist_ok=True); shutil.copy(path, os.path.join(root, to))
    os.makedirs(os.path.join(root, "lahteet"))
    for pattern in SOURCES:
        for path in sorted(glob.glob(os.path.join(HERE, pattern))): shutil.copy(path, os.path.join(root, "lahteet"))
    for md in sorted(glob.glob(os.path.join(HERE, "*.md"))):
        open(os.path.join(root, os.path.basename(md)), "w", encoding="utf-8").write(relink(open(md, encoding="utf-8").read()))
    os.makedirs(out, exist_ok=True); z = os.path.join(out, NAME + ".zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for d, _, files in sorted(os.walk(root)):
            for f in sorted(files): p = os.path.join(d, f); zf.write(p, os.path.relpath(p, os.path.dirname(root)))
    return z


def test(z):
    """Unpacks the zip and follows every relative link of its Markdown files. Returns the list of broken ones."""
    tmp = tempfile.mkdtemp(prefix="kk-purettu-"); zipfile.ZipFile(z).extractall(tmp); root = os.path.join(tmp, NAME); bad, n = [], 0
    for md in sorted(glob.glob(os.path.join(root, "*.md"))):
        text = open(md, encoding="utf-8").read()
        for to in LINK.findall(text):
            if re.match(r"[a-z]+://|#|mailto:", to): continue
            n += 1
            if not os.path.exists(os.path.join(root, to.split("#")[0])): bad.append(f"{os.path.basename(md)}: {to}")
        for to in re.findall(r"`((?:levea|puhelin|kuva-arkit|ennen-jalkeen|lahteet)/[^`\s]+|" + re.escape(NAME) + r"\.pdf)`", text):
            n += 1
            if not os.path.exists(os.path.join(root, to)): bad.append(f"{os.path.basename(md)}: `{to}`")
    files = sum(len(f) for _, _, f in os.walk(root))
    print(f"{z}: {files} tiedostoa, {os.path.getsize(z) / 1e6:.1f} Mt; {n} linkkiä ja polkua testattu puretusta paketista, {len(bad)} rikki")
    for b in bad: print("  -", b)
    return bad


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    sys.exit(1 if test(build(sys.argv[1])) else 0)
