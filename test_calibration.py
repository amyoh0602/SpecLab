"""
SpecLab - Calibration Engine Test

All values in this file are hypothetical.
They are used to verify mathematical functions,
not to establish experimental performance.
"""

from calibration import (
    linear_calibration,
    pixel_to_wavelength,
    absolute_error,
    percentage_error,
    mean_absolute_error,
    root_mean_squared_error,
    measurement_bias,
    repeatability,
    standard_error,
)

# TEST 1: Linear wavelength calibration

slope, intercept = linear_calibration(120, 435.8, 380, 546.1)

print("LINEAR CALIBRATION")
print("-" * 40)

print(f"Slope: {slope:.6f} nm/px")
print(f"Intercept: {intercept:.6f} nm")

wavelength = pixel_to_wavelength(250, slope, intercept)

print(f"Predicted wavelength: {wavelength:.3f} nm")


# TEST 2: Individual measurement error

measured = 548.3
reference = 546.1

print("\nINDIVIDUAL ERROR")
print("-" * 40)

print(f"Absolute error: " f"{absolute_error(measured, reference):.3f} nm")

print(f"Percentage error: " f"{percentage_error(measured, reference):.3f}%")


# TEST 3: Overall measurement accuracy

references = [404.7, 435.8, 546.1, 577.0, 579.1]

measurements = [406.1, 437.2, 548.3, 574.5, 580.2]

print("\nACCURACY ANALYSIS")
print("-" * 40)

mae = mean_absolute_error(measurements, references)

rmse = root_mean_squared_error(measurements, references)

bias = measurement_bias(measurements, references)

print(f"MAE: {mae:.3f} nm")
print(f"RMSE: {rmse:.3f} nm")
print(f"Bias: {bias:.3f} nm")


# TEST 4: Repeatability

trials = [546.8, 547.2, 546.5, 547.0, 546.9]

print("\nREPEATABILITY ANALYSIS")
print("-" * 40)

print(f"Standard deviation: " f"{repeatability(trials):.3f} nm")

print(f"Standard error: " f"{standard_error(trials):.3f} nm")

print("\nAnalysis complete.")
