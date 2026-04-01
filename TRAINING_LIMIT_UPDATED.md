# ✅ Dataset Limit Updated - 20,000 Images Per Class

## What Changed

Your training script now limits dataset size to **20,000 images per class**:

- **Real images:** Up to 20,000
- **Fake images:** Up to 20,000
- **Total:** Up to 40,000 images max

---

## 🚀 How to Train

```bash
cd deepfake_detector\models
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe train.py
```

---

## 📊 Expected Output

When training starts, you'll see:

```
Training with max 20000 samples per class (Real/Fake)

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

Epoch 1/20...
```

---

## 🔧 How to Change the Limit

### **Option 1: Edit train.py**

Open `deepfake_detector/models/train.py` and find:

```python
MAX_SAMPLES = 20000
```

Change to desired value:

```python
MAX_SAMPLES = 5000    # For faster testing
MAX_SAMPLES = 50000   # For more data
```

### **Option 2: Via Code**

```python
trainer = DeepfakeModelTrainer(
    dataset_path='../../Dataset',
    max_samples_per_class=15000  # Custom limit
)
```

---

## ⏱️ Training Time Reference

| Samples | CPU Time | GPU Time |
|---------|----------|----------|
| 5,000 | 30 min | 3-5 min |
| 10,000 | 1 hour | 8-10 min |
| 20,000 | 2-3 hours | 15-20 min |
| 40,000 | 4-5 hours | 30-40 min |

---

## 📈 Features Added

✅ Dataset size limit (configurable)  
✅ Sample count logging  
✅ Dataset info report before training  
✅ Warning if images exceed limit  
✅ Flexible per-split configuration  

---

## 💡 Tips

- **Quick Test:** Set to 1,000-5,000 images
- **Full Training:** Increase limit or set to 999,999
- **Memory Issues:** Reduce limit to 5,000-10,000
- **Balance:** Keep Real/Fake counts equal

---

## ✨ Ready to Train!

Your training script is optimized and ready:

```bash
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe deepfake_detector/models/train.py
```

Training will use max **20,000 per class** (Real/Fake).

See [DATASET_LIMIT_CONFIG.md](e:\DOANTOTNGHIEP\DATASET_LIMIT_CONFIG.md) for detailed guide.
