"""
SpecLab - Optical Modeling Engine

This module predicts the theoretical behavior
of different diffraction grating configurations.

Assumptions:
- Normal incidence
- Nominal groove spacing
- First-order diffraction by default
"""

import math

# Groove spacing in nanometers.
GRATINGS = {
    "Reflective CD": 1600,
    "Reflective DVD": 740,
    "Transparent CD": 1600,
    "Transparent DVD": 740,
    "Commercial Grating": 1000,
}


# Reference mercury emission wavelengths.
MERCURY_LINES = {
    "Violet": 404.7,
    "Blue": 435.8,
    "Green": 546.1,
    "Yellow 1": 577.0,
    "Yellow 2": 579.1,
}


def diffraction_angle(wavelength, spacing, order=1):
    """
    Calculate the theoretical diffraction angle.

    Parameters:
        wavelength: Wavelength in nm.
        spacing: Groove spacing in nm.
        order: Diffraction order.

    Returns:
        Diffraction angle in degrees.
    """

    if wavelength <= 0 or spacing <= 0:
        return None

    ratio = order * wavelength / spacing

    # Inverse sine is only defined from -1 to 1.
    if abs(ratio) > 1:
        return None

    angle = math.asin(ratio)

    return math.degrees(angle)


def angular_dispersion(wavelength, spacing):
    """
    Calculate first-order angular dispersion.

    Returns:
        Degrees per nanometer.
    """

    if not 0 < wavelength < spacing:
        return None

    dispersion = 1 / math.sqrt(spacing**2 - wavelength**2)

    return math.degrees(dispersion)


def groove_density(spacing):
    """
    Convert groove spacing in nm into
    groove density in lines per mm.
    """

    if spacing <= 0:
        raise ValueError("Spacing must be positive.")

    return 1_000_000 / spacing


def resolving_power(spacing, width_mm=10, order=1):
    """
    Calculate ideal grating resolving power.

    The illuminated width is measured across
    the grooves, not along them.
    """

    if width_mm <= 0 or order == 0:
        raise ValueError("Invalid optical parameters.")

    grooves = groove_density(spacing) * width_mm

    return abs(order) * grooves


def theoretical_resolution(wavelength, spacing, width_mm=10, order=1):
    """
    Calculate the ideal minimum resolvable
    wavelength difference in nm.
    """

    if wavelength <= 0:
        raise ValueError("Wavelength must be positive.")

    R = resolving_power(spacing, width_mm, order)

    return wavelength / R


def angular_separation(wavelength1, wavelength2, spacing):
    """
    Calculate angular separation between two
    wavelengths in first-order diffraction.
    """

    angle1 = diffraction_angle(wavelength1, spacing)
    angle2 = diffraction_angle(wavelength2, spacing)

    if angle1 is None or angle2 is None:
        return None

    return abs(angle2 - angle1)


def analyze_gratings():
    """
    Calculate theoretical results for every
    grating and mercury emission wavelength.
    """

    results = []

    for name, spacing in GRATINGS.items():

        for color, wavelength in MERCURY_LINES.items():

            results.append(
                {
                    "Grating": name,
                    "Color": color,
                    "Wavelength_nm": wavelength,
                    "Spacing_nm": spacing,
                    "Density_lines_mm": groove_density(spacing),
                    "Angle_deg": diffraction_angle(wavelength, spacing),
                    "Dispersion_deg_nm": angular_dispersion(wavelength, spacing),
                    "Ideal_resolving_power": resolving_power(spacing),
                    "Ideal_resolution_nm": theoretical_resolution(wavelength, spacing),
                }
            )

    return results
