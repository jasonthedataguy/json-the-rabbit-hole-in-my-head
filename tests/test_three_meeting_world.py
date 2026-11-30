"""Candidate S01/S02 paper worlds: source fidelity, frame order, provenance."""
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
        self.assertEqual(manuscript.decode("utf-8").count("Lần gặp thứ hai,"), 1)

    def test_scenes_order_and_anchors(self):
        self.assertEqual([scene["id"] for scene in self.art["worldScenes"]], ["S01", "S02"])
        for scene, anchor, caption, labels in zip(
            self.art["worldScenes"],
            ["Lần gặp đầu tiên,", "Lần gặp thứ hai,"],
            ["we are just background characters", "with a spark between both of us"],
            [["Before", "After"], ["The Spark", "Bad Timing"]],
        ):
            self.assertEqual(scene["anchor"], anchor)
            self.assertEqual(scene["caption"], caption)
            self.assertEqual([frame["label"] for frame in scene["frames"]], labels)
            for frame in scene["frames"]:
                self.assertIn(f"world-{scene['id'].lower()}-v0.2/", frame["src"])
                self.assertTrue(frame["alt"])

    def test_exact_registered_exports_and_original_sources(self):
        for scene in self.art["worldScenes"]:
            for frame in scene["frames"]:
                public_path, cache_key = frame["src"].split("?v=")
                entries = [asset for asset in self.manifest if asset["public_path"] == public_path]
                self.assertEqual(len(entries), 1)
                (asset,) = entries
                export = ROOT / asset["source"]
                self.assertTrue(export.is_file())
                self.assertEqual(hashlib.sha256(export.read_bytes()).hexdigest(), asset["sha256_at_intake"])
                self.assertEqual(cache_key, asset["sha256_at_intake"][:12])
                source = CHAPTER / "artwork/source/concepts" / f"{scene['id'].lower()}-v0.2" / (Path(public_path).stem + ".png")
                self.assertTrue(source.is_file())

    def test_reader_controls_do_not_rewrite_portal(self):
        app = (ROOT / "shared/web/app.js").read_text(encoding="utf-8")
        style = (ROOT / "shared/web/style.css").read_text(encoding="utf-8")
        self.assertIn("if(slug==='three-meeting-theory'&&Array.isArray(art.worldScenes))", app)
        self.assertIn("aria-pressed", app)
        self.assertIn("image.hidden=index!==selected", app)
        self.assertIn(".paper-world-frames img[hidden]", style)
        self.assertIn('"mainBook"', json.dumps(self.art))

    def test_original_portal_bytes_stay_locked(self):
        folder = ROOT / "shared/artwork/digital-book/three-meeting-theory"
        expected = {
            "mainBook.webp": "486273a870b1baac50d4f0f8dcd78dcc74c620b78d571cdafe5b357a97810b74",
            "map.webp": "bd606a107dff1178daea391fe6d74f2747da70de3071d1f80c38efb4c76f004d",
            "opening.webp": "2de3cf2d019837a17dabbc7470ee4189c16f7b6acfe16cc525ec58bf1b8e1df4",
            "hero.webp": "19c7af3842bd6df2dec064395846d8412af62535f4ef568490bb7c1c7afbfdba",
            "centre.webp": "37a0a022daaffc19a749c103f2356eefa4b0f787cc46a5f736fd83e795b754ad",
        }
        for name, digest in expected.items():
            with self.subTest(portal=name):
                self.assertEqual(hashlib.sha256((folder / name).read_bytes()).hexdigest(), digest)

    def test_v01_concepts_remain_available_as_history(self):
        for scene_id, frames in [("s01", ["before", "after"]),
                                 ("s02", ["spark", "bad-timing"])]:
            for frame in frames:
                with self.subTest(scene=scene_id, frame=frame):
                    self.assertTrue((CHAPTER / f"artwork/source/concepts/{scene_id}-v0.1/{frame}.png").is_file())
                    old = f"assets/digital-book/three-meeting-theory/world-{scene_id}-v0.1/{frame}.webp"
                    self.assertEqual(len([asset for asset in self.manifest if asset["public_path"] == old]), 1)


if __name__ == "__main__":
    unittest.main()
