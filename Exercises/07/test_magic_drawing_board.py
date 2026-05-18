import unittest
from nonpy_drawing_board import MagicDrawingBoard

TestCase = unittest.TestCase


class PublicTestSuite(TestCase):

    def test_invalid_pixel_coordinates(self):
        db = MagicDrawingBoard(6, 4)

        # Test invalid coordinates (non-integer)
        with self.assertRaises(Warning, msg="Invalid pixel coordinates: Coordinates must be integers."):
            db.pixel(("not_an_int", 1))

        # Test invalid coordinates (out of bounds)
        with self.assertRaises(Warning, msg="Invalid pixel coordinates: Out of bounds."):
            db.pixel((7, 1))

    def test_invalid_rect_coordinates(self):
        db = MagicDrawingBoard(6, 4)
        with self.assertWarns(Warning):
            db.rect((2, 2), (1, 1))  # Invalid rectangle coordinates

    def test_valid_rect_coordinates(self):
        db = MagicDrawingBoard(6, 4)
        db.rect((1, 1), (4, 3))  # Valid rectangle coordinates
        actual = db.img()
        expected = "\n".join(["000000",
                              "011100",
                              "011100",
                              "000000"])
        self.assertEqual(expected, actual)

    def test_example(self):
        db = MagicDrawingBoard(6, 4)
        db.pixel((1, 1))
        db.rect((2, 2), (5, 4))
        actual = db.img()
        expected = "\n".join(["000000",
                              "010000",
                              "001110",
                              "001110"])
        self.assertEqual(expected, actual)

    def test_reset(self):
        db = MagicDrawingBoard(4, 4)
        db.pixel((1, 1))
        db.reset()
        actual = db.img()
        expected = "\n".join(["0000",
                              "0000",
                              "0000",
                              "0000"])
        self.assertEqual(expected, actual)

    def test_pixel_out_of_bounds(self):
        db = MagicDrawingBoard(3, 3)
        with self.assertRaises(Warning):
            db.pixel((3, 3))

    def test_rect_invalid_coordinates(self):
        db = MagicDrawingBoard(4, 4)
        with self.assertRaises(Warning):
            db.rect((2, 2), (1, 1))  # End coordinate is smaller than start coordinate

    def test_rect_out_of_bounds(self):
        db = MagicDrawingBoard(3, 3)
        with self.assertRaises(Warning):
            db.rect((1, 1), (4, 4))  # Rectangle extends beyond the board

    def test_invalid_board_size(self):
        with self.assertRaises(Warning):
            MagicDrawingBoard(0, 4)  # Invalid board size, x is smaller than 1

    def test_img_after_reset(self):
        db = MagicDrawingBoard(5, 5)
        db.pixel((2, 2))
        db.reset()
        actual = db.img()
        expected = "\n".join(["00000",
                              "00000",
                              "00000",
                              "00000",
                              "00000"])
        self.assertEqual(expected, actual)


if __name__ == '__main__':
    unittest.main()