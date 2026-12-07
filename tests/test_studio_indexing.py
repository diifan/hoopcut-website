import importlib.util
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

spec = importlib.util.spec_from_file_location('studio', Path(__file__).resolve().parents[1] / 'scripts/build_studio_indexing.py')
studio = importlib.util.module_from_spec(spec); spec.loader.exec_module(studio)

class StudioIndexingTests(unittest.TestCase):
    def test_indexing_sitemap_and_rebuild(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); (root/'studio').mkdir()
            for name, url in [('index','https://hoopcut.ai/studio'),('basketball-editor','https://hoopcut.ai/studio/basketball-editor')]:
                (root/'studio'/f'{name}.html').write_text(f'<html><head><meta content="noindex,nofollow" name="robots"><link rel="canonical" href="{url}"></head><body>Interaction demo: no AI processing</body></html>')
            (root/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://hoopcut.ai/blog/guide</loc></url><url><loc>https://hoopcut.ai/studio/obsolete</loc></url></urlset>')
            urls = studio.build(root)
            first = (root/'sitemap.xml').read_bytes(); studio.build(root)
            self.assertEqual(first, (root/'sitemap.xml').read_bytes())
            self.assertEqual({n.text for n in ET.parse(root/'sitemap.xml').findall('.//{*}loc')}, {'https://hoopcut.ai/blog/guide', *urls})
            for file in (root/'studio').glob('*.html'):
                self.assertEqual(studio.Metadata(file.read_text()).robots, ['index,follow'])
                self.assertIn('Interaction demo: no AI processing', file.read_text())
    def test_invalid_canonical_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); (root/'studio').mkdir()
            (root/'studio/index.html').write_text('<head><link rel="canonical" href="https://hoopcut.ai/wrong"></head>')
            with self.assertRaises(ValueError): studio.build(root)

if __name__ == '__main__': unittest.main()
