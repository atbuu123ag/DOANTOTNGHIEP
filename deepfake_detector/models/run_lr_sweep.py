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


def build_finetune_model(input_size, unfreeze_n):
    base = EfficientNetB0(input_shape=(input_size, input_size, 3), weights='imagenet', include_top=False)
    total = len(base.layers)
    for i, layer in enumerate(base.layers):
        layer.trainable = (i >= total - unfreeze_n)
    # Freeze BatchNorm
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
    return model


if __name__ == '__main__':
    root = os.getcwd()
    dataset_path = os.path.join(root, 'Dataset')
    train_real = os.path.join(dataset_path, 'Train', 'Real')
    train_fake = os.path.join(dataset_path, 'Train', 'Fake')
    val_real = os.path.join(dataset_path, 'Validation', 'Real')
    val_fake = os.path.join(dataset_path, 'Validation', 'Fake')

    for p in [train_real, train_fake, val_real, val_fake]:
        if not os.path.exists(p):
            logger.error('Required dataset subfolder missing: %s', p)
            raise SystemExit(1)

    n_train = 16
    n_val = 16
    input_size = 128

    logger.info('Loading train and validation images...')
    X_train = np.vstack([load_n_images_from_dir(train_real, n_train, input_size),
                         load_n_images_from_dir(train_fake, n_train, input_size)])
    y_train = np.concatenate([np.zeros(n_train, dtype=np.float32), np.ones(n_train, dtype=np.float32)])

    X_val = np.vstack([load_n_images_from_dir(val_real, n_val, input_size),
                       load_n_images_from_dir(val_fake, n_val, input_size)])
    y_val = np.concatenate([np.zeros(n_val, dtype=np.float32), np.ones(n_val, dtype=np.float32)])

    # Shuffle training
    idx = np.arange(len(y_train))
    np.random.shuffle(idx)
    X_train = X_train[idx]
    y_train = y_train[idx]

    # Preprocess
    Xp_train = preprocess_input(X_train.copy())
    Xp_val = preprocess_input(X_val.copy())

    lrs = [1e-5, 5e-5, 1e-4]
    unfreeze_n = 20
    epochs = 50
    batch_size = 8

    results = []
    for lr in lrs:
        logger.info('Starting experiment lr=%g', lr)
        model = build_finetune_model(input_size, unfreeze_n)
        model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=lr),
                      loss='binary_crossentropy',
                      metrics=['accuracy', tf.keras.metrics.Precision(), tf.keras.metrics.Recall()])
        history = model.fit(Xp_train, y_train, epochs=epochs, batch_size=batch_size, verbose=1,
                            validation_data=(Xp_val, y_val))
        val_loss, val_acc, val_prec, val_rec = model.evaluate(Xp_val, y_val, verbose=0)
        logger.info('LR=%g -> val_loss=%.4f val_acc=%.4f val_prec=%.4f val_rec=%.4f', lr, val_loss, val_acc, val_prec, val_rec)
        results.append({'lr': lr, 'val_loss': val_loss, 'val_acc': val_acc, 'val_prec': val_prec, 'val_rec': val_rec})
        try:
            fname = f'temp_lr_{int(lr*1e6)}.h5'
            model.save(fname)
            logger.info('Saved model %s', fname)
        except Exception as e:
            logger.warning('Could not save model: %s', e)

    logger.info('LR sweep complete. Summary:')
    for r in results:
        logger.info(r)
