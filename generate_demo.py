"""
SpecLab - Synthetic Spectrum Generator

Purpose:
    Generate a simulated fluorescent emission
    spectrum for computational testing.

Known calibration:
    wavelength = 0.3 * pixel + 400

This image is synthetic and must not be
presented as experimental research data.
"""

import numpy as np

from PIL import Image

# Image dimensions.
width = 1000
height = 160

# Known wavelength calibration.
slope = 0.3
intercept = 400

# Horizontal pixel positions.
x = np.arange(width)

# Create an initially black RGB image.
image = np.zeros((height, width, 3), dtype=float)


# Each entry contains:
# wavelength, RGB color, relative brightness.

emission_lines = [
    (404.7, (120, 0, 255), 0.65),
    (435.8, (0, 70, 255), 0.90),
    (546.1, (0, 255, 40), 0.95),
    (577.0, (255, 220, 0), 0.75),
    (579.1, (255, 200, 0), 0.60),
]


# Gaussian width parameter in pixels.
sigma = 2.5


for wavelength, color, brightness in emission_lines:

    # Convert wavelength into pixel position.
    center = (wavelength - intercept) / slope

    # Generate Gaussian emission peak.
    peak = np.exp(-0.5 * ((x - center) / sigma) ** 2)

    # Add the peak to each RGB channel.
    for channel in range(3):

        image[:, :, channel] += peak * color[channel] * brightness


# Add simulated camera noise.
# Fixed seed ensures reproducibility.

rng = np.random.default_rng(42)

noise = rng.normal(loc=3, scale=1.5, size=image.shape)

image += noise


# Keep values within the valid RGB range.
image = np.clip(image, 0, 255)

# Convert floating-point values to 8-bit RGB.
image = image.astype(np.uint8)


# Save synthetic spectrum.
Image.fromarray(image).save("synthetic_demo.png")

print("SpecLab synthetic spectrum generated.")

print(f"Image dimensions: {width} x {height}")

print("Saved as synthetic_demo.png")
