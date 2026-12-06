"""Unit tests for the Markdown-to-HTML step of cv/render.py (no browser needed)."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'cv'))
import render  # noqa: E402


class ToHtml(unittest.TestCase):
    def setUp(self):
        self.html = render.to_html((ROOT / 'examples' / 'persona' / 'master-cv.md').read_text(encoding='utf-8'))

    def test_header_and_labelled_links(self):
        self.assertIn('<h1>Riley Sample</h1>', self.html)
        self.assertIn('<a href="mailto:riley.sample@example.com">', self.html)
        self.assertIn('<a href="https://www.example.com/portfolio">Portfolio</a>', self.html)
        self.assertNotIn('](https://', self.html)

    def test_stat_tiles(self):
        self.assertIn('<div class="stats">', self.html)
        self.assertEqual(self.html.count('<p class="stat">'), 4)

    def test_comments_and_markers_are_dropped(self):
        self.assertNotIn('EDITABLE', self.html)
        self.assertNotIn('<!--', self.html)

    def test_roles(self):
        self.assertEqual(self.html.count('<article class="role">'), 3)


if __name__ == '__main__':
    unittest.main()
