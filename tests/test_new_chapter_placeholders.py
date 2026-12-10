import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class NewChapterPlaceholders(unittest.TestCase):
    def test_reader_sources_and_assets(self):
        book = json.loads((ROOT / 'book.json').read_text(encoding='utf-8'))
        manifest = json.loads((ROOT / 'shared/assets.json').read_text(encoding='utf-8'))
        art = json.loads(re.search(r'Object.freeze\((\{.*?\})\);', (ROOT / 'shared/web/digital-art.js').read_text(encoding='utf-8'), re.S).group(1))
        for number, slug, digest in [["36","parallel-universe","e178a06c5c3d69309c18a26d428f8e4b9c665f0a55ce2da6b924e4bf54f64ade"],["37","same-word","0a23d6c6675f4103c665025769f363f9d505ac284eab30c847eb176c66aea1dd"]]:
            with self.subTest(slug=slug):
                self.assertEqual(book['chapters'][int(number)], slug)
                folder = ROOT / 'chapters' / slug
                meta = json.loads((folder / 'chapter.json').read_text(encoding='utf-8'))
                self.assertTrue(meta['publish'])
                self.assertEqual(meta['number'], number)
                self.assertEqual(meta['manuscript_sha256'], digest)
                self.assertEqual(hashlib.sha256((folder / meta['canonical_text']).read_bytes()).hexdigest(), digest)
                for role in ('mainBook', 'map', 'opening', 'hero', 'inline', 'centre'):
                    public = art[slug][role]
                    record, = [a for a in manifest['assets'] if a['public_path'] == public]
                    self.assertEqual(hashlib.sha256((ROOT / record['source']).read_bytes()).hexdigest(), record['sha256_at_intake'])
