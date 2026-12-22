"""Tests for html_link_extractor."""
import unittest
import html_link_extractor as hle


HTML = '<a href="/about#top">About</a><img src="pic.png"><a href="https://x.org">X</a><a href="#top">Top</a>'


class LinkExtractorTests(unittest.TestCase):
    def test_extract_and_resolve(self):
        self.assertEqual(hle.extract(HTML, "https://example.com"),
                         ["https://example.com/about", "https://example.com/pic.png", "https://x.org"])


if __name__ == "__main__":
    unittest.main()
