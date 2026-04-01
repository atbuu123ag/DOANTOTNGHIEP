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
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def save_training_history(history, history_path='training_history.json'):
    """Save training history to JSON file for later visualization"""
    try:
        history_dict = {
            'accuracy': history.history.get('accuracy', []),
            'val_accuracy': history.history.get('val_accuracy', []),
            'loss': history.history.get('loss', []),
            'val_loss': history.history.get('val_loss', []),
            'precision': history.history.get('precision', []),
            'val_precision': history.history.get('val_precision', []),
            'recall': history.history.get('recall', []),
            'val_recall': history.history.get('val_recall', []),
        }
        
        with open(history_path, 'w') as f:
            json.dump(history_dict, f, indent=4)
        
        logger.info(f"Training history saved to: {history_path}")
        return history_path
    except Exception as e:
        logger.warning(f"Could not save training history: {e}")
        return None


def plot_training_curves(history, save_path='training_curves.png'):
    """
    Plot and display training accuracy and loss curves
    
    Args:
        history: Training history object from model.fit()
        save_path: Path to save the figure
    """
    try:
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        # Plot Accuracy
        epochs = range(1, len(history.history['accuracy']) + 1)
        axes[0].plot(epochs, history.history['accuracy'], 'bo-', label='Training Accuracy', linewidth=2, markersize=6)
        axes[0].plot(epochs, history.history['val_accuracy'], 'rs-', label='Validation Accuracy', linewidth=2, markersize=6)
        axes[0].set_title('Model Accuracy', fontsize=14, fontweight='bold')
        axes[0].set_xlabel('Epoch', fontsize=12)
        axes[0].set_ylabel('Accuracy', fontsize=12)
        axes[0].legend(fontsize=11)
        axes[0].grid(True, alpha=0.3)
        axes[0].set_ylim([0, 1.05])
        
        # Plot Loss
        axes[1].plot(epochs, history.history['loss'], 'bo-', label='Training Loss', linewidth=2, markersize=6)
        axes[1].plot(epochs, history.history['val_loss'], 'rs-', label='Validation Loss', linewidth=2, markersize=6)
        axes[1].set_title('Model Loss', fontsize=14, fontweight='bold')
        axes[1].set_xlabel('Epoch', fontsize=12)
        axes[1].set_ylabel('Loss', fontsize=12)
        axes[1].legend(fontsize=11)
        axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save figure
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        logger.info(f"Training curves saved to: {save_path}")
        
        # Display figure
        plt.show()
        
        return fig
    except Exception as e:
        logger.error(f"Could not plot training curves: {e}")
        return None

# Enable mixed precision when a GPU is available to speed up training
try:
    # Defer importing TensorFlow mixed precision until after `tf` was imported above
    gpus = None
    try:
        gpus = tf.config.list_physical_devices('GPU')
    except Exception:
        gpus = []
    if gpus:
        try:
            from tensorflow.keras import mixed_precision
            mixed_precision.set_global_policy('mixed_float16')
            logger.info(f"GPU detected ({len(gpus)}), enabled mixed precision: {mixed_precision.global_policy().name}")
        except Exception as e:
            logger.warning(f"Could not enable mixed precision: {e}")
    else:
        logger.info("No GPU detected — mixed precision not enabled")
except Exception:
    # Keep execution robust in environments where tf isn't fully available yet
    pass


class EpochLogger(keras.callbacks.Callback):
    """Callback that logs explicit epoch/validation start and end events."""
    def on_epoch_begin(self, epoch, logs=None):
        logger.info(f"Epoch {epoch+1} start")

    def on_test_begin(self, logs=None):
        logger.info("Validation start")

    def on_test_end(self, logs=None):
        logger.info("Validation end")

    def on_epoch_end(self, epoch, logs=None):
        # logs may be None in some versions; guard and print succinct summary
        if logs is None:
            logger.info(f"Epoch {epoch+1} end")
        else:
            summary = ', '.join([f"{k}={v:.4f}" for k, v in logs.items() if isinstance(v, (int, float))])
            logger.info(f"Epoch {epoch+1} end: {summary}")
        try:
            import sys
            sys.stdout.flush()
        except Exception:
            pass

class DeepfakeModelTrainer:
    """
    Train EfficientNet model for deepfake detection
    """
    
    def __init__(self, dataset_path, model_path='efficientnet_model.h5', max_samples_per_class=None):
        """
        Initialize trainer
        
        Args:
            dataset_path: Path to dataset folder with Train/Validation/Test subfolders
            model_path: Path to save trained model
            max_samples_per_class: Maximum number of samples to use per class (Real/Fake)
        """
        self.dataset_path = dataset_path
        # Use absolute path for model
        if os.path.isabs(model_path):
            self.model_path = model_path
        else:
            self.model_path = os.path.abspath(model_path)
        self.input_size = 224
        self.batch_size = 32
        self.epochs = 20
        self.max_samples_per_class = max_samples_per_class
        # Number of base model layers to unfreeze for fine-tuning
        self.unfreeze_last_n = 20
        self.model = None
        logger.info(f"Model will be saved to: {self.model_path}")
        logger.info(f"Max samples per class: {self.max_samples_per_class}")
        
    def build_model(self):
        """Build EfficientNet model for binary classification"""
        try:
            # Load pre-trained EfficientNetB0
            base_model = EfficientNetB0(
                input_shape=(self.input_size, self.input_size, 3),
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
                layers.Dense(1, activation='sigmoid', dtype='float32')  # Binary classification (output in float32 for stable loss/metrics)
            ])
            
            # Compile model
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
    
    def load_pretrained_model(self):
        """Load pre-trained model and prepare for fine-tuning"""
        try:
            if os.path.exists(self.model_path):
                logger.info(f"Loading pre-trained model from: {self.model_path}")
                self.model = keras.models.load_model(self.model_path)
                # Fine-tune: unfreeze last N layers of the base model while keeping BatchNorm frozen
                logger.info(f"Fine-tuning mode: unfreezing last {self.unfreeze_last_n} layers of base model")

                # Try to find a base model inside the loaded model (common for Functional/Sequential wrappers)
                base = None
                for layer in self.model.layers:
                    if hasattr(layer, 'layers') and len(layer.layers) > 0:
                        if any('block' in sub.name for sub in layer.layers):
                            base = layer
                            break
                if base is None:
                    base = self.model.layers[0]

                # Freeze all base layers, then unfreeze last N
                for l in base.layers:
                    l.trainable = False
                total = len(base.layers)
                unfreeze_from = max(0, total - int(self.unfreeze_last_n))
                for l in base.layers[unfreeze_from:]:
                    l.trainable = True

                # Keep BatchNormalization layers frozen to avoid training instability
                def freeze_batchnorms(module):
                    for layer in getattr(module, 'layers', []):
                        if isinstance(layer, keras.layers.BatchNormalization):
                            layer.trainable = False
                        if hasattr(layer, 'layers') and len(layer.layers) > 0:
                            freeze_batchnorms(layer)

                freeze_batchnorms(self.model)

                # Recompile with lower learning rate for fine-tuning
                self.model.compile(
                    optimizer=keras.optimizers.Adam(learning_rate=1e-5),
                    loss='binary_crossentropy',
                    metrics=['accuracy', keras.metrics.Precision(), keras.metrics.Recall()]
                )

                logger.info("Model loaded and compiled for fine-tuning")
                return self.model
            else:
                logger.info("Pre-trained model not found, building new model")
                # Build new model and, if requested, prepare it for fine-tuning
                model = self.build_model()

                # If user requested unfreezing last-N layers for fine-tuning, apply it
                if getattr(self, 'unfreeze_last_n', 0) and int(self.unfreeze_last_n) > 0:
                    logger.info(f"Preparing fresh model for fine-tuning: unfreezing last {self.unfreeze_last_n} base layers")
                    # Try to find base model inside the built model
                    base = None
                    for layer in model.layers:
                        if hasattr(layer, 'layers') and len(layer.layers) > 0:
                            if any('block' in sub.name for sub in layer.layers):
                                base = layer
                                break
                    if base is None:
                        base = model.layers[0]

                    # Freeze all then unfreeze last N
                    for l in base.layers:
                        l.trainable = False
                    total = len(base.layers)
                    unfreeze_from = max(0, total - int(self.unfreeze_last_n))
                    for l in base.layers[unfreeze_from:]:
                        l.trainable = True

                    # Keep BatchNormalization layers frozen
                    def freeze_batchnorms(module):
                        for layer in getattr(module, 'layers', []):
                            if isinstance(layer, keras.layers.BatchNormalization):
                                layer.trainable = False
                            if hasattr(layer, 'layers') and len(layer.layers) > 0:
                                freeze_batchnorms(layer)

                    freeze_batchnorms(model)

                    # Recompile with a lower LR for fine-tuning
                    model.compile(
                        optimizer=keras.optimizers.Adam(learning_rate=1e-5),
                        loss='binary_crossentropy',
                        metrics=['accuracy', keras.metrics.Precision(), keras.metrics.Recall()]
                    )

                self.model = model
                return model
        
        except Exception as e:
            logger.error(f"Failed to load pre-trained model: {e}")
            logger.info("Building new model instead")
            return self.build_model()
    
    def create_data_generators(self):
        """Create data augmentation generators"""
        # Use EfficientNet preprocessing to match pretrained weights' expected input
        try:
            from tensorflow.keras.applications.efficientnet import preprocess_input
        except Exception:
            # fallback import path
            from keras.applications.efficientnet import preprocess_input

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
    
    def check_and_limit_dataset(self, dataset_path):
        """
        Check dataset size and log information about limiting
        
        Args:
            dataset_path: Path to dataset folder
        """
        for split in ['Train', 'Validation', 'Test']:
            split_path = os.path.join(dataset_path, split)
            if os.path.exists(split_path):
                real_path = os.path.join(split_path, 'Real')
                fake_path = os.path.join(split_path, 'Fake')
                
                real_count = len([f for f in os.listdir(real_path)]) if os.path.exists(real_path) else 0
                fake_count = len([f for f in os.listdir(fake_path)]) if os.path.exists(fake_path) else 0
                
                logger.info(f"{split} Set: Real={real_count}, Fake={fake_count} (limit: {self.max_samples_per_class} each)")
                
                if self.max_samples_per_class is not None:
                    if real_count > self.max_samples_per_class:
                        logger.warning(f"  ⚠️ Real images ({real_count}) exceed limit ({self.max_samples_per_class})")
                    if fake_count > self.max_samples_per_class:
                        logger.warning(f"  ⚠️ Fake images ({fake_count}) exceed limit ({self.max_samples_per_class})")
                # Only compare counts to max_samples_per_class when it's set (not None)
                # (previous code assumed numeric value; guard against None)
    
    def load_datasets(self, train_datagen, val_test_datagen):
        """Load train, validation, and test datasets using flow_from_directory"""
        try:
            train_path = os.path.join(self.dataset_path, 'Train')
            val_path = os.path.join(self.dataset_path, 'Validation')
            test_path = os.path.join(self.dataset_path, 'Test')
            
            # Use flow_from_directory for efficient loading (no temporary directory needed)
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
            
            # Log actual sample counts
            train_samples = train_generator.samples
            val_samples = val_generator.samples
            test_samples = test_generator.samples
            
            logger.info(f"Training samples: {train_samples}")
            logger.info(f"Validation samples: {val_samples}")
            logger.info(f"Test samples: {test_samples}")
            
            return train_generator, val_generator, test_generator
        
        except Exception as e:
            logger.error(f"Failed to load datasets: {e}")
            raise
    
    def train(self):
        """Train or fine-tune the model"""
        try:
            # Check dataset size
            logger.info("=" * 60)
            logger.info("DATASET INFORMATION")
            logger.info("=" * 60)
            self.check_and_limit_dataset(self.dataset_path)
            logger.info("=" * 60)
            
            # Load pre-trained model or build new one
            self.load_pretrained_model()
            
            # Create data generators
            train_datagen, val_test_datagen = self.create_data_generators()

            # Load datasets
            train_gen, val_gen, test_gen = self.load_datasets(train_datagen, val_test_datagen)

            # Define callbacks
            callbacks = [
                EpochLogger(),
                # Disabled EarlyStopping to allow all epochs to train
                # keras.callbacks.EarlyStopping(
                #     monitor='val_loss',
                #     patience=5,
                #     restore_best_weights=True
                # ),
                keras.callbacks.ReduceLROnPlateau(
                    monitor='val_loss',
                    factor=0.5,
                    patience=3,
                    min_lr=1e-7
                ),
                keras.callbacks.ModelCheckpoint(
                    self.model_path,
                    monitor='val_accuracy',
                    save_best_only=True
                )
            ]
            
            # Train model
            logger.info("Starting training...")
            history = self.model.fit(
                train_gen,
                validation_data=val_gen,
                epochs=self.epochs,
                callbacks=callbacks
            )
            
            # Plot training curves
            logger.info("=" * 60)
            logger.info("PLOTTING TRAINING CURVES")
            logger.info("=" * 60)
            plot_training_curves(history, save_path='training_curves.png')
            save_training_history(history, history_path='training_history.json')
            
            # Evaluate on test set
            logger.info("=" * 60)
            logger.info("EVALUATING ON TEST SET")
            logger.info("=" * 60)
            test_loss, test_accuracy, test_precision, test_recall = self.model.evaluate(test_gen)
            
            logger.info(f"Test Accuracy: {test_accuracy:.4f}")
            logger.info(f"Test Precision: {test_precision:.4f}")
            logger.info(f"Test Recall: {test_recall:.4f}")
            
            # Save final model
            logger.info(f"Saving model to: {self.model_path}")
            self.model.save(self.model_path)
            
            # Verify model was saved
            if os.path.exists(self.model_path):
                file_size = os.path.getsize(self.model_path) / (1024 * 1024)  # Convert to MB
                logger.info(f"SUCCESS: Model saved successfully!")
                logger.info(f"File: {self.model_path}")
                logger.info(f"Size: {file_size:.2f} MB")
            else:
                logger.error(f"ERROR: Model file not found after saving!")
                logger.error(f"Expected location: {self.model_path}")
            
            # Cleanup any temporary subset dataset we created
            try:
                if hasattr(self, '_temp_dataset_dir') and self._temp_dataset_dir:
                    shutil.rmtree(self._temp_dataset_dir, ignore_errors=True)
                    logger.info(f"Removed temporary dataset dir: {self._temp_dataset_dir}")
            except Exception:
                logger.warning("Failed to remove temporary dataset dir")

            return history
        
        except Exception as e:
            logger.error(f"Training failed: {e}")
            raise

if __name__ == '__main__':
    # Set dataset path relative to current working directory
    # Supports running from any directory: e.g., python deepfake_detector/models/train.py
    dataset_path = os.path.join(os.getcwd(), 'Dataset')
    
    if not os.path.exists(dataset_path):
        logger.error(f"Dataset path not found: {dataset_path}")
        logger.error(f"Current directory: {os.getcwd()}")
        logger.error(f"Looking for: {os.path.abspath(dataset_path)}")
        logger.error("Please ensure Dataset folder structure exists")
        exit(1)
    
    # Optional: Set max samples per class
    # Option 1: Use percentage of training data
    # Set TRAIN_PERCENTAGE to 50 to use all training data (no limit)
    TRAIN_PERCENTAGE = 99  # 50% of training data (no limit)
    
    # Option 2: Or use fixed limit per class
    # Uncomment below to use fixed limit instead (e.g., 20000 samples per class)
    # MAX_SAMPLES = 20000
    
    # Calculate MAX_SAMPLES based on percentage
    if TRAIN_PERCENTAGE and TRAIN_PERCENTAGE < 100:
        # Count training images
        train_real_path = os.path.join(dataset_path, 'Train', 'Real')
        train_fake_path = os.path.join(dataset_path, 'Train', 'Fake')
        
        real_count = len([f for f in os.listdir(train_real_path)]) if os.path.exists(train_real_path) else 0
        fake_count = len([f for f in os.listdir(train_fake_path)]) if os.path.exists(train_fake_path) else 0
        
        # Use maximum count to calculate limit
        max_count = max(real_count, fake_count)
        MAX_SAMPLES = int(max_count * (TRAIN_PERCENTAGE / 100))
        
        logger.info(f"Training data percentage: {TRAIN_PERCENTAGE}%")
        logger.info(f"Total training images found: Real={real_count}, Fake={fake_count}")
        logger.info(f"Using max {MAX_SAMPLES} samples per class")
    else:
        MAX_SAMPLES = None
        logger.info("Training with all available samples (no limit)")
#    MAX_SAMPLES = 5000  # Increased from 20 to 5000 samples per class for better training
    # Train model
    model_path = os.path.join(os.path.dirname(__file__), 'efficientnet_model.h5')
    trainer = DeepfakeModelTrainer(
        dataset_path=dataset_path,
        model_path=model_path,
        max_samples_per_class=MAX_SAMPLES
    )
    trainer.train()
