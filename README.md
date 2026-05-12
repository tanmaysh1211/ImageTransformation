# 🖼️ Image Transformer

An interactive image augmentation web app built with **Streamlit** and **OpenCV**.

## Features

| Category         | Options                                                      |
|------------------|--------------------------------------------------------------|
| 🎨 Effects       | Grayscale, Gaussian Blur, Canny Edge Detection, HSV, LAB     |
| 🔄 Rotate        | –180° to +180° with canvas expansion                         |
| 🔃 Flip          | Horizontal, Vertical                                         |
| 📐 Shear         | X/Y shear (-0.5 to 0.5)                                      |
| ↔️ Translate     | X/Y pixel offset (–200 to +200 px)                           |
| ✂️ Crop          | Pixel-level crop from all four sides                         |
| ⬇️ Download      | One-click PNG download of transformed image                  |

## Project Structure

```
image_transformer/
├── app.py                  # Streamlit entry point
├── requirements.txt        # Dependencies
├── README.md
├── utils/
│   ├── __init__.py
│   ├── ui.py               # Sidebar controls & main panel
│   ├── transforms.py       # Rotate, Flip, Shear, Translate, Crop
│   └── effects.py          # Grayscale, Blur, Canny, HSV, LAB
└── assets/
    └── sample.jpg          # Optional test image
```

## Setup & Run

```bash
# 1. Clone / download the project
cd image_transformer

# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the app
streamlit run app.py
```

The app opens automatically at `http://localhost:8501`.

## Usage

1. Click **Browse files** or drag-and-drop a JPG / PNG image.
2. Expand any panel in the left sidebar (Effects, Rotate, Flip, Shear & Translate, Crop).
3. Adjust sliders / checkboxes — the transformed image updates live.
4. Click **Download Transformed Image** to save the result as PNG.

## Tech Stack

- **Python 3.9+**
- **Streamlit** — UI framework
- **OpenCV** (`opencv-python-headless`) — image processing
- **NumPy** — array operations
- **Pillow** — image I/O

## Tags

`#Python` `#OpenCV` `#Streamlit` `#ComputerVision` `#ImageProcessing`
`#MachineLearning` `#DataScience` `#PortfolioProject`
