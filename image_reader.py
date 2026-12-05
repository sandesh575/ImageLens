
from pathlib import Path
from PIL import Image, UnidentifiedImageError


SUPPORTED_FORMATS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".bmp",
    ".gif",
    ".webp"
}


def open_image(image_path):

    path = Path(image_path)

    if not path.exists():
        raise FileNotFoundError("Image file not found!")

    if path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError("Unsupported image format!")

    try:
        with Image.open(path) as image:
            image.load()
            image_format = image.format
            image_copy = image.copy()

        return image_copy, image_format

    except UnidentifiedImageError as error:
        raise ValueError("Invalid image file!") from error


def find_dimension(image):

    return {
        "width": image.width,
        "height": image.height
    }
