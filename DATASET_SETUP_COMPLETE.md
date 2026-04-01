# Dataset Setup - COMPLETE ✅

## Status: Dataset Folder Structure Created

All required folders have been created and verified!

---

## 📁 Folder Structure Created

```
e:\DOANTOTNGHIEP\
├── Dataset/
│   ├── Train/
│   │   ├── Real/          ← Add real images here (100+)
│   │   └── Fake/          ← Add deepfake images here (100+)
│   ├── Validation/
│   │   ├── Real/          ← Add real images here (25+)
│   │   └── Fake/          ← Add deepfake images here (25+)
│   └── Test/
│       ├── Real/          ← Add real images here (25+)
│       └── Fake/          ← Add deepfake images here (25+)
│
└── deepfake_detector/
    ├── frontend/
    ├── backend/
    └── models/
```

---

## ✅ What Was Fixed

- ✓ Created all 6 subdirectories under Dataset
- ✓ Fixed training script path from `../Dataset` to `../../Dataset`
- ✓ Verified Dataset is accessible from training script
- ✓ Script now correctly finds Dataset folder

---

## 📝 Next Steps: Add Your Images

### 1. Prepare Images
- Collect real photographs and deepfake images
- Supported formats: **JPG, PNG**
- Minimum size: **224 × 224 pixels**

### 2. Distribute Into Folders

**Training Set (60-70% of images)**
```
Dataset/Train/Real/        ← ~100+ real images
Dataset/Train/Fake/        ← ~100+ deepfake images
```

**Validation Set (15-20% of images)**
```
Dataset/Validation/Real/   ← ~25+ real images
Dataset/Validation/Fake/   ← ~25+ deepfake images
```

**Test Set (15-20% of images)**
```
Dataset/Test/Real/         ← ~25+ real images
Dataset/Test/Fake/         ← ~25+ deepfake images
```

### 3. Verify Structure
```bash
# Check if folders are ready
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe deepfake_detector/models/dataset_utils.py
```

---

## 🚀 Now You're Ready to Train!

Once you add images, run:

```bash
cd deepfake_detector\models
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe train.py
```

Or use the batch file:
```bash
train_model.bat
```

---

## 🎯 Training Timeline

| Task | Time |
|------|------|
| Model download | ~2 minutes |
| Training on CPU | 2-4 hours |
| Training on GPU | 30-60 minutes |

---

## ⚠️ Important Notes

1. **Minimum Images Required:** At least 150 images total (75 real + 75 fake)
2. **Data Quality Matters:** Good variety improves accuracy
3. **Balanced Dataset:** Equal Real/Fake images work best
4. **Before Training:** Ensure all folders have images

---

## 📊 Example File Count

For optimal training:

| Folder | Real Images | Fake Images |
|--------|------------|------------|
| Train/Real | 100 | - |
| Train/Fake | - | 100 |
| Validation/Real | 25 | - |
| Validation/Fake | - | 25 |
| Test/Real | 25 | - |
| Test/Fake | - | 25 |
| **TOTAL** | **150** | **150** |

---

## ✨ What Happens During Training

1. Model downloads EfficientNetB0 weights (~16 MB)
2. Loads images from Dataset folders
3. Trains for 20 epochs with validation
4. Saves best model as `efficientnet_model.h5`
5. Evaluates on test set
6. Displays accuracy, precision, recall

---

**Next: Add your images to the Dataset folders, then run training!**
