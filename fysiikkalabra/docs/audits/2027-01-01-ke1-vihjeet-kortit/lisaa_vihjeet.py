"""Writes the hints of parit.json + vihjeet-kaannokset.md into the tasks' `mistakes` (fi, en, fi-easy). Run in fysiikkalabra/."""
import json, pathlib, re

D = pathlib.Path(__file__).resolve().parent
ROOT = D.parents[2]
LANG = {"fi": 0, "en": 1, "fi-easy": 2}


def texts():
    rows = re.findall(r"^\| (V\d\d) \| (.*?) \| (.*?) \| (.*?) \|$", (D / "vihjeet-kaannokset.md").read_text(encoding="utf-8"), re.M)
    def tex(s): return s.replace("mol/l", r"$\text{mol/}\textsf{l}$").replace("NaCl", r"$\ce{NaCl}$")
    return {r[0]: [tex(x) for x in r[1:]] for r in rows}


def pairs():
    out = {}
    for p in json.loads((D / "parit.json").read_text(encoding="utf-8")):
        out.setdefault(p["task"], []).append(p)
    return out


def main():
    t, by = texts(), pairs()
    for lang, k in LANG.items():
        for lesson, indent in (("ke1-7", None), ("ke1-8", None)):
            f = ROOT / "content" / lang / "KE1" / lesson / "exercises" / "exercises.json"
            s = f.read_text(encoding="utf-8")
            d = json.loads(s)
            indent = next(n for n in (1, 2) if json.dumps(d, indent=n, ensure_ascii=False) == s.rstrip("\n"))
            for level in d.values():
                for e in level:
                    if e["id"] in by:
                        e["mistakes"] = [{"value": p["value"], "feedback": t[p["hint"]][k]} for p in by[e["id"]]]
            f.write_text(json.dumps(d, indent=indent, ensure_ascii=False) + ("\n" if s.endswith("\n") else ""), encoding="utf-8")
            print(f.relative_to(ROOT))


if __name__ == "__main__":
    main()
