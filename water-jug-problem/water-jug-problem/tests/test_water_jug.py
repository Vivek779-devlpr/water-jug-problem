import unittest
from main import search


class TestWaterJugProblem(unittest.TestCase):
    def test_bfs_finds_target(self):
        path = search(4, 3, 2, "bfs")
        self.assertIsNotNone(path)
        self.assertTrue(any(a == 2 or b == 2 for a, b in path))

    def test_zero_target(self):
        self.assertEqual(search(4, 3, 0), [(0, 0)])

    def test_unreachable_target(self):
        self.assertIsNone(search(2, 4, 5))

    def test_invalid_algorithm(self):
        with self.assertRaises(ValueError):
            search(4, 3, 2, "invalid")


if __name__ == "__main__":
    unittest.main()
