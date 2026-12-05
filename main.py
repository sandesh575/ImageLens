
from report_generator import save_image_report, save_csv_report
from pathlib import Path
from tkinter import Tk, filedialog

from image_reader import open_image, find_dimension
from analyzer import analyze_image, compare_images
from image_transformer import (
    convert_to_grayscale,
    resize_image,
    rotate_image,
    crop_image
)
from chart_generator import save_color_histogram


def main():

    try:
        # Select image
        root = Tk()
        root.withdraw()

        image_path = filedialog.askopenfilename(
            title="Select an Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif *.webp")
            ]
        )

        root.destroy()

        if not image_path:
            print("No image selected.")
            return

        # Open original image
        image, image_format = open_image(image_path)

        # Find image dimensions
        dimensions = find_dimension(image)

        # Analyse original image
        analysis = analyze_image(image)

        # Generate colour histogram
        chart_file = save_color_histogram(image)

        # Image transformations
        print("\nIMAGE TRANSFORMATIONS")

        grayscale_path = convert_to_grayscale(image)
        print("Grayscale:", grayscale_path)

        resized_path = resize_image(image)
        print("Resized:", resized_path)

        rotated_path = rotate_image(image)
        print("Rotated:", rotated_path)

        cropped_path = crop_image(image)
        print("Cropped:", cropped_path)

        # Open grayscale image for comparison
        grayscale_image, _ = open_image(grayscale_path)

        # Compare original and grayscale images
        comparison = compare_images(image, grayscale_image)

        print("\nIMAGE COMPARISON")

        print(
            "Average Pixel Difference:",
            comparison["average_pixel_difference"]
        )

        print(
            "Maximum Pixel Difference:",
            comparison["maximum_pixel_difference"]
        )

        print(
            "Are Images Identical:",
            comparison["identical"]
        )
        
        
        # Prepare image analysis report
        report = {
            "image": {
                        "file_name": Path(image_path).name,
                        "format": image_format,
                        "width": dimensions["width"],
                        "height": dimensions["height"]
                    },

            "analysis": analysis,

            "comparison": comparison,

            "generated_files": {
                                "histogram": str(chart_file),
                                "grayscale": str(grayscale_path),
                                "resized": str(resized_path),
                                "rotated": str(rotated_path),
                                "cropped": str(cropped_path)
                            }
                }

        # Save JSON report
        save_image_report(report)
        save_csv_report(report)


        print("\n========== ImageLens ==========")

        print("Filename:", Path(image_path).name)
        print("Format:", image_format)
        print("Width:", dimensions["width"], "pixels")
        print("Height:", dimensions["height"], "pixels")

        print("\nIMAGE ANALYSIS")

        print("Total Pixels:", analysis["total_pixels"])
        print("Original Colour Mode:", analysis["colour_mode"])
        print("Colour Channels:", analysis["channels"])

        print("Average Red:", analysis["average_red"])
        print("Average Green:", analysis["average_green"])
        print("Average Blue:", analysis["average_blue"])

        print("\nCOLOUR HISTOGRAM")
        print("Histogram:", chart_file)

        grayscale_image.close()
        image.close()

    except (FileNotFoundError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
