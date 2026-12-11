"""Living Book v01 source integrity and placement tests."""
import hashlib
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / 'chapters/three-meeting-theory'
class LivingBookTests(unittest.TestCase):
    def test_locked_assets_and_anchors(self):
        notes = json.loads((CHAPTER / 'docs/LIVING_BOOK_V01.json').read_text(encoding='utf-8'))
        manuscript = (CHAPTER / 'source/approved.md').read_bytes()
        self.assertEqual(hashlib.sha256(manuscript).hexdigest(), notes['chapter']['manuscript_sha256'])
        art = (ROOT / 'shared/web/digital-art.js').read_text(encoding='utf-8').split('  "three-meeting-theory": ', 1)[1].split('\n  "dating-algorithm":', 1)[0]
        entry = json.loads(art.strip().rstrip(','))
        self.assertEqual([p['id'] for p in entry['placements']], [f'S{i:02}' for i in range(1, 6)])
        self.assertIsNone(entry['hero'])
        manifest = json.loads((ROOT / 'shared/assets.json').read_text(encoding='utf-8'))['assets']
        film = json.loads((CHAPTER / 'production.json').read_text(encoding='utf-8'))['films'][0]['segments']
        html = (CHAPTER / 'web/index.html').read_text(encoding='utf-8')
        for scene, place, segment in zip(notes['assets'], entry['placements'], film):
            self.assertEqual(scene['id'], place['id'])
            self.assertEqual(manuscript.decode('utf-8').count(place['anchor']), 1)
            self.assertEqual(segment['scene'], scene['chapter_path'])
            self.assertEqual(hashlib.sha256((CHAPTER / scene['chapter_path']).read_bytes()).hexdigest(), scene['sha256'])
            self.assertEqual(sum(a['public_path'] == place['src'].split('?')[0] and a['sha256_at_intake'] == scene['sha256'] for a in manifest), 1)
            self.assertEqual(html.count(f'data-art-id="{scene["id"]}"'), 1)
        self.assertIn("opening.webp?v=2de3cf2d0198", entry['opening'])
        self.assertIn("mainBook.webp?v=486273a870b1", entry['mainBook'])
if __name__ == '__main__':
    unittest.main()
