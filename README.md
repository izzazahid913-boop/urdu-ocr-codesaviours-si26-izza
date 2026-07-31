# Urdu Handwritten OCR Project
#Overview:
This project focuses on building an Optical Character Recognition (OCR) system for recognizing Urdu handwritten characters. The goal is to convert handwritten Urdu text images into digital text using machine learning and computer vision techniques.

## Week 1 Progress — Dataset Preparation

During Week 1, the project setup and dataset preparation tasks were completed.

## Completed Tasks:
- Studied the concept of Optical Character Recognition (OCR)
- Researched challenges in Urdu OCR compared to English OCR
- Collected Urdu handwritten character images
- Prepared a dataset of 169 Urdu character images
- Created labels.csv file containing image names and corresponding character labels

## Dataset Details

- Total Images: 169
- Image Format: JPG
- Dataset Type: Urdu handwritten characters
- Labels File: labels.csv

## Project Structure
Urdu-OCR-Project
│
├── Week1_Urdu_OCR.ipynb
├── labels.csv
└── data
└── images

## Technologies Used

- Python
- Google Colab
- Pandas
- Computer Vision
- OCR Concepts

## uture Work

- Preprocess Urdu handwritten images
- Train OCR recognition model
- Evaluate model performance
- Convert handwritten Urdu characters into digital text

## Week 2: Image Preprocessing & OCR Analysis

In Week 2, image preprocessing was performed on the collected Urdu OCR dataset. The images were processed using OpenCV techniques including grayscale conversion, resizing, and noise reduction to improve image quality and prepare the data for OCR model training.

Tesseract OCR was tested on sample Urdu images to analyze its performance. The results showed that traditional OCR methods face difficulties in recognizing Urdu text due to connected characters, complex letter shapes, and script variations.

## Why We Need a Better Model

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
 
# Week 5 – Urdu OCR Web Application

## Objective
The objective of Week 5 was to deploy the Urdu OCR project as a web application using Streamlit.

## Tasks Performed
- Created a Streamlit web application.
- Designed a simple user interface for image upload.
- Added image preview functionality.
- Integrated the application with the GitHub repository.
- Successfully deployed the application on Streamlit Cloud.
- Generated a public web application link.

## Result
The Streamlit application was successfully deployed and is accessible through a public URL. Users can upload Urdu text images through the interface. The OCR model deployment is prepared and the web interface is working successfully.

## Tools Used
- Python
- Streamlit
- GitHub
- Streamlit Community Cloud
