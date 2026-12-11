# SpecLab

### A Low-Cost Smartphone Spectrometer and Open-Source Spectral Analysis Software

**Version:** 0.1.0

**Status:** Currently under development

## About SpecLab

SpecLab is an independent research project that I started to explore the possibility of developing a low-cost optical spectrometer using a smartphone camera and inexpensive diffraction gratings.

Alongside the physical instrument, I am developing Python-based software that can process spectral images, identify wavelengths, analyze spectral peaks, and eventually perform quantitative chemical analysis.

Through this project, I want to investigate how computational methods can improve the accuracy and reliability of inexpensive scientific instruments.

## Why I Started This Project

As an 11th-grade student taking AP Chemistry, I became particularly interested in spectroscopy and how light can be used to understand the properties of matter.

I found it fascinating that something as seemingly simple as light could reveal information about atomic structure, molecular composition, and chemical concentration. However, I was learning about these concepts without having regular access to an actual spectrometer.

This made me wonder whether I could build one myself.

Living in the Philippines has also made me aware of how limited access to scientific equipment can affect educational and research opportunities. I wanted to explore whether materials that are relatively inexpensive and accessible could be used to develop a functional scientific instrument.

Rather than simply building a homemade spectrometer, I decided to investigate how its limitations could be addressed through mathematics, physics, and computational methods.

## Research Questions

- How does the choice of diffraction grating affect wavelength accuracy and spectral resolution?
- Can mathematical calibration models improve the accuracy of a low-cost spectrometer?
- How do linear, quadratic, and physics-based calibration models compare?
- What are the main limitations of using smartphone cameras for spectroscopy?
- Could an inexpensive spectrometer eventually be used for quantitative chemical analysis?

## Proposed Experimental Design

I plan to compare five diffraction grating configurations:

1. Reflective CD
2. Reflective DVD
3. Professionally prepared transmission CD
4. Professionally prepared transmission DVD
5. Commercial diffraction grating

The configurations will eventually be compared based on wavelength accuracy, spectral resolution, repeatability, usable wavelength range, and cost.

## Software Development

The software currently explores the following areas:

- Optical diffraction calculations
- Linear and quadratic wavelength calibration
- Physics-based wavelength calibration
- Statistical error analysis
- Cross-validation and model selection
- Spectral image processing
- Spectral peak detection
- Spectral resolution estimation
- Absorbance and transmittance calculations
- Chemical concentration estimation

These components are currently at different stages of development and testing.

## What I Am Learning

One of my main goals throughout this project is to understand the mathematics and science behind the software rather than simply getting the program to work.

Some of the concepts I am studying include:

- Geometrical optics and diffraction
- Physical and analytical chemistry
- Differential calculus
- Linear algebra
- Least-squares regression
- Nonlinear optimization
- Statistical analysis
- Digital image processing
- Scientific programming in Python

Several of these topics are beyond what I currently study in school, so this project also serves as a way for me to explore them independently.

## Getting Started

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

To run a quadratic calibration demonstration:

```bash
python test_quadratic.py
```

## Development Progress

- [x] Two-point linear calibration
- [x] Statistical error analysis
- [x] Multi-point linear calibration
- [x] Quadratic calibration
- [x] Cross-validation framework
- [ ] Complete physics-based calibration testing
- [ ] Generalized optical geometry
- [ ] Measurement uncertainty analysis
- [ ] Camera response correction
- [ ] Integrated spectral analysis software
- [ ] Graphical user interface
- [ ] Physical prototype construction and testing
- [ ] Experimental comparison of diffraction gratings

## Research Journal

I am documenting my progress throughout the project, including the concepts I learn, mathematical derivations, programming challenges, research decisions, and experimental findings.

- [Research and Development Journal](RESEARCH.md)
- [Development Changelog](CHANGELOG.md)

## Future Goals

Eventually, I hope to develop SpecLab into an accessible tool that students and schools with limited laboratory resources can use to explore spectroscopy.

I am also interested in investigating its potential applications in chemical analysis and environmental monitoring, particularly in communities where conventional scientific equipment may be difficult to access.

## Current Limitations

SpecLab is still in its early stages of development. The physical instrument has not yet been experimentally validated, and synthetic computational results should not be interpreted as evidence of actual instrument accuracy.

The software is not intended to replace certified laboratory instruments or determine whether water is safe to drink.

## Development Transparency

I use AI-assisted explanations, programming guidance, and code generation as learning resources throughout this project. I am working to understand the mathematical and computational principles behind the implementation and independently verify its results.

## Project Status

This is an ongoing independent project. I will continue updating the repository as I learn, develop new features, conduct experiments, and improve the instrument.