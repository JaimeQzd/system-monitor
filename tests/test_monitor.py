import unittest
from monitor import status

class StatusTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(status(40), 'normal')

    def test_threshold(self):
        self.assertEqual(status(80), 'warning')

    def test_custom_threshold(self):
        self.assertEqual(status(65, 60), 'warning')
