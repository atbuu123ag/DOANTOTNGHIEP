# TensorFlow 2.20.0 GPU Setup Guide

## Current System State
- NVIDIA Driver: 572.60 ✓
- CUDA: 12.8 ✓
- cuDNN: NOT INSTALLED (this is the issue)
- TensorFlow: 2.20.0 (CPU-only build)

## Solution: Install cuDNN 8.9 for CUDA 12.x

### Step 1: Download cuDNN 8.9.1 for CUDA 12.x
**Windows Package:**
- File: `cudnn-windows-x86_64-8.9.1.23_cuda12-archive.zip`
- Download from: https://developer.nvidia.com/cudnn
  (Note: Requires free NVIDIA Developer Account login)

**Alternative (if NVIDIA download fails):**
- Mirror/Alternative: TensorFlow often auto-detects CUDA; we can try pip install tensorflow-gpu first

### Step 2: Extract & Setup cuDNN (if manually downloading)
1. Extract the ZIP to a folder (e.g., `C:\cudnn`)
2. Add to System PATH:
   - Go to System Settings > Environment Variables
   - Add: `C:\cudnn\bin` to PATH
   - Restart terminal/IDE

### Step 3: Quick Install via pip (RECOMMENDED - easier)
Run in your venv terminal:
```
pip install --upgrade tensorflow[and-cuda]
```

This will:
- Install tensorflow with CUDA support
- Auto-download compatible CUDA/cuDNN libraries
- Handle PATH setup automatically

### Step 4: Verify GPU
After installation, run:
```
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe E:/DOANTOTNGHIEP/deepfake_detector/models/check_tf_gpu.py
```

Expected output:
- `tf.test.is_built_with_cuda(): True`
- `tf.config.list_physical_devices("GPU"): [PhysicalDevice(...)]`

### Step 5: Restart Training
Once GPU is detected, re-run:
```
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe E:/DOANTOTNGHIEP/deepfake_detector/models/run_full_train.py
```

Training should now use GPU (much faster, typically 5-10x speedup for EfficientNet).

---

## Manual cuDNN Install (if pip method fails)

1. Download from: https://developer.nvidia.com/cudnn
   - Select: CUDA 12.x
   - Download: `cudnn-windows-x86_64-8.9.1.23_cuda12-archive.zip`

2. Extract to `C:\cudnn-12.8`

3. Copy files:
   ```
   copy C:\cudnn-12.8\bin\* "C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\bin\"
   copy C:\cudnn-12.8\include\* "C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\include\"
   copy C:\cudnn-12.8\lib\* "C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\lib\x64\"
   ```

4. Verify CUDA toolkit folder exists at above path, or adjust path to your CUDA installation location.

5. Re-run check_tf_gpu.py to verify detection.
