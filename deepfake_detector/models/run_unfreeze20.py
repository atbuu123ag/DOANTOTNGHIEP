import os
import logging
import numpy as np
import sys

import tensorflow as tf
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras import layers, models
from tensorflow.keras.applications import EfficientNetB0
from tensorflow.keras.applications.efficientnet import preprocess_input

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
        arr = img_to_array(img)  # keep 0-255 range
        arrs.append(arr)
    return np.array(arrs, dtype=np.float32)


if __name__ == '__main__':
    root = os.getcwd()
    dataset_path = os.path.join(root, 'Dataset')
    train_real = os.path.join(dataset_path, 'Train', 'Real')
    train_fake = os.path.join(dataset_path, 'Train', 'Fake')

    if not (os.path.exists(train_real) and os.path.exists(train_fake)):
        logger.error('Train/Real or Train/Fake not found under Dataset. Aborting.')
        raise SystemExit(1)

    n_per_class = 16
    logger.info(f'Loading {n_per_class} images per class (total {n_per_class*2})')

    # Use same input size as trainer default (128) if available, else 128
    input_size = 128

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

    # Preprocess using EfficientNet's preprocess_input (expects 0-255)
    Xp = preprocess_input(X.copy())

    # Build model with unfreeze-last-20 and freeze BatchNorm layers
    unfreeze_n = 20
    base = EfficientNetB0(input_shape=(input_size, input_size, 3), weights='imagenet', include_top=False)

    # Freeze all then selectively unfreeze last N
    total = len(base.layers)
    for i, layer in enumerate(base.layers):
        layer.trainable = (i >= total - unfreeze_n)

    # Ensure BatchNormalization layers are not trainable
    for layer in base.layers:
        if isinstance(layer, tf.keras.layers.BatchNormalization):
            layer.trainable = False

    inputs = layers.Input(shape=(input_size, input_size, 3))
    x = base(inputs, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dense(512, activation='relu')(x)
    x = layers.Dropout(0.5)(x)
    x = layers.Dense(256, activation='relu')(x)
    x = layers.Dropout(0.3)(x)
    outputs = layers.Dense(1, activation='sigmoid')(x)
    model = models.Model(inputs, outputs)

    model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=1e-5),
                  loss='binary_crossentropy',
                  metrics=['accuracy', tf.keras.metrics.Precision(), tf.keras.metrics.Recall()])

    model.summary(print_fn=logger.info)

    epochs = 100
    batch_size = 8

    logger.info('Starting fine-tune training: unfreeze_last_n=%d, lr=1e-5', unfreeze_n)
    history = model.fit(Xp, y, epochs=epochs, batch_size=batch_size, verbose=1)

    loss, acc, prec, rec = model.evaluate(Xp, y, verbose=0)
    logger.info(f'Final -> loss={loss:.4f}, accuracy={acc:.4f}, precision={prec:.4f}, recall={rec:.4f}')

    preds = model.predict(Xp)
    logger.info('Sample predictions (first 16):')
    logger.info(np.round(preds.flatten()[:16], 4))

    try:
        model.save('temp_unfreeze20.h5')
        logger.info('Saved temp_unfreeze20.h5')
    except Exception as e:
        logger.warning(f'Could not save model: {e}')
