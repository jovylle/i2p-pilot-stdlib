import unittest

import pilot


class TestSmoke(unittest.TestCase):
    def test_version_is_set(self):
        self.assertEqual(pilot.VERSION, "0.1.0")


if __name__ == "__main__":
    unittest.main()
