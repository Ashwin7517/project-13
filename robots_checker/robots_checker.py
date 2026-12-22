"""Parse robots.txt and evaluate Allow/Disallow rules."""
import argparse
from urllib.parse import urlparse


def parse_robots(text):
    groups = []
    agents, rules = [], []
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        raw_key, raw_value = line.split(":", 1)
        key, value = raw_key.strip().lower(), raw_value.strip()
        if key == "user-agent":
            if rules:
                groups.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            if value:
                rules.append((key == "allow", value))
    if agents or rules:
        groups.append((agents, rules))
    return groups


def is_allowed(groups, path, agent="*"):
    agent = agent.lower()
    matching = [rules for agents, rules in groups if agent in agents]
    if not matching:
        matching = [rules for agents, rules in groups if "*" in agents]
    best = None
    for rules in matching:
        for allowed, pattern in rules:
            if path.startswith(pattern) and (best is None or len(pattern) > len(best[1])):
                best = (allowed, pattern)
    return True if best is None else best[0]


def main():
    p = argparse.ArgumentParser(description="Check robots.txt rules")
    p.add_argument("file")
    p.add_argument("--agent", default="*")
    p.add_argument("--path", required=True, help="URL or path to check")
    a = p.parse_args()
    groups = parse_robots(open(a.file, encoding="utf-8").read())
    path = urlparse(a.path).path or "/"
    print("ALLOWED" if is_allowed(groups, path, a.agent) else "DISALLOWED")


if __name__ == "__main__":
    main()
