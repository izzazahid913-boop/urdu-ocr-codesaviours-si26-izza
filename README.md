# Urdu OCR Tool

An Urdu Optical Character Recognition (OCR) tool that extracts Urdu text from document images using a fine-tuned TrOCR model.

## Why This Matters

Urdu documents are often available as scanned images, which makes their text difficult to search, copy, and process digitally. This project helps convert Urdu text from document images into machine-readable text, making Urdu content easier to use for further processing and analysis.

## Live Demo

Hugging Face Space:(https://www.loom.com/share/9a4ae9159f62486e867e20a5225b4d06)

## How It Works

The user provides an image containing Urdu text. The image is processed and given to a TrOCR-based model trained for the OCR task. The model recognizes the Urdu characters and generates the corresponding text. The extracted text can then be viewed and used digitally.

## Results

* Total Dataset: 169 images
* Training Images: 135
* Testing Images: 34
* Training Epochs: 3
* Final Training Loss: 0.7645

## How to Run Locally

Install the required libraries:

```bash
pip install torch torchvision transformers
pip install streamlit pillow pandas
pip install sentencepiece
```

Run the Streamlit application:

```bash
streamlit run streamlit_app.py
```

## Built By

**Izza Zahid | Code Saviours SI-26 | 2026**
