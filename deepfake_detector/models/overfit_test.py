import os
import logging
import numpy as np
import sys

try:
    import tensorflow as tf
    keras = tf.keras
    from tensorflow.keras.preprocessing.image import load_img, img_to_array
except Exception:
    from keras import backend as keras
    from keras.preprocessing.image import load_img, img_to_array

sys.path.insert(0, os.getcwd())
import types
# Provide a minimal dummy sklearn.metrics if scikit-learn is not installed in the environment
sys.modules.setdefault('sklearn', types.ModuleType('sklearn'))
sys.modules.setdefault('sklearn.metrics', types.ModuleType('sklearn.metrics'))
setattr(sys.modules['sklearn.metrics'], 'classification_report', lambda *a, **k: None)
setattr(sys.modules['sklearn.metrics'], 'confusion_matrix', lambda *a, **k: None)

from deepfake_detector.models.train import DeepfakeModelTrainer
from tensorflow.keras import layers, models
from tensorflow.keras.applications import EfficientNetB0

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_n_images_from_dir(dir_path, n, target_size):
    files = [f for f in os.listdir(dir_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    if len(files) < n:
        raise RuntimeError(f"Not enough images in {dir_path}: found {len(files)}, need {n}")
    files = files[:n]
    arrs = []
    for f in files:
        p = os.path.join(dir_path, f)
        img = load_img(p, target_size=(target_size, target_size))
        arr = img_to_array(img) / 255.0
        arrs.append(arr)
    return np.array(arrs)


if __name__ == '__main__':
    # Use workspace Dataset folder
    dataset_path = os.path.join(os.getcwd(), 'Dataset')
    train_real = os.path.join(dataset_path, 'Train', 'Real')
    train_fake = os.path.join(dataset_path, 'Train', 'Fake')

    if not (os.path.exists(train_real) and os.path.exists(train_fake)):
        logger.error('Train/Real or Train/Fake not found under Dataset. Aborting.')
        raise SystemExit(1)

    # Create trainer and model
    trainer = DeepfakeModelTrainer(dataset_path=dataset_path, model_path='temp_overfit.h5', max_samples_per_class=32)
    input_size = trainer.input_size

    # Number of images per class to use (total = 2 * n_per_class)
    n_per_class = 16  # total 32 images

    logger.info(f'Loading {n_per_class} images per class for overfit test (total {n_per_class*2})')
    X_real = load_n_images_from_dir(train_real, n_per_class, input_size)
    X_fake = load_n_images_from_dir(train_fake, n_per_class, input_size)

    y_real = np.zeros(n_per_class, dtype=np.float32)
    y_fake = np.ones(n_per_class, dtype=np.float32)

    X = np.vstack([X_real, X_fake])
    y = np.concatenate([y_real, y_fake])

    # Shuffle
    idx = np.arange(len(y))
    np.random.shuffle(idx)
    X = X[idx]
    y = y[idx]

    # Helper to build model with configurable dropout and unfreeze
    def build_custom_model(input_size, dropout1=0.5, dropout2=0.3, unfreeze_base_layers=0, lr=1e-4):
        base = EfficientNetB0(input_shape=(input_size, input_size, 3), weights='imagenet', include_top=False)
        # Freeze all then unfreeze last `unfreeze_base_layers` if requested
        if unfreeze_base_layers <= 0:
            base.trainable = False
        else:
            base.trainable = True
            # freeze all but last N layers
            total = len(base.layers)
            for i, layer in enumerate(base.layers):
                layer.trainable = (i >= total - unfreeze_base_layers)

        inputs = layers.Input(shape=(input_size, input_size, 3))
        x = base(inputs, training=False)
        x = layers.GlobalAveragePooling2D()(x)
        x = layers.Dense(512, activation='relu')(x)
        if dropout1 and dropout1 > 0:
            x = layers.Dropout(dropout1)(x)
        x = layers.Dense(256, activation='relu')(x)
        if dropout2 and dropout2 > 0:
            x = layers.Dropout(dropout2)(x)
        outputs = layers.Dense(1, activation='sigmoid')(x)
        model = models.Model(inputs, outputs)
        model.compile(optimizer=keras.optimizers.Adam(learning_rate=lr),
                      loss='binary_crossentropy',
                      metrics=['accuracy', keras.metrics.Precision(), keras.metrics.Recall()])
        return model

    # Experiments to run
    experiments = [
        {'name': 'baseline', 'dropout1': 0.5, 'dropout2': 0.3, 'unfreeze': 0, 'lr': 1e-4, 'epochs': 50},
        {'name': 'no_dropout', 'dropout1': 0.0, 'dropout2': 0.0, 'unfreeze': 0, 'lr': 1e-4, 'epochs': 50},
        {'name': 'unfreeze_20', 'dropout1': 0.5, 'dropout2': 0.3, 'unfreeze': 20, 'lr': 1e-4, 'epochs': 50},
        # Aggressive overfit attempt: remove dropout, raise LR, increase epochs
        {'name': 'no_dropout_high_lr', 'dropout1': 0.0, 'dropout2': 0.0, 'unfreeze': 0, 'lr': 1e-3, 'epochs': 200},
    ]
    batch_size = 8

    for exp in experiments:
        logger.info(f"\n=== Running experiment: {exp['name']} ===")
        model = build_custom_model(input_size, dropout1=exp['dropout1'], dropout2=exp['dropout2'], unfreeze_base_layers=exp['unfreeze'], lr=exp.get('lr', 1e-4))
        history = model.fit(X, y, epochs=exp.get('epochs', 50), batch_size=batch_size, verbose=1)
        loss, acc, prec, rec = model.evaluate(X, y, verbose=0)
        logger.info(f"Experiment {exp['name']} -> loss={loss:.4f}, accuracy={acc:.4f}, precision={prec:.4f}, recall={rec:.4f}")
        preds = model.predict(X)
        logger.info('Sample predictions (first 16):')
        logger.info(np.round(preds.flatten()[:16], 4))
        # save each model
        fname = f"temp_overfit_{exp['name']}.h5"
        try:
            model.save(fname)
            logger.info(f"Saved {fname}")
        except Exception as e:
            logger.warning(f'Could not save model {fname}: {e}')
