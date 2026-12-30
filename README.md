# Night Image Enhancement

A web app that brightens low-light and night-time photos. Upload an image and compare the original with the enhanced result.

The enhancement is based on Zero-DCE (Zero-Reference Deep Curve Estimation, Guo et al., CVPR 2020), which learns light-adjustment curves without needing paired training images.

## Features

- Drag-and-drop or browse to upload an image
- One-click enhancement with a loading indicator
- Original and enhanced images shown for comparison

## Tech Stack

- **Backend:** Python, Flask
- **Model:** Zero-DCE
- **Frontend:** HTML, CSS, JavaScript

## Project Structure

```
Night-Image-Enhancement/
├── app.py              # Web application entry point
├── test_model.py       # Script to test the model
├── requirements.txt    # Python dependencies
├── enhancement/        # Image enhancement code
├── models/             # Model files
├── zerodce_reference/  # Zero-DCE reference code
├── templates/          # HTML templates
└── static/
    ├── css/            # Stylesheets
    ├── js/             # Frontend script
    ├── uploads/        # Uploaded images
    └── results/        # Enhanced images
```

## Getting Started

```bash
git clone https://github.com/Lalitsaraswat001/Night-Image-Enhancement.git
cd Night-Image-Enhancement

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux

pip install -r requirements.txt
python app.py
```

Then open the address shown in the terminal (Flask uses http://127.0.0.1:5000 by default).

## Usage

1. Drop a night-time photo into the upload area, or browse for one.
2. Click **Enhance**.
3. Compare the original with the enhanced image.

## Acknowledgements

- Guo et al., "Zero-Reference Deep Curve Estimation for Low-Light Image Enhancement", CVPR 2020

## Author

**Lalit Kumar Saraswat** ([@Lalitsaraswat001](https://github.com/Lalitsaraswat001))
