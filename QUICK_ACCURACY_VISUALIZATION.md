#!/usr/bin/env python
"""
Quick Start Guide - View Accuracy Curves After Training

This file shows practical examples of how to use the new visualization features.
"""

# =============================================================================
# EXAMPLE 1: Train and automatically view curves
# =============================================================================

"""
Step 1: Run training
    cd deepfake_detector/models
    python train.py

What happens automatically:
    ✅ Model trains for specified epochs
    ✅ Accuracy and loss curves are plotted
    ✅ Matplotlib window opens showing curves
    ✅ training_curves.png is saved to disk
    ✅ training_history.json is saved with all data
    ✅ Test metrics are printed to console
"""


# =============================================================================
# EXAMPLE 2: View curves that were already saved
# =============================================================================

"""
View previously generated curves:
    python visualize_training.py --history training_history.json

Output:
    - Matplotlib window displays curves
    - Statistics printed to console
    - Curves can be saved to custom path with --output
"""


# =============================================================================
# EXAMPLE 3: Compare multiple training runs
# =============================================================================

"""
Compare 3 different training configurations:
    python visualize_training.py --compare \
        run1_history.json \
        run2_history.json \
        run3_history.json \
        --labels "Baseline" "With_Dropout" "Fine_Tuned"

Output:
    - Side-by-side accuracy comparison
    - Validation loss comparison
    - Best metrics highlighted
    - Saved as training_comparison.png
"""


# =============================================================================
# EXAMPLE 4: Programmatic usage (in your own scripts)
# =============================================================================

"""
Use visualization functions in your own code:
"""

import sys
import os
sys.path.insert(0, os.path.join(os.getcwd(), 'deepfake_detector', 'models'))

from train import plot_training_curves, save_training_history
import tensorflow as tf

# After your model training, plot curves:
# history = model.fit(...)
# plot_training_curves(history, save_path='my_curves.png')
# save_training_history(history, history_path='my_history.json')


# =============================================================================
# EXAMPLE 5: Interpret the visualization
# =============================================================================

"""
ACCURACY CURVE (Left Plot):
┌─────────────────────────────────┐
│ Model Accuracy                  │
│ ▲                               │
│ │         Training ●  ●  ●  ● │
│ │ Acc    /              / /     │
│ │    /  /  Validation ✕ ✕ ✕  ✕ │
│ │    /                         │
│ │   /________________          │
│ └─────────────────────────────────┤
│  Epochs →                        │
└─────────────────────────────────┘

✅ GOOD: Both lines go up smoothly
✅ GOOD: Lines stay close together
⚠️  BAD: Large gap = overfitting
⚠️  BAD: Lines plateau too early

LOSS CURVE (Right Plot):
┌─────────────────────────────────┐
│ Model Loss                      │
│ ▲                               │
│ │             Training ●        │
│ │  Loss  \                     │
│ │      \  \       Validation ✕ │
│ │       \ ✕                    │
│ │        ✕_______________      │
│ │      ✕                       │
│ └─────────────────────────────────┤
│  Epochs →                        │
└─────────────────────────────────┘

✅ GOOD: Both lines go down
✅ GOOD: They converge smoothly
⚠️  BAD: Validation loss going up = overfitting
⚠️  BAD: Bouncy lines = learning rate too high
"""


# =============================================================================
# EXAMPLE 6: Export data for external analysis
# =============================================================================

"""
Use the JSON data with pandas or other tools:
"""

import json
import pandas as pd
import numpy as np

# Load training history
with open('training_history.json', 'r') as f:
    history = json.load(f)

# Convert to pandas DataFrame
df = pd.DataFrame({
    'epoch': range(1, len(history['accuracy']) + 1),
    'train_acc': history['accuracy'],
    'val_acc': history['val_accuracy'],
    'train_loss': history['loss'],
    'val_loss': history['val_loss']
})

# Print summary statistics
print(df.describe())

# Find best epoch
best_epoch = df['val_accuracy'].idxmax()
print(f"Best validation accuracy at epoch: {best_epoch + 1}")
print(f"Best validation accuracy: {df['val_accuracy'].max():.4f}")


# =============================================================================
# EXAMPLE 7: Customized visualization
# =============================================================================

"""
Create custom plots using the saved data:
"""

import matplotlib.pyplot as plt
import json

with open('training_history.json', 'r') as f:
    history = json.load(f)

# Custom plot with specific styling
fig, ax = plt.subplots(figsize=(10, 6))

epochs = range(1, len(history['val_accuracy']) + 1)
ax.plot(epochs, history['val_accuracy'], 'g-', linewidth=3, label='Validation Accuracy')
ax.fill_between(epochs, history['val_accuracy'], alpha=0.3, color='green')
ax.set_xlabel('Epoch', fontsize=14)
ax.set_ylabel('Accuracy', fontsize=14)
ax.set_title('My Custom Accuracy Plot', fontsize=16, fontweight='bold')
ax.grid(True, alpha=0.3)
ax.legend(fontsize=12)

plt.tight_layout()
plt.savefig('custom_accuracy_plot.png', dpi=300, bbox_inches='tight')
plt.show()


# =============================================================================
# EXAMPLE 8: File locations and commands reference
# =============================================================================

"""
Directory Structure After Training:
    
    deepfake_detector/models/
    ├── train.py                    ← Main training script
    ├── visualize_training.py       ← Visualization script
    ├── training_curves.png         ← 📊 Generated automatically
    ├── training_history.json       ← 📄 Generated automatically
    ├── efficientnet_model.h5       ← 🤖 Trained model
    └── ...

Quick Commands:

    # Train with auto-visualization
    cd deepfake_detector/models
    python train.py
    
    # View saved curves
    python visualize_training.py
    
    # View with specific file
    python visualize_training.py --history my_history.json
    
    # Compare multiple runs
    python visualize_training.py --compare h1.json h2.json h3.json
    
    # Help and options
    python visualize_training.py --help
"""


# =============================================================================
# EXAMPLE 9: Troubleshooting
# =============================================================================

"""
Common Issues & Solutions:

ISSUE: "No such file: training_history.json"
→ Solution: Run training first with: python train.py

ISSUE: Matplotlib window won't open / "Display not available"
→ Solution: PNG file still saved! Check: training_curves.png

ISSUE: Curves look noisy/jumpy
→ Solution: Normal for small batches. Try larger batch_size

ISSUE: Both accuracy and loss plateauing too early
→ Solution: Increase epochs or learning rate

ISSUE: Large gap between train/val accuracy (overfitting)
→ Solution: Add dropout, regularization, more data, or reduce model size

ISSUE: "Module not found" errors
→ Solution: Run from correct directory: cd deepfake_detector/models
"""


# =============================================================================
# EXAMPLE 10: Integration with training scripts
# =============================================================================

"""
All main training scripts now support visualization:

    python train.py
    python run_trainer_finetune.py
    python run_unfreeze20.py
    python train_quick.py

Each will automatically:
    1. Display curves in matplotlib window
    2. Save training_curves.png
    3. Save training_history.json
    4. Print statistics to console
"""


# =============================================================================
# SUMMARY
# =============================================================================

"""
✅ TRAINING CURVES VISUALIZATION - QUICK REFERENCE

After Training Completes:
    ✓ Matplotlib window shows accuracy/loss curves
    ✓ training_curves.png saved to disk (high-res)
    ✓ training_history.json saved for analysis
    ✓ Statistics printed to console

View Saved Results:
    python visualize_training.py --history training_history.json

Compare Multiple Runs:
    python visualize_training.py --compare h1.json h2.json h3.json

Export Data:
    import json
    with open('training_history.json') as f:
        data = json.load(f)

Files Created:
    - train.py (modified): Added visualization functions
    - visualize_training.py (new): Standalone visualization tool
    - VISUALIZATION_GUIDE.md (new): Complete documentation
    - ACCURACY_VISUALIZATION_COMPLETE.md (new): Implementation summary

Status: ✅ READY TO USE
"""
