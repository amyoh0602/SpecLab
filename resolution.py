"""
SpecLab - Spectral Resolution Engine

Purpose:
    Estimate spectral resolution and
    resolving power from measured peaks.

Scientific principles:
    - Full width at half maximum
    - Wavelength calibration
    - Experimental resolving power
"""

import math


def gaussian_fwhm(sigma):
    """
    Calculate theoretical FWHM
    of a Gaussian function.

    Equation:
        FWHM = 2 * sqrt(2 * ln(2)) * sigma
    """

    if sigma <= 0:
        raise ValueError("Sigma must be positive.")

    return 2 * math.sqrt(2 * math.log(2)) * sigma


def pixel_width_to_nm(width_pixels, slope):
    """
    Convert peak width in pixels
    into wavelength width in nm.

    Valid for linear wavelength calibration.
    """

    if width_pixels <= 0:
        raise ValueError("Peak width must be positive.")

    if slope == 0:
        raise ValueError("Calibration slope cannot be zero.")

    return abs(slope) * width_pixels


def experimental_resolving_power(wavelength, width_nm):
    """
    Estimate resolving power from
    an observed spectral peak width.

    Equation:
        R = wavelength / width
    """

    if wavelength <= 0 or width_nm <= 0:
        raise ValueError("Wavelength and width must be positive.")

    return wavelength / width_nm


def analyze_resolution(peaks, slope, intercept):
    """
    Convert detected peak positions and
    widths into physical wavelength units.

    Uses a linear calibration model.
    """

    results = []

    for peak in peaks:

        wavelength = slope * peak["Pixel"] + intercept

        width_nm = pixel_width_to_nm(peak["Width_pixels"], slope)

        resolving_power = experimental_resolving_power(wavelength, width_nm)

        # Copy the original peak information.
        result = peak.copy()

        # Add calibrated measurements.
        result["Wavelength_nm"] = wavelength

        result["Width_nm"] = width_nm

        result["Resolving_power"] = resolving_power

        results.append(result)

    return results
