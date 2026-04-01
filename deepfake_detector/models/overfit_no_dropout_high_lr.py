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
    from tensorflow.keras.applications import EfficientNetB0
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


def build_model(input_size, dropout1=0.0, dropout2=0.0, lr=1e-3):
    base = EfficientNetB0(input_shape=(input_size, input_size, 3), weights='imagenet', include_top=False)
    base.trainable = False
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
    X_real = load_n_images_from_dir(train_real, n_per_class, 224)
    X_fake = load_n_images_from_dir(train_fake, n_per_class, 224)
    y_real = np.zeros(n_per_class, dtype=np.float32)
    y_fake = np.ones(n_per_class, dtype=np.float32)
    X = np.vstack([X_real, X_fake])
    y = np.concatenate([y_real, y_fake])
    idx = np.arange(len(y))
    np.random.shuffle(idx)
    X = X[idx]
    y = y[idx]

    model = build_model(224, dropout1=0.0, dropout2=0.0, lr=1e-3)
    epochs = 200
    batch_size = 8

    logger.info('Starting focused overfit: no dropout, lr=1e-3, epochs=200')
    history = model.fit(X, y, epochs=epochs, batch_size=batch_size, verbose=1)
    loss, acc, prec, rec = model.evaluate(X, y, verbose=0)
    logger.info(f'Focused Overfit -> loss={loss:.4f}, accuracy={acc:.4f}, precision={prec:.4f}, recall={rec:.4f}')
    preds = model.predict(X)
    logger.info('Sample predictions (first 16):')
    logger.info(np.round(preds.flatten()[:16], 4))
    try:
        model.save('temp_overfit_no_dropout_high_lr.h5')
        logger.info('Saved temp_overfit_no_dropout_high_lr.h5')
    except Exception as e:
        logger.warning(f'Could not save model: {e}')
