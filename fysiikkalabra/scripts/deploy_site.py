#!/usr/bin/env python3
"""Assemble the public copy of Ruukkilabra for https://ruukkilab.fi/ (teacher 2026-11-04).

The source stays in this repository; the workflow .github/workflows/ruukkilabra-deploy.yml runs this script after the
fysiikkalabra-ci run of an approved main commit has passed, and pushes the result to the separate public repository
that GitHub Pages serves at the domain. The published root is the built site/ folder (CI builds it; it is not committed), so the front page is
https://ruukkilab.fi/ and every relative link works as it does under site/.

    python scripts/deploy_site.py OUT [--models DIR] [--audio DIR]

OUT is a checkout of the publishing repository: everything in it except .git is replaced. --models is a checkout of
the read-aloud model repository; its folders supertonic3-v1/ and ort/ are published under models/ (same origin as
the pages, so no CORS). Without --models the models/ folder already in OUT is kept as it is.
The folder tarjoukset/ in OUT is always kept as it is and stays out of the sitemap: the teacher's own deals page, which
.github/workflows/tarjoukset.yml writes there directly (work queue 62, teacher 2026-12-06); the privacy gate reads it too.
--audio is a checkout of the recorded-voice repository (Hellsla/ruukkilabra-audio, teacher 2026-11-15): its fi/<page>/<hash>.mp3
files are published under audio/fi/, beside the manifests that site/ carries (audio/fi/<page>.json). Without --audio no recording
is published and the pages read with the other voices (the manifests name files that are not there, which readaloud.js survives).

Added beside the pages: CNAME (the custom domain), .nojekyll (serve the files as they are), robots.txt and
sitemap.xml (robots.txt refuses AI crawlers), LICENSE (all rights reserved). Then two gates, and the script exits 1 (nothing is pushed) if either fails:
- privacy: no published text file may name the teacher's other sites (hellsla.github.io, github.com/Hellsla);
  Ruukkilabra must never lead to them (teacher 2026-11-04);
- service worker: sw.js and offline.js are at the root (work queue 17a PR 1);
- links: every relative href/src in the pages and every url() in the stylesheets resolves to a file inside the
  published root (font fallbacks .woff/.ttf of KaTeX, which browsers never fetch beside .woff2, are only counted).
"""
import argparse, json, os, pathlib, re, shutil, sys, urllib.parse

import cleanurls

DOMAIN = "ruukkilab.fi"
BASE = f"https://{DOMAIN}/"
ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
MODEL_DIRS = ("supertonic3-v1", "ort")
KEPT = ("models", "tarjoukset")          # folders of OUT that this script neither clears nor lists as pages
FORBIDDEN = re.compile(r"hellsla\.github\.io|github\.com/hellsla", re.I)
TEXT = {".html", ".js", ".mjs", ".css", ".json", ".svg", ".txt", ".md", ".xml", ".webmanifest"}
REF = re.compile(r"""\s(?:href|src|poster)\s*=\s*["']([^"']+)["']""")
CSS_URL = re.compile(r"""url\(\s*["']?([^"')]+?)["']?\s*\)""")


def clear(out):
    for p in out.iterdir():
        if p.name == ".git" or p.name in KEPT:
            continue
        shutil.rmtree(p) if p.is_dir() and not p.is_symlink() else p.unlink()


def copy_models(src, out):
    dest = out / "models"
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir()
    for d in MODEL_DIRS:
        if not (src / d).is_dir():
            sys.exit(f"deploy_site: {src / d} is missing")
        shutil.copytree(src / d, dest / d)


def copy_audio(src, out):
    n = 0
    for f in sorted((src / "fi").glob("*/*.mp3")):
        dest = out / "audio" / "fi" / f.parent.name / f.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dest); n += 1
    return n


def pages(out):
    return sorted(p for p in out.rglob("*.html") if ".git" not in p.parts and p.relative_to(out).parts[0] not in KEPT)


# AI training and scraping crawlers are refused; search engines and people keep full access (teacher 2026-11-10)
AI_CRAWLERS = ("GPTBot", "OAI-SearchBot", "CCBot", "ClaudeBot", "anthropic-ai", "Claude-Web", "Google-Extended",
               "Applebot-Extended", "PerplexityBot", "Bytespider", "Meta-ExternalAgent", "FacebookBot", "Amazonbot",
               "cohere-ai", "Diffbot", "Omgilibot", "ImagesiftBot", "Timpibot")


def robots(base):
    ai = "".join(f"User-agent: {b}\n" for b in AI_CRAWLERS)
    return f"{ai}Disallow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n"


def write_extras(out):
    (out / "CNAME").write_text(DOMAIN + "\n")
    (out / ".nojekyll").write_text("")
    (out / "robots.txt").write_text(robots(BASE))
    shutil.copyfile(ROOT.parent / "LICENSE", out / "LICENSE")
    urls = []
    for p in pages(out):
        rel = p.relative_to(out).as_posix()
        if rel.startswith("kalvot/"):
            continue                            # the teacher's lesson slides are not listed anywhere (noindex, no link; work queue 87.20)
        if rel.split("/")[-1] == "index.html":
            rel = rel[: -len("index.html")]
        elif (p.with_suffix("")).is_dir():
            pass                                # tyokalut.html beside tyokalut/ keeps its .html (cleanurls.py)
        else:
            rel = rel[: -len(".html")]          # the published address is /FY9 (work queue 72.1, B 332)
        urls.append(f"  <url><loc>{BASE}{urllib.parse.quote(rel)}</loc></url>")
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "\n".join(urls) + "\n</urlset>\n")
    return len(urls)


def check_privacy(out):
    bad = []
    for p in out.rglob("*"):
        if ".git" in p.parts or not p.is_file() or p.suffix.lower() not in TEXT:
            continue
        for n, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            m = FORBIDDEN.search(line)
            if m:
                bad.append(f"{p.relative_to(out)}:{n}: {m.group(0)}")
    return bad


def check_links(out):
    missing, fallback = [], 0
    root = out.resolve()
    files = pages(out) + sorted(p for p in out.rglob("*.css") if ".git" not in p.parts)
    for f in files:
        text = f.read_text(errors="ignore")
        refs = REF.findall(text) if f.suffix == ".html" else []
        refs += CSS_URL.findall(text)
        for r in refs:
            r = r.strip()
            if not r or r.startswith(("#", "data:", "mailto:", "javascript:", "blob:", "tel:")) or "${" in r or "{{" in r:
                continue
            if re.match(r"^[a-z][a-z0-9+.-]*:", r, re.I) or r.startswith("//"):
                continue
            path = urllib.parse.unquote(r.split("#")[0].split("?")[0])
            if not path:
                continue
            target = (root / path.lstrip("/")) if path.startswith("/") else (f.resolve().parent / path)
            target = pathlib.Path(os.path.normpath(target))
            if target != root and root not in target.parents:
                missing.append(f"{f.relative_to(out)} -> {r} (outside the site)")
            elif not target.exists() and not cleanurls.resolves(root, f, path):
                if f.suffix == ".css" and target.suffix in (".woff", ".ttf") and target.with_suffix(".woff2").exists():
                    fallback += 1
                else:
                    missing.append(f"{f.relative_to(out)} -> {r}")
    return missing, fallback


def check_canonical(out):
    bad = []
    for p in pages(out):
        m = re.search(r'<link rel="canonical" href="([^"]+)"', p.read_text(errors="ignore"))
        if m and not m.group(1).startswith(BASE):
            bad.append(f"{p.relative_to(out)}: canonical {m.group(1)}")
    return bad


def check_worker(out):
    """The service worker (work queue 17a PR 1) must be published at the root, where its scope covers every language, with
    the script that registers it; a worker that is not at the root would cover only a folder."""
    bad = []
    sw = out / "sw.js"
    if not sw.is_file() or not sw.read_text(errors="ignore").strip():
        bad.append("sw.js is missing or empty at the root")
    elif "__FL_BUILD__" in sw.read_text(errors="ignore"):
        bad.append("sw.js still has its build placeholder")
    if not (out / "offline.js").is_file():
        bad.append("offline.js is missing at the root")
    langs = [out] + [d for d in out.iterdir() if d.is_dir() and (d / "index.html").is_file() and d.name not in KEPT + ("vendor", "sims", "pics", "brand", "laskuri", "prosessi", "esitykset", "tyokalut", "kalvot", "ke")]   # kalvot/: the teacher's slides, not a language of the site; ke/: the chemistry pages (scripts/kemia.py), Finnish, sharing the root's manifest
    for d in langs:                      # the manifest of each language (17a PR 2): start page and icons exist
        m = d / "manifest.webmanifest"
        try:
            j = json.loads(m.read_text())
            if not (d / j["start_url"]).is_file(): bad.append(f"{m.relative_to(out)}: start_url {j['start_url']} is not a page")
            bad += [f"{m.relative_to(out)}: icon {i['src']} is missing" for i in j["icons"] if not (d / i["src"]).resolve().is_file()]
        except (OSError, ValueError, KeyError):
            bad.append(f"{m.relative_to(out)}: manifest.webmanifest is missing or unreadable")
    for p in out.rglob("sw.js"):
        if p != sw and ".git" not in p.parts:
            bad.append(f"{p.relative_to(out)}: a second worker file (only the root sw.js is published)")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out", type=pathlib.Path)
    ap.add_argument("--models", type=pathlib.Path)
    ap.add_argument("--audio", type=pathlib.Path)
    ap.add_argument("--site", type=pathlib.Path, default=SITE)
    a = ap.parse_args()
    out = a.out
    out.mkdir(parents=True, exist_ok=True)
    clear(out)
    for p in a.site.iterdir():
        (shutil.copytree if p.is_dir() else shutil.copy2)(p, out / p.name)
    if a.models:
        copy_models(a.models, out)
    recordings = copy_audio(a.audio, out) if a.audio else 0
    cleanurls.clean_site(out)               # extensionless addresses in the published copy only (72.1; site/ keeps .html for file:// use)
    n = write_extras(out)
    privacy, canon = check_privacy(out), check_canonical(out)
    missing, fallback = check_links(out)
    worker = check_worker(out)
    print(f"deploy_site: {n} pages, models/ {'from ' + str(a.models) if a.models else 'kept as it was'}"
          f"; {recordings} recordings{' from ' + str(a.audio) if a.audio else ' (none: no --audio)'}"
          f"; {fallback} KaTeX font fallbacks (.woff/.ttf beside .woff2) not published, as before")
    for title, items in (("names another site of the teacher (privacy rule 2026-11-04)", privacy),
                         ("canonical address is not on " + DOMAIN, canon), ("broken relative link", missing),
                         ("service worker (sw.js at the root, offline.js)", worker)):
        for i in items[:50]:
            print(f"FAIL {title}: {i}")
        if len(items) > 50:
            print(f"FAIL ... and {len(items) - 50} more")
    if privacy or canon or missing or worker:
        sys.exit(1)
    print("deploy_site: PASS")


if __name__ == "__main__":
    main()
