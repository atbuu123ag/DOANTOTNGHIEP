import os
import sys
import logging
sys.path.insert(0, os.getcwd())
import types
sys.modules.setdefault('sklearn', types.ModuleType('sklearn'))
sys.modules.setdefault('sklearn.metrics', types.ModuleType('sklearn.metrics'))
setattr(sys.modules['sklearn.metrics'], 'classification_report', lambda *a, **k: None)
setattr(sys.modules['sklearn.metrics'], 'confusion_matrix', lambda *a, **k: None)

from deepfake_detector.models.train import DeepfakeModelTrainer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

if __name__ == '__main__':
    dataset_path = os.path.join(os.getcwd(), 'Dataset')
    trainer = DeepfakeModelTrainer(dataset_path=dataset_path, model_path='efficientnet_full.h5', max_samples_per_class=None)
    trainer.unfreeze_last_n = 20
    trainer.epochs = 20
    trainer.batch_size = 32
    trainer.input_size = 224
    logger.info('Starting full dataset training (this may take a long time).')
    trainer.train()
    logger.info('Full training finished')
