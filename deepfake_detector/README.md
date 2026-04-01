# Deepfake Image Detection System - MVP

A minimal viable product for detecting deepfake images using EfficientNet CNN.

## Project Structure

```
deepfake_detector/
├── frontend/              # Web interface
│   ├── index.html        # Main UI
│   ├── styles.css        # Styling
│   └── script.js         # Client-side logic
├── backend/              # Flask API
│   ├── app.py           # Flask application
│   ├── model.py         # Detection model
│   └── requirements.txt  # Python dependencies
└── models/              # Model training
    └── train.py         # Training script
```

## Installation

### Backend Setup

1. Navigate to backend folder (or use the provided launcher script which handles the cwd for you):
```bash
cd deepfake_detector\backend
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run Flask server:
```bash
python app.py
```

> **Note:** the application resolves the model file using an absolute path built from `backend/app.py`. If you start the server from a different working directory, use `deepfake_detector\start_backend.bat` (Windows) or `deepfake_detector/start_backend.sh` which automatically `cd` into the correct folder before starting. This prevents "Model not loaded" errors when the relative path cannot be resolved.

Server will start at `http://localhost:5000`

### Model Training

1. Place your dataset in `Dataset/` folder with structure:
```
Dataset/
├── Train/
│   ├── Real/
│   └── Fake/
├── Validation/
│   ├── Real/
│   └── Fake/
└── Test/
    ├── Real/
    └── Fake/
```

2. Train the model:
```bash
cd deepfake_detector\models
python train.py
```

Trained model will be saved as `efficientnet_model.h5`

### Frontend Setup

1. Open `frontend/index.html` in a web browser
2. Or use a local server:
```bash
cd deepfake_detector\frontend
python -m http.server 8000
```

Then navigate to `http://localhost:8000`

## Usage

1. Start the Flask backend server
2. Open the frontend interface
3. Upload an image (JPG or PNG)
4. Click "Analyze Image"
5. View the detection result

## API Endpoint

### POST /api/predict

Analyzes an image and returns deepfake detection result.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: `image` field with image file

**Response:**
```json
{
  "label": "Real",
  "confidence": 0.95
}
```

**Error Response:**
```json
{
  "error": "Invalid or corrupted image"
}
```

## Technical Details

### Model Architecture
- **Base Model:** EfficientNetB0 (pre-trained on ImageNet)
- **Input Size:** 224 x 224 pixels
- **Output:** Binary classification (Real/Deepfake)
- **Confidence:** Sigmoid probability (0-1)

### Image Processing
- RGB conversion
- Resize to 224x224
- ImageNet normalization
- Binary classification threshold: 0.5

## Performance Metrics

The model performance is evaluated using:
- Accuracy
- Precision
- Recall
- Confusion Matrix

## Requirements

- Python 3.8+
- TensorFlow 2.10+
- Flask 2.3+
- NumPy
- Pillow
- scikit-learn

## Notes

- Maximum image size: 10MB
- Supported formats: JPG, PNG
- Real-time inference
- CORS enabled for cross-origin requests

## Future Improvements

- User authentication
- Image storage
- Batch processing
- Explainability features (GradCAM)
- Model ensemble
- API rate limiting
