# Quick Reference - Training Commands

## 🚀 Start Training

```bash
cd deepfake_detector\models
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe train.py
```

## ⚙️ Limit Options

Default limit: **20,000 images per class**

To change, edit `train.py` line ~260:

```python
MAX_SAMPLES = 20000  # Change this number
```

**Examples:**
```python
MAX_SAMPLES = 1000      # Quick test
MAX_SAMPLES = 5000      # Fast training
MAX_SAMPLES = 10000     # Medium training
MAX_SAMPLES = 20000     # Full training (default)
MAX_SAMPLES = 999999    # Use all images
```

## 📊 What It Tracks

- Real images per class
- Fake images per class
- Training samples total
- Validation samples total
- Test samples total

## ✅ What the Script Does

1. Checks dataset size
2. Reports sample counts
3. Builds EfficientNetB0 model
4. Loads images (up to limit)
5. Trains for 20 epochs
6. Evaluates on test set
7. Saves model as `efficientnet_model.h5`

## 📝 Key Configuration

| Parameter | Value | Where |
|-----------|-------|-------|
| Input Size | 224×224 | `train.py` line 35 |
| Batch Size | 32 | `train.py` line 36 |
| Epochs | 20 | `train.py` line 37 |
| Max Samples | 20000 | `train.py` line 260 |
| Learning Rate | 1e-4 | `train.py` line 72 |

## 🔄 Training Output Files

After training completes:

- `deepfake_detector/models/efficientnet_model.h5` - Trained model (~19 MB)

## ⏱️ Typical Training Time

- **CPU (i5/i7):** 2-3 hours for 20,000 samples
- **GPU (NVIDIA):** 15-20 minutes for 20,000 samples

## 🎯 Next Steps After Training

1. Model is automatically saved
2. Start backend: `python deepfake_detector/backend/app.py`
3. Open frontend: `deepfake_detector/frontend/index.html`
4. Upload test images
5. See predictions

---

**Everything is set up and ready to train!** 🚀
