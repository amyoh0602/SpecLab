"""
SpecLab - Spectral Image Processing Engine

Purpose:
    Convert digital spectrum photographs
    into numerical spectral profiles.

Processing pipeline:
    1. Load image
    2. Correct image orientation
    3. Select region of interest
    4. Convert image into numerical array
    5. Average pixel intensities
    6. Extract RGB channels
    7. Visualize spectral profile
    8. Export numerical data

Limitations:
    RGB pixel values are camera signals,
    not calibrated optical intensities.

    Quantitative absorbance measurements
    require a characterized sensor response.
"""

import csv

import numpy as np
import matplotlib.pyplot as plt

from PIL import Image, ImageOps


def load_image(file_path):
    """
    Open an image and convert it to RGB.

    ImageOps.exif_transpose corrects image
    orientation using camera metadata.

    Returns:
        A Pillow RGB image.
    """

    with Image.open(file_path) as image:

        image = ImageOps.exif_transpose(image)

        return image.convert("RGB")


def crop_spectrum(image, left, top, right, bottom):
    """
    Select the region of interest.

    Parameters:
        image: Original image.
        left: Starting horizontal coordinate.
        top: Starting vertical coordinate.
        right: Ending horizontal coordinate.
        bottom: Ending vertical coordinate.

    Returns:
        Cropped image.
    """

    width, height = image.size

    # Ensure the crop lies within the image.
    if not (0 <= left < right <= width and 0 <= top < bottom <= height):
        raise ValueError("Invalid crop coordinates.")

    return image.crop((left, top, right, bottom))


def extract_spectrum(image, x_offset=0):
    """
    Convert a 2D RGB image into a 1D
    spectral intensity profile.

    Assumes:
        Wavelength changes horizontally.

    x_offset:
        Original horizontal crop position.
        This preserves absolute pixel coordinates.
    """

    # Convert image to numerical array.
    pixels = np.asarray(image.convert("RGB"), dtype=float)

    # Average vertically across image rows.
    # Resulting shape: (width, 3)
    profile = np.mean(pixels, axis=0)

    # Extract individual color channels.
    red = profile[:, 0]
    green = profile[:, 1]
    blue = profile[:, 2]

    # Calculate combined camera signal.
    intensity = (red + green + blue) / 3

    # Generate original pixel coordinates.
    positions = np.arange(len(intensity)) + x_offset

    return {
        "Pixel": positions,
        "Red": red,
        "Green": green,
        "Blue": blue,
        "Intensity": intensity,
    }


def normalize_intensity(intensity):
    """
    Scale intensity values between 0 and 1.

    Equation:
        normalized = (I - minimum)
                     / (maximum - minimum)

    Intended for visualization only.
    """

    intensity = np.asarray(intensity, dtype=float)

    minimum = np.min(intensity)
    maximum = np.max(intensity)

    # Prevent division by zero.
    if maximum == minimum:
        return np.zeros_like(intensity)

    return (intensity - minimum) / (maximum - minimum)


def plot_spectrum(data):
    """
    Display individual RGB channels
    and the combined camera signal.
    """

    plt.figure(figsize=(11, 5))

    plt.plot(data["Pixel"], data["Red"], color="red", label="Red channel")

    plt.plot(data["Pixel"], data["Green"], color="green", label="Green channel")

    plt.plot(data["Pixel"], data["Blue"], color="blue", label="Blue channel")

    plt.plot(
        data["Pixel"],
        data["Intensity"],
        color="black",
        linestyle="--",
        label="Combined signal",
    )

    plt.xlabel("Pixel position")
    plt.ylabel("Camera signal (0-255)")

    plt.title("SpecLab - Extracted Spectrum")

    plt.legend()
    plt.grid(alpha=0.2)
    plt.tight_layout()
    plt.show()


def export_spectrum(data, filename="spectrum.csv"):
    """
    Export numerical spectral data
    to a CSV file.

    CSV files can be opened in Excel
    or other scientific software.
    """

    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        # Write column names.
        writer.writerow(data.keys())

        # Write each measurement.
        writer.writerows(zip(*data.values()))

    print(f"Spectrum exported to {filename}")
