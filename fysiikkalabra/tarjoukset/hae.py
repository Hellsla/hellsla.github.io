#!/usr/bin/env python3
"""Tarjousapuri: hakee toivelistan tuotteiden hinnat ja aihepiirien alennukset kauppojen sivuilta (työjono 62).

Opettajan oma sivu https://ruukkilab.fi/tarjoukset/ (opettaja 2026-12-06), ei oppimateriaalia. Työnkulku
.github/workflows/tarjoukset.yml ajaa tämän kerran päivässä ja vie tuloksen suoraan julkaisurepoon; sivu ei kulje
build.py:n eikä site/:n kautta. Vain Pythonin vakiokirjasto.

    python tarjoukset/hae.py aja --ulos DIR [--edellinen DIR/data.json]   hae hinnat, kirjoita DIR/index.html ja DIR/data.json
    python tarjoukset/hae.py tutki URL [URL ...]                          mitä sivulta löytyy (robots, rakenteinen data, linkit)

Mitä haetaan, on tiedostossa toivelista.json (README.md kertoo muodon). Hinnat luetaan sivun rakenteisesta datasta
(schema.org Product ja Offer JSON-LD:nä, product:price-metatiedot, Shopify-kaupan products.json), ei kauppakohtaisilla
kaapimilla. Kohteliaisuus: robots.txt:ää noudatetaan, saman kaupan hakujen välissä odotetaan, hakujen määrä on rajattu
ja jokainen sivu haetaan enintään kerran ajossa. Sivu, jota ei saa hakea tai josta hintaa ei löydy, näkyy sivulla syineen.
"""
import argparse, datetime, email.utils, html, json, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request, urllib.robotparser
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
UA = "tarjousapuri/1.0 (oma hintaseuranta; kerran paivassa)"
AGENT = "tarjousapuri"
TIMEOUT, MAX_BYTES, MAX_REQUESTS, DELAY, MAX_DELAY = 20, 3_000_000, 80, 3.0, 30.0
KEEP_DAYS, REF_DAYS, STALE_DAYS = 120, 30, 30
TIP_DAYS, TIPS_PER_FEED = 14, 40
FEED_LINK = re.compile(r"<link\s[^>]*type\s*=\s*[\"']application/(?:rss|atom)\+xml[\"'][^>]*>", re.I)
LD = re.compile(r"<script[^>]*type\s*=\s*[\"']application/ld\+json[\"'][^>]*>(.*?)</script>", re.S | re.I)
META = re.compile(r"<meta\s[^>]*>", re.I)
ATTR = re.compile(r"([a-zA-Z:-]+)\s*=\s*(?:\"([^\"]*)\"|'([^']*)')")
LINK = re.compile(r"<a\s[^>]*href\s*=\s*[\"']([^\"'#]+)[\"'][^>]*>(.*?)</a>", re.S | re.I)
HINTS = re.compile(r"ale\b|/ale|tarjou|rss|deal|kampanj|outlet|poisto|lego|lautapel|palapel|sisustu|rakennussarj", re.I)


class Net:
    """Kaikki verkkohaut: robots.txt, odotus kaupan sisällä, hakujen katto. Testit antavat oman `open_`-funktion."""

    def __init__(self, open_=None, sleep=time.sleep, delay=DELAY):
        self.open_, self.sleep, self.delay = open_ or self._open, sleep, delay
        self.robots, self.last, self.count, self.cache = {}, {}, 0, {}

    @staticmethod
    def _open(url):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json;q=0.9,*/*;q=0.5",
                                                   "Accept-Language": "fi"})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status, r.read(MAX_BYTES).decode(r.headers.get_content_charset() or "utf-8", "replace")

    def _robots(self, host):
        if host not in self.robots:
            rp = urllib.robotparser.RobotFileParser()
            try:
                _, text = self.open_(f"https://{host}/robots.txt")
                rp.parse(text.splitlines())
            except urllib.error.HTTPError as e:
                if e.code >= 500 or e.code in (401, 403):
                    rp = None                       # kauppa ei kerro sääntöjään tai torjuu meidät: ei haeta
                else:
                    rp.parse([])                    # ei robots.txt:ää: saa hakea
            except Exception:
                rp = None
            self.robots[host] = rp
        return self.robots[host]

    def get(self, url):
        """(teksti, None) tai (None, syy)."""
        if url in self.cache:
            return self.cache[url]
        self.cache[url] = out = self._get(url)
        return out

    def _get(self, url):
        u = urllib.parse.urlsplit(url)
        if u.scheme != "https" or not u.hostname:
            return None, "osoitteen pitää alkaa https://"
        rp = self._robots(u.hostname)
        if rp is None:
            return None, "kaupan robots.txt:ää ei saatu luettua"
        if not rp.can_fetch(AGENT, url):
            return None, "kaupan robots.txt kieltää haun"
        if self.count >= MAX_REQUESTS:
            return None, f"ajon hakukatto ({MAX_REQUESTS}) täyttyi"
        wait = min(max(self.delay, float(rp.crawl_delay(AGENT) or 0)), MAX_DELAY)
        since = time.monotonic() - self.last.get(u.hostname, -1e9)
        if since < wait:
            self.sleep(wait - since)
        self.count += 1
        try:
            status, text = self.open_(url)
        except urllib.error.HTTPError as e:
            return None, f"kauppa vastasi {e.code}"
        except Exception as e:
            return None, f"haku epäonnistui ({type(e).__name__})"
        finally:
            self.last[u.hostname] = time.monotonic()
        return (text, None) if status == 200 else (None, f"kauppa vastasi {status}")


# ---------- rakenteinen data ----------

def _num(v):
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v) if v > 0 else None
    s = re.sub(r"[^\d.,]", "", str(v))
    if not s:
        return None
    if "," in s and "." in s:                       # 1.299,00 tai 1,299.00: viimeinen merkki on desimaalierotin
        dec = "," if s.rfind(",") > s.rfind(".") else "."
        s = s.replace("." if dec == "," else ",", "").replace(dec, ".")
    else:
        s = s.replace(",", ".")
    try:
        f = float(s)
    except ValueError:
        return None
    return f if f > 0 else None


def _types(node):
    t = node.get("@type")
    return [str(x) for x in (t if isinstance(t, list) else [t]) if x]


def _text(v):
    if isinstance(v, dict):
        v = v.get("name") or v.get("url") or v.get("@id")
    if isinstance(v, list):
        v = v[0] if v else None
        return _text(v)
    return html.unescape(str(v)).strip() if v not in (None, "") else None


def _offer(o):
    """Yhdestä Offer/AggregateOffer-solmusta (hinta, alkuperäinen hinta, valuutta, saatavuus)."""
    if not isinstance(o, dict):
        return None
    price = _num(o.get("price")) or _num(o.get("lowPrice"))
    cur, orig = o.get("priceCurrency"), None
    specs = o.get("priceSpecification")
    for s in (specs if isinstance(specs, list) else [specs] if isinstance(specs, dict) else []):
        if not isinstance(s, dict):
            continue
        p, kind = _num(s.get("price")), str(s.get("priceType") or "")
        cur = cur or s.get("priceCurrency")
        if re.search(r"Strikethrough|ListPrice|SRP|MSRP", kind, re.I):
            orig = max(orig or 0, p or 0) or None
        elif p and not price:
            price = p
    if not price:
        return None
    avail = str(o.get("availability") or "").rsplit("/", 1)[-1] or None
    return {"hinta": price, "alkuperainen": orig if orig and orig > price else None, "valuutta": cur, "saatavuus": avail}


def _walk(node, found):
    if isinstance(node, list):
        for x in node:
            _walk(x, found)
    elif isinstance(node, dict):
        if any(t in ("Product", "ProductGroup", "IndividualProduct") for t in _types(node)):
            found.append(node)
        for k, v in node.items():
            if k != "offers" and isinstance(v, (dict, list)):
                _walk(v, found)


def products(text, base):
    """Sivun tuotteet rakenteisesta datasta: lista {nimi, url, hinta, alkuperainen, valuutta, saatavuus}."""
    nodes = []
    for raw in LD.findall(text):
        try:
            _walk(json.loads(raw.strip(), strict=False), nodes)
        except ValueError:
            continue
    out, seen = [], set()
    for n in nodes:
        offers = n.get("offers")
        cands = [c for c in (_offer(o) for o in (offers if isinstance(offers, list) else [offers])) if c]
        if not cands:
            continue
        best = min(cands, key=lambda c: c["hinta"])
        name = _text(n.get("name"))
        url = _text(n.get("url")) or (_text(offers.get("url")) if isinstance(offers, dict) else None) or base
        url = urllib.parse.urljoin(base, url)
        if not name or not url.startswith("https://") or (url, best["hinta"]) in seen:
            continue
        seen.add((url, best["hinta"]))
        out.append({"nimi": name[:200], "url": url, **best})
    return out


def metas(text):
    out = {}
    for tag in META.findall(text):
        a = {k.lower(): html.unescape(v1 or v2) for k, v1, v2 in ATTR.findall(tag)}
        key = a.get("property") or a.get("name") or a.get("itemprop")
        if key and "content" in a:
            out.setdefault(key.lower(), a["content"])
    return out


def product_page(text, url):
    """Yhden tuotesivun hinta: JSON-LD ensin, muuten product:price-metatiedot."""
    ps = products(text, url)
    if ps:
        same = [p for p in ps if p["url"].split("?")[0].rstrip("/") == url.split("?")[0].rstrip("/")]
        return (same or ps)[0]
    m = metas(text)
    price = _num(m.get("product:price:amount") or m.get("og:price:amount") or m.get("price"))
    if not price:
        return None
    orig = _num(m.get("product:original_price:amount"))
    return {"nimi": (m.get("og:title") or "")[:200] or None, "url": url, "hinta": price,
            "alkuperainen": orig if orig and orig > price else None,
            "valuutta": m.get("product:price:currency") or m.get("og:price:currency") or m.get("pricecurrency"),
            "saatavuus": (m.get("product:availability") or m.get("og:availability") or "").rsplit("/", 1)[-1] or None}


def shopify(text, url, net):
    """Shopify-kaupan kokoelmasivu: sama osoite + /products.json antaa hinnan ja vertailuhinnan."""
    u = urllib.parse.urlsplit(url)
    if "cdn.shopify.com" not in text or "/collections/" not in u.path:
        return []
    body, err = net.get(urllib.parse.urlunsplit((u.scheme, u.netloc, u.path.rstrip("/") + "/products.json", "limit=250", "")))
    if err:
        return []
    try:
        items = json.loads(body).get("products") or []
    except (ValueError, AttributeError):
        return []
    out = []
    for p in items:
        vs = [v for v in (p.get("variants") or []) if _num(v.get("price"))]
        if not vs or not p.get("handle"):
            continue
        v = min(vs, key=lambda v: _num(v["price"]))
        price, orig = _num(v["price"]), _num(v.get("compare_at_price"))
        out.append({"nimi": str(p.get("title") or "")[:200], "url": f"https://{u.netloc}/products/{p['handle']}", "hinta": price,
                    "alkuperainen": orig if orig and orig > price else None, "valuutta": "EUR",
                    "saatavuus": "InStock" if any(x.get("available") for x in vs) else "OutOfStock"})
    return out


def shop(url):
    h = urllib.parse.urlsplit(url).hostname or ""
    return h[4:] if h.startswith("www.") else h


ECB = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
RATE = re.compile(r"currency=['\"]([A-Z]{3})['\"]\s+rate=['\"]([\d.]+)['\"]")


class Rates:
    """Muun EU-maan kaupan hinta euroiksi EKP:n päivän viitekurssilla; kurssit haetaan vasta, kun niitä tarvitaan."""

    def __init__(self, net):
        self.net, self.table = net, None

    def eur(self, p):
        """Tuote euroissa (kenttä `valuutta_alkup` kertoo muunnoksen) tai None, jos valuutalle ei ole kurssia."""
        cur = (p.get("valuutta") or "EUR").upper()
        if cur == "EUR":
            return p
        if self.table is None:
            text, err = self.net.get(ECB)
            self.table = {} if err else {c: float(r) for c, r in RATE.findall(text) if float(r) > 0}
        rate = self.table.get(cur)
        if not rate:
            return None
        q = dict(p, hinta=round(p["hinta"] / rate, 2), valuutta="EUR", valuutta_alkup=cur)
        if p.get("alkuperainen"):
            q["alkuperainen"] = round(p["alkuperainen"] / rate, 2)
        return q


def _local(tag):
    return tag.rsplit("}", 1)[-1].lower()


def feed(text, base):
    """RSS- tai Atom-syötteen viestit: lista {otsikko, url, pvm} (pvm ISO-päivä tai None). Muu kuin syöte antaa None."""
    try:
        root = ET.fromstring(text.lstrip("\ufeff \n\r\t").encode("utf-8"))
    except ET.ParseError:
        return None
    if _local(root.tag) not in ("rss", "feed", "rdf"):
        return None
    out = []
    for it in root.iter():
        if _local(it.tag) not in ("item", "entry"):
            continue
        f = {}
        for c in it:
            k = _local(c.tag)
            if k == "link":
                if c.get("rel") in (None, "alternate"):
                    f.setdefault("link", (c.get("href") or c.text or "").strip())
            elif k in ("title", "pubdate", "date", "updated", "published"):
                f.setdefault(k, (c.text or "").strip())
        url = urllib.parse.urljoin(base, f.get("link") or "")
        title = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", f.get("title") or ""))).strip()
        title = re.sub(r"^-?\d+°\s*-\s*", "", title)       # Pepper-sivustojen lämpölukema otsikon alusta pois
        if not title or not f.get("link") or not url.startswith("https://"):
            continue
        raw, day = f.get("pubdate") or f.get("published") or f.get("updated") or f.get("date"), None
        if raw:
            try:
                day = email.utils.parsedate_to_datetime(raw).date().isoformat()
            except (TypeError, ValueError):
                m = re.match(r"\d{4}-\d{2}-\d{2}", raw)
                day = m.group(0) if m else None
        out.append({"otsikko": title[:200], "url": url, "pvm": day})
    return out


# ---------- ajo ----------

def run(cfg, prev, net, today):
    fx = Rates(net)
    hist = {u: [[d, p] for d, p in rows if (today - datetime.date.fromisoformat(d)).days <= KEEP_DAYS]
            for u, rows in (prev.get("historia") or {}).items()}
    iso = today.isoformat()

    def note(url, price):
        rows = hist.setdefault(url, [])
        if rows and rows[-1][0] == iso:
            rows[-1][1] = price
        else:
            rows.append([iso, price])

    def earlier(url):
        return [p for d, p in hist.get(url, []) if d != iso]

    wishes = []
    for w in cfg.get("tuotteet") or []:
        offers, errors = [], []
        for url in w.get("linkit") or []:
            text, err = net.get(url)
            p = None if err else product_page(text, url)
            if p and not fx.eur(p):
                p, err = None, f"valuutalle {p['valuutta']} ei saatu kurssia"
            p = p and fx.eur(p)
            if not p:
                errors.append({"kauppa": shop(url), "url": url, "syy": err or "sivulta ei löytynyt hintaa"})
                continue
            past = earlier(url)
            note(url, p["hinta"])
            offers.append({"kauppa": shop(url), "url": url, "nimi": p["nimi"], "hinta": p["hinta"], "alkuperainen": p["alkuperainen"],
                           "saatavuus": p["saatavuus"], "valuutta_alkup": p.get("valuutta_alkup"), "alin": min(past + [p["hinta"]]), "edellinen": past[-1] if past else None,
                           "historia": hist[url][-60:]})
        offers.sort(key=lambda o: (o["saatavuus"] in ("OutOfStock", "SoldOut", "Discontinued"), o["hinta"]))
        target = _num(w.get("tavoitehinta"))
        wishes.append({"nimi": w.get("nimi") or (offers[0]["nimi"] if offers else "Nimetön tuote"), "tavoitehinta": target,
                       "tarjoukset": offers, "virheet": errors,
                       "tavoitteessa": bool(target and offers and offers[0]["hinta"] <= target)})

    limit, top = float(cfg.get("alennus_vahintaan", 15)), int(cfg.get("loytoja_enintaan", 30))
    finds, sources = [], []
    for cat in cfg.get("aihepiirit") or []:
        words = [w.lower() for w in cat.get("sanat") or []]
        got = []
        for url in cat.get("lahteet") or []:
            text, err = net.get(url)
            items = [] if err else (products(text, url) or shopify(text, url, net))
            items = [q for q in (fx.eur(p) for p in items if p["url"] != url) if q]
            if words:
                items = [p for p in items if any(w in p["nimi"].lower() for w in words)]
            sources.append({"aihepiiri": cat.get("nimi"), "kauppa": shop(url), "url": url, "tuotteita": len(items),
                            "syy": err or (None if items else "sivulta ei löytynyt tuotteita hintoineen")})
            for p in items:
                past = earlier(p["url"])[-REF_DAYS:]
                note(p["url"], p["hinta"])
                ref, why = (p["alkuperainen"], "kaupan ilmoittama") if p["alkuperainen"] else (max(past), "oma seuranta") if past else (None, None)
                pct = round(100 * (1 - p["hinta"] / ref)) if ref and ref > p["hinta"] else 0
                if pct >= limit and p["saatavuus"] not in ("OutOfStock", "SoldOut", "Discontinued"):
                    got.append({"aihepiiri": cat.get("nimi"), "kauppa": shop(p["url"]), "nimi": p["nimi"], "url": p["url"],
                                "hinta": p["hinta"], "vertailuhinta": ref, "alennus": pct, "peruste": why})
        best = {}
        for f in sorted(got, key=lambda f: -f["alennus"]):
            best.setdefault(f["url"], f)
        finds += list(best.values())[:top]

    mine = [w.lower() for w in [*(cfg.get("haut") or []), *(w.get("nimi") or "" for w in cfg.get("tuotteet") or [])] if w]
    since, tips = (today - datetime.timedelta(days=TIP_DAYS)).isoformat(), []
    for src in cfg.get("syotteet") or []:
        url, name = src.get("url") or "", src.get("nimi") or shop(src.get("url") or "")
        text, err = net.get(url)
        items = None if err else feed(text, url)
        if items is None:
            sources.append({"aihepiiri": "Vinkit", "kauppa": name, "url": url, "tuotteita": 0, "syy": err or "osoite ei ole RSS- tai Atom-syöte"})
            continue
        words = mine + [w.lower() for w in src.get("sanat") or []]
        known = {t["url"] for t in tips}                     # sama viesti kahdessa syötteessä (alue ja sen ala-alue) vain kerran
        fresh = [i for i in items if (not i["pvm"] or i["pvm"] >= since) and i["url"] not in known][:TIPS_PER_FEED]
        sources.append({"aihepiiri": "Vinkit", "kauppa": name, "url": url, "tuotteita": len(fresh), "syy": None})
        for i in fresh:
            # osuma: jokin oma hakusana kokonaan, tai sen kaikki sanat, on otsikossa
            low = i["otsikko"].lower()
            hit = next((w for w in words if all(part in low for part in w.split())), None)
            tips.append({**i, "lahde": name, "osuma": hit})
    tips.sort(key=lambda t: (t["osuma"] is None, t["pvm"] is None, [-ord(ch) for ch in t["pvm"] or ""]))

    stale = (today - datetime.timedelta(days=STALE_DAYS)).isoformat()
    hist = {u: rows for u, rows in hist.items() if rows and rows[-1][0] >= stale}
    return {"paiva": iso, "alennus_vahintaan": limit, "haut": [str(h)[:80] for h in cfg.get("haut") or []], "tuotteet": wishes, "loydot": finds, "vinkit": tips, "lahteet": sources,
            "hakuja": net.count, "historia": hist}


def render(data, now):
    view = {k: v for k, v in data.items() if k != "historia"}
    view["paivitetty"] = now
    blob = json.dumps(view, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\!--")
    return (HERE / "sivu.html").read_text(encoding="utf-8").replace("__DATA__", blob)


def summary(data):
    rows = [f"Tarjousapuri {data['paiva']}: {data['hakuja']} hakua, {len(data['tuotteet'])} toivelistan tuotetta, {len(data['loydot'])} löytöä, {len(data['vinkit'])} vinkkiä (omia osumia {sum(1 for t in data['vinkit'] if t['osuma'])}).", ""]
    for w in data["tuotteet"]:
        o = w["tarjoukset"][0] if w["tarjoukset"] else None
        rows.append(f"- {w['nimi']}: " + (f"{o['hinta']:.2f} € ({o['kauppa']})" if o else "ei hintaa")
                    + "".join(f"; {e['kauppa']}: {e['syy']}" for e in w["virheet"]))
    for s in data["lahteet"]:
        rows.append(f"- {s['aihepiiri']} / {s['kauppa']}: {s['tuotteita']} tuotetta" + (f" ({s['syy']})" if s["syy"] else ""))
    return "\n".join(rows)


def probe(urls, net):
    for url in urls:
        text, err = net.get(url)
        print(f"\n## {url}")
        if err:
            print(f"- ei haettu: {err}")
            continue
        items = feed(text, url)
        if items is not None:
            print(f"- syöte: {len(items)} viestiä")
            for i in items[:5]:
                print(f"  - {i['pvm']} | {i['otsikko'][:90]} | {i['url'][:100]}")
            continue
        for tag in FEED_LINK.findall(text)[:8]:
            a = {k.lower(): v1 or v2 for k, v1, v2 in ATTR.findall(tag)}
            print(f"- syöte tarjolla: {urllib.parse.urljoin(url, html.unescape(a.get('href', '')))} | {a.get('title', '')[:60]}")
        types = {}
        for raw in LD.findall(text):
            try:
                stack = [json.loads(raw.strip(), strict=False)]
            except ValueError:
                types["(virheellinen JSON-LD)"] = types.get("(virheellinen JSON-LD)", 0) + 1
                continue
            while stack:
                n = stack.pop()
                if isinstance(n, list):
                    stack += n
                elif isinstance(n, dict):
                    for t in _types(n):
                        types[t] = types.get(t, 0) + 1
                    stack += [v for v in n.values() if isinstance(v, (dict, list))]
        ps = products(text, url)
        m = metas(text)
        print(f"- {len(text)} merkkiä; JSON-LD-tyypit: {types or 'ei'}")
        print(f"- tuotteita hintoineen: {len(ps)}; alkuperäinen hinta mukana: {sum(1 for p in ps if p['alkuperainen'])}")
        for p in ps[:3]:
            print(f"  - {p['nimi'][:60]} | {p['hinta']} {p['valuutta']} | {p['alkuperainen']} | {p['saatavuus']} | {p['url'][:100]}")
        print(f"- product:price:amount: {m.get('product:price:amount')}; Shopify: {'cdn.shopify.com' in text}; "
              f"__NEXT_DATA__: {'__NEXT_DATA__' in text}; og:title: {(m.get('og:title') or '')[:60]}")
        links = {}
        for href, label in LINK.findall(text):
            label = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", label)).strip()
            full = urllib.parse.urljoin(url, html.unescape(href))
            if HINTS.search(href + " " + label) and shop(full) == shop(url):
                links.setdefault(full, label[:50])
        for full, label in list(links.items())[:40]:
            print(f"  - {full} | {label}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("aja")
    a.add_argument("--ulos", type=pathlib.Path, required=True)
    a.add_argument("--edellinen", type=pathlib.Path)
    a.add_argument("--toivelista", type=pathlib.Path, default=HERE / "toivelista.json")
    t = sub.add_parser("tutki")
    t.add_argument("urls", nargs="+")
    args = ap.parse_args()
    net = Net()
    if args.cmd == "tutki":
        probe(args.urls, net)
        return
    cfg = json.loads(args.toivelista.read_text(encoding="utf-8"))
    prev = {}
    if args.edellinen and args.edellinen.is_file():
        try:
            prev = json.loads(args.edellinen.read_text(encoding="utf-8"))
        except ValueError:
            print("hae: edellistä data.json:ia ei saatu luettua, hintahistoria alkaa alusta", file=sys.stderr)
    now = datetime.datetime.now(datetime.timezone.utc)
    data = run(cfg, prev, net, now.date())
    args.ulos.mkdir(parents=True, exist_ok=True)
    (args.ulos / "data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    (args.ulos / "index.html").write_text(render(data, now.isoformat(timespec="minutes")), encoding="utf-8")
    print(summary(data))


if __name__ == "__main__":
    main()
