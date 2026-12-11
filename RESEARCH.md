# SpecLab — Research Journal

**Project:** Development and Computational Optimization of a Low-Cost Smartphone-Based Optical Spectrometer

**Research type:** Independent student research

**Status:** Ongoing

---

# Day 001 — Building the Computational Foundation

**Date:** December 11, 2026

## What I Wanted to Accomplish

Today, I wanted to establish the mathematical and computational foundation of SpecLab before moving further into the construction and testing of the physical instrument.

I initially thought that developing the spectrometer would mainly involve understanding diffraction and processing photographs. However, as I began working on the project, I realized that converting a photograph into reliable scientific data involved considerably more mathematics than I had expected.

## 1. Understanding the Optics

I began by studying how diffraction gratings separate light into different wavelengths.

The main equation I investigated was:

mλ = d sin(θ)

I explored how groove spacing affects diffraction angles and why CDs and DVDs produce different diffraction patterns.

I was particularly interested in whether the smaller groove spacing of a DVD could improve spectral resolution compared to a CD.

However, I also learned that theoretical resolving power does not necessarily reflect the actual performance of an instrument. Factors such as slit width, camera resolution, optical alignment, and noise could significantly affect the results.

This made me realize that choosing the diffraction grating would involve more than simply selecting the one with the highest theoretical resolving power.

## 2. Developing Wavelength Calibration

One of the first computational problems I encountered was figuring out how to convert pixel positions in a photograph into wavelengths.

I started with two-point linear calibration:

λ = mx + b

Although this was relatively straightforward, I wanted to investigate whether using more reference measurements could produce a more reliable calibration.

I therefore moved on to multi-point linear regression.

Having previously studied AP Statistics helped me understand the idea of finding a line of best fit and minimizing residuals. It was interesting to see something I had learned in a statistics class become useful in an actual scientific project.

I also worked on functions for calculating:

- Mean absolute error
- Root mean squared error
- Measurement bias
- Standard deviation
- Standard error
- Percentage error

These will eventually help me evaluate and compare the performance of different spectrometer configurations.

## 3. Exploring Quantitative Chemistry

I wanted the spectrometer to eventually do more than identify wavelengths.

I began investigating how it could be used to estimate the concentration of a substance through the Beer-Lambert law:

A = εbc

I explored the relationships between light intensity, transmittance, absorbance, and concentration.

However, I realized that using a smartphone camera introduces several complications. The numerical brightness recorded by a camera is not necessarily directly proportional to the amount of light reaching its sensor.

This is something I will need to investigate further before attempting quantitative chemical measurements.

## 4. Exploring Digital Image Processing

I investigated how a two-dimensional image could be converted into a one-dimensional spectral intensity profile.

The basic idea is to extract the RGB values from the photograph and average the intensities across multiple rows of pixels.

I also explored how synthetic spectral images could be generated to test the software before collecting real experimental data.

Another area I investigated was spectral peak detection, particularly how peak width and prominence could be used to identify emission lines and estimate spectral resolution.

These parts of the project still require further implementation and testing.

## 5. Learning Linear Algebra and Quadratic Regression

This was probably one of the most challenging parts of today's work.

After developing linear calibration, I wanted to investigate whether a quadratic equation could better represent the relationship between pixel position and wavelength:

λ = ax² + bx + c

While trying to understand how the coefficients could be calculated, I encountered linear algebra.

Since I have not formally studied linear algebra in school, I spent time learning the basics of vectors, matrices, matrix multiplication, transposition, and systems of equations.

I then explored how a regression problem could be represented using a design matrix and solved using least squares.

At first, I found it difficult to understand why matrices were necessary for something that seemed like an ordinary quadratic equation. However, studying the relationship between the individual observations and the matrix representation helped me understand the purpose of the method.

I also used differentiation to calculate the local wavelength scale:

dλ/dx = 2ax + b

This was particularly interesting because I could apply concepts from calculus to a problem involving physical measurements.

## 6. Cross-Validation and Overfitting

After developing linear and quadratic calibration models, I started wondering how I would determine which one was actually better.

A quadratic model might fit the original data more closely, but that does not necessarily mean it would predict new wavelengths more accurately.

To investigate this, I learned about Leave-One-Out Cross-Validation.

The method involves removing one reference measurement, fitting the model using the remaining measurements, and then predicting the excluded wavelength.

I incorporated this approach into the calibration framework so that the models could be compared based on predictive errors rather than fitting errors alone.

I also learned why interpolation and extrapolation should be considered separately.

## 7. Physics-Based Calibration

Toward the end of today's development, I became interested in whether wavelength calibration could be derived directly from the physics of the instrument.

Instead of relying entirely on empirical equations, I combined the diffraction grating equation with camera projection geometry.

Starting with:

mλ = d sin(θ)

and:

tan(θ) = (x − x₀)/f

I obtained the following preliminary calibration model:

λ(x) = d(x − x₀) / [m√(f² + (x − x₀)²)]

This introduced another mathematical challenge because the unknown parameters could not be fitted in the same way as ordinary linear regression.

I began learning about nonlinear least-squares optimization and how SciPy could be used to estimate the effective focal length and optical-axis position.

I also explored covariance matrices and their relationship to parameter uncertainty.

The current physical model assumes ideal optical alignment and normal incidence, which means it will need to be modified to account for the actual geometry of the spectrometer.

## Challenges I Encountered

One of my biggest challenges today was understanding unfamiliar mathematics while simultaneously trying to implement it in Python.

I encountered concepts that I had never formally studied before, particularly linear algebra and nonlinear optimization.

I also experienced programming difficulties involving Python imports, numerical arrays, and organizing functions into separate modules.

Rather than moving forward without understanding these concepts, I spent time revisiting the mathematics and trying to understand what the individual functions were doing.

There are still parts of the implementation that I need to study and test further.

## Personal Reflection

What I enjoyed most about today's work was seeing how subjects that I normally study separately could be applied to the same problem.

Calculus became useful for understanding wavelength scales, statistics became useful for evaluating calibration accuracy, chemistry gave the instrument a potential application, and physics explained the relationship between the light and the measurements.

I originally started this project because I wanted to build a spectrometer. However, I am becoming increasingly interested in the computational side of the instrument and how mathematical models could potentially compensate for limitations in its physical design.

I also realized how much more there is to learn. Developing an equation or writing a program is only one part of the process. I still need to determine whether the models work with actual experimental measurements.

Although I have not reached that stage yet, I am excited to investigate the difference between theoretical predictions and real results.

## Current Limitations

- The physical instrument has not yet been experimentally validated.
- Several computational modules require additional testing.
- Synthetic data cannot establish actual instrument accuracy.
- The current physical calibration model assumes idealized optical geometry.
- Smartphone camera response has not yet been characterized.

## Questions I Want to Investigate Next

- How does the angle of the diffraction grating affect wavelength calibration?
- Can a physics-based model outperform polynomial regression on real measurements?
- How can I estimate uncertainty in the predicted wavelengths?
- How much does smartphone camera processing affect spectral intensity measurements?
- Can computational corrections compensate for inexpensive optical hardware?

## Next Steps

My next objective is to generalize the physical calibration model to account for non-normal incidence and camera orientation.

Afterward, I want to investigate uncertainty propagation and begin integrating the individual computational modules into a more complete spectral analysis program.

## Development Notes

I used AI-assisted programming guidance, mathematical explanations, and code generation while developing this project. I am using these resources to study unfamiliar concepts and understand their applications.

The code and mathematical models require further verification, and no experimental conclusions have been established yet.

---

**End of Day 001**