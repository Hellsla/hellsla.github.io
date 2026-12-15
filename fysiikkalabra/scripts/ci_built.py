"""The built site shared between the jobs of the CI run (work queue 83.4b, teacher 2026-12-14, B 437).

  python scripts/ci_built.py write  site [preview ...] [--root DIR]    list every file of DIR/site with its SHA-256 into DIR/ci-built/site.manifest
  python scripts/ci_built.py verify site [preview ...] [--root DIR]    fail unless DIR/site holds exactly the files of that manifest, byte for byte
  python scripts/ci_built.py same A.manifest B.manifest                 fail unless two manifests (two renders of one commit) are equal

The plan job builds `site/` (build.py; it builds the base commit's beside it for the scope), build-preview `preview/` (build.py --all); each uploads its folder
together with its manifest as a build artifact, and every job that opens the built pages downloads it instead of building it again (a build is 7-22 minutes of a job, and the
jobs repeated it 24 times). A job that downloads verifies the manifest before any test: a file that is missing, extra or changed (an artifact that was
cut short, a folder that was not downloaded, a stale or hidden file lost on the way) fails here with its name, never as a test that skips a page
(scripts/test_oikotiet.py before 83.7 passed on an empty folder). The manifest is also how `qa` tells that two renders of one commit, made on two
machines, are the same files (it replaces checks-15's two builds in one job). Files only; an empty folder is not a page. DIR defaults to the
fysiikkalabra/ folder."""
import hashlib, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
NAMES = ("site", "preview")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()


def listing(root, name):
    """{relative path under root: sha256} of every file below root/name (hidden files included)."""
    base = root / name
    if not base.is_dir(): return None
    return {p.relative_to(root).as_posix(): sha(p) for p in sorted(base.rglob("*")) if p.is_file() and not p.is_symlink()}


def manifest_path(root, name): return root / "ci-built" / f"{name}.manifest"


def write_manifest(path, files):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(f"{h}  {p}\n" for p, h in files.items()))


def read_manifest(path):
    out = {}
    for line in pathlib.Path(path).read_text().splitlines():
        if line.strip():
            h, _, p = line.partition("  ")
            out[p] = h
    return out


def verify(root, name):
    """Problems of root/name against its manifest (an empty list when it is exactly the manifest's files)."""
    mp = manifest_path(root, name)
    if not mp.is_file(): return [f"{name}: no manifest {mp} (the artifact was not downloaded?)"]
    want = read_manifest(mp)
    if not want: return [f"{name}: the manifest lists no file"]
    have = listing(root, name)
    if have is None: return [f"{name}: the folder {root / name} is missing"]
    bad = [f"{name}: missing {p}" for p in want if p not in have]
    bad += [f"{name}: extra {p}" for p in have if p not in want]
    bad += [f"{name}: changed {p}" for p in want if p in have and have[p] != want[p]]
    return bad


def differ(a, b):
    """The files two manifests do not agree on."""
    bad = [f"only in the first: {p}" for p in a if p not in b] + [f"only in the second: {p}" for p in b if p not in a]
    return bad + [f"differs: {p}" for p in a if p in b and a[p] != b[p]]


def main(argv):
    root = HERE.parent
    if "--root" in argv:
        i = argv.index("--root"); root = pathlib.Path(argv[i + 1]).resolve(); argv = argv[:i] + argv[i + 2:]
    if len(argv) >= 3 and argv[0] == "same":
        a, b = read_manifest(argv[1]), read_manifest(argv[2])
        if not a or not b: print("an empty manifest: nothing to compare"); return 1
        bad = differ(a, b)
        print("\n".join(bad[:40]) + (f"\n... {len(bad) - 40} more" if len(bad) > 40 else "") if bad else f"two renders agree: {len(a)} files")
        if bad: print("two builds of one commit differ: the pages a pull request alters cannot be told from build noise")
        return 1 if bad else 0
    if len(argv) >= 2 and argv[0] in ("write", "verify") and all(n in NAMES for n in argv[1:]):
        code = 0
        for name in argv[1:]:
            if argv[0] == "write":
                files = listing(root, name)
                if not files: print(f"{name}: nothing built in {root / name}"); code = 1; continue
                write_manifest(manifest_path(root, name), files); print(f"{name}: {len(files)} files")
            else:
                bad = verify(root, name)
                print("\n".join(bad[:40]) if bad else f"{name}: {len(read_manifest(manifest_path(root, name)))} files, as built")
                if bad: print(f"::error::{name}/ is not what the build job made ({len(bad)} problems)"); code = 1
        return code
    print(__doc__.split("\n\n")[0]); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
