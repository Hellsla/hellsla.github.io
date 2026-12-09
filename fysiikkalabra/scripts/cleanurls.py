#!/usr/bin/env python3
"""Extensionless addresses for the published copy (work queue 72.1, teacher B 332: "voisiko näkyä tuossakin vain fy9?").

GitHub Pages serves /FY9 as FY9.html and /en/ as en/index.html, so the published site can use https://ruukkilab.fi/FY9
in every link and in the address bar. site/ itself keeps the `.html` addresses: it is opened as files (file:// does not
map /FY9 to FY9.html), by the browser checks, by print_book and as the `site` artifact. Only the copy that
scripts/deploy_site.py assembles goes through `clean_site`. Decision: docs/decisions/puhtaat-osoitteet.md.

Changed in a page (a link target and nothing else; no text):
- <a href> and <link rel=canonical|alternate|prev|next href> that name a built page of the site, relative or on
  ruukkilab.fi: `x.html` -> `x`, `index.html` -> the folder (`./`, `../`, `en/`); query and #fragment stay;
- <meta property="og:url" content> likewise;
- one small script in <head>: a visitor who arrives on an old `x.html` address sees `x` (history.replaceState; only on
  http(s), never on file://).
Kept as they are: an <a download> (its file name is the download), data-* attributes and strings in scripts (the page
scripts navigate to `.html`, which still works, and the script above shows the short address), and a page whose short
name is also a folder (tyokalut.html beside tyokalut/: /tyokalut would be sent to the folder).

    python scripts/cleanurls.py SITE OUT      # write the clean copy of SITE to OUT (for the build diff)
"""
import os, pathlib, re, shutil, sys, urllib.parse

BASE = "https://ruukkilab.fi/"
SKIP_DIRS = ("vendor", "tarjoukset", "models", "audio")
TAG = re.compile(r"<(?:a|link|meta)\b[^>]*>", re.I)
LINK_RELS = {"canonical", "alternate", "prev", "next", "home", "up"}
# an address with .html (an old link, a script's navigation) shows without it; not on file://, where the file name is needed
SHORTEN = ('<script>if(/^https?:$/.test(location.protocol)&&/\\.html$/.test(location.pathname)){try{history.replaceState(null,"",'
           'location.pathname.replace(/index\\.html$/,"").replace(/\\.html$/,"")+location.search+location.hash)}catch(e){}}</script>')


def short(url, page, root):
    """The clean form of one address found in `page` (a path under `root`), or None when it stays as it is."""
    absolute = url.startswith(BASE)
    if not absolute and (re.match(r"^[a-z][a-z0-9+.-]*:", url, re.I) or url.startswith(("//", "/", "#", "?"))):
        return None
    path, tail = re.match(r"^([^?#]*)(.*)$", url).groups()
    if not path.endswith(".html"):
        return None
    local = urllib.parse.unquote(path[len(BASE):] if absolute else path)
    target = pathlib.Path(os.path.normpath(root / local if absolute else page.parent / local))
    if not target.is_file() or target.with_suffix("").is_dir():
        return None                                   # not a built page, or /name would be sent to the folder name/
    head, _, name = path.rpartition("/")
    if name == "index.html":
        head = head + "/" if head else ("" if absolute else "./")
        return head + tail
    return (head + "/" if head else "") + name[:-len(".html")] + tail


def _tag(m, page, root):
    t = m.group(0)
    kind = t[1:2].lower()
    if kind == "a":
        if re.search(r"\sdownload\b", t, re.I):
            return t
        attr = "href"
    elif t[1:5].lower() == "link":
        rel = re.search(r"""\srel\s*=\s*["']([^"']*)["']""", t)
        if not rel or not LINK_RELS & set(rel.group(1).lower().split()):
            return t
        attr = "href"
    else:
        if 'property="og:url"' not in t:
            return t
        attr = "content"
    return re.sub(r"""(\s%s\s*=\s*)(["'])([^"']*)\2""" % attr,
                  lambda a: a.group(1) + a.group(2) + (short(a.group(3), page, root) or a.group(3)) + a.group(2), t)


def clean_html(html, page, root):
    """`html` of `page` with its page addresses made extensionless (see the module text)."""
    out = TAG.sub(lambda m: _tag(m, page, root), html)
    if "</head>" in out and SHORTEN not in out:
        out = out.replace("</head>", SHORTEN + "</head>", 1)
    return out


def pages(root):
    return sorted(p for p in root.rglob("*.html") if p.relative_to(root).parts[0] not in SKIP_DIRS)


def clean_site(root):
    """Rewrite every page under `root` in place; returns how many pages changed."""
    root = pathlib.Path(root).resolve()
    n = 0
    for p in pages(root):
        old = p.read_text()
        new = clean_html(old, p, root)
        if new != old:
            p.write_text(new); n += 1
    return n


def resolves(root, page, url):
    """Whether a relative address of `page` leads to a file the way GitHub Pages serves it: the file itself, name.html for
    name, and index.html for a folder."""
    path = urllib.parse.unquote(re.split(r"[?#]", url)[0])
    t = pathlib.Path(os.path.normpath(root / path.lstrip("/") if path.startswith("/") else page.parent / path))
    if path.endswith("/") or t.is_dir():
        return (t / "index.html").is_file()
    return t.is_file() or (not t.suffix and t.with_name(t.name + ".html").is_file())


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = map(pathlib.Path, sys.argv[1:])
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(src, out)
    print(f"cleanurls: {clean_site(out)} pages changed")
