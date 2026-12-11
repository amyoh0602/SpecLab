from optics import GRATINGS, diffraction_angle, angular_dispersion, groove_density

print("=" * 65)
print("SpecLab - Spectral Analysis Software")
print("Version 0.1.0")
print("=" * 65)

wavelength = float(input("Enter wavelength (nm): "))

print()
print(f"Wavelength: {wavelength} nm")
print("-" * 65)

for name, spacing in GRATINGS.items():

    angle = diffraction_angle(wavelength, spacing)
    dispersion = angular_dispersion(wavelength, spacing)
    density = groove_density(spacing)

    print(f"\n{name}")
    print(f"Groove spacing: {spacing} nm")
    print(f"Groove density: {density:.2f} lines/mm")

    if angle is not None:
        print(f"Diffraction angle: {angle:.4f} degrees")
    else:
        print("No valid diffraction angle")

    if dispersion is not None:
        print(f"Dispersion: {dispersion:.6f} degrees/nm")

print("\nAnalysis complete.")
