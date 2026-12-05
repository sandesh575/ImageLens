
# ImageLens - Image Analyzer

## Project Overview

ImageLens is a Python-based image analysis and processing
application built using Streamlit.

It allows users to upload images, analyse their properties,
visualise colour distributions, apply transformations and
download analysis reports.

## Features

- Image upload and preview
- Image dimensions and format detection
- RGB colour analysis
- RGB colour histograms
- Grayscale conversion
- Image resizing
- Image rotation
- Centre cropping
- Image pixel comparison
- JSON report generation
- CSV report generation
- Download transformed images
- Upload validation and size restrictions

## Technologies Used

- Python
- Streamlit
- Pillow
- NumPy
- Matplotlib
- JSON
- CSV
- pathlib
- unittest

## Project Structure

ImageLens/
│
├── main.py
├── app.py
├── image_reader.py
├── analyzer.py
├── image_transformer.py
├── chart_generator.py
├── report_generator.py
├── requirements.txt
├── .gitignore
│
├── test_analyzer.py
├── test_image_transformer.py
├── test_report_generator.py
└── test_integration.py

## Installation

Clone the repository:

    git clone YOUR_GITHUB_REPOSITORY_URL

Open the project folder:

    cd ImageLens

Install dependencies:

    python -m pip install -r requirements.txt

## Run the Application

    python -m streamlit run app.py

Open the local URL displayed in your terminal.

## Run Tests

    python -m unittest discover -v

## Output Files

- Processed PNG images
- RGB histogram
- JSON analysis report
- CSV analysis report

## Security

ImageLens includes:
- Upload size restrictions
- Supported image format validation
- Image dimension restrictions
- Error handling

## Project Status

Development project. Features and documentation may evolve.
