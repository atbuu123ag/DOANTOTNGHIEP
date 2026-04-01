"""
Utility script to organize dataset images
"""

import os
import shutil
from pathlib import Path

def create_dataset_structure(base_path='../Dataset'):
    """Create dataset folder structure"""
    
    folders = [
        'Train/Real',
        'Train/Fake',
        'Validation/Real',
        'Validation/Fake',
        'Test/Real',
        'Test/Fake'
    ]
    
    base = Path(base_path)
    
    for folder in folders:
        path = base / folder
        path.mkdir(parents=True, exist_ok=True)
        print(f"✓ Created: {path}")
    
    print(f"\n✓ Dataset structure created at: {base}")
    print("\nNow add your images to:")
    print(f"  - {base}/Train/Real/        (Training real images)")
    print(f"  - {base}/Train/Fake/        (Training fake images)")
    print(f"  - {base}/Validation/Real/   (Validation real images)")
    print(f"  - {base}/Validation/Fake/   (Validation fake images)")
    print(f"  - {base}/Test/Real/         (Test real images)")
    print(f"  - {base}/Test/Fake/         (Test fake images)")

def check_dataset_balance(base_path='../Dataset'):
    """Check dataset balance"""
    
    base = Path(base_path)
    
    print("\nDataset Statistics:")
    print("=" * 50)
    
    for split in ['Train', 'Validation', 'Test']:
        real_count = len(list((base / split / 'Real').glob('*')))
        fake_count = len(list((base / split / 'Fake').glob('*')))
        total = real_count + fake_count
        
        print(f"\n{split}:")
        print(f"  Real: {real_count}")
        print(f"  Fake: {fake_count}")
        print(f"  Total: {total}")
        
        if total > 0:
            real_pct = (real_count / total) * 100
            fake_pct = (fake_count / total) * 100
            print(f"  Real %: {real_pct:.1f}%")
            print(f"  Fake %: {fake_pct:.1f}%")

if __name__ == '__main__':
    print("=" * 50)
    print("Dataset Utility Tool")
    print("=" * 50)
    
    # Create structure
    create_dataset_structure()
    
    # Check existing structure
    try:
        check_dataset_balance()
    except Exception as e:
        print(f"\nNote: {e}")
        print("Add images to the dataset folders first")
