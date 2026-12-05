
from pathlib import Path
from PIL import Image


OUTPUT_DIR = Path("processed")


def save_processed_image(image, filename):

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_path = OUTPUT_DIR / filename

    image.save(output_path)

    return output_path


def convert_to_grayscale(image):

    grayscale = image.convert("L")

    return save_processed_image(
        grayscale,
        "grayscale.png"
    )


def resize_image(image):

    resized = image.copy()

    resized.thumbnail(
        (800, 800),
        Image.Resampling.LANCZOS
    )

    return save_processed_image(
        resized,
        "resized.png"
    )


def rotate_image(image):

    rotated = image.rotate(90, expand=True)

    return save_processed_image(
        rotated,
        "rotated.png"
    )


def crop_image(image):

    width, height = image.size

    new_width = int(width * 0.8)
    new_height = int(height * 0.8)

    left = (width - new_width) // 2
    top = (height - new_height) // 2

    right = left + new_width
    bottom = top + new_height

    cropped = image.crop(
        (left, top, right, bottom)
    )

    return save_processed_image(
        cropped,
        "cropped.png"
    )

def apply_transformation(
    image,
    operation,
    scale_percent=50,
    angle=90,
    crop_percent=80
):

    # Original image
    if operation == "Original":
        return image.copy()

    # Convert into grayscale
    elif operation == "Grayscale":
        return image.convert("L")

    # Resize image while preserving proportions
    elif operation == "Resize":

        ratio = scale_percent / 100

        new_width = max(1, round(image.width * ratio))
        new_height = max(1, round(image.height * ratio))

        return image.resize(
            (new_width, new_height),
            Image.Resampling.LANCZOS
        )

    # Rotate image
    elif operation == "Rotate":

        return image.rotate(
            angle,
            expand=True
        )

    # Crop the centre portion
    elif operation == "Center Crop":

        crop_width = int(image.width * crop_percent / 100)
        crop_height = int(image.height * crop_percent / 100)

        left = (image.width - crop_width) // 2
        top = (image.height - crop_height) // 2

        right = left + crop_width
        bottom = top + crop_height

        return image.crop(
            (left, top, right, bottom)
        )

    else:
        raise ValueError("Unsupported transformation!")
