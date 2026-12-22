"""Extract and resolve links from HTML using html.parser."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urldefrag

ATTRS = {"a": "href", "img": "src", "link": "href", "script": "src", "iframe": "src"}


class LinkParser(HTMLParser):
    def __init__(self, base=""):
        super().__init__()
        self.base = base
        self.links = []

    def handle_starttag(self, tag, attrs):
        attr = ATTRS.get(tag.lower())
        if not attr:
            return
        for name, value in attrs:
            if name == attr and value and not value.startswith(("#", "javascript:", "mailto:")):
                self.links.append(urldefrag(urljoin(self.base, value))[0])


def extract(html, base=""):
    parser = LinkParser(base)
    parser.feed(html)
    return list(dict.fromkeys(parser.links))


def main():
    p = argparse.ArgumentParser(description="Extract links from HTML")
    p.add_argument("file")
    p.add_argument("--base", default="", help="base URL for resolving relative links")
    a = p.parse_args()
    for link in extract(Path(a.file).read_text(encoding="utf-8", errors="replace"), a.base):
        print(link)


if __name__ == "__main__":
    main()
