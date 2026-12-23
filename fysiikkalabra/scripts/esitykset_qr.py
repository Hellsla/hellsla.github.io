"""The QR codes of the closing slides of the presentations (work queue 87.15, teacher 2026-12-18 "JOO").

  python scripts/esitykset_qr.py           write assets/shared/esitykset/qr/<deck>-<fi|en>.svg for every presentation that has a closing slide
  python scripts/esitykset_qr.py --check   fail when a file is missing, is not what segno makes now, or no slide uses it (needs segno; skipped without it)

Local and offline (segno, the same library as scripts/print_book.py); no external service. The address is https://ruukkilab.fi/esitykset/<deck>.html?lang=<fi|en>:
the QR code is a plain SVG file the slide shows as an <img>, committed so the build needs nothing new. A deck whose HTML has no qr/<deck>-fi.svg
reference gets no file."""
import io, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
EX = HERE.parent / "assets/shared/esitykset"
BASE = "https://ruukkilab.fi/esitykset/"


def decks():
    return sorted(p.stem for p in EX.glob("*.html") if p.stem != "index" and f"qr/{p.stem}-fi.svg" in p.read_text(encoding="utf-8"))


def make(deck, lang):
    import segno
    buf = io.BytesIO()
    segno.make(f"{BASE}{deck}.html?lang={lang}", error="m").save(buf, kind="svg", scale=4, border=2, xmldecl=False, svgns=True, dark="#1a4b2e", light="#ffffff")
    return buf.getvalue().decode() + "\n"


def main(argv):
    try:
        import segno  # noqa: F401
    except ImportError:
        print("segno is not installed: QR check skipped"); return 0
    bad = []
    for d in decks():
        for lang in ("fi", "en"):
            f = EX / "qr" / f"{d}-{lang}.svg"
            svg = make(d, lang)
            if "--check" in argv:
                if not f.is_file(): bad.append(f"missing {f.name}")
                elif f.read_text(encoding="utf-8") != svg: bad.append(f"{f.name} is not what segno makes now: run scripts/esitykset_qr.py")
            else:
                f.parent.mkdir(exist_ok=True); f.write_text(svg, encoding="utf-8")
    if "--check" in argv:
        used = {m for p in EX.glob("*.html") for m in re.findall(r"qr/([a-z0-9-]+\.svg)", p.read_text(encoding="utf-8"))}
        for f in (EX / "qr").glob("*.svg") if (EX / "qr").is_dir() else []:
            if f.name not in used: bad.append(f"{f.name}: no slide uses it")
        print("\n".join(bad) or "QR codes ok"); return 1 if bad else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
