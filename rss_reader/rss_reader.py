"""Parse RSS 2.0 and Atom feeds with xml.etree.ElementTree."""
import argparse
import xml.etree.ElementTree as ET


def strip_ns(tag):
    return tag.rsplit("}", 1)[-1]


def text_of(elem, *names):
    for child in elem:
        if strip_ns(child.tag) in names:
            return (child.text or "").strip()
    return ""


def parse_feed(xml_text):
    root = ET.fromstring(xml_text)
    kind = strip_ns(root.tag)
    if kind == "rss":
        channel = next((c for c in root if strip_ns(c.tag) == "channel"), root)
        entries = [c for c in channel if strip_ns(c.tag) == "item"]
    else:
        entries = [c for c in root if strip_ns(c.tag) == "entry"]
    items = []
    for entry in entries:
        link = ""
        for child in entry:
            if strip_ns(child.tag) == "link":
                link = (child.text or child.attrib.get("href", "")).strip()
                if link:
                    break
        items.append({"title": text_of(entry, "title"), "link": link,
                      "date": text_of(entry, "pubDate", "published", "updated"),
                      "summary": text_of(entry, "description", "summary")})
    return items


def main():
    p = argparse.ArgumentParser(description="Read an RSS or Atom feed")
    p.add_argument("file")
    p.add_argument("--limit", type=int, default=10)
    a = p.parse_args()
    items = parse_feed(open(a.file, encoding="utf-8").read())
    for i, item in enumerate(items[:a.limit], 1):
        print(f"{i}. {item['title']} ({item['date']})\n   {item['link']}")


if __name__ == "__main__":
    main()
