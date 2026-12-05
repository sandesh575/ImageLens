
import unittest
import json
import csv

from io import StringIO

from report_generator import (
    create_json_report,
    create_csv_report
)


class TestReportGenerator(unittest.TestCase):

    def setUp(self):

        self.report = {
            "image": {
                "filename": "sample.jpg",
                "width": 100,
                "height": 80
            },

            "analysis": {
                "total_pixels": 8000,
                "average_red": 120.5
            }
        }

    def test_json_generation(self):

        result = create_json_report(self.report)

        data = json.loads(result)

        self.assertEqual(
            data["image"]["filename"],
            "sample.jpg"
        )

        self.assertEqual(
            data["analysis"]["total_pixels"],
            8000
        )

    def test_csv_generation(self):

        result = create_csv_report(self.report)

        rows = list(csv.reader(StringIO(result)))

        self.assertEqual(
            rows[0],
            ["Section", "Property", "Value"]
        )

        self.assertIn(
            ["image", "filename", "sample.jpg"],
            rows
        )


if __name__ == "__main__":
    unittest.main()
