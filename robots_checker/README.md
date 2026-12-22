# robots.txt Rule Checker

Parse robots.txt groups and check whether a URL path is allowed for a user agent.

## Run

```sh
python3 robots_checker.py robots.txt --agent MyBot --path "/private/page"
```

## Test

```sh
python3 -m unittest discover -p 'test_*.py'
```

Part of the project-13 collection.
