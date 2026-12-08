import math
import unittest
from lab_python_oop.figure import Figure
from lab_python_oop.color import FigureColor
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


class TestFigures(unittest.TestCase):

    def test_abstract_figure(self):
        with self.assertRaises(TypeError):
            Figure()

    def test_figure_color(self):
        fc = FigureColor()
        fc.colorproperty = "желтого"
        self.assertEqual(fc.colorproperty, "желтого")

    def test_rectangle(self):
        rect = Rectangle(4, 5, "синего")
        self.assertEqual(rect.area(), 20)
        self.assertEqual(Rectangle.get_figure_type(), "Прямоугольник")
        self.assertEqual(
            repr(rect),
            "Прямоугольник синего цвета шириной 4 и высотой 5 площадью 20."
        )

    def test_circle(self):
        circle = Circle(3, "зеленого")
        self.assertAlmostEqual(circle.area(), math.pi * 9)
        self.assertEqual(Circle.get_figure_type(), "Круг")

    def test_square(self):
        square = Square(6, "красного")
        self.assertTrue(issubclass(Square, Rectangle))
        self.assertEqual(square.area(), 36)
        self.assertEqual(Square.get_figure_type(), "Квадрат")
        self.assertEqual(
            repr(square),
            "Квадрат красного цвета со стороной 6 площадью 36."
        )


if __name__ == "__main__":
    unittest.main()
