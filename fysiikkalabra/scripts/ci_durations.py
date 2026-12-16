"""Makes scripts/ci_durations.json, the unit durations the shards are divided by (work queue 83, B 437), from the reports of a CI run.

  python scripts/ci_durations.py <reports-dir> [--write]      the `ci-report/*.json` files of a full run (artifacts `report-sims-*`, `report-layout-*`, `report-inquiry-*`)

Each report lists the seconds of every unit it ran (ci_parallel.py). A runner can be twice as fast as another one (inquiry units took 255-307 s in one job and
488-556 s in another in the same run), so a unit's time is first divided by the median unit time of its own job and then multiplied by the median of those
medians: the file holds the relative cost of a unit in seconds of an average runner. A unit that ran at several widths gets the mean over them. Without --write
the new table is only printed; with it the file is updated: a unit seen now is the mean of the file's value and the new one (so one slow runner moves it
half way), a unit not seen stays, and `_source` names the run. Units run a second time alone (`alone`) are left out. Only ci_shard.py reads the file."""
import json, pathlib, statistics, sys, collections
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ci_shard

KINDS = ("sims", "simtext", "layout", "inquiry")


def measure(reports):
    """{kind: {unit: relative seconds}} of the reports (dicts as ci_parallel.py writes them)."""
    per_job = collections.defaultdict(list)
    for r in reports:
        us = [u for u in r["units"] if not u.get("alone") and u.get("seconds")]
        if us: per_job[r["kind"]].append((r.get("shard"), statistics.median(u["seconds"] for u in us), us))
    out = {}
    for kind, jobs in per_job.items():
        scale = statistics.median(m for _, m, _ in jobs)
        seen = collections.defaultdict(list)
        for _, med, us in jobs:
            for u in us: seen[u["id"]].append(u["seconds"] / med * scale)
        out[kind] = {k: round(statistics.mean(v), 1) for k, v in sorted(seen.items())}
    return out


def merge(old, new):
    out = {k: dict(v) if isinstance(v, dict) else v for k, v in old.items()}
    for kind, units in new.items():
        cur = out.setdefault(kind, {})
        for u, s in units.items(): cur[u] = round((cur[u] + s) / 2, 1) if u in cur else s
        out[kind] = dict(sorted(cur.items()))
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__.split("\n\n")[0])
    reports = [json.loads(f.read_text()) for f in sorted(pathlib.Path(sys.argv[1]).rglob("*.json"))]
    new = measure([r for r in reports if r.get("kind") in KINDS])
    table = merge(ci_shard.table(), new)
    for kind, units in new.items():
        v = sorted(units.values()); print(f"{kind}: {len(units)} units, median {statistics.median(v):.0f} s, shortest {v[0]:.0f}, longest {v[-1]:.0f}")
    if "--write" in sys.argv:
        ci_shard.DURATIONS.write_text(json.dumps(table, indent=0, ensure_ascii=False) + "\n"); print(f"written {ci_shard.DURATIONS}")
