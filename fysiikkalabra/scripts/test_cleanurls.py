#!/usr/bin/env python3
"""Extensionless addresses in the published copy (work queue 72.1): cleanurls.py and its use in deploy_site.py.
Only link targets change; site/ itself keeps .html; every cleaned address still resolves as GitHub Pages serves it."""
import pathlib, re, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cleanurls, deploy_site

HEAD = '<!doctype html><html><head><link rel="canonical" href="https://ruukkilab.fi/%s"><meta property="og:url" content="https://ruukkilab.fi/%s"></head><body>%s</body></html>'


def tree(t):
    root = pathlib.Path(t)
    for rel in ("index.html", "FY9.html", "en/index.html", "en/FY9.html", "tyokalut.html", "tyokalut/a.html", "fy9-1.html"):
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("<html></html>")
    (root / "FY9.html").write_text(HEAD % ("FY9.html", "FY9.html", (
        '<a href="index.html">a</a><a href="index.html#moduulit">b</a><a href="en/index.html">c</a><a href="en/FY9.html?x=1#y">d</a>'
        '<a href="fy9-1.html#testi" rel="next">e</a><a href="tyokalut.html">f</a><a href="tyokalut/a.html" download>g</a>'
        '<a href="gone.html">h</a><a href="https://example.org/x.html">i</a><a href="https://ruukkilab.fi/fy9-1.html">j</a>'
        '<p data-href="FY9.html">k</p><script>var u="fy9-1.html"</script>')))
    (root / "en/FY9.html").write_text(HEAD % ("en/FY9.html", "en/FY9.html", '<a href="index.html">a</a><a href="../FY9.html">b</a><a href="../index.html">c</a>'))
    return root


class Clean(unittest.TestCase):
    def test_links(self):
        with tempfile.TemporaryDirectory() as t:
            root = tree(t)
            cleanurls.clean_site(root)
            h = (root / "FY9.html").read_text()
            hrefs = re.findall(r'<a [^>]*href="([^"]*)"', h)
            self.assertEqual(hrefs, ["./", "./#moduulit", "en/", "en/FY9?x=1#y", "fy9-1#testi", "tyokalut.html",
                                     "tyokalut/a.html", "gone.html", "https://example.org/x.html", "https://ruukkilab.fi/fy9-1"])
            self.assertIn('rel="canonical" href="https://ruukkilab.fi/FY9"', h)
            self.assertIn('og:url" content="https://ruukkilab.fi/FY9"', h)
            self.assertIn('data-href="FY9.html"', h)          # data attributes and scripts are left as they are
            self.assertIn('var u="fy9-1.html"', h)
            self.assertEqual(h.count(cleanurls.SHORTEN), 1)
            e = (root / "en/FY9.html").read_text()
            self.assertEqual(re.findall(r'<a [^>]*href="([^"]*)"', e), ["./", "../FY9", "../"])

    def test_idempotent(self):
        with tempfile.TemporaryDirectory() as t:
            root = tree(t)
            cleanurls.clean_site(root)
            first = (root / "FY9.html").read_text()
            cleanurls.clean_site(root)
            self.assertEqual((root / "FY9.html").read_text(), first)

    def test_resolves_like_github_pages(self):
        with tempfile.TemporaryDirectory() as t:
            root = tree(t).resolve()
            p = root / "FY9.html"
            for u in ("./", "en/", "FY9", "fy9-1#x", "en/FY9?x=1", "tyokalut.html", "FY9.html"):
                self.assertTrue(cleanurls.resolves(root, p, u), u)
            self.assertFalse(cleanurls.resolves(root, p, "gone"))

    def test_only_link_targets_change(self):
        tag = re.compile(r"<[^>]*>")
        with tempfile.TemporaryDirectory() as t:
            root = tree(t)
            before = (root / "FY9.html").read_text()
            cleanurls.clean_site(root)
            after = (root / "FY9.html").read_text().replace(cleanurls.SHORTEN, "", 1)
            self.assertEqual(tag.sub("", before), tag.sub("", after))
            strip = lambda s: re.sub(r'(href|content)="[^"]*"', r'\1=""', s)
            self.assertEqual([strip(x) for x in tag.findall(before)], [strip(x) for x in tag.findall(after)])

    def test_deploy_link_check_and_sitemap(self):
        with tempfile.TemporaryDirectory() as t:
            root = tree(t)
            cleanurls.clean_site(root)
            missing, _ = deploy_site.check_links(root)
            self.assertEqual(missing, ["FY9.html -> gone.html"])   # the fixture's one dead link; the cleaned ones all resolve
            (root / "gone-link.html").write_text('<a href="nowhere">x</a>')
            self.assertEqual(len(deploy_site.check_links(root)[0]), 2)

    def test_worker_knows_short_addresses(self):
        sw = (pathlib.Path(__file__).resolve().parents[1] / "templates" / "sw.js").read_text()
        self.assertIn('!/\\.[A-Za-z0-9]+$/.test(url.pathname)', sw)      # /FY9 is a page for the cache
        self.assertIn('cache.match(key + ".html")', sw)                 # and finds the copy kept as FY9.html


if __name__ == "__main__":
    unittest.main()
