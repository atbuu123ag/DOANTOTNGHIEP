import os
import sys
import logging
import numpy as np

sys.path.insert(0, os.getcwd())

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    import tensorflow as tf
    from tensorflow.keras.preprocessing.image import load_img, img_to_array
    from tensorflow.keras import layers, models
except Exception:
    raise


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


def build_tiny_cnn(input_size, lr=1e-3):
    inputs = layers.Input(shape=(input_size, input_size, 3))
    x = layers.Conv2D(32, (3,3), activation='relu')(inputs)
    x = layers.MaxPooling2D((2,2))(x)
    x = layers.Conv2D(64, (3,3), activation='relu')(x)
    x = layers.MaxPooling2D((2,2))(x)
    x = layers.Conv2D(128, (3,3), activation='relu')(x)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dense(128, activation='relu')(x)
    outputs = layers.Dense(1, activation='sigmoid')(x)
    model = models.Model(inputs, outputs)
    model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=lr),
                  loss='binary_crossentropy',
                  metrics=['accuracy', tf.keras.metrics.Precision(), tf.keras.metrics.Recall()])
    return model


if __name__ == '__main__':
    dataset_path = os.path.join(os.getcwd(), 'Dataset')
    train_real = os.path.join(dataset_path, 'Train', 'Real')
    train_fake = os.path.join(dataset_path, 'Train', 'Fake')

    if not (os.path.exists(train_real) and os.path.exists(train_fake)):
        logger.error('Train/Real or Train/Fake not found under Dataset. Aborting.')
        raise SystemExit(1)

    n_per_class = 16
    X_real = load_n_images_from_dir(train_real, n_per_class, 128)
    X_fake = load_n_images_from_dir(train_fake, n_per_class, 128)
    y_real = np.zeros(n_per_class, dtype=np.float32)
    y_fake = np.ones(n_per_class, dtype=np.float32)
    X = np.vstack([X_real, X_fake])
    y = np.concatenate([y_real, y_fake])
    idx = np.arange(len(y))
    np.random.shuffle(idx)
    X = X[idx]
    y = y[idx]

    model = build_tiny_cnn(128, lr=1e-3)
    epochs = 200
    batch_size = 8

    logger.info('Starting tiny CNN overfit test (128x128 inputs)')
    history = model.fit(X, y, epochs=epochs, batch_size=batch_size, verbose=1)
    loss, acc, prec, rec = model.evaluate(X, y, verbose=0)
    logger.info(f'Tiny CNN Overfit -> loss={loss:.4f}, accuracy={acc:.4f}, precision={prec:.4f}, recall={rec:.4f}')
    preds = model.predict(X)
    logger.info('Sample predictions (first 16):')
    logger.info(np.round(preds.flatten()[:16], 4))
    try:
        model.save('tiny_cnn_overfit.h5')
        logger.info('Saved tiny_cnn_overfit.h5')
    except Exception as e:
        logger.warning(f'Could not save model: {e}')
