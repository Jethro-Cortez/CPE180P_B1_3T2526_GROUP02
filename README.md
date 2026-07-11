# VIT Image Captioning System

An AI-powered Image Captioning System developed using **Python**, **Gradio**, and the VIT **Microsoft GIT (Generative Image-to-Text)** pretrained model from Hugging Face. The application allows users to upload an image through a simple web interface and automatically generates a descriptive caption.

---

## Features

- Upload images through a web interface
- AI-generated image captions using Microsoft GIT
- CPU-compatible (no GPU required)
- Simple Gradio-based user interface
- Local deployment on Windows, Linux, or Raspberry Pi

---

# 👥 Core Development Team

- **Jomari Angelo Tamson** (@Jom412)
- **Jethro Cortez** (@Jethro-Cortez)
- **Jose Enrique Vilora** (@VIJeno)

---

## Technologies Used

- Python 3.10+
- Gradio
- PyTorch (CPU)
- Hugging Face Transformers
- Microsoft GIT Image Captioning Model
- Pillow

---

# Project Structure

```text
vit-captioner/
│
├── app.py
├── requirements.txt
├── README.md
└── sample_images/
```

---

# Prerequisites

- Python 3.10 or newer
- Git
- Internet connection (first run only, to download the pretrained model)

---

# Installation Guide

## 1. Clone the Repository

```bash
git clone https://github.com/<YOUR_USERNAME>/<YOUR_REPOSITORY>.git
```

Navigate into the project directory:

```bash
cd <YOUR_REPOSITORY>
```

---

## 2. Create a Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

### Linux / Raspberry Pi

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install CPU Version of PyTorch

Install the CPU version of PyTorch:

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

---

## 4. Install Remaining Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

Start the application:

```bash
python app.py
```

Gradio will automatically launch in your browser.

If it does not open automatically, visit:

```text
http://localhost:7860
```

---

# How to Use

1. Launch the application.
2. Click **Upload Image**.
3. Select an image from your computer.
4. Wait a few seconds.
5. The generated caption will appear below the uploaded image.

---

# First Run

During the first execution, Hugging Face will automatically download the Microsoft GIT pretrained model.

This download occurs only once.

Subsequent launches will use the locally cached model.

---

# Requirements

Example `requirements.txt`

```text
gradio
transformers
pillow
accelerate
sentencepiece
```

Install PyTorch separately:

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

---

# Sample Workflow

```text
Start Application
        │
        ▼
Upload Image
        │
        ▼
Image Preprocessing
        │
        ▼
Microsoft GIT Model
        │
        ▼
Caption Generation
        │
        ▼
Display Caption
```

---

# Troubleshooting

## Browser does not open

Open manually:

```text
http://localhost:7860
```

---

## Model downloading takes a long time

The Microsoft GIT model is downloaded only during the first execution.

Future runs will load the model from the local cache.

---

## Missing packages

Reinstall dependencies:

```bash
pip install -r requirements.txt
```

---

# Future Improvements

- Camera support
- Batch image captioning
- Speech output (Text-to-Speech)
- Mobile-friendly interface
- Docker deployment
- Raspberry Pi optimization

---

# Authors

Developed as part of the CPE180P Artificial Intelligence Specialization Project.
