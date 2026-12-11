"""
SpecLab - Spectral Image Processing Test

Purpose:
    Verify that the software can convert
    a synthetic spectrum photograph into
    numerical spectral data.
"""

from spectrum import (
    load_image,
    crop_spectrum,
    extract_spectrum,
    plot_spectrum,
    export_spectrum,
)

print("SPECLAB - IMAGE ANALYSIS")
print("=" * 45)


# STEP 1: Load synthetic image.

image = load_image("synthetic_demo.png")

print(f"Image dimensions: {image.size}")


# STEP 2: Select region of interest.

left = 0
top = 20
right = 1000
bottom = 140

cropped = crop_spectrum(image, left, top, right, bottom)

print(f"Cropped dimensions: {cropped.size}")


# STEP 3: Extract spectral profile.

data = extract_spectrum(cropped, x_offset=left)

print(f"Spectral data points: " f"{len(data['Pixel'])}")


# STEP 4: Inspect the first five values.

print("\nFIRST FIVE DATA POINTS")
print("-" * 40)

for i in range(5):

    print(
        f"Pixel: {data['Pixel'][i]}, "
        f"R: {data['Red'][i]:.2f}, "
        f"G: {data['Green'][i]:.2f}, "
        f"B: {data['Blue'][i]:.2f}, "
        f"I: {data['Intensity'][i]:.2f}"
    )


# STEP 5: Export numerical data.

export_spectrum(data, "synthetic_spectrum.csv")


# STEP 6: Display spectral graph.

plot_spectrum(data)

print("\nAnalysis complete.")
