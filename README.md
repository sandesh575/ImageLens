
# 🖼️ ImageLens — Image Analyzer

A Python-based image analysis and processing application built using Streamlit, Pillow, NumPy and Matplotlib.

ImageLens allows users to upload images, inspect image properties, analyse RGB colour distributions, perform image transformations and download analysis reports.

## 🚀 Features

### Image Analysis
- Upload and preview images.
- Detect image format and dimensions.
- Calculate total pixels.
- Calculate average RGB values.
- Analyse colour distributions using histograms.

### Image Transformations
- Convert images to grayscale.
- Resize images.
- Rotate images.
- Crop images.
- Download transformed images.

### Reports
- Generate JSON reports.
- Generate CSV reports.
- Download reports directly from the web interface.

### Security
- File format validation.
- 10 MB upload limit.
- Image dimension restrictions.
- Error handling.

### Desktop Application
- Select images using a Tkinter file dialog.
- Analyse image properties.
- Compare original and transformed images.
- Generate image reports.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Pillow | Image processing |
| NumPy | Numerical image analysis |
| Matplotlib | Colour histogram visualisation |
| Tkinter | Desktop file selection |
| JSON | Structured report generation |
| CSV | Spreadsheet-compatible reports |
| unittest | Automated testing |
| Git and GitHub | Version control |

## 📁 Project Structure

```text
ImageLens/
│
├── app.py
├── main.py
│
├── image_reader.py
├── analyzer.py
├── image_transformer.py
├── chart_generator.py
├── report_generator.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── test_analyzer.py
├── test_image_transformer.py
├── test_report_generator.py
└── test_integration.py
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/sandesh575/ImageLens.git
```

### 2. Open the project folder

```bash
cd ImageLens
```

### 3. Create a virtual environment

Windows:

```powershell
python -m venv .venv
```

### 4. Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## ▶️ Running ImageLens

### Web Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

### Desktop Application

```bash
python main.py
```

## 🧪 Running Tests

Run all automated tests:

```bash
python -m unittest discover -v
```

Individual test files:

```bash
python -m unittest -v test_analyzer
python -m unittest -v test_image_transformer
python -m unittest -v test_report_generator
python -m unittest -v test_integration
```

## 📊 Generated Outputs

ImageLens can generate:

- Processed PNG images.
- RGB colour histogram.
- JSON analysis report.
- CSV analysis report.

## 🔐 Security and Limitations

- Supports PNG, JPG, JPEG, BMP, GIF and WEBP uploads.
- Web uploads are limited to 10 MB.
- Image dimensions are limited to 40 million pixels.
- Image processing depends on the capabilities of the installed libraries.
- This version does not include user authentication or database storage.

## 📌 Project Status

ImageLens is a learning and portfolio project developed to explore Python programming, image processing, data analysis, modular software development and application testing.

## 👨‍💻 Repository

GitHub: https://github.com/sandesh575/ImageLens
