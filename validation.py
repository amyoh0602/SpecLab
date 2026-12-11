"""
SpecLab - Calibration Validation Engine

Purpose:
    Evaluate and compare the predictive accuracy
    of different wavelength calibration models.

Methods:
    1. Leave-One-Out Cross-Validation (LOOCV)
    2. Mean Absolute Error (MAE)
    3. Root Mean Squared Error (RMSE)
    4. Measurement bias
    5. Calibration model selection

Scientific principle:
    A model should be evaluated using measurements
    that were not used to determine its coefficients.
"""

import numpy as np

from calibration import (
    multipoint_linear_calibration,
    quadratic_calibration,
    quadratic_predict,
    mean_absolute_error,
    root_mean_squared_error,
    measurement_bias,
)

# ==========================================================
# SECTION 1: INPUT VALIDATION
# ==========================================================


def validate_reference_data(pixels, wavelengths):
    """
    Check whether reference measurements are suitable
    for cross-validation.

    At least four distinct reference points are needed
    because quadratic calibration requires at least
    three points after one point is removed.
    """

    pixels = np.asarray(pixels, dtype=float)
    wavelengths = np.asarray(wavelengths, dtype=float)

    if pixels.ndim != 1 or wavelengths.ndim != 1:
        raise ValueError("Inputs must be one-dimensional.")

    if len(pixels) != len(wavelengths):
        raise ValueError("Data lengths must match.")

    if len(pixels) < 4:
        raise ValueError("At least four reference points are required.")

    if not np.all(np.isfinite(pixels)):
        raise ValueError("Invalid pixel positions.")

    if not np.all(np.isfinite(wavelengths)):
        raise ValueError("Invalid wavelengths.")

    if len(np.unique(pixels)) != len(pixels):
        raise ValueError("Reference pixels must be distinct.")

    return pixels, wavelengths


# ==========================================================
# SECTION 2: LEAVE-ONE-OUT CROSS-VALIDATION
# ==========================================================


def leave_one_out_validation(pixels, wavelengths, model="linear"):
    """
    Evaluate a calibration model using LOOCV.

    Algorithm:
        1. Remove one reference measurement.
        2. Fit the model using the remaining measurements.
        3. Predict the wavelength of the removed point.
        4. Calculate its prediction error.
        5. Repeat for every reference measurement.

    Parameters:
        pixels:
            Reference pixel positions.

        wavelengths:
            Known reference wavelengths.

        model:
            "linear" or "quadratic".

    Returns:
        A dictionary containing predictions,
        residuals and statistical error measurements.
    """

    pixels, wavelengths = validate_reference_data(pixels, wavelengths)

    if model not in ("linear", "quadratic"):
        raise ValueError("Unknown calibration model.")

    # Determine the total number of observations.

    n = len(pixels)

    # Create empty lists to store results.

    predictions = []
    fold_results = []

    # Repeat the experiment n times.
    #
    # During each iteration, i identifies the
    # observation that will be excluded from training.

    for i in range(n):

        # STEP 1: Remove the testing observation.
        #
        # np.delete(array, i) creates a new array
        # without the element at index i.

        training_pixels = np.delete(pixels, i)

        training_wavelengths = np.delete(wavelengths, i)

        # STEP 2: Identify the excluded observation.

        test_pixel = pixels[i]

        reference_wavelength = wavelengths[i]

        # STEP 3: Fit the selected model using
        # only the training observations.

        if model == "linear":

            slope, intercept = multipoint_linear_calibration(
                training_pixels, training_wavelengths
            )

            predicted = slope * test_pixel + intercept

        elif model == "quadratic":

            a, b, c = quadratic_calibration(training_pixels, training_wavelengths)

            predicted = quadratic_predict(test_pixel, a, b, c)

        # STEP 4: Calculate prediction error.
        #
        # Residual = reference - predicted

        predicted = float(predicted)

        residual = reference_wavelength - predicted

        absolute = abs(residual)

        # STEP 5: Determine whether the prediction
        # involves interpolation or extrapolation.
        #
        # Interpolation:
        # Inside the training pixel range.
        #
        # Extrapolation:
        # Outside the training pixel range.

        if test_pixel < min(training_pixels) or test_pixel > max(training_pixels):

            prediction_type = "Extrapolation"

        else:

            prediction_type = "Interpolation"

        # STEP 6: Store the predicted wavelength.

        predictions.append(predicted)

        # Store detailed information about this fold.

        fold_results.append(
            {
                "Fold": i + 1,
                "Pixel": float(test_pixel),
                "Reference_nm": float(reference_wavelength),
                "Predicted_nm": predicted,
                "Residual_nm": float(residual),
                "Absolute_error_nm": float(absolute),
                "Prediction_type": prediction_type,
            }
        )

    # ======================================================
    # SECTION 3: STATISTICAL EVALUATION
    # ======================================================

    predictions = np.asarray(predictions)

    residuals = wavelengths - predictions

    # MAE measures average absolute prediction error.

    mae = mean_absolute_error(predictions, wavelengths)

    # RMSE gives greater weight to larger errors.

    rmse = root_mean_squared_error(predictions, wavelengths)

    # Bias = predicted - reference.
    #
    # Positive bias indicates overestimation.
    # Negative bias indicates underestimation.

    bias = measurement_bias(predictions, wavelengths)

    # Return all results in a dictionary.

    return {
        "Model": model,
        "Pixels": pixels,
        "Reference_wavelengths": wavelengths,
        "Predictions": predictions,
        "Residuals": residuals,
        "MAE": float(mae),
        "RMSE": float(rmse),
        "Bias": float(bias),
        "Folds": fold_results,
    }


# ==========================================================
# SECTION 4: MODEL COMPARISON
# ==========================================================


def compare_calibration_models(pixels, wavelengths):
    """
    Compare linear and quadratic calibration using
    identical cross-validation measurements.

    Selection criterion:
        Lowest cross-validation RMSE.

    A smaller RMSE indicates better predictive
    performance on the available reference data.

    This does not guarantee that the selected model
    will perform best on independent experimental data.
    """

    linear_results = leave_one_out_validation(pixels, wavelengths, model="linear")

    quadratic_results = leave_one_out_validation(pixels, wavelengths, model="quadratic")

    # Compare predictive errors.
    #
    # Prefer the simpler linear model if the errors
    # are effectively equal within numerical precision.

    if np.isclose(
        linear_results["RMSE"], quadratic_results["RMSE"], rtol=1e-6, atol=1e-9
    ):

        best_model = "linear"

    elif linear_results["RMSE"] < quadratic_results["RMSE"]:

        best_model = "linear"

    else:

        best_model = "quadratic"

    return {
        "Linear": linear_results,
        "Quadratic": quadratic_results,
        "Recommended_model": best_model,
    }
