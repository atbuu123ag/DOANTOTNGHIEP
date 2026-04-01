# Visualization Guide - Deepfake Detection Training Curves

## Overview

After successful training, the system automatically generates and displays:
- ✅ **Accuracy Curves** (Training vs Validation)
- ✅ **Loss Curves** (Training vs Validation)
- ✅ **Training Statistics** Summary
- ✅ **Saved Figures** for later reference

---

## 📊 Automatic Visualization (Built-in)

### What Happens During Training

When you run any training script, the system automatically:

```bash
.venv/Scripts/python.exe deepfake_detector/models/train.py
```

The training process will:
1. ✅ Train the model for specified epochs
2. ✅ Plot training curves automatically
3. ✅ Save curves to `training_curves.png`
4. ✅ Save history to `training_history.json`
5. ✅ Display curves in matplotlib window

### Output Files Generated

After training completes, you'll find:

```
deepfake_detector/models/
├── training_curves.png          # Figure with accuracy and loss plots
├── training_history.json        # Raw training data (JSON format)
├── efficientnet_model.h5        # Trained model
└── other files...
```

---

## 🎨 Manual Visualization

Use the standalone visualization script to view or compare training results:

### 1️⃣ View Single Training Run

```bash
cd deepfake_detector/models
python visualize_training.py --history training_history.json
```

### 2️⃣ View with Custom Output Path

```bash
python visualize_training.py --history training_history.json --output my_curves.png
```

### 3️⃣ Compare Multiple Training Runs

```bash
python visualize_training.py --compare history1.json history2.json history3.json
```

### 4️⃣ Compare with Custom Labels

```bash
python visualize_training.py --compare history1.json history2.json \
    --labels "Model_V1" "Model_V2"
```

---

## 📈 What the Curves Show

### Accuracy Curve (Left Plot)
- **Blue line (bo-)**: Training accuracy over epochs
- **Red line (rs-)**: Validation accuracy over epochs
- ✅ **Goal**: Both lines should increase and converge
- ⚠️ **Watch for**: Gap between lines (overfitting)

### Loss Curve (Right Plot)
- **Blue line (bo-)**: Training loss over epochs
- **Red line (rs-)**: Validation loss over epochs
- ✅ **Goal**: Both lines should decrease
- ⚠️ **Watch for**: Validation loss increasing (overfitting)

---

## 🔍 Training Statistics

When using the visualization script, you'll see:

```
============================================================
TRAINING STATISTICS
============================================================
Training Accuracy:
  Initial: 0.5200
  Final:   0.9850
  Best:    0.9850
  Improvement: 0.4650

Validation Accuracy:
  Initial: 0.5100
  Final:   0.9800
  Best:    0.9850
  Best Epoch: 15

Validation Loss:
  Initial: 0.6931
  Final:   0.0450
  Best (Min): 0.0200
  Best Epoch: 18
============================================================
```

---

## 📁 Training History JSON Format

The `training_history.json` file contains:

```json
{
    "accuracy": [0.52, 0.60, 0.68, ..., 0.98],
    "val_accuracy": [0.51, 0.59, 0.67, ..., 0.97],
    "loss": [0.693, 0.655, 0.620, ..., 0.045],
    "val_loss": [0.694, 0.660, 0.625, ..., 0.050],
    "precision": [...],
    "val_precision": [...],
    "recall": [...],
    "val_recall": [...]
}
```

---

## 🚀 Example Workflow

### Step 1: Train Model
```bash
cd deepfake_detector/models
python train.py
# ✅ Automatically shows curves and saves files
```

### Step 2: Review Results
- View the displayed matplotlib window
- Check `training_curves.png` in file explorer
- Review statistics in console output

### Step 3: Compare with Previous Runs (Optional)
```bash
# Compare current run with previous runs
python visualize_training.py --compare \
    training_history.json \
    old_history.json \
    --labels "Current" "Previous"
```

---

## 🎯 Interpreting Results

### ✅ Good Training Indicators
- Accuracy increases smoothly over epochs
- Validation accuracy closely follows training accuracy
- Loss decreases and stabilizes
- No large gaps between training and validation curves
- Final validation accuracy > 90%

### ⚠️ Potential Issues

| Issue | Indicator | Solution |
|-------|-----------|----------|
| **Overfitting** | Large gap between train/val accuracy | Increase dropout, add regularization |
| **Underfitting** | Both accuracies plateau too low | Use more epochs, larger model |
| **Unstable Training** | Noisy, erratic curves | Reduce learning rate |
| **Early Convergence** | Stops improving after few epochs | Increase epochs, adjust learning rate |

---

## 🛠️ Tips & Tricks

### Customize Visualization Colors/Styles
Edit `visualize_training.py` to modify:
- Line colors
- Marker styles
- Figure size
- Font sizes

### Save High-Quality Figures
The script saves at 150 DPI by default. Increase in code:
```python
plt.savefig(save_path, dpi=300, bbox_inches='tight')  # 300 DPI
```

### Export Data for External Analysis
The JSON file can be used with any data analysis tool:
```python
import json
import pandas as pd

with open('training_history.json', 'r') as f:
    data = json.load(f)

df = pd.DataFrame(data)
# Use pandas for further analysis
```

---

## ❓ FAQ

**Q: Where are the curves saved?**
A: In the same directory where you run training (usually `deepfake_detector/models/`)

**Q: Can I view old training curves?**
A: Yes! Keep `training_history.json` and use `visualize_training.py --history <path>`

**Q: How do I compare models?**
A: Save multiple `training_history.json` files and use the `--compare` flag

**Q: Why is the validation accuracy jittery?**
A: Normal if batch size is small or dataset is imbalanced. Smooth out by averaging.

---

## 📝 Notes

- Curves display automatically during training
- All data is saved for later visualization
- Works with single GPU, CPU, or multi-GPU setups
- Compatible with all training scripts (train.py, run_trainer_finetune.py, etc.)

---

**Last Updated:** April 2026  
**Status:** ✅ Ready to use
