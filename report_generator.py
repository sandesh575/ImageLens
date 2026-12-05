
import json
import csv
from io import StringIO
from pathlib import Path


def save_image_report(report, filename="image_report.json"):

    output_path = Path(filename)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("JSON report saved:", output_path)

    return output_path


def save_csv_report(report, filename="image_report.csv"):

    output_path = Path(filename)

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(["ImageLens Analysis Report"])

        writer.writerow(["IMAGE INFORMATION"])

        for key, value in report["image"].items():
            writer.writerow([key, value])

        writer.writerow([])

        writer.writerow(["IMAGE ANALYSIS"])

        for key, value in report["analysis"].items():
            writer.writerow([key, value])

        writer.writerow([])

        writer.writerow(["IMAGE COMPARISON"])

        for key, value in report["comparison"].items():
            writer.writerow([key, value])

        writer.writerow([])

        writer.writerow(["GENERATED FILES"])

        for key, value in report["generated_files"].items():
            writer.writerow([key, value])

    print("CSV report saved:", output_path)

    return output_path

def create_json_report(report):

    json_data = json.dumps(
        report,
        indent=4,
        ensure_ascii=False
    )

    return json_data


def create_csv_report(report):

    output = StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "Section",
        "Property",
        "Value"
    ])

    for section, values in report.items():

        for key, value in values.items():

            if isinstance(value, (dict, list)):
                value = json.dumps(value)

            writer.writerow([
                section,
                key,
                value
            ])

    return output.getvalue()
