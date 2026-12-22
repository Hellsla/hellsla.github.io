#!/usr/bin/env python3
"""YO-tehtävien hakemisto: tietomuoto ja tarkistin (työjono 47.1; suunnitelma docs/audits/2026-12-04-yo-hakemisto-suunnitelma.md).

Usage:
  python scripts/yo_index.py check            skeema, avainten ehjyys, URL-mallit, luvut, pisteet; ei verkkoa; PASS = exit 0
  python scripts/yo_index.py check --online   lisäksi: jokainen koesivu haetaan kerran ja kerta, numero, nimi, pisteet ja ankkuri
                                              verrataan riveihin (HTML: sisällysluettelo tai otsikot, PDF: pdftotext);
                                              vara-linkki 200. Ei kuulu fysiikkalabra-ci:hin (tehtävä 47.2).
  python scripts/yo_index.py stats            rivien ja kertojen määrät (tila, kerta, ehdotettu moduuli, luvut)

Tiedot: yo/kerrat.json (koekerta: linkki, rakenne) ja yo/tehtavat.json (yksi rivi per tehtävä tai osatehtävä); skeema
yo/schema.json. Rivi sisältää vain viitteen: koekerta, tehtävän numero, oma aihe ja linkki. YTL:n tehtävänimi ja pisteet
tallennetaan vain koneelliseen tarkistukseen eivätkä koskaan näy sivulla; tehtävänantoa tai pisteytysohjetta ei kopioida
(fysiikkalabra/CLAUDE.md "Never"). Rakennus ei käy verkossa; vain `nakyvat()` valitsee, mitä sivu saa näyttää.
"""
import argparse, collections, datetime, json, pathlib, re, subprocess, sys, tempfile, time, urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT  # noqa: E402

YO = ROOT / "yo"
TILAT = ("luonnos", "tarkistettu", "hylatty")
TYYPIT = ("monivalinta", "laskenta", "selitys", "kuvaaja", "aineisto", "suunnittelu")
OPS = ("lops2019", "lops2016-sama", "lops2016-ero")
HTML_URL = re.compile(r"^https://tiedostot\.ylioppilastutkinto\.fi/kokeet/(\d{4}-\d\d-\d\d)_FY_fi/grading-instructions\.html$")
PDF_URL = re.compile(r"^https://info\.ylioppilastutkinto\.fi/hvp/(final|prel)/(\d{4})_([ks])_fy\.pdf$")
VARA_URL = re.compile(r"^https://www\.ylioppilastutkinto\.fi/fi/tutkinnon-suorittaminen/hyvan-vastauksen-piirteet/[a-z0-9-]+$")
ANKKURIT = ("question-nr-{n}", "{n}")
DATE = re.compile(r"^\d{4}-\d\d-\d\d$")
ID_OSA = re.compile(r"^[0-9a-z.]+$")
MAX_AIHE_SANAA = 12
UA = "ruukkilabra-yo-linkkitarkistus"
REQUIRED_KERTA = ("id", "kausi", "tyyppi", "linkki", "ankkuri", "vara", "tehtavat", "pisteet", "lahde", "luettu")
REQUIRED_ROW = ("id", "kerta", "tehtava", "nimi", "osa", "pisteet", "aihe", "luvut", "linkki", "luettu", "tarkistus")


SCHEMA = json.loads((YO / "schema.json").read_text(encoding="utf-8")) if (YO / "schema.json").exists() else None


def schema_keys(name):
    """Sallitut ja pakolliset avaimet skeemasta (ei ulkopuolista riippuvuutta)."""
    d = SCHEMA["definitions"][name]
    return set(d["properties"]), set(d["required"]), d


def load(root=None):
    base = (root or ROOT) / "yo"
    return (json.loads((base / "kerrat.json").read_text(encoding="utf-8")),
            json.loads((base / "tehtavat.json").read_text(encoding="utf-8")))


def lesson_ids(root=None):
    cur = json.loads(((root or ROOT) / "curriculum.json").read_text(encoding="utf-8"))
    return {l["id"] for v in cur.values() if isinstance(v, dict) for l in v.get("lessons", [])}


def points_of(kerta, n):
    """Tehtävän n pisteet kerran rakenteesta: pisteet = {"2-8": 15, ...} (alku-loppu)."""
    for rng, p in kerta["pisteet"].items():
        a, b = (int(x) for x in rng.split("-"))
        if a <= n <= b: return p
    return None


def is_fictional(row):
    return str(row.get("id", "")).startswith("KUVITTEELLINEN") or str(row.get("kerta", "")).startswith("KUVITTEELLINEN")


def expected_link(kerta, n):
    if kerta["tyyppi"] == "html": return kerta["linkki"] + "#" + kerta["ankkuri"].format(n=n)
    return kerta["linkki"]


def validate(kerrat, rows, lessons, today=None):
    """-> (errors, warnings). Kone tarkistaa; mikään rivi ei muutu."""
    err, warn = [], []
    today = today or datetime.date.today()
    by = {}
    prev = ""
    if SCHEMA is not None:
        for k in kerrat:
            for x in sorted(set(k) - schema_keys("kerta")[0]): err.append(f"kerta {k.get('id')}: tuntematon kenttä {x}")
        for r in rows:
            for x in sorted(set(r) - schema_keys("rivi")[0]): err.append(f"{r.get('id')}: tuntematon kenttä {x}")
            tk = r.get("tarkistus")
            if isinstance(tk, dict):
                for x in sorted(set(tk) - set(schema_keys("rivi")[2]["properties"]["tarkistus"]["properties"])): err.append(f"{r.get('id')}: tuntematon tarkistus-kenttä {x}")
                if "kone" in tk and not DATE.match(str(tk["kone"])): err.append(f"{r.get('id')}: tarkistus.kone ei ole päivämäärä")
    for k in kerrat:
        for f in REQUIRED_KERTA:
            if f not in k: err.append(f"kerta {k.get('id')}: kenttä {f} puuttuu")
        kid = k.get("id", "")
        if not DATE.match(str(kid)): err.append(f"kerta {kid}: id ei ole päivämäärä"); continue
        if kid in by: err.append(f"kerta {kid}: kahdesti")
        if kid <= prev: err.append(f"kerta {kid}: ei nousevassa järjestyksessä")
        prev = kid; by[kid] = k
        if k.get("tyyppi") == "html":
            m = HTML_URL.match(k.get("linkki", ""))
            if not m: err.append(f"kerta {kid}: HTML-linkin malli väärä")
            elif m.group(1) != kid: err.append(f"kerta {kid}: linkin päivä {m.group(1)} ei vastaa id:tä")
            if k.get("ankkuri") not in ANKKURIT: err.append(f"kerta {kid}: ankkuri {k.get('ankkuri')!r} ei ole {ANKKURIT}")
        elif k.get("tyyppi") == "pdf":
            m = PDF_URL.match(k.get("linkki", ""))
            if not m: err.append(f"kerta {kid}: PDF-linkin malli väärä")
            else:
                kausi = "k" if int(kid[5:7]) < 7 else "s"
                if m.group(2) != kid[:4] or m.group(3) != kausi: err.append(f"kerta {kid}: PDF-linkin vuosi/kausi ei vastaa id:tä")
            if k.get("ankkuri") is not None: err.append(f"kerta {kid}: PDF:llä ei ole ankkuria")
        else:
            err.append(f"kerta {kid}: tyyppi {k.get('tyyppi')!r} ei ole html eikä pdf")
        if k.get("vara") is not None and not VARA_URL.match(k["vara"]): err.append(f"kerta {kid}: vara-linkin malli väärä")
        if k.get("vara") is None: warn.append(f"kerta {kid}: vara-linkki puuttuu")
        tl = k.get("tehtavat")
        if not (isinstance(tl, list) and len(tl) == 2 and all(isinstance(x, int) for x in tl) and tl[0] <= tl[1]):
            err.append(f"kerta {kid}: tehtavat pitää olla [ensimmäinen, viimeinen]"); continue
        for n in range(tl[0], tl[1] + 1):
            if n >= 2 and points_of(k, n) is None: err.append(f"kerta {kid}: tehtävällä {n} ei ole pisteitä rakenteessa")
    ids = set()
    per_task = collections.defaultdict(list)
    for r in rows:
        rid = r.get("id", "?")
        for f in REQUIRED_ROW:
            if f not in r: err.append(f"{rid}: kenttä {f} puuttuu")
        if is_fictional(r): err.append(f"{rid}: kuvitteellinen esimerkki ei kuulu tiedostoon"); continue
        if rid in ids: err.append(f"{rid}: id kahdesti")
        ids.add(rid)
        k = by.get(r.get("kerta"))
        if not k: err.append(f"{rid}: kerta {r.get('kerta')!r} ei ole kerrat.json:ssa"); continue
        n, osa = r.get("tehtava"), r.get("osa")
        if not isinstance(n, int) or not (k["tehtavat"][0] <= n <= k["tehtavat"][1]):
            err.append(f"{rid}: tehtävä {n!r} ei ole kerran {k['id']} tehtävissä {k['tehtavat']}"); continue
        if not (isinstance(osa, str) and (osa == "-" or ID_OSA.match(osa))): err.append(f"{rid}: osa {osa!r} väärä")
        else:
            want = f"{k['id']}-t{n}" + ("" if osa == "-" else f"-{osa}")
            if rid != want: err.append(f"{rid}: id pitäisi olla {want}")
        if r.get("linkki") != expected_link(k, n): err.append(f"{rid}: linkki ei ole {expected_link(k, n)}")
        if not (isinstance(r.get("nimi"), str) and 0 < len(r["nimi"]) <= 100): err.append(f"{rid}: nimi puuttuu tai on yli 100 merkkiä")
        p = r.get("pisteet")
        if p is not None and not (isinstance(p, int) and p > 0): err.append(f"{rid}: pisteet {p!r} väärä")
        if osa == "-" and n >= 2 and p is not None and p != points_of(k, n): err.append(f"{rid}: pisteet {p} ≠ rakenteen {points_of(k, n)}")
        if not DATE.match(str(r.get("luettu", ""))): err.append(f"{rid}: luettu ei ole päivämäärä")
        tk = r.get("tarkistus")
        tila = tk.get("tila") if isinstance(tk, dict) else None
        if tila not in TILAT: err.append(f"{rid}: tarkistus.tila {tila!r} ei ole {TILAT}"); continue
        luvut = r.get("luvut")
        if not isinstance(luvut, list): err.append(f"{rid}: luvut ei ole lista"); luvut = []
        for l in luvut:
            if l not in lessons: err.append(f"{rid}: luku {l!r} ei ole curriculum.json:ssa")
        if r.get("tyyppi") is not None and r["tyyppi"] not in TYYPIT: err.append(f"{rid}: tyyppi {r['tyyppi']!r} väärä")
        if r.get("ops") is not None and r["ops"] not in OPS: err.append(f"{rid}: ops {r['ops']!r} väärä")
        if r.get("ops") == "lops2016-ero" and not r.get("ero"): err.append(f"{rid}: ops lops2016-ero vaatii kentän ero")
        aihe = r.get("aihe")
        if aihe is not None:
            if not isinstance(aihe, str) or not aihe.strip(): err.append(f"{rid}: aihe tyhjä")
            else:
                if len(aihe.split()) > MAX_AIHE_SANAA: err.append(f"{rid}: aihe on yli {MAX_AIHE_SANAA} sanaa (viite, ei tehtävänanto)")
                if re.search(r"\d", aihe): err.append(f"{rid}: aiheessa on numero (ei lukuarvoja)")
                if "?" in aihe: err.append(f"{rid}: aihe on kysymys (ei kysymyksen sanamuotoa)")
        if tila == "tarkistettu":
            if not aihe: err.append(f"{rid}: tarkistettu rivi tarvitsee aiheen")
            if not luvut: err.append(f"{rid}: tarkistettu rivi tarvitsee luvun")
            if luvut and r.get("paaluku") not in luvut: err.append(f"{rid}: paaluku puuttuu tai ei ole luvuissa")
            if not (tk.get("toinen") and DATE.match(str(tk.get("pvm", "")))): err.append(f"{rid}: tarkistettu rivi tarvitsee toisen lukijan ja päivän")
            if osa == "-" and n >= 2: warn.append(f"{rid}: tarkistettu rivi on tehtävätasolla (osatehtävä puuttuu)")
        if r.get("paaluku") is not None and r["paaluku"] not in luvut: err.append(f"{rid}: paaluku ei ole luvuissa")
        per_task[(k["id"], n)].append(r)
    for (kid, n), rs in per_task.items():
        if any(x.get("osa") == "-" for x in rs):
            if len(rs) > 1: err.append(f"{kid} t{n}: rivi osa=- ei voi olla muiden osien kanssa")
        else:
            ps = [x.get("pisteet") for x in rs]
            if all(isinstance(p, int) for p in ps) and sum(ps) != points_of(by[kid], n):
                err.append(f"{kid} t{n}: osien pisteet {sum(ps)} ≠ tehtävän {points_of(by[kid], n)}")
    for k in kerrat:
        for n in range(k["tehtavat"][0], k["tehtavat"][1] + 1):
            if n >= 2 and (k["id"], n) not in per_task: err.append(f"kerta {k['id']}: tehtävältä {n} puuttuu rivi")
    per_luku = collections.Counter(l for r in nakyvat(rows) for l in r["luvut"])
    for l, c in sorted(per_luku.items()):
        if c > 6: warn.append(f"luku {l}: {c} tarkistettua riviä (enintään 6 näytetään)")
    if per_luku:
        for l in sorted(lessons):
            if 0 < per_luku.get(l, 0) < 3: warn.append(f"luku {l}: vain {per_luku[l]} tarkistettua riviä (normaalisti 3–6)")
    if kerrat:
        newest = datetime.date.fromisoformat(kerrat[-1]["id"])
        if (today - newest).days > 8 * 30: warn.append(f"viimeisin kerta {kerrat[-1]['id']} on yli 8 kuukautta vanha: päivitys")
    return err, warn


def nakyvat(rows):
    """Rivit, jotka sivu saa näyttää: vain tila = tarkistettu; kuvitteellinen ei koskaan. Rakennus kutsuu tätä, ei verkkoa."""
    return [r for r in rows if not is_fictional(r) and isinstance(r.get("tarkistus"), dict)
            and r["tarkistus"].get("tila") == "tarkistettu" and r.get("luvut")]


def lesson_order(lid):
    """Luvun paikka kurssijärjestyksessä: (kurssin numero, luvun numero); tuntematon tunnus viimeiseksi."""
    m = re.fullmatch(r"fy(\d+)-(\d+)", lid)
    return (int(m.group(1)), int(m.group(2))) if m else (99, 0)


def rows_for_lesson(lid, rows, kerrat, limit=6):
    """Luvun lopun lohkon rivit (47.4; suunnitelman kohta 9): vain `nakyvat()`; rivi näytetään siinä luvussa, jossa sen
    viimeinen tarvittava asia on opittu eli `luvut`-listan viimeisimmässä luvussa; vanhan opetussuunnitelman rivi vain jos
    `ops` ei ole lops2016-ero; uusin kerta ensin, enintään `limit`. Ei verkkoa."""
    kausi = {k["id"]: k for k in kerrat}
    out = [r for r in nakyvat(rows) if r["kerta"] in kausi and r.get("ops") != "lops2016-ero"
           and max(r["luvut"], key=lesson_order) == lid]
    out.sort(key=lambda r: (r["tehtava"], r["osa"]))
    out.sort(key=lambda r: r["kerta"], reverse=True)
    return out[:limit]


def row_ref(row):
    """Tehtävän numero rivin viitteeksi: osa `6.3` sellaisenaan, `b` tehtävän perässä (`4b`), ei osia = tehtävän numero."""
    osa = row["osa"]
    if osa == "-": return str(row["tehtava"])
    return osa if re.match(r"^\d+\.\d+$", osa) else f"{row['tehtava']}{osa}"


def lesson_block(lid, T, esc, root=None):
    """Luvun lopun YO-lohko (47.4): suljettu <details>, jossa jokainen rivi on yksi linkki (kerta, tehtävän numero, oma aihe).
    Tyhjä merkkijono, jos luvulla ei ole tarkistettuja rivejä. Ei YTL:n nimeä, ei pisteitä, ei tehtävätekstiä."""
    kerrat, rows = load(root)
    chosen = rows_for_lesson(lid, rows, kerrat)
    if not chosen: return ""
    by = {k["id"]: k for k in kerrat}
    items = []
    for r in chosen:
        year, season = by[r["kerta"]]["kausi"].split()
        ref = T("yo.kevat" if season == "kevät" else "yo.syksy", y=year) + " · " + T("yo.task", n=row_ref(r))
        aihe = r["aihe"]
        items.append(
            f'<li><a class="yo-row" href="{esc(r["linkki"])}" target="_blank" rel="noopener noreferrer">'
            f'<span class="yo-text"><span class="yo-ref">{esc(ref)}</span> <span class="yo-topic" lang="fi">{esc(aihe)}</span> '
            f'<span class="visually-hidden">{esc(T("yo.open"))}</span></span>'   # no aria-label: it would hide the topic's lang="fi" from a screen reader
            f'<span class="yo-ext" aria-hidden="true">\u2197</span></a></li>')
    return (f'<details class="fold yo-fold" data-fold="yo-hakemisto"><summary><span class="fold-title">{esc(T("yo.title"))}</span></summary>'
            f'<div class="fold-body"><p class="yo-hint">{esc(T("yo.hint"))}</p><ul class="yo-list">{"".join(items)}</ul></div></details>')


# ---- verkkotarkistus ---------------------------------------------------------------------------------------------------
def fetch(url, tries=3):
    """-> (HTTP-tila tai None, tavut). Uudelleenyritys kahdesti; ei lähetä mitään henkilötietoja."""
    last = (None, b"")
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as resp: return resp.status, resp.read()
        except urllib.error.HTTPError as e:
            last = (e.code, b"")
            if e.code in (403, 404, 410): return last
        except Exception:
            last = (None, b"")
        time.sleep(1 + i)
    return last


def _text(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&#8211;", "–").replace("&quot;", '"').replace("&#39;", "'")
    return re.sub(r"\s+", " ", s).strip()


def parse_html(html):
    """{numero: (nimi, pisteet)} ja ankkurijoukko; kaksi YTL:n sivupohjaa: sisällysluettelo (question-nr-N) ja otsikot (id="N")."""
    out = {}
    anchors = set(re.findall(r'id="(question-nr-\d+)"', html))
    for n, name, p in re.findall(r'<li data-list-number="(\d+)\."[^>]*>.*?<a href="#question-nr-\d+">(.*?)</a>.*?(\d+) p\.</span>', html, re.S):
        out[int(n)] = (_text(name), int(p))
    if not out:
        for n, name, p in re.findall(r'id="(\d+)"><h3 class="exam-question-title"><strong[^>]*>\d+\. </strong>\s*(.*?)<span class="e-score[^>]*>(\d+) p\.', html, re.S):
            out[int(n)] = (_text(name), int(p)); anchors.add(n)
    return out, anchors


def parse_pdf_text(txt):
    """{numero: (nimi, pisteet)} pdftotext-tekstistä: rivi `N. Nimi (P p.)` ."""
    out = {}
    for n, name, p in re.findall(r"^\s*(\d{1,2})\.\s+([^\n(]+?)\s*\((\d+)\s?p\.?\)\s*$", txt, re.M):
        out.setdefault(int(n), (_text(name), int(p)))
    return out


def norm(s):
    return re.sub(r"[^0-9a-zåäö]+", "", s.casefold())


def check_online(kerrat, rows, fetcher=fetch, pdftotext=None):
    """-> (errors, warnings). Jokainen sivu haetaan kerran."""
    err, warn = [], []
    pdftotext = pdftotext or (lambda data: subprocess.run(["pdftotext", "-layout", "-", "-"], input=data, capture_output=True, timeout=120).stdout.decode("utf-8", "replace"))
    for k in kerrat:
        st, body = fetcher(k["linkki"])
        if st != 200: err.append(f"kerta {k['id']}: {k['linkki']} palautti {st}"); continue
        if k["tyyppi"] == "html":
            page, anchors = parse_html(body.decode("utf-8", "replace"))
        else:
            page, anchors = parse_pdf_text(pdftotext(body)), set()
        if not page: err.append(f"kerta {k['id']}: sivulta ei löytynyt tehtäväluetteloa"); continue
        lo, hi = k["tehtavat"]
        for n in sorted(page):
            if n >= 2 and not (lo <= n <= hi): err.append(f"kerta {k['id']}: sivulla on tehtävä {n}, kerran rakenne on {lo}–{hi}")
        for n in range(lo, hi + 1):
            if n not in page: err.append(f"kerta {k['id']}: tehtävä {n} puuttuu sivulta")
        for r in (x for x in rows if x["kerta"] == k["id"]):
            n = r["tehtava"]
            if n not in page: err.append(f"{r['id']}: tehtävää {n} ei löydy sivulta"); continue
            name, p = page[n]
            if norm(name) != norm(r["nimi"]): err.append(f"{r['id']}: nimi {r['nimi']!r} ≠ sivun {name!r}")
            if r["osa"] == "-" and r["pisteet"] is not None and r["pisteet"] != p: err.append(f"{r['id']}: pisteet {r['pisteet']} ≠ sivun {p}")
            if k["tyyppi"] == "html" and k["ankkuri"].format(n=n) not in anchors: err.append(f"{r['id']}: ankkuri #{k['ankkuri'].format(n=n)} puuttuu sivulta")
        if k.get("vara"):
            st2, _ = fetcher(k["vara"])
            if st2 != 200: err.append(f"kerta {k['id']}: vara {k['vara']} palautti {st2}")
    return err, warn


def stats(kerrat, rows):
    lines = [f"kertoja {len(kerrat)}, rivejä {len(rows)}"]
    lines.append("tila: " + ", ".join(f"{t} {c}" for t, c in sorted(collections.Counter(r["tarkistus"]["tila"] for r in rows).items())))
    lines.append("kerta: " + ", ".join(f"{k} {c}" for k, c in sorted(collections.Counter(r["kerta"] for r in rows).items())))
    lines.append("ehdotettu moduuli (auditin otos, ei valmis luokitus): "
                 + ", ".join(f"{m} {c}" for m, c in sorted(collections.Counter(r["ehdotus"]["moduuli"] for r in rows if r.get("ehdotus")).items())))
    lines.append("näkyviä rivejä sivulle: " + str(len(nakyvat(rows))))
    lines.append("luvuittain (tarkistetut): " + (", ".join(f"{l} {c}" for l, c in sorted(collections.Counter(l for r in nakyvat(rows) for l in r["luvut"]).items())) or "–"))
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("--online", action="store_true")
    sub.add_parser("stats")
    a = ap.parse_args(argv)
    kerrat, rows = load()
    if a.cmd == "stats": print(stats(kerrat, rows)); return 0
    err, warn = validate(kerrat, rows, lesson_ids())
    if a.online:
        e2, w2 = check_online(kerrat, rows); err += e2; warn += w2
    for w in warn[:40]: print("WARN", w)
    if len(warn) > 40: print(f"WARN ... {len(warn) - 40} muuta varoitusta")
    for e in err[:80]: print("FAIL", e)
    if len(err) > 80: print(f"FAIL ... {len(err) - 80} muuta virhettä")
    print(("PASS" if not err else "FAIL") + f": {len(kerrat)} kertaa, {len(rows)} riviä" + (" (verkossa)" if a.online else ""))
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main())
