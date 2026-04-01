from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import numpy as np
from PIL import Image
import io
from model import DeepfakeDetector
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Initialize model
try:
    # build absolute path based on this file's directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_file = os.path.normpath(os.path.join(base_dir, '..', 'models', 'efficientnet_model.h5'))
    detector = DeepfakeDetector(model_path=model_file)
    logger.info("Model loaded successfully")
except Exception as e:
    logger.error(f"Failed to load model: {e}")
    detector = None

# if we couldn't initialize the detector the server shouldn't start since predictions will always fail
if detector is None:
    logger.critical("Deepfake detector unavailable, exiting")
    # fail fast: stop the application
    raise SystemExit(1)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def validate_image(image_data):
    """Validate image format and size"""
    try:
        img = Image.open(image_data)
        img.verify()
        return True
    except Exception as e:
        logger.error(f"Image validation failed: {e}")
        return False

@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Predict if image is real or deepfake
    
    Request: multipart/form-data with 'image' field
    Response: JSON with 'label' and 'confidence'
    """
    try:
        # Check if detector is loaded
        if detector is None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        # Validate request
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Only JPG and PNG allowed'}), 400
        
        # Read and validate image
        image_data = io.BytesIO(file.read())
        if not validate_image(image_data):
            return jsonify({'error': 'Invalid or corrupted image'}), 400
        
        # Reset file pointer for processing
        image_data.seek(0)
        
        # Make prediction
        label, confidence = detector.predict(image_data)
        
        logger.info(f"Prediction: {label} with confidence {confidence:.4f}")
        
        return jsonify({
            'label': label,
            'confidence': float(confidence)
        }), 200
    
    except Exception as e:
        logger.error(f"Error during prediction: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200

@app.errorhandler(413)
def too_large(e):
    """Handle file too large error"""
    return jsonify({'error': 'File too large. Maximum size is 10MB'}), 413

@app.errorhandler(404)
def not_found(e):
    """Handle not found error"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle internal server error"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
