"""Rastien muoto (scripts/practice.py rasti_problems) ja pistesummat. Aja fysiikkalabra-kansiosta: python3 docs/audits/2027-01-02-ke1-sovella-koe/tarkista.py"""
import pathlib, re, sys
sys.path.insert(0, "scripts")
import practice

HERE = pathlib.Path(__file__).parent
for name in ("sovella.md", "koe.md"):
    f = HERE / name
    if not f.is_file(): continue
    for block in re.split(r"^## ", f.read_text(), flags=re.M)[1:]:
        head = block.splitlines()[0]
        m = re.search(r"\((\d+) p", head)
        rub = re.search(r"^### Rubriikki\n(.*?)(?=^### |^---|\Z)", block, re.M | re.S)
        if not (m and rub): continue
        total = 0
        for line in rub.group(1).strip().splitlines():
            part = line.split(")", 1)[0]
            crit = [c.strip() for c in line.split(")", 1)[1].split(" · ")]
            want = re.search(rf"^- \*\*{part}\)\*\*.*\((\d+) p\)\s*$", block, re.M)
            if not want or int(want.group(1)) != len(crit): print(name, head, part, "rasteja", len(crit), "pisteitä", want and want.group(1))
            total += len(crit)
            for c in crit:
                for msg in practice.rasti_problems(c, detail="x"): print(name, head, part, msg, "|", c)
        if total != int(m.group(1)): print(name, head, "summa", total, "≠", m.group(1))
    print(name, "tarkistettu")
