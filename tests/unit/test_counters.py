import unittest

from counter_service.counters import Counters


class CountersTest(unittest.TestCase):
    def test_add_and_get(self):
        c = Counters()
        c.add("rrc", "attempts", 3)
        self.assertEqual(c.get("rrc", "attempts"), 3)


if __name__ == "__main__":
    unittest.main()
