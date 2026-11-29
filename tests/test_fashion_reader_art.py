"""Fashion V1.1 private reader integration: source anchors and locked asset integrity."""
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / "chapters/fashion"
EXPORTS = CHAPTER / "artwork/exports/reader-v1_1"
RUNTIME = ROOT / "shared/web/digital-art.js"
ASSET_MANIFEST = ROOT / "shared/assets.json"
SOURCE = CHAPTER / "source/author-approved-v0.5.md"


def fashion_runtime():
    text = RUNTIME.read_text(encoding="utf-8")
    marker = '  "fashion": '
    assert text.count(marker) == 1, "Fashion entry must be unique"
    start = text.index(marker) + len(marker)
    end = text.index('\n  "flow":', start)
    return json.loads(text[start:end].strip().rstrip(','))


class FashionReaderArtTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.art = fashion_runtime()
        cls.manifest = json.loads(ASSET_MANIFEST.read_text(encoding="utf-8"))
        cls.manuscript = SOURCE.read_text(encoding="utf-8")
        cls.exports = {asset["public_path"]: asset for asset in cls.manifest["assets"]
                       if asset["public_path"].startswith("assets/digital-book/fashion/v1.1/")}

    def test_portal_roles_have_correct_foreground(self):
        art = self.art
        self.assertEqual(art["mainBook"], art["map"])
        self.assertIn("v5.1/f00-without-observer-clean-edge.webp", art["mainBook"])
        self.assertIn("v5.2/f00-with-observer-clean-alpha-lossless.webp", art["opening"])
        self.assertIsNone(art["hero"], "F00 must not repeat as a hero illustration")
        self.assertIn("f00-centre.webp", art["centre"])
        self.assertNotEqual(art["mainBook"], art["opening"])

    def test_exactly_ten_unique_captioned_manuscript_anchors(self):
        places = self.art["placements"]
        self.assertEqual([x["id"] for x in places], [f"F{i:02}" for i in range(1, 11)])
        positions = []
        for place in places:
            with self.subTest(id=place["id"]):
                self.assertTrue(place["caption"].strip())
                self.assertTrue(place["alt"].strip())
                self.assertTrue(place["anchor"].strip())
                self.assertEqual(self.manuscript.count(place["anchor"]), 1)
                positions.append(self.manuscript.index(place["anchor"]))
                path = place["src"].split("?")[0]
                if place["id"] == "F01":
                    self.assertEqual(path, "assets/digital-book/fashion/v1.3/f01-sneaker-dream.webp")
                    self.assertEqual(len([a for a in self.manifest["assets"] if a["public_path"] == path]), 1)
                else:
                    self.assertIn(path, self.exports)
        self.assertEqual(positions, sorted(positions), "Illustrations must follow manuscript order")

    def test_fourteen_locked_web_assets_are_retrievable_and_exact(self):
        self.assertEqual(len(self.exports), 14)
        self.assertEqual(len({a["public_path"] for a in self.exports.values()}), 14)
        for url, asset in self.exports.items():
            with self.subTest(path=url):
                source = ROOT / asset["source"]
                self.assertTrue(source.is_file(), str(source))
                self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(),
                                 asset["sha256_at_intake"])
                raw = source.read_bytes()[:16]
                if source.suffix == ".webp":
                    self.assertEqual(raw[:4], b"RIFF")
                    self.assertEqual(raw[8:12], b"WEBP")
                else:
                    self.assertEqual(raw[:8], b"\x89PNG\r\n\x1a\n")

    def test_f01_author_selected_replacement_is_exact_and_separate(self):
        f01 = self.art["placements"][0]
        self.assertEqual(f01["id"], "F01")
        asset_url = "assets/digital-book/fashion/v1.3/f01-sneaker-dream.webp"
        self.assertEqual(f01["src"], asset_url + "?v=5a80feba402a")
        self.assertIn("bộ sưu tập sneakers", f01["alt"])
        matches = [a for a in self.manifest["assets"] if a["public_path"] == asset_url]
        self.assertEqual(len(matches), 1)
        asset = matches[0]
        self.assertEqual(asset["source"], "chapters/fashion/artwork/exports/reader-v1_3/f01-sneaker-dream.webp")
        self.assertEqual(asset["sha256_at_intake"], "5a80feba402ab1f8e0bf470846d3d4f2108b5e8627b594869d1d67412297d613")
        data = (ROOT / asset["source"]).read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), "5a80feba402ab1f8e0bf470846d3d4f2108b5e8627b594869d1d67412297d613")
        self.assertEqual(data[:4], b"RIFF")
        self.assertEqual(data[8:12], b"WEBP")

    def test_fashion_has_dedicated_reader_layout_and_cache_keys(self):
        app = (ROOT / "shared/web/app.js").read_text(encoding="utf-8")
        index = (ROOT / "shared/web/index.html").read_text(encoding="utf-8")
        style = (ROOT / "shared/web/style.css").read_text(encoding="utf-8")
        self.assertIn("if(slug==='fashion'&&Array.isArray(art.placements))", app)
        self.assertIn("Missing Fashion art anchor", app)
        self.assertIn("digital-book-fashion-scene", app)
        self.assertIn("digital-book-fashion-scene", style)
        self.assertIn("if(chapter.slug==='fashion')", app)
        self.assertIn("if(slug==='fashion')", app)
        self.assertNotIn("clip-path:circle(48.7% at 50% 50%)", style)
        # Cache keys move with other chapters' reader changes; the Fashion
        # placements and locked asset versions above remain unchanged.
        self.assertIn("app.js?v=89", index)
        self.assertIn("style.css?v=65", index)
        self.assertIn("./digital-art.js?v=10", app)
        self.assertIn("cover.css?v=57", index)
        cover = (ROOT / "shared/web/cover.css").read_text(encoding="utf-8")
        self.assertIn("dataset.portalSlug=page.chapter?.slug || page.kind", app)
        self.assertIn('[data-portal-slug="fashion"] .cover-rotor.digital-book-cover-ring{visibility:hidden}', cover)
        self.assertIn('[data-portal-slug="fashion"] .cover-scene.digital-book-cover-centre{mask-image:none', cover)
        self.assertIn("background-image:none!important", cover)
        # Other chapters keep their rotating-ring and stationary-centre treatment.
        self.assertIn("$('#cover-rotor').style.transform", app)


    def test_transparent_f00_pair_is_registered_and_binary_exact(self):
        pair = {
            "f00-with-character-transparent.webp": "f245c3795ae8bcd4332749d0f8b17ddd4ea1ecd29fbe7fd7520cac5acd114fe3",
            "f00-without-character-transparent.webp": "95ff1c00d71a6836e7ff4f4ba96b666cb444a9401135e919e9008a733ee1aa86",
        }
        for name, expected_hash in pair.items():
            with self.subTest(name=name):
                public = "assets/digital-book/fashion/v1.2/" + name
                matches = [a for a in self.manifest["assets"] if a["public_path"] == public]
                self.assertEqual(len(matches), 1)
                asset = matches[0]
                file_bytes = (ROOT / asset["source"]).read_bytes()
                self.assertEqual(hashlib.sha256(file_bytes).hexdigest(), expected_hash)
                self.assertEqual(asset["sha256_at_intake"], expected_hash)
                self.assertEqual(file_bytes[:4], b"RIFF")
                self.assertEqual(file_bytes[8:12], b"WEBP")
                self.assertEqual(file_bytes[12:16], b"VP8X")
                self.assertIn(b"ALPH", file_bytes[:64], "Portal exports must retain transparency")


    def test_v5_selected_portal_and_review_candidate_have_exact_web_bytes(self):
        pair = {
            "f00-with-observer-transparent.webp": "eb8f22e130dd786260768a3ef885603f8cbc0bb08e5ad1faeaa60db65335699b",
            "f00-without-observer-REVIEW-transparent.webp": "ba80312c30acd63692df47f1ae0fadd7f1b0f16be9c2b8b167b773da8f388b1f",
        }
        for name, expected_hash in pair.items():
            with self.subTest(name=name):
                public = "assets/digital-book/fashion/v5.0/" + name
                matches = [a for a in self.manifest["assets"] if a["public_path"] == public]
                self.assertEqual(len(matches), 1)
                asset = matches[0]
                file_bytes = (ROOT / asset["source"]).read_bytes()
                self.assertEqual(hashlib.sha256(file_bytes).hexdigest(), expected_hash)
                self.assertEqual(asset["sha256_at_intake"], expected_hash)
                self.assertEqual(file_bytes[:4], b"RIFF")
                self.assertEqual(file_bytes[8:12], b"WEBP")
                self.assertIn(b"ALPH", file_bytes[:80])
        self.assertIn("v5.1/f00-without-observer-clean-edge.webp", self.art["mainBook"],
                      "Corrected observer-free asset must replace V5.0 preview in map/homepage")


    def test_v51_clean_edge_asset_exact_bytes(self):
        expected = "da0b51263d9b73c445bf0e9d50ae9f10ae826c97956226cacd292bf5bffefd5e"
        public = "assets/digital-book/fashion/v5.1/f00-without-observer-clean-edge.webp"
        matches = [a for a in self.manifest["assets"] if a["public_path"] == public]
        self.assertEqual(len(matches), 1)
        asset = matches[0]
        raw = (ROOT / asset["source"]).read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), expected)
        self.assertEqual(asset["sha256_at_intake"], expected)
        self.assertEqual(raw[:4], b"RIFF")
        self.assertEqual(raw[8:12], b"WEBP")
        self.assertTrue(b"ALPH" in raw[:128] or b"VP8L" in raw[:32], "WebP must encode its alpha channel")
        self.assertTrue(self.art["map"].startswith(public))
        self.assertTrue(self.art["mainBook"].startswith(public))
        self.assertIn("v5.2/f00-with-observer-clean-alpha-lossless.webp", self.art["opening"])


    def test_v52_original_rim_alpha_clean_opening(self):
        """Approved V5.2 opening preserves the original illustrated rim and replaces only exterior alpha."""
        public = "assets/digital-book/fashion/v5.2/f00-with-observer-clean-alpha-lossless.webp"
        expected_hash = "278c4e3c4b5b59c8d1ff36819bf945bad1e9b8854c98894eab8e657bf99a9354"
        source_hash = "564bb37197a4bd32a396c49ff041a849404618e1ca30965931e64222af84c7ba"
        self.assertEqual(self.art["opening"], public + "?v=278c4e3c4b5b")
        self.assertIn("v5.1/f00-without-observer-clean-edge.webp", self.art["mainBook"])
        self.assertEqual(self.art["mainBook"], self.art["map"])
        matches = [asset for asset in self.manifest["assets"] if asset["public_path"] == public]
        self.assertEqual(len(matches), 1, "V5.2 must be registered exactly once")
        entry = matches[0]
        self.assertEqual(entry["source"], "chapters/fashion/artwork/exports/reader-v5_2/f00-with-observer-clean-alpha-lossless.webp")
        self.assertEqual(entry["sha256_at_intake"], expected_hash)
        self.assertIn(source_hash, entry["provenance"])
        self.assertIn("alpha-only", entry["provenance"])
        content = (ROOT / entry["source"]).read_bytes()
        self.assertEqual(hashlib.sha256(content).hexdigest(), expected_hash)
        self.assertEqual(content[:4], b"RIFF")
        self.assertEqual(content[8:12], b"WEBP")
        self.assertEqual(content[12:16], b"VP8L", "Use exact-lossless RGBA WebP")


if __name__ == "__main__":
    unittest.main()
