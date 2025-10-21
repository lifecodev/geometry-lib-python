import unittest
import math
from geometry import Circle, Triangle, area_of

class TestGeometry(unittest.TestCase):

    def test_circle_area(self):
        c = Circle(1)
        self.assertAlmostEqual(c.area(), math.pi)

    def test_triangle_area(self):
        t = Triangle(3, 4, 5)
        self.assertAlmostEqual(t.area(), 6)

    def test_triangle_is_right(self):
        t = Triangle(3, 4, 5)
        self.assertTrue(t.is_right())
        t2 = Triangle(2, 3, 4)
        self.assertFalse(t2.is_right())

    def test_area_of_function(self):
        c = Circle(2)
        t = Triangle(3, 4, 5)
        self.assertAlmostEqual(area_of(c), math.pi * 4)
        self.assertAlmostEqual(area_of(t), 6)

    def test_invalid_triangle(self):
        with self.assertRaises(ValueError):
            Triangle(1, 2, 3)

    def test_invalid_circle(self):
        with self.assertRaises(ValueError):
            Circle(0)

if __name__ == "__main__":
    unittest.main()