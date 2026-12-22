"""Tests for robots_checker."""
import unittest
import robots_checker as rc


ROBOTS = "User-agent: *\nDisallow: /private\nAllow: /private/public\nUser-agent: GoodBot\nAllow: /\n"


class RobotsCheckerTests(unittest.TestCase):
    def test_longest_match(self):
        groups = rc.parse_robots(ROBOTS)
        self.assertFalse(rc.is_allowed(groups, "/private/secret"))
        self.assertTrue(rc.is_allowed(groups, "/private/public/page"))
        self.assertTrue(rc.is_allowed(groups, "/private/secret", "GoodBot"))


if __name__ == "__main__":
    unittest.main()
