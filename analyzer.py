
import numpy as np


def analyze_image(image):

    # Convert the image into RGB format
    rgb_image = image.convert("RGB")

    # Convert image pixels into a NumPy array
    pixels = np.asarray(rgb_image)

    # Get image dimensions and colour channels
    height, width, channels = pixels.shape

    # Calculate total pixels
    total_pixels = height * width

    # Calculate average RGB values
    average_rgb = np.mean(pixels, axis=(0, 1))

    return {
        "total_pixels": total_pixels,
        "colour_mode": image.mode,
        "channels": channels,
        "average_red": round(float(average_rgb[0]), 2),
        "average_green": round(float(average_rgb[1]), 2),
        "average_blue": round(float(average_rgb[2]), 2)
    }

def compare_images(original_image, modified_image):

    # Check whether both images have the same dimensions
    if original_image.size != modified_image.size:
        raise ValueError(
            "Images must have the same dimensions."
        )

    # Convert both images into RGB NumPy arrays
    original_pixels = np.asarray(
        original_image.convert("RGB"),
        dtype=np.int16
    )

    modified_pixels = np.asarray(
        modified_image.convert("RGB"),
        dtype=np.int16
    )

    # Calculate absolute pixel differences
    difference = np.abs(
        original_pixels - modified_pixels
    )

    # Calculate average and maximum differences
    average_difference = np.mean(difference)
    maximum_difference = np.max(difference)

    return {
        "average_pixel_difference": round(
            float(average_difference), 2
        ),
        "maximum_pixel_difference": int(maximum_difference),
        "identical": bool(
            np.array_equal(original_pixels, modified_pixels)
        )
    }
