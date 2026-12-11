"""
SpecLab - Spectral Peak Detection Engine

Purpose:
    Automatically identify significant peaks
    within extracted spectral profiles.

Applications:
    - Emission line identification
    - Wavelength calibration
    - Spectral resolution analysis
    - Diffraction grating comparison
"""

import numpy as np

from scipy.signal import find_peaks
from scipy.signal import peak_widths


def detect_peaks(intensity, prominence=10, distance=3, height=None):
    """
    Detect significant spectral peaks.

    Parameters:
        intensity:
            One-dimensional camera signal.

        prominence:
            Minimum prominence of a peak.

        distance:
            Minimum separation in pixels.

        height:
            Optional minimum peak height.

    Returns:
        Peak indices and peak properties.
    """

    intensity = np.asarray(intensity, dtype=float)

    if intensity.ndim != 1:
        raise ValueError("Intensity must be one-dimensional.")

    if not np.all(np.isfinite(intensity)):
        raise ValueError("Intensity contains invalid values.")

    # Locate significant local maxima.
    peaks, properties = find_peaks(
        intensity, prominence=prominence, distance=distance, height=height
    )

    return peaks, properties


def analyze_peaks(pixel, intensity, prominence=10, distance=3):
    """
    Extract numerical information about
    each detected spectral peak.

    Returns:
        Pixel position
        Peak intensity
        Peak prominence
        Peak width
        Left and right width boundaries
    """

    pixel = np.asarray(pixel, dtype=float)

    intensity = np.asarray(intensity, dtype=float)

    if pixel.ndim != 1:
        raise ValueError("Pixel positions must be one-dimensional.")

    if len(pixel) != len(intensity):
        raise ValueError("Pixel and intensity lengths differ.")

    if not np.all(np.isfinite(pixel)):
        raise ValueError("Invalid pixel positions.")

    if not np.all(np.diff(pixel) > 0):
        raise ValueError("Pixel positions must increase.")

    peaks, properties = detect_peaks(
        intensity, prominence=prominence, distance=distance
    )

    if len(peaks) == 0:
        return []

    # Calculate peak widths at half prominence.
    widths, heights, left, right = peak_widths(intensity, peaks, rel_height=0.5)

    indices = np.arange(len(pixel))

    results = []

    for i, peak in enumerate(peaks):

        # Convert fractional array indices
        # into original pixel coordinates.
        left_pixel = np.interp(left[i], indices, pixel)

        right_pixel = np.interp(right[i], indices, pixel)

        results.append(
            {
                "Pixel": float(pixel[peak]),
                "Intensity": float(intensity[peak]),
                "Prominence": float(properties["prominences"][i]),
                "Width_pixels": float(right_pixel - left_pixel),
                "Left_pixel": float(left_pixel),
                "Right_pixel": float(right_pixel),
                "Width_height": float(heights[i]),
            }
        )

    return results


from scipy.signal import savgol_filter


def smooth_spectrum(intensity, window_length=7, polyorder=2):
    """
    Reduce high-frequency noise using
    a Savitzky-Golay filter.

    Parameters:
        intensity:
            Original spectral signal.

        window_length:
            Number of neighboring points
            used for polynomial fitting.

        polyorder:
            Degree of the fitted polynomial.
    """

    intensity = np.asarray(intensity, dtype=float)

    if intensity.ndim != 1:
        raise ValueError("Intensity must be one-dimensional.")

    if not np.all(np.isfinite(intensity)):
        raise ValueError("Invalid intensity values.")

    if window_length <= 0:
        raise ValueError("Window length must be positive.")

    if window_length % 2 == 0:
        raise ValueError("Window length must be odd.")

    if window_length > len(intensity):
        raise ValueError("Window exceeds spectrum length.")

    if not 0 <= polyorder < window_length:
        raise ValueError("Invalid polynomial order.")

    return savgol_filter(intensity, window_length, polyorder)
