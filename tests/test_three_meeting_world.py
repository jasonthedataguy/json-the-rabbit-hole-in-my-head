"""Candidate S01 world scene: source fidelity, frame order, asset provenance."""
import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / "chapters/three-meeting-theory"


class ThreeMeetingWorldTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        script = (ROOT / "shared/web/digital-art.js").read_text(encoding="utf-8")
        start = script.index('  "three-meeting-theory": ') + len('  "three-meeting-theory": ')
        end = script.index('\n  "dating-algorithm":', start)
        cls.art = json.loads(script[start:end].strip().rstrip(','))
        cls.manifest = json.loads((ROOT / "shared/assets.json").read_text(encoding="utf-8"))["assets"]

    def test_approved_manuscript_is_untouched(self):
        manuscript = (CHAPTER / "source/approved.md").read_bytes()
        self.assertEqual(hashlib.sha256(manuscript).hexdigest(),
                         "b5b27a3d38118db90eb440f12b095a44fc66a73e631e7ca1f5f232b4c65651c2")
        self.assertEqual(manuscript.decode("utf-8").count("Lần gặp đầu tiên,"), 1)

    def test_s01_order_and_anchor(self):
        (scene,) = self.art["worldScenes"]
        self.assertEqual(scene["id"], "S01")
        self.assertEqual(scene["anchor"], "Lần gặp đầu tiên,")
        self.assertEqual(scene["caption"], "we are just background characters")
        self.assertEqual([frame["label"] for frame in scene["frames"]], ["Before", "After"])
        for frame in scene["frames"]:
            self.assertIn("world-s01-v0.1/", frame["src"])
            self.assertTrue(frame["alt"])

    def test_exact_registered_exports_and_original_sources(self):
        (scene,) = self.art["worldScenes"]
        for frame in scene["frames"]:
            public_path, cache_key = frame["src"].split("?v=")
            entries = [asset for asset in self.manifest if asset["public_path"] == public_path]
            self.assertEqual(len(entries), 1)
            (asset,) = entries
            export = ROOT / asset["source"]
            self.assertTrue(export.is_file())
            self.assertEqual(hashlib.sha256(export.read_bytes()).hexdigest(), asset["sha256_at_intake"])
            self.assertEqual(cache_key, asset["sha256_at_intake"][:12])
            source = CHAPTER / "artwork/source/concepts/s01-v0.1" / (frame["label"].lower() + ".png")
            self.assertTrue(source.is_file())

    def test_reader_controls_do_not_rewrite_portal(self):
        app = (ROOT / "shared/web/app.js").read_text(encoding="utf-8")
        style = (ROOT / "shared/web/style.css").read_text(encoding="utf-8")
        self.assertIn("if(slug==='three-meeting-theory'&&Array.isArray(art.worldScenes))", app)
        self.assertIn("aria-pressed", app)
        self.assertIn("image.hidden=index!==selected", app)
        self.assertIn(".paper-world-frames img[hidden]", style)
        self.assertIn('"mainBook"', json.dumps(self.art))


if __name__ == "__main__":
    unittest.main()
