# Deepfake Image Detection System – Basic Architecture (MVP)

## 1. System Overview
This project develops a **basic and fast-to-implement web-based system** for detecting deepfake images in online fraud scenarios.  
The system focuses on core functionality only and is designed to support research objectives rather than full-scale deployment.

The application allows users to upload an image and automatically determines whether the image is **real or deepfake** using a fine-tuned **EfficientNet CNN model**.

---

## 2. System Architecture

The system adopts a **simple client–server architecture**, consisting of three main components:

- Frontend (HTML/CSS/JavaScript)
- Backend API (Python)
- AI Detection Model (EfficientNet)

### Architecture Diagram (Logical View)

```
User (Browser)
   |
   v
HTML / CSS / JavaScript (Frontend)
   |
   v
Python Backend API (Flask)
   |
   v
EfficientNet CNN Model
```

---

## 3. Frontend Layer

### Technologies
- HTML
- CSS
- JavaScript (Fetch API)

### Responsibilities
- Provide an image upload interface
- Send uploaded images to the backend via HTTP request
- Display detection results returned from the backend

### Key Features
- Image upload form (JPG/PNG)
- Submit button to trigger detection
- Result display:
  - Classification label (Real / Deepfake)
  - Confidence score (%)

The frontend does not perform any AI processing and only handles user interaction and result visualization.

---

## 4. Backend Layer

### Technologies
- Python
- Flask (lightweight web framework)

### Responsibilities
- Receive image files from the frontend
- Validate image format and size
- Perform image preprocessing (resize, normalization)
- Forward images to the AI model for prediction
- Return classification results to the frontend in JSON format

### Example API Response
```json
{
  "label": "Deepfake",
  "confidence": 0.92
}
```

---

## 5. AI Detection Module

### Model
- Convolutional Neural Network (CNN)
- EfficientNet (fine-tuned)

### Responsibilities
- Receive preprocessed images from the backend
- Perform binary classification:
  - Real
  - Deepfake
- Output prediction label and confidence score

This module represents the core of the research and is used to evaluate the effectiveness of deepfake image detection.

---

## 6. System Workflow

1. The user uploads an image via the web interface.
2. The frontend sends the image to the backend API.
3. The backend validates and preprocesses the image.
4. The image is passed to the EfficientNet model.
5. The model predicts whether the image is real or deepfake.
6. The backend returns the result to the frontend.
7. The frontend displays the result to the user.

---

## 7. Scope of the MVP

Included:
- Single image upload
- Real vs. deepfake classification
- Confidence score output

Excluded:
- User authentication
- Image storage
- Admin dashboard
- Advanced explainability features

---

## 8. Purpose in the Research

This minimal product serves as a **proof-of-concept tool** to:
- Demonstrate the feasibility of AI-based deepfake image detection
- Support evaluation of model performance
- Provide practical context for research on online fraud and deepfake risks
