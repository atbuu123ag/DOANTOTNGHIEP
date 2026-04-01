import tensorflow as tf
print('tf.__version__:', tf.__version__)
print('tf.test.is_built_with_cuda():', tf.test.is_built_with_cuda())
print('tf.config.list_physical_devices("GPU"):', tf.config.list_physical_devices('GPU'))
try:
    build_info = tf.sysconfig.get_build_info()
    print('Build info CUDA version:', build_info.get('cuda_version'))
    print('Build info cuDNN version:', build_info.get('cudnn_version'))
except Exception as e:
    print('Could not get build info:', e)

# show visible devices at runtime
from tensorflow.python.client import device_lib
print('Local devices:', device_lib.list_local_devices())
