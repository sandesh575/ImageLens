
import matplotlib.pyplot as plt
import numpy as np

def save_color_histogram(image):

    # Convert image to RGB
    rgb_image = image.convert("RGB")

    # Get individual colour channels
    red, green, blue = rgb_image.split()

    # Create histogram
    plt.figure(figsize=(10, 6))

    plt.hist(
        list(red.getdata()),
        bins=256,
        range=(0, 256),
        histtype="step",
        color="red",
        label="Red"
    )

    plt.hist(
        list(green.getdata()),
        bins=256,
        range=(0, 256),
        histtype="step",
        color="green",
        label="Green"
    )

    plt.hist(
        list(blue.getdata()),
        bins=256,
        range=(0, 256),
        histtype="step",
        color="blue",
        label="Blue"
    )

    plt.title("Image RGB Colour Histogram")
    plt.xlabel("Colour Intensity (0-255)")
    plt.ylabel("Number of Pixels")

    plt.legend()
    plt.tight_layout()

    plt.savefig("color_histogram.png", dpi=150)
    plt.close()

    return "color_histogram.png"

import numpy as np


def create_color_histogram(image):

    # Convert image into RGB
    rgb_image = image.convert("RGB")

    # Convert pixels into NumPy array
    pixels = np.asarray(rgb_image)

    # Create Matplotlib figure
    fig, ax = plt.subplots(figsize=(10, 5))

    # Plot Red channel
    ax.hist(
        pixels[:, :, 0].ravel(),
        bins=256,
        range=(0, 256),
        color="red",
        alpha=0.45,
        label="Red"
    )

    # Plot Green channel
    ax.hist(
        pixels[:, :, 1].ravel(),
        bins=256,
        range=(0, 256),
        color="green",
        alpha=0.45,
        label="Green"
    )

    # Plot Blue channel
    ax.hist(
        pixels[:, :, 2].ravel(),
        bins=256,
        range=(0, 256),
        color="blue",
        alpha=0.45,
        label="Blue"
    )

    ax.set_title("RGB Colour Histogram")
    ax.set_xlabel("Colour Intensity (0-255)")
    ax.set_ylabel("Number of Pixels")

    ax.legend()
    fig.tight_layout()

    return fig

