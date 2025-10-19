import unittest
import math
from geometry.shapes import Circle, Triangle
from geometry.factory import area_shape


class TestCircle(unittest.TestCase):
    def test_area(self):
        c = Circle(2)
        self.assertAlmostEqual(c.area(), math.pi * 4, places=5)

    def test_invalid_radius(self):
        with self.assertRaises(ValueError):
            Circle(-1)


class TestTriangle(unittest.TestCase):
    def test_area(self):
        t = Triangle(3,4,5)
        self.assertAlmostEqual(t.area(), 6.0, places=5)

    def test_is_right_triangle(self):
        t = Triangle(3,4,5)
        self.assertTrue(t.is_right_triangle())

    def test_not_right_triangle(self):
        t = Triangle(3, 3, 3)
        self.assertFalse(t.is_right_triangle())

    def test_nonexistent_triangle(self):
        with self.assertRaises(ValueError):
            Triangle(1, 2, 3)

    def test_invalid_triangle(self):
        with self.assertRaises(ValueError):
            Triangle(-1,2,3)


class TestFactory(unittest.TestCase):
    def test_create_circle(self):
        area = area_shape("circle", 3)
        self.assertAlmostEqual(area, math.pi * 9, places=5)

    def test_create_triangle(self):
        area = area_shape("triangle", 3, 4, 5)
        self.assertAlmostEqual(area, 6.0, places=5)

    def test_unknown_shape(self):
        with self.assertRaises(ValueError):
            area_shape("square", 2)


if __name__ == "__main__":
    unittest.main()