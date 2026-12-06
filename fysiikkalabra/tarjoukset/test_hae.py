#!/usr/bin/env python3
"""Tarjousapurin testit ilman verkkoa: python tarjoukset/test_hae.py (työnkulku tarjoukset.yml ajaa nämä ennen hakua)."""
import datetime, json, pathlib, sys, urllib.error

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import hae

PRODUCT = """<html><head><script type="application/ld+json">
{"@context":"https://schema.org","@graph":[{"@type":"BreadcrumbList"},
 {"@type":"Product","name":"Rakennussarja &amp; auto","url":"https://kauppa.example/p/1",
  "offers":{"@type":"Offer","price":"79,90","priceCurrency":"EUR","availability":"https://schema.org/InStock",
            "priceSpecification":[{"@type":"UnitPriceSpecification","priceType":"https://schema.org/StrikethroughPrice","price":99.9}]}}]}
</script></head></html>"""
META = '<meta property="og:title" content="Peli"><meta property="product:price:amount" content="24.95"><meta property="product:price:currency" content="EUR">'
LISTING = """<script type="application/ld+json">{"@type":"ItemList","itemListElement":[
 {"@type":"ListItem","item":{"@type":"Product","name":"Lautapeli A","url":"/p/a","offers":{"price":30,"priceCurrency":"EUR"}}},
 {"@type":"ListItem","item":{"@type":"Product","name":"Palapeli B","url":"/p/b","offers":{"@type":"AggregateOffer","lowPrice":"12.00","priceCurrency":"EUR"}}},
 {"@type":"ListItem","item":{"@type":"Product","name":"Loppu C","url":"/p/c","offers":{"price":5,"priceCurrency":"EUR","availability":"http://schema.org/OutOfStock",
   "priceSpecification":{"priceType":"ListPrice","price":10}}}},
 {"@type":"ListItem","item":{"@type":"Product","name":"Dollarit D","url":"/p/d","offers":{"price":1,"priceCurrency":"XXX"}}},
 {"@type":"ListItem","item":{"@type":"Product","name":"Kruunut E","url":"/p/e","offers":{"price":110,"priceCurrency":"SEK",
   "priceSpecification":{"priceType":"ListPrice","price":220}}}}]}</script>"""
ECB_XML = "<Cube><Cube time='2026-12-04'><Cube currency='USD' rate='1.1'/><Cube currency='SEK' rate='11.0'/></Cube></Cube>"
SHOPIFY = '<link href="https://cdn.shopify.com/x.css">'
SHOPIFY_JSON = json.dumps({"products": [{"title": "Maljakko", "handle": "maljakko",
                                         "variants": [{"price": "20.00", "compare_at_price": "40.00", "available": True}]}]})


def net(pages, robots="User-agent: *\nDisallow: /kielletty/\n"):
    calls = []

    def open_(url):
        calls.append(url)
        if url.endswith("/robots.txt"):
            if robots is None:
                raise urllib.error.HTTPError(url, 403, "Forbidden", None, None)
            return 200, robots
        if url not in pages:
            raise urllib.error.HTTPError(url, 404, "Not Found", None, None)
        return 200, pages[url]

    n = hae.Net(open_=open_, sleep=lambda s: None, delay=0)
    n.calls = calls
    return n


def test_numbers():
    assert hae._num("79,90") == 79.9 and hae._num("1.299,00 €") == 1299.0 and hae._num("1,299.00") == 1299.0
    assert hae._num(0) is None and hae._num("") is None and hae._num(None) is None and hae._num(True) is None


def test_product_page():
    p = hae.product_page(PRODUCT, "https://kauppa.example/p/1")
    assert p["nimi"] == "Rakennussarja & auto" and p["hinta"] == 79.9 and p["alkuperainen"] == 99.9 and p["saatavuus"] == "InStock", p
    m = hae.product_page(META, "https://kauppa.example/p/2")
    assert m["hinta"] == 24.95 and m["nimi"] == "Peli" and m["alkuperainen"] is None, m
    assert hae.product_page("<html>ei mitään</html>", "https://kauppa.example/p/3") is None
    assert hae.products('<script type="application/ld+json">{rikki</script>', "https://kauppa.example/") == []


def test_politeness():
    n = net({"https://kauppa.example/kielletty/x": "x", "https://kauppa.example/ok": "ok"})
    assert n.get("https://kauppa.example/kielletty/x") == (None, "kaupan robots.txt kieltää haun")
    assert n.get("https://kauppa.example/ok") == ("ok", None) and n.get("https://kauppa.example/ok") == ("ok", None)
    assert n.calls.count("https://kauppa.example/ok") == 1 and n.calls.count("https://kauppa.example/robots.txt") == 1
    assert n.get("http://kauppa.example/ok")[0] is None
    assert n.get("https://kauppa.example/puuttuu") == (None, "kauppa vastasi 404")
    closed = net({"https://kauppa.example/ok": "ok"}, robots=None)
    assert closed.get("https://kauppa.example/ok") == (None, "kaupan robots.txt:ää ei saatu luettua") and len(closed.calls) == 1
    n.count = hae.MAX_REQUESTS
    assert "hakukatto" in n.get("https://kauppa.example/uusi")[1]


RSS = """<?xml version="1.0"?><rss version="2.0"><channel><title>Foorumi</title>
<item><title>Makita akkuporakone DHP486 nyt 129 € &amp; ilmainen toimitus</title><link>https://foorumi.example/t/1</link><pubDate>Sat, 05 Dec 2026 10:00:00 +0200</pubDate></item>
<item><title>Kahvinkeitin -40 %</title><link>https://foorumi.example/t/2</link><pubDate>Fri, 04 Dec 2026 10:00:00 +0200</pubDate></item>
<item><title>Vanha vinkki</title><link>https://foorumi.example/t/3</link><pubDate>Sun, 01 Nov 2026 10:00:00 +0200</pubDate></item>
<item><title>Ei linkkiä</title></item></channel></rss>"""
ATOM = """<feed xmlns="http://www.w3.org/2005/Atom"><entry><title type="html">190° - Lego &lt;b&gt;Technic&lt;/b&gt; alessa</title>
<link rel="alternate" href="/d/9"/><updated>2026-12-06T08:00:00Z</updated></entry></feed>"""
CFG = {"alennus_vahintaan": 15, "haut": ["Makita DHP486"],
       "syotteet": [{"nimi": "Foorumi", "url": "https://foorumi.example/rss"}, {"url": "https://diilit.example/atom", "sanat": ["lego"]},
                    {"nimi": "Rikki", "url": "https://kauppa.example/ale"}, {"nimi": "Sama uudestaan", "url": "https://foorumi.example/rss2"}],
       "tuotteet": [{"nimi": "Auto", "tavoitehinta": 80, "linkit": ["https://kauppa.example/p/1", "https://toinen.example/p/2", "https://kauppa.example/puuttuu"]}],
       "aihepiirit": [{"nimi": "Pelit", "lahteet": ["https://kauppa.example/ale"]},
                      {"nimi": "Sisustus", "sanat": ["maljakko"], "lahteet": ["https://sisustus.example/collections/ale"]}]}
PAGES = {"https://kauppa.example/p/1": PRODUCT, "https://toinen.example/p/2": META, "https://kauppa.example/ale": LISTING, hae.ECB: ECB_XML,
         "https://foorumi.example/rss": RSS, "https://foorumi.example/rss2": RSS, "https://diilit.example/atom": ATOM,
         "https://sisustus.example/collections/ale": SHOPIFY, "https://sisustus.example/collections/ale/products.json?limit=250": SHOPIFY_JSON}


def test_run():
    day = datetime.date(2026, 12, 6)
    prev = {"historia": {"https://kauppa.example/p/a": [["2026-12-01", 40], ["2026-12-05", 40]],     # 40 -> 30: oma seuranta, 25 %
                         "https://kauppa.example/p/b": [["2026-12-05", 12.5]],                          # 4 %: alle rajan
                         "https://kauppa.example/p/1": [["2026-12-05", 85], ["2026-01-01", 1]],        # vanha rivi putoaa pois
                         "https://kauppa.example/poistunut": [["2026-10-01", 9]]}}
    data = hae.run(CFG, prev, net(PAGES), day)
    w = data["tuotteet"][0]
    assert [o["kauppa"] for o in w["tarjoukset"]] == ["toinen.example", "kauppa.example"], w
    assert w["tavoitteessa"] and w["tarjoukset"][1]["edellinen"] == 85 and w["tarjoukset"][1]["alin"] == 79.9
    assert [e["syy"] for e in w["virheet"]] == ["kauppa vastasi 404"]
    finds = {f["nimi"]: f for f in data["loydot"]}
    assert set(finds) == {"Lautapeli A", "Maljakko", "Kruunut E"}, finds   # B alle rajan, C loppu, D:n valuutalle ei kurssia
    assert finds["Kruunut E"]["hinta"] == 10.0 and finds["Kruunut E"]["vertailuhinta"] == 20.0 and finds["Kruunut E"]["alennus"] == 50
    assert data["haut"] == ["Makita DHP486"]
    tips = data["vinkit"]
    assert [t["url"] for t in tips] == ["https://diilit.example/d/9", "https://foorumi.example/t/1", "https://foorumi.example/t/2"], tips
    assert tips[0]["otsikko"] == "Lego Technic alessa" and tips[0]["osuma"] == "lego" and tips[0]["lahde"] == "diilit.example"
    assert tips[1]["osuma"] == "makita dhp486" and tips[1]["pvm"] == "2026-12-05" and tips[2]["osuma"] is None
    assert [s["syy"] for s in data["lahteet"] if s["aihepiiri"] == "Vinkit"] == [None, None, "osoite ei ole RSS- tai Atom-syöte", None]
    assert hae.feed("<html><body>ei syöte</body></html>", "https://x.example/") is None
    assert finds["Lautapeli A"]["alennus"] == 25 and finds["Lautapeli A"]["peruste"] == "oma seuranta"
    assert finds["Maljakko"]["alennus"] == 50 and finds["Maljakko"]["peruste"] == "kaupan ilmoittama"
    assert finds["Maljakko"]["url"] == "https://sisustus.example/products/maljakko"
    assert data["lahteet"][0]["tuotteita"] == 4 and data["lahteet"][0]["syy"] is None
    h = data["historia"]
    assert h["https://kauppa.example/p/a"][-1] == ["2026-12-06", 30] and "https://kauppa.example/poistunut" not in h
    assert ["2026-01-01", 1] not in h["https://kauppa.example/p/1"]
    again = hae.run(CFG, data, net(PAGES), day)                       # sama päivä uudestaan: ei toista riviä
    assert again["historia"]["https://kauppa.example/p/a"] == h["https://kauppa.example/p/a"]
    page = hae.render(data, "2026-12-06T05:00+00:00")
    assert "__DATA__" not in page and 'name="robots" content="noindex' in page and "Lautapeli A" in page
    assert '"historia":{' not in page                                 # koko hintahistoria ei kulje sivussa
    evil = hae.render({**data, "tuotteet": [{**w, "nimi": "</script><script>alert(1)</script>"}]}, "x")
    assert "</script><script>alert(1)" not in evil
    assert "Auto: 24.95 €" in hae.summary(data)


def test_config():
    cfg = json.loads((hae.HERE / "toivelista.json").read_text(encoding="utf-8"))
    urls = cfg["kaupat"] + [s["url"] for s in cfg.get("syotteet", [])] + [u for w in cfg["tuotteet"] for u in w["linkit"]] + [u for c in cfg["aihepiirit"] for u in c["lahteet"]]
    assert all(u.startswith("https://") for u in urls), urls
    assert all(w.get("nimi") and w.get("linkit") for w in cfg["tuotteet"]) and all(c.get("nimi") for c in cfg["aihepiirit"])
    hae.run(cfg, {}, net({}), datetime.date(2026, 12, 6))


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
