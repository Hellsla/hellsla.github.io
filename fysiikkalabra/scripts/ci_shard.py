"""Dividing the units of a check between the jobs of a matrix by their measured duration (work queue 83, B 437: `--shard i/n` and the duration-based split).

  from ci_shard import parse, weights, split, pick

A check that is divided between jobs has units (a page id, a template file, a part of a test script) and each job takes `--shard i/n`, the i-th of n parts.
`split` is the longest-processing-time rule: the units, the longest first, one after another into the part that has the least work so far. It is a partition:
every unit is in exactly one part, for every n, whatever the weights. The weights are the seconds in scripts/ci_durations.json (`{kind: {unit: seconds}}`, made from
the reports and logs of a run by scripts/ci_durations.py); a unit that is not in the file weighs the median of the known ones of its kind (1 when there are none).
With no durations at all every unit weighs the same and `split` is the plain round robin of the sorted units (part i = the units i, i + n, i + 2n …), which is
what the scripts did before. Nothing here decides what is tested, only which job tests it: the gate of scripts/ci_parallel.py and scripts/test_ci_jobs.py still
require every unit exactly once."""
import json, pathlib, statistics, sys

HERE = pathlib.Path(__file__).resolve().parent
DURATIONS = HERE / "ci_durations.json"


def parse(spec):
    """`i/n` -> (i, n) with n >= 1 and 0 <= i < n; anything else ends the script with a message."""
    try: i, n = (int(x) for x in str(spec).split("/"))
    except ValueError: sys.exit(f"--shard {spec}: not i/n")
    if n < 1 or not 0 <= i < n: sys.exit(f"--shard {spec}: not i/n with n >= 1 and 0 <= i < n")
    return i, n


def table(path=None):
    """{kind: {unit: seconds}} of the durations file (empty when there is none or it cannot be read: the split is then the round robin)."""
    try: return json.loads((path or DURATIONS).read_text())
    except (OSError, ValueError): return {}


def weights(kind, ids, known=None):
    """{unit: weight}: the file's seconds, the median of the known ones for a unit that is not in it, 1 when nothing is known."""
    known = (table() if known is None else known).get(kind, {})
    seen = [float(known[i]) for i in ids if i in known]
    fill = statistics.median(seen) if seen else 1.0
    return {i: float(known[i]) if i in known else fill for i in ids}


def split(ids, weight, n):
    """n lists (longest unit first in each): the longest-processing-time partition of `ids`. Deterministic: ties go by id, then to the lowest part."""
    parts, load = [[] for _ in range(n)], [0.0] * n
    for u in sorted(ids, key=lambda u: (-weight[u], u)):
        k = min(range(n), key=lambda j: (load[j], j))
        parts[k].append(u); load[k] += weight[u]
    return parts


def pick(kind, ids, shard, known=None):
    """The units of part `shard` ("i/n") of `ids`, longest first."""
    i, n = parse(shard)
    ids = sorted(set(ids))
    return split(ids, weights(kind, ids, known), n)[i]
