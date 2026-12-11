"""
SpecLab - Chemical Analysis Test

All measurements are simulated.
This test verifies calculations rather than
actual spectrophotometer performance.
"""

from chemistry import (
    transmittance,
    percentage_transmittance,
    absorbance,
    beer_lambert_concentration,
    fit_concentration_calibration,
    concentration_from_calibration,
)

# Simulated camera measurements.
blank = 200
sample = 80
dark = 5


print("SPECLAB - CHEMICAL ANALYSIS")
print("=" * 45)


# TEST 1: Transmittance and absorbance.

T = transmittance(sample, blank, dark)

percent_T = percentage_transmittance(sample, blank, dark)

A = absorbance(sample, blank, dark)

print("\nOPTICAL ANALYSIS")
print("-" * 40)

print(f"Blank intensity: {blank}")
print(f"Sample intensity: {sample}")
print(f"Dark signal: {dark}")

print(f"Transmittance: {T:.6f}")
print(f"Percentage transmittance: {percent_T:.3f}%")
print(f"Absorbance: {A:.6f}")


# TEST 2: Beer-Lambert concentration.

epsilon = 20000
path_length = 1.0

concentration = beer_lambert_concentration(A, epsilon, path_length)

print("\nBEER-LAMBERT ANALYSIS")
print("-" * 40)

print(f"Concentration: {concentration:.6e} mol/L")


# TEST 3: Empirical calibration.

standards = [0, 1, 2, 3, 4, 5]

standard_absorbances = [0.010, 0.260, 0.510, 0.760, 1.010, 1.260]

slope, intercept, r_squared = fit_concentration_calibration(
    standards, standard_absorbances
)

print("\nCONCENTRATION CALIBRATION")
print("-" * 40)

print(f"Slope: {slope:.6f}")
print(f"Intercept: {intercept:.6f}")
print(f"R-squared: {r_squared:.6f}")


# TEST 4: Predict unknown concentration.

unknown = concentration_from_calibration(A, slope, intercept)

print("\nUNKNOWN SAMPLE")
print("-" * 40)

print(f"Absorbance: {A:.6f}")
print(f"Estimated concentration: {unknown:.4f} mg/L")

if not min(standards) <= unknown <= max(standards):
    print("Warning: Outside calibration range.")

print("\nAnalysis complete.")
