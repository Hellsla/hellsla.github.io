"""All the course booklets at once (FY1-FY8 in Finnish and English, 16 books), several courses at a time.

    python scripts/publish_booklets.py                  build into print/ to look at them; booklets/ is not touched
    python scripts/publish_booklets.py --publish        also into booklets/ (the site's Vihkot page); commit booklets/ after it
    python scripts/publish_booklets.py --jobs 2 FY4 FY5

The built site/ must be current (python scripts/build.py). The languages of one course run one after the other, so that the
second takes the first's cut into parts (print_book.choose_parts)."""
import argparse, concurrent.futures, pathlib, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent


def course_books(course, a):
    failed = []
    for f in pathlib.Path(a.out).glob(f".parts-{course}-*.json"):   # a cut noted by an earlier run does not steer this one
        f.unlink()
    for lang in ("fi", "en"):
        cmd = [sys.executable, str(ROOT / "scripts/print_book.py"), course, "--lang", lang, "--out", a.out] + (["--publish"] if a.publish else [])
        t = time.time()
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        print(f"{course}-{lang}: {'ok' if r.returncode == 0 else 'FAILED'} in {time.time() - t:.0f} s", flush=True)
        print("".join(l + "\n" for l in r.stdout.splitlines() if " part " in l), end="", flush=True)
        if r.returncode:
            print(r.stderr[-2000:], flush=True)
            failed.append(f"{course}-{lang}")
    return failed


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("courses", nargs="*", default=[f"FY{i}" for i in range(1, 9)])
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--out", default=str(ROOT / "print"))
    ap.add_argument("--publish", action="store_true")
    a = ap.parse_args()
    t = time.time()
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as pool:
        failed = [x for fs in pool.map(lambda c: course_books(c, a), [c.upper() for c in a.courses]) for x in fs]
    if a.publish:
        sys.path.insert(0, str(ROOT / "scripts"))
        import booklets
        errs = booklets.check()
        print("\n".join(errs) if errs else "booklets: ok")
        failed += errs
    print(f"{len(a.courses)} courses in {(time.time() - t) / 60:.1f} min" + (f"; failed: {failed}" if failed else ""))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
