"""Release identity and stale-file regressions; no external services required."""
import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urlsplit
from scripts.verify_preview import MANIFEST, REQUIRED, build_manifest, preview_url, verify_release, check_export_metadata

SOURCE = "a" * 40
PUBLISHED = "b" * 40
URL = preview_url("alishapandit228/girl-in-the-cloud", PUBLISHED)


class PreviewReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        for name in REQUIRED:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(("fixture: " + name).encode())
        self.expected = build_manifest(self.root, SOURCE)
        self.remote = {
            name: (self.root / name).read_bytes() for name in self.expected["files"]
        }
        self.remote[MANIFEST] = json.dumps(self.expected).encode()

    def download(self, url):
        name = urlsplit(url).path.split(PUBLISHED + "/", 1)[1]
        if name not in self.remote:
            raise FileNotFoundError(name)
        return self.remote[name]

    def test_full_sha_url_keeps_html_and_relative_assets_on_one_revision(self):
        self.assertEqual(URL, f"https://raw.githack.com/alishapandit228/girl-in-the-cloud/{PUBLISHED}/index.html")
        for bad in ["portfolio-preview", "main", "abc123"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                preview_url("alishapandit228/girl-in-the-cloud", bad)

    def test_complete_release_passes(self):
        self.assertTrue(verify_release(URL, self.expected, self.download).endswith(PUBLISHED + "/"))

    def test_manifest_excludes_itself_and_is_deterministic(self):
        (self.root / MANIFEST).write_text("old manifest")
        self.assertEqual(build_manifest(self.root, SOURCE), self.expected)
        self.assertNotIn(MANIFEST, self.expected["files"])

    def test_stale_html_with_http_success_is_rejected(self):
        self.remote["index.html"] = b"previous portfolio"
        with self.assertRaisesRegex(AssertionError, "index.html"):
            verify_release(URL, self.expected, self.download)

    def test_stale_css_is_rejected_even_if_html_is_current(self):
        self.remote["site.css"] = b"old CSS"
        with self.assertRaisesRegex(AssertionError, "site.css"):
            verify_release(URL, self.expected, self.download)

    def test_missing_resume_is_rejected(self):
        del self.remote["media/resume.pdf"]
        with self.assertRaises(FileNotFoundError):
            verify_release(URL, self.expected, self.download)

    def test_manifest_from_another_source_is_rejected(self):
        altered = {**self.expected, "source_revision": "c" * 40}
        self.remote[MANIFEST] = json.dumps(altered).encode()
        with self.assertRaisesRegex(AssertionError, "manifest"):
            verify_release(URL, self.expected, self.download)

    def test_mutable_alias_cannot_be_verified_as_release(self):
        with self.assertRaises(ValueError):
            verify_release(URL.replace(PUBLISHED, "portfolio-preview"), self.expected, self.download)

    def test_invalid_test_server_metadata_is_rejected(self):
        (self.root / "index.html").write_text('<link rel="canonical" href="http://testserver/">')
        with self.assertRaisesRegex(AssertionError, "test-server"):
            check_export_metadata(self.root)

    def test_preview_without_fake_origin_metadata_passes(self):
        (self.root / "index.html").write_text('<meta name="robots" content="noindex,nofollow">')
        check_export_metadata(self.root)


if __name__ == "__main__":
    unittest.main()
