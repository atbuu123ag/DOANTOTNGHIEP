import os
import numpy as np
from PIL import Image
import io
from tensorflow import keras
from tensorflow.keras.preprocessing import image as keras_image
import logging

logger = logging.getLogger(__name__)

class DeepfakeDetector:
    """
    EfficientNet-based Deepfake Detection Model
    
    Binary classification: Real vs Deepfake
    """
    
    def __init__(self, model_path=None):
        """
        Initialize detector
        
        Args:
            model_path: Path to saved EfficientNet model
        """
        self.model = None
        self.input_size = 224  # EfficientNet standard input size
        
        # resolve path relative to this file if given as relative
        if model_path:
            # allow paths relative to backend folder
            if not os.path.isabs(model_path):
                base_dir = os.path.dirname(os.path.abspath(__file__))
                model_path = os.path.normpath(os.path.join(base_dir, model_path))
        if model_path and os.path.exists(model_path):
            self.load_model(model_path)
        else:
            logger.warning(f"Model path not found: {model_path}. Falling back to default EfficientNetB0")
            self.load_default_model()
        
        if self.model is None:
            # if we still don't have a valid model, raise so caller can handle it
            raise ValueError("Failed to initialize deepfake detector model")
    
    def load_model(self, model_path):
        """Load trained model from disk"""
        try:
            self.model = keras.models.load_model(model_path)
            logger.info(f"Model loaded from {model_path}")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            self.load_default_model()
    
    def load_default_model(self):
        """Load a simple pre-trained EfficientNetB0 backbone with a binary head"""
        try:
            # load base model without top so we can attach a binary classifier
            base = keras.applications.EfficientNetB0(
                weights='imagenet',
                include_top=False,
                input_shape=(self.input_size, self.input_size, 3),
                pooling='avg'
            )
            x = keras.layers.Dense(1, activation='sigmoid', name='predictions')(base.output)
            self.model = keras.Model(inputs=base.input, outputs=x)
            logger.info("Default EfficientNetB0 binary model loaded")
        except Exception as e:
            logger.error(f"Failed to load default model: {e}")
    
    def preprocess_image(self, image_data):
        """
        Preprocess image for model input
        
        Args:
            image_data: Image file object or PIL Image
        
        Returns:
            Preprocessed numpy array
        """
        try:
            # Load image
            if isinstance(image_data, io.BytesIO):
                img = Image.open(image_data)
            else:
                img = image_data
            
            # Convert to RGB if necessary
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Resize to model input size
            img = img.resize((self.input_size, self.input_size))
            
            # Convert to numpy array
            img_array = keras_image.img_to_array(img)
            
            # Normalize (ImageNet normalization)
            img_array = keras.applications.efficientnet.preprocess_input(img_array)
            
            # Add batch dimension
            img_array = np.expand_dims(img_array, axis=0)
            
            return img_array
        except Exception as e:
            logger.error(f"Image preprocessing failed: {e}")
            raise
    
    def predict(self, image_data):
        """
        Predict if image is real or deepfake
        
        Args:
            image_data: Image file object or PIL Image
        
        Returns:
            Tuple of (label, confidence)
            label: 'Real' or 'Deepfake'
            confidence: Float between 0 and 1
        """
        try:
            if self.model is None:
                raise ValueError("Model not loaded")
            
            # Preprocess image
            processed_image = self.preprocess_image(image_data)
            
            # Make prediction
            prediction = self.model.predict(processed_image, verbose=0)
            
            # Extract confidence and label
            confidence = float(prediction[0][0]) if len(prediction[0]) > 0 else 0.5
            
            # Threshold at 0.5
            if confidence >= 0.5:
                label = 'Deepfake'
                confidence = confidence
            else:
                label = 'Real'
                confidence = 1 - confidence
            
            return label, confidence
        
        except Exception as e:
            logger.error(f"Prediction failed: {e}")
            raise

import os
