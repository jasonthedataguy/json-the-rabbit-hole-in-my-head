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
        for number, slug, digest in [["36","parallel-universe","0e01a545066ec8b6078c90fc430c0a48cb92752a4bf291f8a008cc7665c15395"],["37","three-builders","e22b38456384d18487fc5f58d516a8701d93ddf3a8108360a32d766ff21f547c"],["38","the-life-i-didnt-live","026d063a90500373bedb7a77eb29147b9f5dd636a34c21cc860c7a60878155c8"],["39","the-last-song","a066e4a38a4360b5ba1ab22ffb6efc19b4a5ae1dea9f0626c5baafdc398807f7"],["40","the-number-they-forgot-to-revoke","1ff348b0e367ec4dfd1e011af229f8723cd3fea54a2225d2ad63034b5c3316fa"],["41","the-city-i-didnt-leave","015be6ff75e44800086ebf7de927c252236bcaaa267110d1386baa0aca709267"],["42","the-things-we-misunderstood","af45e003c0df63c519247cc5f37f5380fb444823ddbc6e4a0d83978e26eca16d"],["43","friday-to-monday","4527d018298f2999271d37ee466bde055dedb22b3b625df9ca147d962bf577b2"],["44","merge-conflict","f0d6c67cfcf6988ec794300cc473d9344dbc8359299a5371a3e04661b6736140"],["45","four-or-five","7352326f7ae2cfc942dfe19f6a1c06fe21925b78d86b1e6ba6ef2bfefa949b7d"],["46","same-word","a480e4494149d346ddee3ae96c640b576f037c73000284b222db0d6c120df206"],["47","waking-up-together-with-you","cabf88cf62d33e91ab57c0b56d2dc41d52a7b3953727a5f689b51fd31ad272e1"],["48","two-cups-of-instant-noodles","ee7bd088df04f6deec380d58d7071190bfb66d504870dd82a077ffc428db1c7f"],["49","the-hanoi-i-remember","f714def5a25ec4f0d9e1fecb8461ee5cb44ff9f309f71900b4beb67c00d6c65b"],["50","lovely-day","0254dcf315de0fb3b41372993e49b28687a3a9bf0dc7ecaebacb1206170331f5"]]:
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

    def test_part_six_and_source_preservation(self):
        book = json.loads((ROOT / 'book.json').read_text(encoding='utf-8'))
        self.assertEqual(book['parts'][-1]['key'], 'out_of_sample')
        self.assertEqual(book['acts'][-2]['range'], '31–35')
        self.assertEqual(book['acts'][-1]['range'], '36–50')
        self.assertEqual(len(book['chapters']), 51)
        for slug, version, digest in [["parallel-universe","v05","e178a06c5c3d69309c18a26d428f8e4b9c665f0a55ce2da6b924e4bf54f64ade"],["same-word","v03","0a23d6c6675f4103c665025769f363f9d505ac284eab30c847eb176c66aea1dd"]]:
            original = ROOT / 'chapters' / slug / 'source' / f'arc-{version}.md'
            self.assertEqual(hashlib.sha256(original.read_bytes()).hexdigest(), digest)
        self.assertIn('#chapter/46', (ROOT / 'shared/web/read/same-word/index.html').read_text(encoding='utf-8'))
        for slug in book['chapters'][36:]:
            meta = json.loads((ROOT / 'chapters' / slug / 'chapter.json').read_text(encoding='utf-8'))
            self.assertEqual(meta['part'], 6)
            self.assertTrue(meta['title'].startswith(meta['short_title'] + ' - '))
