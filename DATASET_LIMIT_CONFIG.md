# Dataset Limit Configuration - 20,000 Images Per Class

## ✅ Changes Made

The training script has been updated to support limiting dataset size:

**Feature:** Maximum 20,000 images per class (Real/Fake)  
**Location:** `deepfake_detector/models/train.py`  
**Status:** ✅ Enabled by default

---

## 📊 How It Works

### **Dataset Size Limit**

```
Maximum per class: 20,000 images
- Real images: Up to 20,000
- Fake images: Up to 20,000

Total maximum: 40,000 images (20k Real + 20k Fake)
```

### **Applied to All Splits**

- ✅ Training set
- ✅ Validation set
- ✅ Test set

Each split will report how many images it's using.

---

## 🚀 How to Run

### **Default (20,000 per class)**

```bash
cd deepfake_detector\models
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe train.py
```

### **Custom Limit**

Edit `train.py` and change this line:

```python
MAX_SAMPLES = 20000  # Change this value
```

**Examples:**

```python
MAX_SAMPLES = 5000    # Limit to 5,000 per class
MAX_SAMPLES = 10000   # Limit to 10,000 per class
MAX_SAMPLES = 50000   # Limit to 50,000 per class
```

---

## 📋 Output During Training

When training starts, you'll see:

```
============================================================
DATASET INFORMATION
============================================================
Train Set: Real=20000, Fake=20000 (limit: 20000 each)
Validation Set: Real=5000, Fake=5000 (limit: 20000 each)
Test Set: Real=5000, Fake=5000 (limit: 20000 each)
============================================================

Training samples: 40000
Validation samples: 10000
Test samples: 10000

Starting training...
```

---

## ⚙️ Configuration Options

### **Option 1: Change Default in Script**

Edit `train.py`:

```python
if __name__ == '__main__':
    MAX_SAMPLES = 10000  # Change default limit
    
    trainer = DeepfakeModelTrainer(
        dataset_path=dataset_path,
        max_samples_per_class=MAX_SAMPLES
    )
```

### **Option 2: Pass via Constructor**

```python
# Use custom limit
trainer = DeepfakeModelTrainer(
    dataset_path='../../Dataset',
    max_samples_per_class=15000  # Custom limit
)
```

---

## 📈 Benefits

| Benefit | Details |
|---------|---------|
| **Faster Training** | Reduces training time |
| **Memory Efficient** | Uses less RAM |
| **Flexible** | Easy to adjust limit |
| **Fair Comparison** | Control dataset size for experiments |
| **Testing** | Quick tests with smaller datasets |

---

## ⏱️ Training Time Estimates

| Dataset Size | CPU Time | GPU Time |
|-------------|----------|----------|
| 5,000 images | 30 min | 3-5 min |
| 10,000 images | 1 hour | 8-10 min |
| 20,000 images | 2-3 hours | 15-20 min |
| 40,000 images | 4-5 hours | 30-40 min |

(Estimates: Intel i7 CPU, NVIDIA GPU)

---

## 🔍 Check Your Dataset Size

Before training, check how many images you have:

```bash
# Windows PowerShell
cd e:\DOANTOTNGHIEP\Dataset\Train\Real
(Get-ChildItem).Count  # Count files

cd ..\Fake
(Get-ChildItem).Count  # Count files
```

Or use Python:

```python
import os
real_count = len(os.listdir('Dataset/Train/Real'))
fake_count = len(os.listdir('Dataset/Train/Fake'))
print(f"Real: {real_count}, Fake: {fake_count}")
```

---

## ✅ Features Added

- ✓ Max samples per class limit (20,000)
- ✓ Dataset information logging
- ✓ Sample count reporting
- ✓ Warning if images exceed limit
- ✓ Configurable limit

---

## 📝 Training Script Changes

### **Before:**
```python
def __init__(self, dataset_path, model_path='efficientnet_model.h5'):
    # No limit
```

### **After:**
```python
def __init__(self, dataset_path, model_path='efficientnet_model.h5', max_samples_per_class=20000):
    # With 20,000 limit
    self.max_samples_per_class = max_samples_per_class
```

---

## 🚀 Ready to Train!

```bash
cd deepfake_detector\models
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe train.py
```

Dataset will be limited to:
- **20,000 real images**
- **20,000 fake images**
- **Per split (Train/Validation/Test)**

---

## 💡 Tips

1. **For Quick Testing:** Set limit to 1,000
2. **For Production:** Use full dataset (increase limit)
3. **For Experimentation:** Try 5,000 or 10,000
4. **Monitor Memory:** Reduce if running out of RAM

---

**Training is optimized and ready to go!** 🎯
