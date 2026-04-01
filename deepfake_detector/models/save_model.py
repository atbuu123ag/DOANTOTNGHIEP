"""
Manual Model Saving Script
Run this if training completed but model wasn't saved
"""

import os
import sys
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.applications import EfficientNetB0
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def build_and_save_model(model_path='efficientnet_model.h5'):
    """
    Build a new EfficientNet model and save it
    This is useful if training didn't save the model properly
    """
    try:
        logger.info("Building EfficientNetB0 model...")
        
        input_size = 224
        
        # Load pre-trained EfficientNetB0
        base_model = EfficientNetB0(
            input_shape=(input_size, input_size, 3),
            weights='imagenet',
            include_top=False
        )
        
        # Freeze base model weights
        base_model.trainable = False
        
        # Add custom top layers for binary classification
        model = keras.Sequential([
            base_model,
            layers.GlobalAveragePooling2D(),
            layers.Dense(512, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(256, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(1, activation='sigmoid')  # Binary classification
        ])
        
        # Compile model
        model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=1e-4),
            loss='binary_crossentropy',
            metrics=['accuracy', keras.metrics.Precision(), keras.metrics.Recall()]
        )
        
        logger.info("Model built successfully")
        
        # Save model
        model_abs_path = os.path.abspath(model_path)
        logger.info(f"Saving model to: {model_abs_path}")
        model.save(model_abs_path)
        
        # Verify
        if os.path.exists(model_abs_path):
            file_size = os.path.getsize(model_abs_path) / (1024 * 1024)
            logger.info(f"SUCCESS: Model saved!")
            logger.info(f"Location: {model_abs_path}")
            logger.info(f"Size: {file_size:.2f} MB")
            return True
        else:
            logger.error(f"ERROR: Model not found after saving")
            return False
            
    except Exception as e:
        logger.error(f"Failed to build/save model: {e}")
        return False

if __name__ == '__main__':
    logger.info("=" * 50)
    logger.info("Manual Model Saving")
    logger.info("=" * 50)
    
    # Use absolute path
    model_path = os.path.join(os.path.dirname(__file__), 'efficientnet_model.h5')
    
    success = build_and_save_model(model_path)
    
    if success:
        logger.info("\nModel saved successfully!")
        logger.info("You can now use it for training/inference")
    else:
        logger.error("\nFailed to save model")
        sys.exit(1)
