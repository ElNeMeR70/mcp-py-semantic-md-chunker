import unittest
import core

class TestTool(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(len(core.chunk_markdown('a\n'*300, 100)), 6)

if __name__ == "__main__":
    unittest.main()
