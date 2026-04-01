# Configuration file for Deepfake Detection System

# Flask Configuration
FLASK_ENV = 'development'
FLASK_DEBUG = True
SECRET_KEY = 'dev-secret-key-change-in-production'

# Server Configuration
HOST = 'localhost'
PORT = 5000
THREADED = True

# File Upload Configuration
MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
UPLOAD_FOLDER = 'uploads'

# Model Configuration
MODEL_PATH = '../models/efficientnet_model.h5'
MODEL_INPUT_SIZE = 224
MODEL_BATCH_SIZE = 1

# Inference Configuration
CONFIDENCE_THRESHOLD = 0.5
ENABLE_GPU = False

# CORS Configuration
CORS_ORIGINS = ['http://localhost:8000', 'http://localhost:3000', 'http://localhost:5173']
