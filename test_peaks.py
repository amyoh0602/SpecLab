"""
SpecLab - Peak and Resolution Analysis Test

Uses synthetic emission spectra.

The calibration coefficients are known
because the image was generated artificially.
"""

import csv
import matplotlib.pyplot as plt

from spectrum import load_image, extract_spectrum

from peaks import analyze_peaks

from resolution import analyze_resolution, gaussian_fwhm

# STEP 1: Load synthetic image.

image = load_image("synthetic_demo.png")


# STEP 2: Extract numerical spectrum.

data = extract_spectrum(image)

pixel = data["Pixel"]
intensity = data["Intensity"]


# STEP 3: Automatically detect peaks.

detected = analyze_peaks(pixel, intensity, prominence=10, distance=3)


# STEP 4: Apply known synthetic calibration.

slope = 0.3
intercept = 400

results = analyze_resolution(detected, slope, intercept)


# STEP 5: Display numerical results.

print("SPECLAB - SPECTRAL PEAK ANALYSIS")
print("=" * 45)

print(f"Detected peaks: {len(results)}")

for i, peak in enumerate(results, start=1):

    print(f"\nPEAK {i}")
    print("-" * 35)

    print(f"Pixel: " f"{peak['Pixel']:.2f}")

    print(f"Wavelength: " f"{peak['Wavelength_nm']:.3f} nm")

    print(f"Intensity: " f"{peak['Intensity']:.3f}")

    print(f"Width: " f"{peak['Width_pixels']:.3f} px")

    print(f"Spectral width: " f"{peak['Width_nm']:.3f} nm")

    print(f"Resolving power: " f"{peak['Resolving_power']:.2f}")


# STEP 6: Compare with theoretical
# synthetic Gaussian peak width.

expected_width = gaussian_fwhm(2.5)

print("\nSYNTHETIC REFERENCE")
print("-" * 35)

print(f"Expected isolated peak width: " f"{expected_width:.3f} px")

print(f"Expected wavelength width: " f"{expected_width * slope:.3f} nm")


# STEP 7: Export detected peaks.

if results:

    with open("synthetic_peaks.csv", "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=results[0].keys())

        writer.writeheader()
        writer.writerows(results)

    print("\nSaved synthetic_peaks.csv")


# STEP 8: Convert the entire horizontal
# axis from pixels into wavelengths.

wavelengths = slope * pixel + intercept


# STEP 9: Plot calibrated spectrum.

plt.figure(figsize=(12, 6))

plt.plot(wavelengths, intensity, label="Combined camera signal")


# Mark detected peaks.

for peak in results:

    wavelength = peak["Wavelength_nm"]

    plt.scatter(wavelength, peak["Intensity"], color="red")

    plt.annotate(
        f"{wavelength:.1f} nm",
        (wavelength, peak["Intensity"]),
        xytext=(0, 12),
        textcoords="offset points",
        ha="center",
        rotation=45,
    )

    # Draw measured peak width.
    left_nm = slope * peak["Left_pixel"] + intercept

    right_nm = slope * peak["Right_pixel"] + intercept

    plt.hlines(peak["Width_height"], left_nm, right_nm, colors="orange", linewidth=2)


plt.xlabel("Wavelength (nm)")

plt.ylabel("Camera signal")

plt.title("SpecLab - Synthetic Emission Spectrum")

plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()
plt.show()

print("\nAnalysis complete.")
