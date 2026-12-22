"""Tests for rss_reader."""
import unittest
import rss_reader as rr


RSS = "<rss><channel><item><title>One</title><link>https://a.test</link><pubDate>Mon</pubDate></item></channel></rss>"
ATOM = '<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Two</title><link href="https://b.test"/><updated>Tue</updated></entry></feed>'


class FeedReaderTests(unittest.TestCase):
    def test_rss(self):
        self.assertEqual(rr.parse_feed(RSS)[0]["title"], "One")

    def test_atom(self):
        item = rr.parse_feed(ATOM)[0]
        self.assertEqual((item["title"], item["link"], item["date"]), ("Two", "https://b.test", "Tue"))


if __name__ == "__main__":
    unittest.main()
