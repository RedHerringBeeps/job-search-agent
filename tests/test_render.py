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


class PageReport(unittest.TestCase):
    def _blank_pdf(self, pages):
        import tempfile
        from pypdf import PdfWriter
        writer = PdfWriter()
        for _ in range(pages):
            writer.add_blank_page(width=595, height=842)
        path = pathlib.Path(tempfile.mkdtemp()) / 'blank.pdf'
        with open(path, 'wb') as f:
            writer.write(f)
        return path

    def test_counts_pages(self):
        try:
            import pypdf  # noqa: F401
        except ImportError:
            self.skipTest('pypdf not installed')
        self.assertEqual(render.page_report(self._blank_pdf(3))[0], 3)

    def test_counts_pages_without_pypdf(self):
        try:
            path = self._blank_pdf(3)
        except ImportError:
            self.skipTest('pypdf not installed')
        saved = sys.modules.get('pypdf')
        sys.modules['pypdf'] = None  # makes "from pypdf import ..." raise ImportError
        try:
            self.assertEqual(render.page_report(path), (3, None))
        finally:
            if saved is None:
                del sys.modules['pypdf']
            else:
                sys.modules['pypdf'] = saved

    def test_default_limit_is_two(self):
        self.assertEqual(render.MAX_PAGES, 2)


if __name__ == '__main__':
    unittest.main()
