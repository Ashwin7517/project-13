# project-13: Web Parsing

Extract links, read RSS feeds, and inspect robots.txt rules.

Three complete, standalone Python 3 applications. Standard library only — no dependencies to install.

| Application | What it does | Run |
| --- | --- | --- |
| [html_link_extractor](html_link_extractor/) | Parse HTML and list absolute links from href and src attributes with deduplication. | `cd html_link_extractor && python3 html_link_extractor.py --help` |
| [rss_reader](rss_reader/) | Parse RSS 2.0 or Atom XML feeds and print item titles, dates, and links. | `cd rss_reader && python3 rss_reader.py --help` |
| [robots_checker](robots_checker/) | Parse robots.txt groups and check whether a URL path is allowed for a user agent. | `cd robots_checker && python3 robots_checker.py --help` |

## Test everything in this repo

```sh
for d in */; do (cd "$d" && python3 -m unittest discover -p 'test_*.py'); done
```
