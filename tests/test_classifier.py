import unittest
from src.classifier import classify_intent


class TestClassifier(unittest.TestCase):
    def test_default(self):
        self.assertEqual(classify_intent("hello"), "default")

    def test_help(self):
        self.assertEqual(classify_intent("I need help"), "help")


if __name__ == '__main__':
    unittest.main()