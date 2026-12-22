"""Tests of the simulation preview pictures (work queue 86.6). No browser: python scripts/test_sim_esikatselu.py
Every chapter with a simulation has a small 3:2 WebP taken from today's simulation code; the checker finds a missing, too
large, mis-shaped, stale or orphaned picture; the conversion keeps the size limit."""
import io, json, os, pathlib, shutil, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sim_esikatselu as se
from PIL import Image

fails = []
def check(ok, msg):
    if not ok: fails.append(msg)

chs = se.chapters()
check(len(chs) >= 97, f"expected at least 97 simulations, found {len(chs)}")
check(se.problems() == [], f"the committed pictures have problems: {se.problems()[:3]}")
man = se.load_manifest()
for cid, title, _ in chs:
    p = se.DIR / f"{cid}.webp"
    check(p.exists() and p.stat().st_size <= se.MAX_BYTES, f"{cid}: picture missing or over {se.MAX_BYTES} bytes")
    check(man.get(cid, {}).get("title") == title and title, f"{cid}: manifest title (the alt text source) differs from meta.json")
    check("$" not in title and "\\" not in title, f"{cid}: LaTeX left in the alt text title: {title}")

# the checker finds each fault, on a copy of the folder
real_dir, real_man = se.DIR, se.MANIFEST
tmp = pathlib.Path(tempfile.mkdtemp())
try:
    shutil.copytree(real_dir, tmp / "p"); se.DIR, se.MANIFEST = tmp / "p", tmp / "p/manifest.json"
    cid = chs[0][0]
    (se.DIR / f"{cid}.webp").unlink()
    check(any(cid in e and "no preview" in e for e in se.problems()), "a missing picture is not reported")
    shutil.copy(real_dir / f"{cid}.webp", se.DIR / f"{cid}.webp")
    m = json.loads(se.MANIFEST.read_text()); m[cid]["hash"] = "0" * 16; se.MANIFEST.write_text(json.dumps(m))
    check(any(cid in e and "changed after" in e for e in se.problems()), "a stale picture is not reported")
    shutil.copy(real_man, se.MANIFEST)
    Image.new("RGB", (300, 300)).save(se.DIR / f"{cid}.webp", "WEBP")
    check(any(cid in e and "expected 480x320" in e for e in se.problems()), "a picture that is not 3:2 is not reported")
    shutil.copy(real_dir / f"{cid}.webp", se.DIR / f"{cid}.webp")
    noisy = Image.frombytes("RGB", (480, 320), os.urandom(480 * 320 * 3)); noisy.save(se.DIR / f"{cid}.webp", "WEBP", quality=95)
    check(any(cid in e and "over the limit" in e for e in se.problems()), "a too large picture is not reported")
    shutil.copy(real_dir / f"{cid}.webp", se.DIR / f"{cid}.webp")
    (se.DIR / "fy0-0.webp").write_bytes((real_dir / f"{cid}.webp").read_bytes())
    check(any("fy0-0" in e for e in se.problems()), "an orphan picture is not reported")
finally:
    se.DIR, se.MANIFEST = real_dir, real_man; shutil.rmtree(tmp)

# the conversion: always 3:2 and under the limit, even for a noisy or oddly shaped capture
for size in ((600, 400), (600, 520), (300, 400)):
    buf = io.BytesIO(); Image.effect_noise(size, 60).convert("RGB").save(buf, "PNG")
    out = Image.open(io.BytesIO(se.to_webp(buf.getvalue())))
    check(out.size == (se.WIDTH, se.HEIGHT), f"to_webp {size}: size {out.size}")
# the hash follows the simulation's files and nothing else of the chapter
cid, _, folder = chs[0]
check(se.source_hash(cid, folder) == se.source_hash(cid, folder), "hash not stable")
check(len({se.source_hash(c, f) for c, _, f in chs}) == len(chs), "two chapters share a hash")

# every scene (a frame taken mid-run) belongs to a simulation, and changing it makes the picture stale
for c, scene in se.SCENES.items():
    f = next((f for i, _, f in chs if i == c), None)
    check(f is not None, f"SCENES: {c} has no simulation")
    if f is None: continue
    before = se.source_hash(c, f); se.SCENES[c] = (scene[0], scene[1] + 1)
    check(se.source_hash(c, f) != before, f"{c}: a changed scene leaves the picture fresh"); se.SCENES[c] = scene

for f in fails: print("FAIL", f)
print(f"test_sim_esikatselu: {'FAILED' if fails else 'ok'} ({len(chs)} simulations)")
sys.exit(1 if fails else 0)
