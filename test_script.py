import unittest

from script import angle_between


class Angles(unittest.TestCase):
    def test_known_angles(self):
        corner = (100, 100)
        right = (200, 100)
        for second, degrees in [
            ((200, 100), 0),
            ((200, 0), 45),
            ((100, 0), 90),    # straight up
            ((100, 200), 90),  # straight down
            ((0, 0), 135),
            ((0, 100), 180),
        ]:
            with self.subTest(second=second):
                self.assertEqual(angle_between(corner, right, second), degrees)
                self.assertEqual(angle_between(corner, second, right), degrees)

    def test_across_the_left_side_takes_the_short_way(self):
        self.assertEqual(angle_between((100, 100), (0, 90), (0, 110)), 11)


if __name__ == '__main__':
    unittest.main()
