
import unittest
from PIL import Image

from image_transformer import apply_transformation


class TestImageTransformations(unittest.TestCase):

    def setUp(self):
        # Create a test image: 100 x 80 pixels
        self.image = Image.new(
            "RGB",
            (100, 80),
            (255, 0, 0)
        )

    def test_grayscale(self):

        result = apply_transformation(
            self.image,
            "Grayscale"
        )

        self.assertEqual(result.mode, "L")
        self.assertEqual(result.size, (100, 80))

        result.close()

    def test_resize(self):

        result = apply_transformation(
            self.image,
            "Resize",
            scale_percent=50
        )

        self.assertEqual(result.size, (50, 40))

        result.close()

    def test_rotate(self):

        result = apply_transformation(
            self.image,
            "Rotate",
            angle=90
        )

        self.assertEqual(result.size, (80, 100))

        result.close()

    def test_center_crop(self):

        result = apply_transformation(
            self.image,
            "Center Crop",
            crop_percent=80
        )

        self.assertEqual(result.size, (80, 64))

        result.close()

    def test_original(self):

        result = apply_transformation(
            self.image,
            "Original"
        )

        self.assertEqual(result.size, (100, 80))
        self.assertIsNot(result, self.image)

        result.close()

    def tearDown(self):
        self.image.close()


if __name__ == "__main__":
    unittest.main()
