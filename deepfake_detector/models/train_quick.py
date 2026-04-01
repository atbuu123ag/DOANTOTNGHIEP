# Quick training script - reduced dataset size for faster testing
from dataset_utils import check_dataset_balance
import os
import numpy as np
import logging
import shutil
import tempfile

# Import TensorFlow and use bundled Keras
import tensorflow as tf
keras = tf.keras
layers = keras.layers
ImageDataGenerator = keras.preprocessing.image.ImageDataGenerator
EfficientNetB0 = keras.applications.EfficientNetB0

from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EpochLogger(keras.callbacks.Callback):
    """Callback that logs explicit epoch/validation start and end events."""
    def on_epoch_begin(self, epoch, logs=None):
        logger.info(f"Epoch {epoch+1} start")

    def on_test_begin(self, logs=None):
        logger.info("Validation start")

    def on_test_end(self, logs=None):
        logger.info("Validation end")

    def on_epoch_end(self, epoch, logs=None):
        if logs is None:
            logger.info(f"Epoch {epoch+1} end")
        else:
            summary = ', '.join([f"{k}={v:.4f}" for k, v in logs.items() if isinstance(v, (int, float))])
            logger.info(f"Epoch {epoch+1} end: {summary}")

class DeepfakeModelTrainer:
    def __init__(self, dataset_path, model_path='efficientnet_model.h5', max_samples_per_class=None):
        self.dataset_path = dataset_path
        if os.path.isabs(model_path):
            self.model_path = model_path
        else:
            self.model_path = os.path.abspath(model_path)
        self.input_size = 224
        self.batch_size = 32
        self.epochs = 5  # Reduced from 20 to 5 for quick testing
        self.max_samples_per_class = max_samples_per_class
        self.unfreeze_last_n = 10  # Reduced from 20
        self.model = None
        logger.info(f"Model will be saved to: {self.model_path}")
        logger.info(f"Max samples per class: {self.max_samples_per_class}")
        
    def build_model(self):
        """Build EfficientNet model for binary classification"""
        try:
            base_model = EfficientNetB0(
                input_shape=(self.input_size, self.input_size, 3),
                weights='imagenet',
                include_top=False
            )
            base_model.trainable = False
            
            model = keras.Sequential([
                base_model,
                layers.GlobalAveragePooling2D(),
                layers.Dense(256, activation='relu'),
                layers.Dropout(0.3),
                layers.Dense(1, activation='sigmoid', dtype='float32')
            ])
            
            model.compile(
                optimizer=keras.optimizers.Adam(learning_rate=1e-3),
                loss='binary_crossentropy',
                metrics=['accuracy', keras.metrics.Precision(), keras.metrics.Recall()]
            )
            
            self.model = model
            logger.info("Model built successfully")
            return model
        except Exception as e:
            logger.error(f"Failed to build model: {e}")
            raise
    
    def create_data_generators(self):
        """Create data augmentation generators"""
        from tensorflow.keras.applications.efficientnet import preprocess_input

        train_datagen = ImageDataGenerator(
            preprocessing_function=preprocess_input,
            rotation_range=20,
            width_shift_range=0.2,
            height_shift_range=0.2,
            horizontal_flip=True,
            zoom_range=0.2,
            shear_range=0.2,
            fill_mode='nearest'
        )
        
        val_test_datagen = ImageDataGenerator(preprocessing_function=preprocess_input)
        return train_datagen, val_test_datagen
    
    def load_datasets(self, train_datagen, val_test_datagen):
        """Load train, validation, and test datasets quickly using flow_from_directory"""
        try:
            train_path = os.path.join(self.dataset_path, 'Train')
            val_path = os.path.join(self.dataset_path, 'Validation')
            test_path = os.path.join(self.dataset_path, 'Test')

            logger.info(f"Loading training data...")
            train_generator = train_datagen.flow_from_directory(
                train_path,
                target_size=(self.input_size, self.input_size),
                batch_size=self.batch_size,
                class_mode='binary',
                classes={'Real': 0, 'Fake': 1},
                shuffle=True
            )

            logger.info(f"Loading validation data...")
            val_generator = val_test_datagen.flow_from_directory(
                val_path,
                target_size=(self.input_size, self.input_size),
                batch_size=self.batch_size,
                class_mode='binary',
                classes={'Real': 0, 'Fake': 1},
                shuffle=False
            )
            
            logger.info(f"Loading test data...")
            test_generator = val_test_datagen.flow_from_directory(
                test_path,
                target_size=(self.input_size, self.input_size),
                batch_size=self.batch_size,
                class_mode='binary',
                shuffle=False,
                classes={'Real': 0, 'Fake': 1}
            )
            
            logger.info("Datasets loaded successfully")
            logger.info(f"Training samples: {train_generator.samples}")
            logger.info(f"Validation samples: {val_generator.samples}")
            logger.info(f"Test samples: {test_generator.samples}")
            
            return train_generator, val_generator, test_generator
        
        except Exception as e:
            logger.error(f"Failed to load datasets: {e}")
            raise
    
    def train(self):
        """Train the model"""
        try:
            # Build new model
            self.build_model()
            
            # Create data generators
            train_datagen, val_test_datagen = self.create_data_generators()

            # Load datasets
            train_gen, val_gen, test_gen = self.load_datasets(train_datagen, val_test_datagen)

            # Define callbacks
            callbacks = [EpochLogger()]

            # Calculate steps
            steps_per_epoch = max(1, train_gen.samples // self.batch_size)
            validation_steps = max(1, val_gen.samples // self.batch_size)

            logger.info(f"Starting training for {self.epochs} epochs...")
            logger.info(f"Steps per epoch: {steps_per_epoch}")
            logger.info(f"Validation steps: {validation_steps}")

            # Train model
            history = self.model.fit(
                train_gen,
                steps_per_epoch=min(steps_per_epoch, 50),  # Limit to 50 steps for quick testing
                validation_data=val_gen,
                validation_steps=min(validation_steps, 20),  # Limit to 20 steps
                epochs=self.epochs,
                callbacks=callbacks,
                verbose=1
            )

            logger.info("Training completed!")
            
            # Save model
            logger.info(f"Saving model to: {self.model_path}")
            self.model.save(self.model_path)
            
            if os.path.exists(self.model_path):
                file_size = os.path.getsize(self.model_path) / (1024 * 1024)
                logger.info(f"SUCCESS: Model saved successfully!")
                logger.info(f"File: {self.model_path}")
                logger.info(f"Size: {file_size:.2f} MB")
            else:
                logger.error(f"ERROR: Model file not found after saving!")

            return history
        
        except Exception as e:
            logger.error(f"Training failed: {e}")
            raise

if __name__ == '__main__':
    dataset_path = os.path.join(os.getcwd(), 'Dataset')
    
    if not os.path.exists(dataset_path):
        logger.error(f"Dataset path not found: {dataset_path}")
        exit(1)
    
    logger.info("=" * 60)
    logger.info("QUICK TRAINING TEST")
    logger.info("=" * 60)
    logger.info("Using flow_from_directory for faster data loading")
    logger.info("Limited to 50 steps per epoch for quick validation")
    logger.info("=" * 60)
    
    model_path = os.path.join(os.path.dirname(__file__), 'efficientnet_model_quick.h5')
    trainer = DeepfakeModelTrainer(
        dataset_path=dataset_path,
        model_path=model_path,
        max_samples_per_class=None
    )
    trainer.train()
