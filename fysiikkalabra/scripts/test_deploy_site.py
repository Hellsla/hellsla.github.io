#!/usr/bin/env python3
"""check_worker in deploy_site.py: kept folders (tarjoukset/) are not language folders and need no manifest."""
import pathlib, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import deploy_site


def make_out(tmp, extra):
    out = pathlib.Path(tmp)
    (out / "sw.js").write_text("// worker")
    (out / "offline.js").write_text("// offline")
    (out / "manifest.webmanifest").write_text('{"start_url": "index.html", "icons": []}')
    (out / "index.html").write_text("<html></html>")
    for name in extra:
        (out / name).mkdir()
        (out / name / "index.html").write_text("<html></html>")
    return out


class CheckWorker(unittest.TestCase):
    def test_tarjoukset_without_manifest_is_fine(self):
        with tempfile.TemporaryDirectory() as t:
            self.assertEqual(deploy_site.check_worker(make_out(t, ["tarjoukset"])), [])

    def test_language_folder_without_manifest_fails(self):
        with tempfile.TemporaryDirectory() as t:
            bad = deploy_site.check_worker(make_out(t, ["fi"]))
            self.assertEqual(len(bad), 1)
            self.assertIn("fi/manifest.webmanifest", bad[0])


if __name__ == "__main__":
    unittest.main()
