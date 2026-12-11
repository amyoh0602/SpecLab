"""
SpecLab - Wavelength Calibration Engine

Purpose:
    Convert camera pixel positions into physical wavelengths
    and evaluate the accuracy and precision of measurements.

Calibration models:
    1. Two-point linear calibration
    2. Multi-point linear calibration
    3. Quadratic calibration

Statistical tools:
    - Absolute error
    - Percentage error
    - Mean absolute error (MAE)
    - Root mean squared error (RMSE)
    - Measurement bias
    - Repeatability
    - Standard error
"""

import math
import statistics
import numpy as np

# ==========================================================
# SECTION 1: TWO-POINT LINEAR CALIBRATION
# ==========================================================


def linear_calibration(pixel1, wavelength1, pixel2, wavelength2):
    """
    Calculate a linear calibration equation using two
    known reference emission lines.

    Mathematical model:
        wavelength = slope * pixel + intercept

    Slope:
        m = (y2 - y1) / (x2 - x1)

    Intercept:
        b = y1 - m*x1

    Units:
        slope: nm/pixel
        intercept: nm
    """

    if pixel1 == pixel2:
        raise ValueError("Reference pixels must be different.")

    if wavelength1 == wavelength2:
        raise ValueError("Reference wavelengths must be different.")

    # Calculate wavelength change per pixel.
    slope = (wavelength2 - wavelength1) / (pixel2 - pixel1)

    # Calculate the vertical intercept.
    intercept = wavelength1 - slope * pixel1

    return slope, intercept


def pixel_to_wavelength(pixel, slope, intercept):
    """
    Convert pixel position into wavelength.

    Equation:
        wavelength = slope * pixel + intercept
    """

    return slope * pixel + intercept


def wavelength_to_pixel(wavelength, slope, intercept):
    """
    Convert wavelength into its predicted pixel position.

    Rearranging the linear equation:

        wavelength = slope * pixel + intercept

        pixel = (wavelength - intercept) / slope
    """

    if slope == 0:
        raise ValueError("Calibration slope cannot be zero.")

    return (wavelength - intercept) / slope


# ==========================================================
# SECTION 2: STATISTICAL ERROR ANALYSIS
# ==========================================================


def absolute_error(measured, reference):
    """
    Calculate the magnitude of the difference between
    a measured wavelength and its reference value.

    Equation:
        Absolute error = |measured - reference|

    Units:
        nm
    """

    return abs(measured - reference)


def percentage_error(measured, reference):
    """
    Express absolute error as a percentage of the
    reference wavelength.

    Equation:
        Percentage error = |measured - reference|
                           / |reference| * 100
    """

    if reference == 0:
        raise ValueError("Reference cannot be zero.")

    return abs(measured - reference) / abs(reference) * 100


def mean_absolute_error(measured, reference):
    """
    Calculate the average absolute error.

    Equation:
        MAE = sum(|measured - reference|) / n

    Smaller MAE indicates better agreement with
    reference measurements.

    Units:
        nm
    """

    if len(measured) != len(reference) or len(measured) == 0:
        raise ValueError("Invalid data lengths.")

    errors = [abs(m - r) for m, r in zip(measured, reference)]

    return sum(errors) / len(errors)


def root_mean_squared_error(measured, reference):
    """
    Calculate the root mean squared error.

    Equation:
        RMSE = sqrt(sum((measured - reference)^2) / n)

    Squaring the errors makes RMSE more sensitive
    to large errors than MAE.

    Units:
        nm
    """

    if len(measured) != len(reference) or len(measured) == 0:
        raise ValueError("Invalid data lengths.")

    squared_errors = [(m - r) ** 2 for m, r in zip(measured, reference)]

    return math.sqrt(sum(squared_errors) / len(squared_errors))


def measurement_bias(measured, reference):
    """
    Calculate the average signed measurement error.

    Positive bias:
        Measurements tend to overestimate wavelengths.

    Negative bias:
        Measurements tend to underestimate wavelengths.

    Equation:
        Bias = sum(measured - reference) / n
    """

    if len(measured) != len(reference) or len(measured) == 0:
        raise ValueError("Invalid data lengths.")

    errors = [m - r for m, r in zip(measured, reference)]

    return sum(errors) / len(errors)


def repeatability(measurements):
    """
    Calculate the sample standard deviation of
    repeated wavelength measurements.

    Equation:
        s = sqrt(sum((x - mean)^2) / (n - 1))

    Smaller standard deviation indicates greater
    measurement precision.

    Precision is not necessarily the same as accuracy.
    """

    if len(measurements) < 2:
        raise ValueError("At least two measurements are required.")

    return statistics.stdev(measurements)


def standard_error(measurements):
    """
    Estimate the standard error of the sample mean.

    Equation:
        SE = s / sqrt(n)

    Assumes independent repeated measurements.

    Standard error describes uncertainty in the
    estimated mean, not total instrument uncertainty.
    """

    return repeatability(measurements) / math.sqrt(len(measurements))


# ==========================================================
# SECTION 3: MULTI-POINT LINEAR CALIBRATION
# ==========================================================


def multipoint_linear_calibration(pixels, wavelengths):
    """
    Calculate a best-fit linear calibration equation
    using multiple reference emission lines.

    Method:
        Ordinary least-squares regression.

    Mathematical model:
        wavelength = slope * pixel + intercept

    Slope:
        m = sum((x - x_mean)(y - y_mean))
            / sum((x - x_mean)^2)

    Intercept:
        b = y_mean - m*x_mean

    Unlike two-point calibration, the regression line
    does not have to pass through every reference point.
    """

    # STEP 1: Validate the input data.

    if len(pixels) != len(wavelengths):
        raise ValueError("Data lengths must match.")

    if len(pixels) < 2:
        raise ValueError("At least two reference points are required.")

    if not all(math.isfinite(v) for v in list(pixels) + list(wavelengths)):
        raise ValueError("Invalid numerical values.")

    # STEP 2: Determine the number of observations.

    n = len(pixels)

    # STEP 3: Calculate the arithmetic means.

    x_mean = sum(pixels) / n
    y_mean = sum(wavelengths) / n

    # STEP 4: Calculate the sum of products of deviations.

    numerator = sum((x - x_mean) * (y - y_mean) for x, y in zip(pixels, wavelengths))

    # STEP 5: Calculate the sum of squared pixel deviations.

    denominator = sum((x - x_mean) ** 2 for x in pixels)

    if denominator == 0:
        raise ValueError("Reference pixels must vary.")

    # STEP 6: Calculate the regression coefficients.

    slope = numerator / denominator
    intercept = y_mean - slope * x_mean

    if slope == 0:
        raise ValueError("Calibration slope cannot be zero.")

    return slope, intercept


# ==========================================================
# SECTION 4: QUADRATIC WAVELENGTH CALIBRATION
# ==========================================================


def quadratic_calibration(pixels, wavelengths):
    """
    Calculate a quadratic wavelength calibration model.

    Mathematical model:
        wavelength = a*x^2 + b*x + c

    Unlike a linear model, a quadratic model allows
    the wavelength change per pixel to vary.

    LINEAR ALGEBRA NOTES:

        X * beta = y

        X:
            Design matrix containing x^2, x and 1.

        beta:
            Coefficient vector containing a, b and c.

        y:
            Vector of known reference wavelengths.

    Example:

        X = [[    0,   0, 1],
             [10000, 100, 1],
             [40000, 200, 1],
             [90000, 300, 1]]

        beta = [a, b, c]

        y = [400, 429, 456, 481]

    Least squares determines the coefficients that
    minimize the sum of squared residuals.

    Returns:
        a, b, c
    """

    # STEP 1: Convert lists into NumPy arrays.
    #
    # NumPy allows mathematical operations to be
    # performed on entire arrays simultaneously.

    pixels = np.asarray(pixels, dtype=float)

    wavelengths = np.asarray(wavelengths, dtype=float)

    # STEP 2: Validate the dimensions.
    #
    # ndim describes the number of array dimensions.
    # A simple list of measurements is one-dimensional.

    if pixels.ndim != 1 or wavelengths.ndim != 1:
        raise ValueError("Inputs must be one-dimensional.")

    if len(pixels) != len(wavelengths):
        raise ValueError("Data lengths must match.")

    # Three unknown coefficients require at least
    # three distinct reference pixel positions.

    if len(np.unique(pixels)) < 3:
        raise ValueError("At least three distinct reference pixels required.")

    # Reject infinite values and NaN (Not a Number).

    if not np.all(np.isfinite(pixels)):
        raise ValueError("Invalid pixel positions.")

    if not np.all(np.isfinite(wavelengths)):
        raise ValueError("Invalid wavelengths.")

    # STEP 3: Construct the design matrix.
    #
    # Column 1: x^2
    # Column 2: x
    # Column 3: 1
    #
    # The column of ones represents the constant c.

    X = np.column_stack([pixels**2, pixels, np.ones_like(pixels)])

    # STEP 4: Solve the least-squares problem.
    #
    # np.linalg.lstsq() finds the coefficient vector
    # that minimizes:
    #
    #     sum((y - X*beta)^2)
    #
    # It avoids explicitly calculating a matrix inverse.

    coefficients, residuals, rank, singular_values = np.linalg.lstsq(
        X, wavelengths, rcond=None
    )

    # Rank describes the number of numerically
    # independent columns in the design matrix.
    #
    # Rank 3 is required to uniquely estimate a, b and c.

    if rank < 3:
        raise ValueError("Calibration matrix is rank deficient.")

    # STEP 5: Unpack the coefficient vector.

    a, b, c = coefficients

    return a, b, c


def quadratic_predict(pixel, a, b, c):
    """
    Convert pixel positions into wavelengths using
    the fitted quadratic calibration equation.

    Equation:
        wavelength = a*x^2 + b*x + c

    Accepts either a single pixel or an array of pixels.
    """

    pixel = np.asarray(pixel, dtype=float)

    return a * pixel**2 + b * pixel + c


def quadratic_wavelength_scale(pixel, a, b):
    """
    Calculate the local wavelength change per pixel.

    CALCULUS NOTES:

        wavelength = a*x^2 + b*x + c

    Differentiating using the power rule:

        d(wavelength)/dx = 2*a*x + b

    The constant c disappears because its derivative
    is zero.

    This derivative describes how rapidly wavelength
    changes at a particular pixel position.

    Units:
        nm/pixel
    """

    pixel = np.asarray(pixel, dtype=float)

    return 2 * a * pixel + b
