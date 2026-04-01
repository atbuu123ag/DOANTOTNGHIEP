#!/bin/bash
set -e

echo "=== WSL2 GPU Setup for Deepfake Detection ==="

# 1. Update system
echo "[1/8] Updating system..."
sudo apt update && sudo apt upgrade -y

# 2. Install build tools
echo "[2/8] Installing build tools..."
sudo apt install -y build-essential curl wget git python3.10 python3.10-venv python3.10-dev

# 3. Install NVIDIA GPU support
echo "[3/8] Setting up NVIDIA CUDA Toolkit..."
sudo apt-key adv --fetch-keys https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/3bf863cc.pub
sudo add-apt-repository -y "deb https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/ /"
sudo apt update
sudo apt install -y cuda-toolkit-12-4

# 4. Install cuDNN
echo "[4/8] Installing cuDNN..."
sudo apt install -y cudnn9-cuda-12

# 5. Create Python venv
echo "[5/8] Creating Python virtual environment..."
cd /mnt/e/DOANTOTNGHIEP
python3.10 -m venv wsl2_venv
source wsl2_venv/bin/activate

# 6. Install Python packages
echo "[6/8] Installing TensorFlow GPU and dependencies..."
pip install --upgrade pip setuptools wheel
pip install tensorflow[and-cuda]==2.16.1 numpy scipy scikit-image scikit-learn matplotlib

# 7. Verify GPU detection
echo "[7/8] Verifying GPU detection..."
python3 << 'EOF'
import tensorflow as tf
print("\n=== TensorFlow GPU Verification ===")
print(f"TensorFlow Version: {tf.__version__}")
print(f"Built with CUDA: {tf.test.is_built_with_cuda()}")
gpus = tf.config.list_physical_devices('GPU')
print(f"GPUs detected: {len(gpus)}")
if gpus:
    for gpu in gpus:
        print(f"  - {gpu}")
else:
    print("  WARNING: No GPU detected. Check NVIDIA driver.")
EOF

echo "[8/8] Setup complete!"
echo ""
echo "=== Next Steps ==="
echo "1. Activate venv: source /mnt/e/DOANTOTNGHIEP/wsl2_venv/bin/activate"
echo "2. Run training: python /mnt/e/DOANTOTNGHIEP/deepfake_detector/models/run_full_train.py"
