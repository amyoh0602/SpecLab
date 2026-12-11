"""
SpecLab - Chemical Analysis Engine

Purpose:
    Calculate optical transmittance, absorbance,
    and estimated chemical concentrations.

Scientific principles:
    - Dark-signal correction
    - Optical transmittance
    - Beer-Lambert law
    - Empirical concentration calibration

Assumptions:
    Intensity measurements must be proportional
    to the optical signal.

    Blank and sample measurements must use
    consistent experimental conditions.
"""

import math


def dark_correction(intensity, dark=0):
    """
    Subtract the background dark signal
    from a measured intensity.

    Equation:
        corrected intensity = intensity - dark
    """

    return intensity - dark


def transmittance(sample, blank, dark=0):
    """
    Calculate dark-corrected transmittance.

    Parameters:
        sample: Measured sample intensity.
        blank: Measured reference intensity.
        dark: Measured dark signal.

    Returns:
        Fractional transmittance.

    Equation:
        T = (sample - dark) / (blank - dark)
    """

    corrected_sample = dark_correction(sample, dark)

    corrected_blank = dark_correction(blank, dark)

    # Prevent division by zero and invalid
    # logarithmic calculations later.
    if corrected_blank <= 0:
        raise ValueError("Corrected blank must be positive.")

    if corrected_sample <= 0:
        raise ValueError("Corrected sample must be positive.")

    return corrected_sample / corrected_blank


def percentage_transmittance(sample, blank, dark=0):
    """
    Convert fractional transmittance
    into percentage transmittance.
    """

    T = transmittance(sample, blank, dark)

    return T * 100


def absorbance(sample, blank, dark=0):
    """
    Calculate dark-corrected absorbance.

    Equation:
        A = -log10(T)
    """

    T = transmittance(sample, blank, dark)

    return -math.log10(T)


def beer_lambert_concentration(absorbance_value, molar_absorptivity, path_length=1.0):
    """
    Estimate molar concentration using
    the Beer-Lambert law.

    Parameters:
        absorbance_value: Absorbance.
        molar_absorptivity: L/(mol cm).
        path_length: Optical path in cm.

    Returns:
        Concentration in mol/L.

    Equation:
        c = A / (epsilon * b)
    """

    if molar_absorptivity <= 0:
        raise ValueError("Molar absorptivity must be positive.")

    if path_length <= 0:
        raise ValueError("Path length must be positive.")

    if absorbance_value < 0:
        raise ValueError("Negative absorbance requires investigation.")

    return absorbance_value / (molar_absorptivity * path_length)


def predicted_absorbance(concentration, molar_absorptivity, path_length=1.0):
    """
    Predict theoretical absorbance
    from a known concentration.

    Equation:
        A = epsilon * b * c
    """

    if concentration < 0:
        raise ValueError("Concentration cannot be negative.")

    if molar_absorptivity <= 0 or path_length <= 0:
        raise ValueError("Invalid optical parameters.")

    return molar_absorptivity * path_length * concentration


def concentration_from_calibration(absorbance_value, slope, intercept):
    """
    Estimate concentration from an empirical
    concentration calibration curve.

    Calibration model:
        A = slope * c + intercept

    Rearranged:
        c = (A - intercept) / slope

    Concentration units depend on the units
    used to prepare the calibration standards.
    """

    if slope <= 0:
        raise ValueError("Calibration slope must be positive.")

    return (absorbance_value - intercept) / slope


def fit_concentration_calibration(concentrations, absorbances):
    """
    Fit a linear concentration calibration
    using ordinary least-squares regression.

    Independent variable:
        Concentration

    Dependent variable:
        Absorbance

    Returns:
        slope, intercept, R-squared
    """

    if len(concentrations) != len(absorbances):
        raise ValueError("Data lengths must match.")

    if len(concentrations) < 2:
        raise ValueError("At least two standards are required.")

    if not all(math.isfinite(v) for v in concentrations + absorbances):
        raise ValueError("Non-finite input.")

    n = len(concentrations)

    # Calculate the means.
    x_mean = sum(concentrations) / n
    y_mean = sum(absorbances) / n

    # Calculate the numerator of the slope.
    numerator = sum(
        (x - x_mean) * (y - y_mean) for x, y in zip(concentrations, absorbances)
    )

    # Calculate the denominator.
    denominator = sum((x - x_mean) ** 2 for x in concentrations)

    if denominator == 0:
        raise ValueError("Concentrations must vary.")

    # Regression coefficients.
    slope = numerator / denominator
    intercept = y_mean - slope * x_mean

    # Calculate predicted absorbances.
    predictions = [slope * x + intercept for x in concentrations]

    # Sum of squared residuals.
    ss_residual = sum(
        (actual - predicted) ** 2 for actual, predicted in zip(absorbances, predictions)
    )

    # Total sum of squares.
    ss_total = sum((y - y_mean) ** 2 for y in absorbances)

    # R-squared is undefined when all
    # observed absorbances are identical.
    if ss_total == 0:
        r_squared = None
    else:
        r_squared = 1 - (ss_residual / ss_total)

    return slope, intercept, r_squared
