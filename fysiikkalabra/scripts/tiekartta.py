"""Roadmap integrity check (work queue 70.1, B 325; plan docs/audits/2026-12-08-tiekartan-tilatiedot-suunnitelma.md §4–5).

Usage:
  python scripts/tiekartta.py check [--pulls pulls.json] [--repo OWNER/NAME]
  python scripts/tiekartta.py fetch [--repo OWNER/NAME] > pulls.json

`check` reads docs/tyojono.md, docs/tyojono-loki.md and docs/hyvaksynnat.md and compares them with the pull requests of
GitHub (REST, `pulls?state=all&per_page=100&page=N`, via `gh api`; with `--pulls` a saved list and no network). It changes
nothing and prints one line per finding: `VIKA <E-code> <text>` (exit status 1) or `HUOM <E-code> <text>` (exit 0).
`write` and `html` are work queue 70.2; E11–E13 and E15 need the derived model and come with it.

Rules (numbers of the plan §5):
  E1  a line that calls #N done (TEHTY, yhdistetty) while GitHub has it open or closed unmerged
  E2  a line that calls a merged #N open (luonnos, työn alla, odottaa yhdistämistä, avoin)
  E3  a line that calls a closed-unmerged #N open or in progress
  E5  the day log: a day's header count = its rows = GitHub's merged PRs of that Helsinki day
  E6  every merged PR from the log's first day on is in the log exactly once (exceptions: docs/tiekartta-poikkeukset.tsv)
  E7  a dependency (vasta N.k:n jälkeen, Edellyttää N.k, #NNNN, B NNN) points at something that exists
  E8  one step id and one `Varattu` branch on one line only (a line saying `rinnakkain` may repeat its id)
  E9  a log row's time is merged_at in Europe/Helsinki and sits under that local day
  E10 an `Arvio:` has a date, an estimator and a date of making; `check_generated_text` (run on docs/tiekartta.md once 70.2 writes it) allows no `%` or `~`
  E14 (note) a `Varattu` branch whose pull request is merged or closed, on a line without TEHTY
  E16 (note) docs/tyojono.md of 200 lines or more
Day log format (docs/tyojono-loki.md): `### YYYY-MM-DD (N)` and rows `- HH.MM #NNNN title`; a file with no such header
skips E5, E6 and E9 (the note says so). E4 is the generated roadmap's (70.2)."""
import argparse, datetime as dt, json, pathlib, re, subprocess, sys
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
HKI = ZoneInfo("Europe/Helsinki")
QUEUE_MAX_LINES = 200
STEP = r"\d+\.\d+[a-z]?"
DONE_WORDS = re.compile(r"yhdistetty|TEHTY", re.I)
OPEN_WORDS = re.compile(r"luonnos|työn alla|odottaa yhdistämistä|\bavoin\b|odottaa katselmointia", re.I)


class Finding:
    def __init__(self, code, text, fatal=True):
        self.code, self.text, self.fatal = code, text, fatal

    def __str__(self):
        return f"{'VIKA' if self.fatal else 'HUOM'} {self.code} {self.text}"


# ---------------------------------------------------------------- GitHub

def fetch_pulls(repo: str) -> list[dict]:
    out, page = [], 1
    while True:
        r = subprocess.run(["gh", "api", "-X", "GET", f"repos/{repo}/pulls", "-f", "state=all", "-f", "per_page=100", "-f", f"page={page}"],
                           capture_output=True, text=True, check=True)
        rows = json.loads(r.stdout)
        out += rows
        if len(rows) < 100:
            return out
        page += 1


def pr_state(p: dict) -> str:
    """merged | closed | draft | open"""
    if p.get("merged_at"):
        return "merged"
    if p.get("state") == "closed":
        return "closed"
    return "draft" if p.get("draft") else "open"


def helsinki(utc: str) -> dt.datetime:
    return dt.datetime.fromisoformat(utc.replace("Z", "+00:00")).astimezone(HKI)


# ---------------------------------------------------------------- the queue

def read(path) -> str:
    p = pathlib.Path(path)
    return p.read_text(encoding="utf-8") if p.is_file() else ""


def pr_claims(line: str):
    """(number, 'done'|'open') for each #N the line says something about; an open word near the reference wins."""
    refs = list(re.finditer(r"#(\d{2,5})\b", line))
    for i, m in enumerate(refs):
        lo = max(refs[i - 1].end() if i else 0, m.start() - 30)
        hi = min(refs[i + 1].start() if i + 1 < len(refs) else len(line), m.end() + 40)
        win = line[lo:hi]
        if OPEN_WORDS.search(win):
            yield int(m.group(1)), "open"
        elif DONE_WORDS.search(win):
            yield int(m.group(1)), "done"


def check_queue(queue: str, loki: str, approvals: str, pulls: dict[int, dict], branches: dict[str, dict]) -> list[Finding]:
    f: list[Finding] = []
    lines = queue.splitlines()
    if len(lines) >= QUEUE_MAX_LINES:
        f.append(Finding("E16", f"tyojono.md has {len(lines)} lines (must stay under {QUEUE_MAX_LINES})", False))
    known_steps = set(re.findall(rf"^\s*(?:[-*]\s+|#+\s+|\|\s*)?(?:\*\*)?({STEP})\b", queue, re.M)) | set(re.findall(rf"(?<![\w.])({STEP})(?![\w.])", loki))
    b_rows = set(re.findall(r"^\|\s*(\d+)\s*\|", approvals, re.M))
    seen_ids, seen_branches = {}, {}
    for n, line in enumerate(lines, 1):
        where = f"tyojono.md:{n}"
        for num, claim in pr_claims(line):
            p = pulls.get(num)
            if p is None:
                if pulls:
                    f.append(Finding("E7", f"{where}: #{num} is not a pull request of the repository"))
                continue
            st = pr_state(p)
            if claim == "done" and st != "merged":
                f.append(Finding("E1", f"{where}: #{num} is called done but is {st}"))
            elif claim == "open" and st == "merged":
                f.append(Finding("E2", f"{where}: #{num} is called open but is merged"))
            elif claim == "open" and st == "closed":
                f.append(Finding("E3", f"{where}: #{num} is called open but was closed without merging"))
        for m in re.finditer(rf"(?:vasta|Edellyttää|edellyttää)\s+(?:kohdan\s+)?({STEP}(?:\s*(?:,|ja|–|-)\s*{STEP})*)", line):
            for dep in re.findall(STEP, m.group(1)):
                if dep not in known_steps:
                    f.append(Finding("E7", f"{where}: dependency {dep} is not a step anywhere"))
        for m in re.finditer(r"\bB\s+(\d{2,3})\b", line):
            if b_rows and m.group(1) not in b_rows:
                f.append(Finding("E7", f"{where}: B {m.group(1)} has no row in hyvaksynnat.md"))
        sid = re.match(rf"\s*(?:[-*]\s+)?({STEP})\b", line)
        if sid:
            if sid.group(1) in seen_ids and "rinnakkain" not in line and "rinnakkain" not in lines[seen_ids[sid.group(1)] - 1]:
                f.append(Finding("E8", f"{where}: step {sid.group(1)} is also on line {seen_ids[sid.group(1)]}"))
            seen_ids.setdefault(sid.group(1), n)
        for m in re.finditer(r"Varattu:\s*([A-Za-z0-9._/-]+)", line):
            br = m.group(1).rstrip(".")
            if br in ("PR", "haara"):
                continue
            if br in seen_branches:
                f.append(Finding("E8", f"{where}: branch {br} is also on line {seen_branches[br]}"))
            seen_branches.setdefault(br, n)
            p = branches.get(br)
            if p and pr_state(p) in ("merged", "closed") and not DONE_WORDS.search(line):
                f.append(Finding("E14", f"{where}: Varattu {br}, but #{p['number']} is {pr_state(p)} and the line has no TEHTY", False))
        if re.search(r"\bArvio:", line) and not re.search(r"Arvio:\s*\d{4}-\d{2}-\d{2}\s*\([^)\d]*[^)\d\s][^)\d]*\d{4}-\d{2}-\d{2}\)", line):
            f.append(Finding("E10", f"{where}: Arvio needs `Arvio: YYYY-MM-DD (arvioija YYYY-MM-DD)`"))
    return f


def check_generated_text(text: str, name="tiekartta.md") -> list[Finding]:
    """E10: no percentage and no `~` estimate in the generated roadmap's text fields."""
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        if "%" in line or re.search(r"~\s*\d", line):
            out.append(Finding("E10", f"{name}:{n}: no % and no ~ estimate (state, x/y and dated estimates only)"))
    return out


# ---------------------------------------------------------------- the day log

def parse_log(loki: str):
    """[(header line no, 'YYYY-MM-DD', header count, [(row line no, 'HH.MM', pr number)])]"""
    days, cur = [], None
    for n, line in enumerate(loki.splitlines(), 1):
        h = re.match(r"###\s+(\d{4}-\d{2}-\d{2})\s*\((\d+)\)", line)
        if h:
            cur = (n, h.group(1), int(h.group(2)), [])
            days.append(cur)
            continue
        r = re.match(r"\s*[-*]\s+(\d{1,2})[.:](\d{2})\s+((?:#\d+[,\s]*)+)", line)
        if r and cur:
            for num in re.findall(r"#(\d+)", r.group(3)):
                cur[3].append((n, f"{int(r.group(1)):02d}.{r.group(2)}", int(num)))
        elif re.match(r"#{1,3}\s", line):
            cur = None
    return days


def parse_exceptions(text: str) -> set[tuple[str, int]]:
    """`<E-code><TAB><PR number><TAB><reason>`; a row without a reason is an error (ValueError)."""
    ex = set()
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 3 or not parts[1].strip().lstrip("#").isdigit() or not parts[2].strip():
            raise ValueError(f"tiekartta-poikkeukset.tsv line {n}: needs `<code><TAB><PR><TAB><reason>`")
        ex.add((parts[0].strip(), int(parts[1].strip().lstrip("#"))))
    return ex


def check_log(loki: str, pulls: dict[int, dict], exceptions=frozenset()) -> list[Finding]:
    days = parse_log(loki)
    if not days:
        return [Finding("E5", "tyojono-loki.md has no `### YYYY-MM-DD (N)` day headers: E5, E6 and E9 skipped", False)]
    f: list[Finding] = []
    merged = {n: helsinki(p["merged_at"]) for n, p in pulls.items()
              if p.get("merged_at") and p.get("base", {}).get("ref", "main") == "main"}
    by_day: dict[str, set[int]] = {}
    for num, t in merged.items():
        by_day.setdefault(t.date().isoformat(), set()).add(num)
    logged: dict[int, int] = {}
    for hn, day, count, rows in days:
        if count != len(rows):
            f.append(Finding("E5", f"tyojono-loki.md:{hn}: {day} says {count} but has {len(rows)} rows"))
        gh = by_day.get(day, set())
        if pulls and len(gh) != len(rows) and not ({("E5", x) for x in gh ^ {r[2] for r in rows}} <= set(exceptions)):
            f.append(Finding("E5", f"tyojono-loki.md:{hn}: {day} has {len(rows)} rows, GitHub merged {len(gh)} that day"))
        for rn, hhmm, num in rows:
            logged[num] = logged.get(num, 0) + 1
            if num in merged:
                t = merged[num]
                want = f"{t.hour:02d}.{t.minute:02d}"
                if t.date().isoformat() != day:
                    f.append(Finding("E9", f"tyojono-loki.md:{rn}: #{num} merged {t:%Y-%m-%d %H.%M} Helsinki, listed under {day}"))
                elif hhmm != want and ("E9", num) not in exceptions:
                    f.append(Finding("E9", f"tyojono-loki.md:{rn}: #{num} time {hhmm}, merged_at in Helsinki is {want}"))
            elif pulls and ("E6", num) not in exceptions:
                f.append(Finding("E6", f"tyojono-loki.md:{rn}: #{num} is not a merged pull request"))
    start = min(d[1] for d in days)
    for num, t in sorted(merged.items()):
        if t.date().isoformat() < start or ("E6", num) in exceptions:
            continue
        k = logged.get(num, 0)
        if k != 1:
            f.append(Finding("E6", f"#{num} (merged {t:%Y-%m-%d}) is in the log {k} times"))
    for num, k in logged.items():
        if k > 1 and ("E6", num) not in exceptions and not any(x.code == "E6" and f"#{num} " in x.text for x in f):
            f.append(Finding("E6", f"#{num} is in the log {k} times"))
    return f


# ---------------------------------------------------------------- the command

def run_check(pulls_list: list[dict], docs: "pathlib.Path | None" = None) -> list[Finding]:
    docs = docs or DOCS
    pulls = {p["number"]: p for p in pulls_list}
    branches = {}   # a branch with several pull requests: an open one wins, else the newest number
    for p in sorted(pulls_list, key=lambda x: x["number"]):
        r = p.get("head", {}).get("ref")
        if r and not (r in branches and pr_state(branches[r]) in ("open", "draft") and pr_state(p) in ("closed", "merged")):
            branches[r] = p
    queue, loki, appr = read(docs / "tyojono.md"), read(docs / "tyojono-loki.md"), read(docs / "hyvaksynnat.md")
    exc = parse_exceptions(read(docs / "tiekartta-poikkeukset.tsv"))
    out = check_queue(queue, loki, appr, pulls, branches) + check_log(loki, pulls, exc)
    out += check_generated_text(read(docs / "tiekartta.md"))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["check", "fetch"])
    ap.add_argument("--pulls", help="saved pulls list (JSON); no network")
    ap.add_argument("--repo", default="Hellsla/hellsla.github.io")
    a = ap.parse_args(argv)
    if a.cmd == "fetch":
        json.dump(fetch_pulls(a.repo), sys.stdout)
        return 0
    pulls = json.loads(pathlib.Path(a.pulls).read_text(encoding="utf-8")) if a.pulls else fetch_pulls(a.repo)
    found = run_check(pulls)
    for x in found:
        print(x)
    bad = sum(x.fatal for x in found)
    print(f"tiekartta check: {bad} vikaa, {len(found) - bad} huomautusta ({len(pulls)} PR:ää)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
