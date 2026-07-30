# Urdu Handwritten OCR Project
#Overview:
This project focuses on building an Optical Character Recognition (OCR) system for recognizing Urdu handwritten characters. The goal is to convert handwritten Urdu text images into digital text using machine learning and computer vision techniques.

#Week 1 Progress — Dataset Preparation

During Week 1, the project setup and dataset preparation tasks were completed.

#Completed Tasks:
- Studied the concept of Optical Character Recognition (OCR)
- Researched challenges in Urdu OCR compared to English OCR
- Collected Urdu handwritten character images
- Prepared a dataset of 169 Urdu character images
- Created labels.csv file containing image names and corresponding character labels

#Dataset Details

- Total Images: 169
- Image Format: JPG
- Dataset Type: Urdu handwritten characters
- Labels File: labels.csv

#Project Structure
Urdu-OCR-Project
│
├── Week1_Urdu_OCR.ipynb
├── labels.csv
└── data
└── images

#Technologies Used

- Python
- Google Colab
- Pandas
- Computer Vision
- OCR Concepts

#Future Work

- Preprocess Urdu handwritten images
- Train OCR recognition model
- Evaluate model performance
- Convert handwritten Urdu characters into digital text

#Week 2: Image Preprocessing & OCR Analysis

In Week 2, image preprocessing was performed on the collected Urdu OCR dataset. The images were processed using OpenCV techniques including grayscale conversion, resizing, and noise reduction to improve image quality and prepare the data for OCR model training.

Tesseract OCR was tested on sample Urdu images to analyze its performance. The results showed that traditional OCR methods face difficulties in recognizing Urdu text due to connected characters, complex letter shapes, and script variations.

Why We Need a Better Model

Tesseract fails on Urdu because Urdu is a complex script with connected characters, different letter shapes, and context-dependent writing styles. Traditional OCR engines often struggle with Urdu because they are mainly optimized for Latin-based languages. Urdu characters change their appearance depending on their position in a word, making recognition difficult. A specialized deep learning based OCR model trained on Urdu handwritten and printed data can provide better accuracy.

# Week 3 - PyTorch Dataset for Urdu OCR

# Tasks Completed
- Extracted Urdu OCR image dataset
- Loaded labels.csv using Pandas
- Created custom PyTorch Dataset class
- Loaded Microsoft TrOCR Processor
- Tested dataset successfully
- Split dataset into Training and Testing sets

# Dataset Information
- Total Images: 169
- Labels: 169

# Technologies Used
- Python
- PyTorch
- Transformers (TrOCR)
- Pandas
- Pillow

  
# Week 4 – Fine-Tuning TrOCR on Urdu Dataset

## Objective
The objective of this week's task was to fine-tune Microsoft's TrOCR model on an Urdu OCR dataset, evaluate its performance, and save the trained model.

## Tasks Performed
- Loaded the pretrained TrOCR model.
- Prepared the Urdu OCR dataset.
- Created training and testing datasets.
- Fine-tuned the model for 3 epochs.
- Evaluated the trained model.
- Saved the trained model to Google Drive.

## Results
- Training Loss:
  - Epoch 1: 2.9374
  - Epoch 2: 1.1450
  - Epoch 3: 0.7645

- Final Accuracy:
  - 29.41%
 
  # Week 5 – Gradio Interface & Deployment

#Objective

The objective of this week's task was to build a Gradio-based web application for the trained Urdu OCR model, prepare the project for deployment, and update the GitHub repository with a professional README.

---

#Tasks Performed

- Installed the required libraries (Gradio, Transformers, PyTorch, and Pillow).
- Loaded the fine-tuned TrOCR model from Google Drive.
- Created an OCR prediction function for extracting Urdu text from uploaded images.
- Built a Gradio web interface with image upload and text output.
- Successfully tested the application in Google Colab using a public Gradio link.
- Created deployment files (`app.py` and `requirements.txt`) for Hugging Face Spaces.
- Updated the GitHub repository with a complete project README.

---

#Results

- Successfully built and tested the Urdu OCR Gradio application in Google Colab.
- The application accepts an Urdu image as input and predicts the extracted Urdu text.
- Deployment files were prepared according to the internship instructions.
- The project documentation was completed with all required sections.

---

#Skills Learned

- Gradio Interface Development
- Model Deployment Preparation
- AI Application Development
- GitHub Documentation
- Project Presentation

---

#Tools Used
- Python
- Google Colab
- PyTorch
- Hugging Face Transformers
- TrOCR
