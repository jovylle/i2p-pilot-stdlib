"""Reproduction test for the missing pilot.shout() helper."""

import unittest

import pilot


class TestShout(unittest.TestCase):
    def test_shout_upper_cases_text(self):
        self.assertTrue(
            hasattr(pilot, "shout"),
            "pilot.shout is not defined",
        )
        self.assertEqual(pilot.shout("hi"), "HI")
        self.assertEqual(pilot.shout("Hello, World"), "HELLO, WORLD")


if __name__ == "__main__":
    unittest.main()
