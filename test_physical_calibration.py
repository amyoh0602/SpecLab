"""
SpecLab - Physical Calibration Test

Objectives:
    1. Generate synthetic wavelength measurements.
    2. Recover unknown physical parameters.
    3. Evaluate prediction errors.
    4. Compare calibration models.

These measurements are simulated and do not
represent actual experimental results.
"""

import numpy as np
import matplotlib.pyplot as plt
import csv

from physical_calibration import (
    physical_wavelength,
    physical_wavelength_scale,
    fit_physical_calibration,
    parameter_uncertainties,
)

from calibration import (
    multipoint_linear_calibration,
    quadratic_calibration,
    quadratic_predict,
    mean_absolute_error,
    root_mean_squared_error,
)

# ==========================================================
# SECTION 1: SIMULATED INSTRUMENT PARAMETERS
# ==========================================================

# Nominal CD groove spacing in nanometers.

spacing = 1600

# True parameters of the simulated instrument.

true_f = 1500

true_x0 = -300

order = 1


# ==========================================================
# SECTION 2: GENERATE SYNTHETIC MEASUREMENTS
# ==========================================================

pixels = np.array([100, 150, 200, 250, 300, 350, 400], dtype=float)

true_wavelengths = physical_wavelength(pixels, spacing, true_f, true_x0, order)

# Simulate small reference-measurement errors.
#
# default_rng creates a random number generator.
#
# The seed 42 makes the random values reproducible.

rng = np.random.default_rng(42)

# Generate normally distributed errors.
#
# Mean = 0 nm
# Standard deviation = 0.5 nm
#
# This is a simplified noise simulation.

noise = rng.normal(loc=0, scale=0.5, size=len(pixels))

wavelengths = true_wavelengths + noise


# ==========================================================
# SECTION 3: FIT THE PHYSICAL MODEL
# ==========================================================

fitted_f, fitted_x0, covariance = fit_physical_calibration(
    pixels, wavelengths, spacing, initial_f=1000, initial_x0=-200, order=order
)

physical_predictions = physical_wavelength(pixels, spacing, fitted_f, fitted_x0, order)


# ==========================================================
# SECTION 4: FIT THE LINEAR MODEL
# ==========================================================

slope, intercept = multipoint_linear_calibration(pixels, wavelengths)

linear_predictions = slope * pixels + intercept


# ==========================================================
# SECTION 5: FIT THE QUADRATIC MODEL
# ==========================================================

a, b, c = quadratic_calibration(pixels, wavelengths)

quadratic_predictions = quadratic_predict(pixels, a, b, c)


# ==========================================================
# SECTION 6: DISPLAY PARAMETER RECOVERY
# ==========================================================

print("=" * 55)
print("SPECLAB - PHYSICAL CALIBRATION")
print("=" * 55)

print("\nPARAMETER RECOVERY")

print(f"True focal length: {true_f:.3f} px")

print(f"Fitted focal length: {fitted_f:.3f} px")

print(f"True optical-axis position: {true_x0:.3f} px")

print(f"Fitted optical-axis position: {fitted_x0:.3f} px")


# ==========================================================
# SECTION 7: PARAMETER STANDARD ERRORS
# ==========================================================

standard_errors = parameter_uncertainties(covariance)

f_error, x0_error = standard_errors

print("\nESTIMATED PARAMETER STANDARD ERRORS")

print(f"Focal length SE: {f_error:.4f} px")

print(f"Optical-axis position SE: {x0_error:.4f} px")

print("\nCOVARIANCE MATRIX")

print(covariance)


# ==========================================================
# SECTION 8: TRAINING ERROR ANALYSIS
# ==========================================================

models = {
    "Linear": linear_predictions,
    "Quadratic": quadratic_predictions,
    "Physical": physical_predictions,
}

print("\nTRAINING ERROR COMPARISON")

for name, predictions in models.items():

    mae = mean_absolute_error(predictions, wavelengths)

    rmse = root_mean_squared_error(predictions, wavelengths)

    print(f"{name:12} | " f"MAE: {mae:.6f} nm | " f"RMSE: {rmse:.6f} nm")


# ==========================================================
# SECTION 9: INDEPENDENT SYNTHETIC TEST POINTS
# ==========================================================

# These pixel positions were not used during fitting.

test_pixels = np.array([125, 175, 225, 275, 325, 375], dtype=float)

# Generate the known synthetic wavelengths.

test_reference = physical_wavelength(test_pixels, spacing, true_f, true_x0, order)

test_predictions = {
    "Linear": slope * test_pixels + intercept,
    "Quadratic": quadratic_predict(test_pixels, a, b, c),
    "Physical": physical_wavelength(test_pixels, spacing, fitted_f, fitted_x0, order),
}

print("\nINDEPENDENT SYNTHETIC TEST ERRORS")

for name, predictions in test_predictions.items():

    mae = mean_absolute_error(predictions, test_reference)

    rmse = root_mean_squared_error(predictions, test_reference)

    print(f"{name:12} | " f"MAE: {mae:.6f} nm | " f"RMSE: {rmse:.6f} nm")


# ==========================================================
# SECTION 10: LOCAL WAVELENGTH SCALE
# ==========================================================

print("\nLOCAL WAVELENGTH SCALE")

for pixel in pixels:

    scale = physical_wavelength_scale(pixel, spacing, fitted_f, fitted_x0, order)

    print(f"Pixel {pixel:.0f}: " f"{scale:.6f} nm/pixel")


# ==========================================================
# SECTION 11: EXPORT SYNTHETIC TEST RESULTS
# ==========================================================

with open("physical_calibration_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(
        [
            "Pixel",
            "Reference_nm",
            "Linear_prediction_nm",
            "Quadratic_prediction_nm",
            "Physical_prediction_nm",
        ]
    )

    for i in range(len(test_pixels)):

        writer.writerow(
            [
                test_pixels[i],
                test_reference[i],
                test_predictions["Linear"][i],
                test_predictions["Quadratic"][i],
                test_predictions["Physical"][i],
            ]
        )

print("\nResults exported successfully.")


# ==========================================================
# SECTION 12: PLOT CALIBRATION CURVES
# ==========================================================

x_curve = np.linspace(min(pixels), max(pixels), 500)

plt.figure(figsize=(10, 6))

plt.scatter(
    pixels, wavelengths, color="black", label="Synthetic reference measurements"
)

plt.plot(x_curve, slope * x_curve + intercept, linestyle="--", label="Linear model")

plt.plot(x_curve, quadratic_predict(x_curve, a, b, c), label="Quadratic model")

plt.plot(
    x_curve,
    physical_wavelength(x_curve, spacing, fitted_f, fitted_x0, order),
    linestyle=":",
    linewidth=2.5,
    label="Physical model",
)

plt.xlabel("Pixel position")

plt.ylabel("Wavelength (nm)")

plt.title("SpecLab - Calibration Model Comparison")

plt.legend()

plt.grid(alpha=0.2)

plt.tight_layout()

plt.savefig("physical_calibration_comparison.png", dpi=300)

plt.show()


# ==========================================================
# SECTION 13: PLOT INDEPENDENT TEST RESIDUALS
# ==========================================================

plt.figure(figsize=(10, 6))

for name, predictions in test_predictions.items():

    residuals = test_reference - predictions

    plt.plot(test_pixels, residuals, marker="o", label=name)

plt.axhline(y=0, color="black", linestyle="--")

plt.xlabel("Pixel position")

plt.ylabel("Prediction residual (nm)")

plt.title("SpecLab - Independent Synthetic Test")

plt.legend()

plt.grid(alpha=0.2)

plt.tight_layout()

plt.savefig("physical_calibration_residuals.png", dpi=300)

plt.show()
