"""
SpecLab - Physics-Based Wavelength Calibration

Purpose:
    Develop a wavelength calibration model based
    on diffraction physics and camera geometry.

PHYSICS NOTES
=============

Diffraction grating equation at normal incidence:

    d * sin(theta) = m * wavelength

Camera projection equation:

    tan(theta) = (pixel - x0) / f

Combining these equations:

    wavelength = (d / m) * u / sqrt(f^2 + u^2)

where:

    u = pixel - x0

Parameters:

    d:
        Grating groove spacing in nanometers.

    m:
        Diffraction order.

    f:
        Effective focal length in pixel units.

    x0:
        Pixel coordinate of the optical axis.

MODEL ASSUMPTIONS
=================

    - Normal incidence
    - Ideal camera projection
    - Camera aligned with the grating normal
    - Negligible lens distortion
    - Horizontal spectral dispersion

This is a preliminary theoretical model.
It does not yet describe every experimental
spectrometer configuration.
"""

import numpy as np

from scipy.optimize import curve_fit

# ==========================================================
# SECTION 1: PHYSICAL WAVELENGTH MODEL
# ==========================================================


def physical_wavelength(pixel, spacing, focal_length, x0, order=1):
    """
    Convert pixel positions into wavelengths
    using a simplified physical model.

    Equation:

        wavelength = (d / m) * u / sqrt(f^2 + u^2)

    Returns:
        Predicted wavelength in nanometers.
    """

    # Validate the physical parameters.

    if spacing <= 0:
        raise ValueError("Grating spacing must be positive.")

    if focal_length <= 0:
        raise ValueError("Focal length must be positive.")

    if order == 0:
        raise ValueError("Diffraction order cannot be zero.")

    # Convert the input into a NumPy array.
    #
    # This allows the function to process either
    # a single pixel or an entire spectrum.

    pixel = np.asarray(pixel, dtype=float)

    # Calculate displacement from the optical axis.

    u = pixel - x0

    # Apply the Pythagorean theorem.

    denominator = np.sqrt(focal_length**2 + u**2)

    # Calculate wavelength using diffraction physics.

    wavelength = (spacing / order) * (u / denominator)

    return wavelength


# ==========================================================
# SECTION 2: LOCAL WAVELENGTH SCALE
# ==========================================================


def physical_wavelength_scale(pixel, spacing, focal_length, x0, order=1):
    """
    Calculate the derivative of wavelength
    with respect to pixel position.

    CALCULUS NOTES
    ==============

    Original function:

        wavelength = (d / m) * u * (f^2 + u^2)^(-1/2)

    Differentiate using the product and chain rules.

    Final derivative:

        d(wavelength)/dx =
            d*f^2 / (m*(f^2 + u^2)^(3/2))

    Units:
        Nanometers per pixel.
    """

    if spacing <= 0 or focal_length <= 0:
        raise ValueError("Invalid physical parameters.")

    if order == 0:
        raise ValueError("Invalid diffraction order.")

    pixel = np.asarray(pixel, dtype=float)

    u = pixel - x0

    numerator = spacing * focal_length**2

    denominator = order * (focal_length**2 + u**2) ** 1.5

    return numerator / denominator


# ==========================================================
# SECTION 3: NONLINEAR LEAST-SQUARES REGRESSION
# ==========================================================


def fit_physical_calibration(
    pixels, wavelengths, spacing, initial_f=1000, initial_x0=None, order=1
):
    """
    Estimate the unknown physical parameters
    using nonlinear least-squares regression.

    Known parameters:

        spacing
        diffraction order

    Unknown parameters:

        focal length
        optical-axis position

    MATHEMATICAL NOTES
    ==================

    The optimization algorithm minimizes:

        SSE = sum((reference - predicted)^2)

    Unlike ordinary linear regression, the unknown
    parameters occur inside squares, square roots,
    and fractions.

    Therefore, an iterative numerical optimization
    method is used.

    Returns:

        focal_length
        x0
        covariance
    """

    # STEP 1: Convert input measurements into arrays.

    pixels = np.asarray(pixels, dtype=float)

    wavelengths = np.asarray(wavelengths, dtype=float)

    # STEP 2: Validate the reference data.

    if pixels.ndim != 1 or wavelengths.ndim != 1:
        raise ValueError("Inputs must be one-dimensional.")

    if len(pixels) != len(wavelengths):
        raise ValueError("Data lengths must match.")

    if len(np.unique(pixels)) < 3:
        raise ValueError("At least three distinct reference pixels required.")

    if not np.all(np.isfinite(pixels)):
        raise ValueError("Invalid pixel positions.")

    if not np.all(np.isfinite(wavelengths)):
        raise ValueError("Invalid wavelengths.")

    if spacing <= 0 or initial_f <= 0:
        raise ValueError("Invalid physical parameters.")

    if order <= 0:
        raise ValueError("This fitting model requires a positive order.")

    if np.any(wavelengths <= 0):
        raise ValueError("Reference wavelengths must be positive.")

    # The simplified normal-incidence model requires:
    #
    #     m * wavelength < d

    if np.any(order * wavelengths >= spacing):
        raise ValueError("Wavelength exceeds the physical model range.")

    # STEP 3: Estimate an initial optical-axis position.
    #
    # This is only a starting guess for optimization.

    if initial_x0 is None:

        initial_x0 = min(pixels) - 200

    if initial_x0 >= min(pixels):
        raise ValueError("Initial x0 must be below the reference pixels.")

    # STEP 4: Define the function to be optimized.
    #
    # This is a nested function.
    #
    # spacing and order remain constant.
    # SciPy adjusts only f and x0.

    def model(pixel, f, x0):

        return physical_wavelength(pixel, spacing, f, x0, order)

    # STEP 5: Specify initial parameter guesses.

    initial_parameters = [initial_f, initial_x0]

    # STEP 6: Define parameter bounds.
    #
    # The focal length must remain positive.
    #
    # For this simplified positive-order model,
    # x0 must remain below the reference pixels.

    lower_bounds = [1e-6, -np.inf]

    upper_bounds = [np.inf, min(pixels) - 1e-6]

    # STEP 7: Perform nonlinear optimization.
    #
    # curve_fit repeatedly adjusts the parameters
    # to reduce the sum of squared residuals.
    #
    # maxfev limits the number of function evaluations.

    parameters, covariance = curve_fit(
        model,
        pixels,
        wavelengths,
        p0=initial_parameters,
        bounds=(lower_bounds, upper_bounds),
        maxfev=10000,
    )

    # STEP 8: Extract the optimized parameters.

    focal_length, x0 = parameters

    return focal_length, x0, covariance


# ==========================================================
# SECTION 4: PARAMETER UNCERTAINTY
# ==========================================================


def parameter_uncertainties(covariance):
    """
    Estimate parameter standard errors from
    the covariance matrix.

    LINEAR ALGEBRA AND STATISTICS NOTES
    ===================================

    A covariance matrix describes estimated
    uncertainty and relationships between parameters.

    For two parameters:

        covariance = [
            [Var(f),     Cov(f, x0)],
            [Cov(f, x0), Var(x0)]
        ]

    The diagonal contains estimated variances.

    Standard error = sqrt(variance)

    These estimates depend on the regression
    assumptions and do not represent total
    instrument uncertainty.
    """

    covariance = np.asarray(covariance, dtype=float)

    if covariance.shape != (2, 2):
        raise ValueError("Expected a 2 by 2 covariance matrix.")

    variances = np.diag(covariance)

    if not np.all(np.isfinite(variances)):
        raise ValueError("Parameter uncertainty could not be estimated.")

    if np.any(variances < 0):
        raise ValueError("Invalid parameter variances.")

    standard_errors = np.sqrt(variances)

    return standard_errors
