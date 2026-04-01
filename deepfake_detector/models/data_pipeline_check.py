import os
import sys
import logging
import numpy as np

# Ensure repo root is importable
sys.path.insert(0, os.getcwd())

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    import tensorflow as tf
    from tensorflow.keras.preprocessing.image import load_img, img_to_array
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
except Exception:
    from keras.preprocessing.image import load_img, img_to_array
    from keras.preprocessing.image import ImageDataGenerator


def main():
    dataset_path = os.path.join(os.getcwd(), 'Dataset')
    train_path = os.path.join(dataset_path, 'Train')

    if not os.path.exists(train_path):
        logger.error(f"Train path not found: {train_path}")
        return

    classes = {'Real': 0, 'Fake': 1}

    # Count files per class
    for cls in ['Real', 'Fake']:
        p = os.path.join(train_path, cls)
        n = len([f for f in os.listdir(p) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]) if os.path.exists(p) else 0
        logger.info(f"Train/{cls}: {n} images")

    # Create ImageDataGenerator with only rescale (to match train.py)
    datagen = ImageDataGenerator(rescale=1.0/255.0)
    gen = datagen.flow_from_directory(
        train_path,
        target_size=(224, 224),
        batch_size=8,
        class_mode='binary',
        classes=classes,
        shuffle=False
    )

    logger.info(f"Generator samples: {gen.samples}")
    logger.info(f"Class indices: {gen.class_indices}")
    logger.info(f"First 10 filenames (relative): {gen.filenames[:10]}")
    logger.info(f"First 10 classes array: {gen.classes[:10]}")

    # Fetch one batch
    x_batch, y_batch = next(gen)
    logger.info(f"Batch shapes: x={x_batch.shape}, y={y_batch.shape}, dtype={x_batch.dtype}")
    logger.info(f"Batch y: {y_batch}")

    # Compare generator images to direct load for first batch filenames
    discrepancies = []
    for i in range(x_batch.shape[0]):
        relfname = gen.filenames[i]
        fname = os.path.join(train_path, relfname)
        try:
            arr = img_to_array(load_img(fname, target_size=(224, 224)))
        except Exception as e:
            logger.warning(f"Could not load file {fname}: {e}")
            continue
        arr_scaled = arr / 255.0
        gen_img = x_batch[i]
        # Compute max absolute diff
        maxdiff = float(np.max(np.abs(arr_scaled - gen_img)))
        mean_direct = float(np.mean(arr_scaled))
        mean_gen = float(np.mean(gen_img))
        discrepancies.append((relfname, maxdiff, mean_direct, mean_gen))

    for fn, md, mdirect, mgen in discrepancies[:10]:
        logger.info(f"File: {fn} | maxdiff={md:.6f} | mean_direct={mdirect:.6f} | mean_gen={mgen:.6f}")

    # Verify labels by folder name
    label_mismatch = []
    for i, relfname in enumerate(gen.filenames[:50]):
        folder = relfname.split(os.path.sep)[0]
        expected = classes.get(folder, None)
        actual = int(gen.classes[i])
        if expected is None:
            logger.warning(f"Unknown folder in filename: {relfname}")
        if expected != actual:
            label_mismatch.append((relfname, folder, expected, actual))

    if label_mismatch:
        logger.error(f"Found {len(label_mismatch)} label mismatches (showing up to 10): {label_mismatch[:10]}")
    else:
        logger.info("No label mismatches found in first 50 samples.")

    # Quick check: sample pixel ranges and types
    logger.info(f"Generator pixel min/max across batch: {x_batch.min():.6f}/{x_batch.max():.6f}")
    logger.info(f"Generator pixel mean across batch: {x_batch.mean():.6f}")

    logger.info('Pipeline check complete.')


if __name__ == '__main__':
    main()
