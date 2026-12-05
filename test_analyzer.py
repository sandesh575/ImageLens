
import unittest
from PIL import Image

from analyzer import analyze_image, compare_images


class TestImageAnalyzer(unittest.TestCase):

    def setUp(self):
        # Create a 2x2 red image for testing
        self.red_image = Image.new(
            "RGB",
            (2, 2),
            (255, 0, 0)
        )

    def test_total_pixels(self):

        result = analyze_image(self.red_image)

        self.assertEqual(
            result["total_pixels"],
            4
        )

    def test_average_rgb(self):

        result = analyze_image(self.red_image)

        self.assertEqual(result["average_red"], 255.0)
        self.assertEqual(result["average_green"], 0.0)
        self.assertEqual(result["average_blue"], 0.0)

    def test_identical_images(self):

        another_image = self.red_image.copy()

        result = compare_images(
            self.red_image,
            another_image
        )

        self.assertTrue(result["identical"])
        self.assertEqual(
            result["average_pixel_difference"],
            0.0
        )

        another_image.close()

    def test_different_images(self):

        green_image = Image.new(
            "RGB",
            (2, 2),
            (0, 255, 0)
        )

        result = compare_images(
            self.red_image,
            green_image
        )

        self.assertFalse(result["identical"])

        green_image.close()

    def test_different_dimensions(self):

        different_image = Image.new(
            "RGB",
            (3, 3),
            (255, 0, 0)
        )

        with self.assertRaises(ValueError):

            compare_images(
                self.red_image,
                different_image
            )

        different_image.close()

    def tearDown(self):
        self.red_image.close()


if __name__ == "__main__":
    unittest.main()
