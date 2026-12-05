
import unittest
import json

from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image
import matplotlib.pyplot as plt

from image_reader import open_image, find_dimension
from analyzer import analyze_image, compare_images
from image_transformer import apply_transformation
from chart_generator import create_color_histogram
from report_generator import create_json_report, create_csv_report


class TestImageLensIntegration(unittest.TestCase):

    def test_complete_image_workflow(self):

        with TemporaryDirectory() as temp_dir:

            # 1. Create a test image
            image_path = Path(temp_dir) / "test_image.png"

            test_image = Image.new(
                "RGB",
                (20, 10),
                (255, 0, 0)
            )

            test_image.save(image_path)
            test_image.close()

            # 2. Open image using image_reader
            image, image_format = open_image(image_path)

            transformed = None

            try:

                self.assertEqual(image_format, "PNG")

                # 3. Retrieve dimensions
                dimensions = find_dimension(image)

                self.assertEqual(dimensions["width"], 20)
                self.assertEqual(dimensions["height"], 10)

                # 4. Analyse image
                analysis = analyze_image(image)

                self.assertEqual(
                    analysis["total_pixels"],
                    200
                )

                # 5. Transform image
                transformed = apply_transformation(
                    image,
                    "Grayscale"
                )

                self.assertEqual(transformed.mode, "L")

                # 6. Compare original and transformed images
                comparison = compare_images(
                    image,
                    transformed
                )

                self.assertFalse(comparison["identical"])

                # 7. Generate histogram
                fig = create_color_histogram(image)

                self.assertIsNotNone(fig)

                plt.close(fig)

                # 8. Prepare complete report
                report = {

                    "image": {
                        "filename": "test_image.png",
                        "format": image_format,
                        "width": dimensions["width"],
                        "height": dimensions["height"]
                    },

                    "analysis": analysis,

                    "comparison": comparison
                }

                # 9. Generate JSON
                json_data = create_json_report(report)

                json_result = json.loads(json_data)

                self.assertEqual(
                    json_result["image"]["filename"],
                    "test_image.png"
                )

                # 10. Generate CSV
                csv_data = create_csv_report(report)

                self.assertIn(
                    "test_image.png",
                    csv_data
                )

            finally:

                if transformed is not None:
                    transformed.close()

                image.close()


if __name__ == "__main__":
    unittest.main()
