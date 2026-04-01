# Virtual Environment & Dependencies - Quick Reference

## ✅ Status: All Dependencies Installed

All required packages have been successfully installed in the virtual environment.

---

## 🔧 Activating Virtual Environment

### Windows
```bash
.venv\Scripts\activate
```

### Linux/macOS
```bash
source .venv/bin/activate
```

After activation, you'll see `(.venv)` in your terminal.

---

## 📦 Installed Packages

### Core ML Libraries
- **TensorFlow** 2.20.0 - Deep learning
- **Keras** 3.13.2 - Neural networks
- **scikit-learn** 1.8.0 - Machine learning utilities ✓
- **NumPy** 2.4.1 - Numerical computing
- **SciPy** 1.17.0 - Scientific computing

### Web & Image Processing
- **Flask** 3.1.2 - Web framework
- **Flask-CORS** 6.0.2 - Cross-origin support
- **Pillow** 12.1.0 - Image processing

### Utilities
- **Matplotlib** 3.10.8 - Visualization
- **Requests** 2.32.5 - HTTP library
- **h5py** 3.15.1 - HDF5 support

---

## 🔍 Verifying sklearn Installation

### Check sklearn version
```bash
python -c "import sklearn; print('sklearn version:', sklearn.__version__)"
```

Expected output:
```
sklearn version: 1.8.0
```

### Check sklearn metrics
```bash
python -c "from sklearn.metrics import classification_report, confusion_matrix; print('sklearn.metrics OK')"
```

---

## ❌ Fixing Common Issues

### Error: "No module named 'sklearn'"

**Problem:** Using wrong Python interpreter

**Solution 1:** Activate venv first
```bash
# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate

# Then run your script
python train.py
```

**Solution 2:** Use full path to venv Python
```bash
# Windows
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe train.py

# Linux/macOS
./venv/bin/python train.py
```

**Solution 3:** Reinstall sklearn
```bash
pip install --upgrade scikit-learn
```

---

## 🚀 Running Training & Backend

### With venv activated:
```bash
# Train model
python deepfake_detector/models/train.py

# Start backend
python deepfake_detector/backend/app.py

# Run tests
python deepfake_detector/backend/test_api.py
```

### Without venv activated (use full path):
```bash
# Train model
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe deepfake_detector/models/train.py

# Start backend
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe deepfake_detector/backend/app.py
```

---

## 📋 Complete Dependencies List

**50+ packages installed including:**

```
tensorflow==2.20.0
keras==3.13.2
flask==3.1.2
flask-cors==6.0.2
pillow==12.1.0
numpy==2.4.1
scikit-learn==1.8.0 ✓
scipy==1.17.0
matplotlib==3.10.8
h5py==3.15.1
requests==2.32.5
tensorboard==2.20.0
```

Plus all dependencies for the above packages.

---

## 💡 Pro Tips

### 1. Check if venv is activated
```bash
# You'll see (.venv) prefix if activated
(.venv) PS E:\DOANTOTNGHIEP>
```

### 2. List all installed packages
```bash
pip list
```

### 3. Check venv Python path
```bash
which python  # Linux/macOS
where python  # Windows
```

### 4. Update pip
```bash
python -m pip install --upgrade pip
```

### 5. Deactivate venv (when needed)
```bash
deactivate
```

---

## 🎯 Next Steps

1. **Prepare Dataset** - Copy images to `Dataset/Train/Real`, `Dataset/Train/Fake`, etc.

2. **Train Model**
   ```bash
   python deepfake_detector/models/train.py
   ```

3. **Start Backend**
   ```bash
   python deepfake_detector/backend/app.py
   ```

4. **Open Frontend**
   - Open `deepfake_detector/frontend/index.html` in browser

5. **Test System**
   ```bash
   python deepfake_detector/backend/test_api.py
   ```

---

## ✨ Verified Working

All imports tested and verified:
- ✓ sklearn 1.8.0
- ✓ tensorflow 2.20.0
- ✓ keras 3.13.2
- ✓ flask 3.1.2
- ✓ numpy 2.4.1
- ✓ pillow 12.1.0
- ✓ matplotlib 3.10.8

System is ready for development!
