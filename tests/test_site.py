"""Static deployment checks; run with python3 -m unittest discover -s tests -v."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urljoin, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.references = []
        self.ids = set()
        self.images = []
        self.feed(source)
        self.references.extend(re.findall(r'url\([\s\'\"]*([^\s\'\")]+)', source))
        self.references.extend(re.findall(r'@import\s+[\'\"]([^\'\"]+)', source))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        for name in ('src', 'href', 'action', 'poster'):
            if attrs.get(name):
                self.references.append(attrs[name])
        if attrs.get('srcset'):
            self.references.extend(item.strip().split()[0]
                                   for item in attrs['srcset'].split(','))
        if tag == 'img':
            self.images.append(attrs)


class SiteTests(unittest.TestCase):
    def setUp(self):
        self.source = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.page = Page(self.source)

    def test_resources_under_root_and_repository_subpath(self):
        for mount in ('/', '/baybe-project/'):
            for entry in ('', 'index.html'):
                base = 'https://example.test' + mount + entry
                for reference in self.page.references:
                    with self.subTest(base=base, reference=reference):
                        if reference.startswith('data:'):
                            continue
                        resolved = urlsplit(urljoin(base, reference))
                        self.assertEqual(resolved.netloc, 'example.test')
                        self.assertTrue(resolved.path.startswith(mount))
                        if reference.startswith('#'):
                            self.assertIn(unquote(resolved.fragment), self.page.ids)
                        else:
                            path = unquote(resolved.path[len(mount):])
                            self.assertTrue((ROOT / path).is_file(), path)

    def test_four_distinct_photos_and_bulgarian_identity(self):
        self.assertEqual(len(self.page.images), 4)
        self.assertEqual(len({image['src'] for image in self.page.images}), 4)
        for image in self.page.images:
            self.assertTrue(image.get('alt'))
        self.assertIn('<html lang="bg">', self.source)
        self.assertIn('БебЦе!', self.source)
        self.assertIn('Коледния&nbsp;Базар?', self.source)
        self.assertIn('--font-display: ui-rounded, "SF Pro Rounded", Comfortaa, Nunito, system-ui', self.source)

    def test_old_entry_removed(self):
        self.assertFalse((ROOT / 'design/build-a-complete-funny-romantic-interactive-single-page/index.html').exists())


if __name__ == '__main__':
    unittest.main()
