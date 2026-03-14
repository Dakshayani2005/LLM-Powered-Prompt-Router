import unittest
from src.router import route_and_respond


class TestRouter(unittest.TestCase):
    def test_help(self):
        self.assertEqual(route_and_respond("help"), "Here is some help.")

    def test_default(self):
        self.assertEqual(route_and_respond("unknown"), "I don't understand.")


if __name__ == '__main__':
    unittest.main()