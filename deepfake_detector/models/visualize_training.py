"""
Visualization script for training curves
This script can display accuracy and loss curves from:
1. Live training (if history object is available)
2. Saved training history JSON file
3. Previously saved model training logs
"""

import os
import sys
import json
import argparse
import logging
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def plot_from_history_dict(history_dict, save_path='training_curves.png', title_suffix=''):
    """
    Plot training curves from history dictionary
    
    Args:
        history_dict: Dictionary with keys: accuracy, val_accuracy, loss, val_loss
        save_path: Path to save the figure
        title_suffix: Additional info to add to title
    """
    try:
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        epochs = range(1, len(history_dict.get('accuracy', [])) + 1)
        
        # Plot Accuracy
        if 'accuracy' in history_dict and 'val_accuracy' in history_dict:
            axes[0].plot(epochs, history_dict['accuracy'], 'bo-', 
                        label='Training Accuracy', linewidth=2, markersize=6)
            axes[0].plot(epochs, history_dict['val_accuracy'], 'rs-', 
                        label='Validation Accuracy', linewidth=2, markersize=6)
        
        axes[0].set_title(f'Model Accuracy{title_suffix}', fontsize=14, fontweight='bold')
        axes[0].set_xlabel('Epoch', fontsize=12)
        axes[0].set_ylabel('Accuracy', fontsize=12)
        axes[0].legend(fontsize=11)
        axes[0].grid(True, alpha=0.3)
        axes[0].set_ylim([0, 1.05])
        
        # Plot Loss
        if 'loss' in history_dict and 'val_loss' in history_dict:
            axes[1].plot(epochs, history_dict['loss'], 'bo-', 
                        label='Training Loss', linewidth=2, markersize=6)
            axes[1].plot(epochs, history_dict['val_loss'], 'rs-', 
                        label='Validation Loss', linewidth=2, markersize=6)
        
        axes[1].set_title(f'Model Loss{title_suffix}', fontsize=14, fontweight='bold')
        axes[1].set_xlabel('Epoch', fontsize=12)
        axes[1].set_ylabel('Loss', fontsize=12)
        axes[1].legend(fontsize=11)
        axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save figure
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            logger.info(f"✓ Training curves saved to: {save_path}")
        
        # Display figure
        plt.show()
        
        return fig
        
    except Exception as e:
        logger.error(f"✗ Could not plot training curves: {e}")
        return None


def plot_from_json_file(json_path):
    """
    Load and plot training curves from JSON file
    
    Args:
        json_path: Path to training_history.json file
    """
    try:
        logger.info(f"Loading history from: {json_path}")
        
        if not os.path.exists(json_path):
            logger.error(f"✗ File not found: {json_path}")
            return None
        
        with open(json_path, 'r') as f:
            history_dict = json.load(f)
        
        logger.info(f"✓ Loaded training history with {len(history_dict['accuracy'])} epochs")
        
        # Generate save path
        save_path = json_path.replace('.json', '_curves.png')
        
        return plot_from_history_dict(history_dict, save_path=save_path)
        
    except Exception as e:
        logger.error(f"✗ Could not load or plot from JSON: {e}")
        return None


def plot_multiple_trainings(history_files, labels=None):
    """
    Plot and compare multiple training runs
    
    Args:
        history_files: List of paths to training_history.json files
        labels: List of labels for each training run
    """
    try:
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        if labels is None:
            labels = [f"Run {i+1}" for i in range(len(history_files))]
        
        colors = ['blue', 'red', 'green', 'orange', 'purple', 'brown', 'pink', 'gray']
        
        max_epochs = 0
        histories = []
        
        # Load all histories
        for hist_file in history_files:
            if not os.path.exists(hist_file):
                logger.warning(f"⚠ File not found: {hist_file}")
                continue
            
            with open(hist_file, 'r') as f:
                hist_dict = json.load(f)
                histories.append(hist_dict)
                max_epochs = max(max_epochs, len(hist_dict.get('val_accuracy', [])))
        
        # Plot accuracies
        for i, (hist, label) in enumerate(zip(histories, labels)):
            if 'val_accuracy' in hist:
                epochs = range(1, len(hist['val_accuracy']) + 1)
                marker = ['o', 's', '^', 'D', 'v', '*', 'p', 'h'][i % len(colors)]
                axes[0].plot(epochs, hist['val_accuracy'], marker=marker, 
                           label=f"{label} (Val Acc: {max(hist['val_accuracy']):.4f})", 
                           linewidth=2, markersize=5, color=colors[i % len(colors)])
        
        axes[0].set_title('Validation Accuracy Comparison', fontsize=14, fontweight='bold')
        axes[0].set_xlabel('Epoch', fontsize=12)
        axes[0].set_ylabel('Accuracy', fontsize=12)
        axes[0].legend(fontsize=10)
        axes[0].grid(True, alpha=0.3)
        axes[0].set_ylim([0, 1.05])
        
        # Plot losses
        for i, (hist, label) in enumerate(zip(histories, labels)):
            if 'val_loss' in hist:
                epochs = range(1, len(hist['val_loss']) + 1)
                marker = ['o', 's', '^', 'D', 'v', '*', 'p', 'h'][i % len(colors)]
                axes[1].plot(epochs, hist['val_loss'], marker=marker,
                           label=f"{label} (Min Loss: {min(hist['val_loss']):.4f})",
                           linewidth=2, markersize=5, color=colors[i % len(colors)])
        
        axes[1].set_title('Validation Loss Comparison', fontsize=14, fontweight='bold')
        axes[1].set_xlabel('Epoch', fontsize=12)
        axes[1].set_ylabel('Loss', fontsize=12)
        axes[1].legend(fontsize=10)
        axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save comparison figure
        save_path = 'training_comparison.png'
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        logger.info(f"✓ Comparison curves saved to: {save_path}")
        
        plt.show()
        
        return fig
        
    except Exception as e:
        logger.error(f"✗ Could not create comparison plot: {e}")
        return None


def print_training_statistics(history_dict):
    """Print summary statistics from training history"""
    try:
        logger.info("\n" + "="*60)
        logger.info("TRAINING STATISTICS")
        logger.info("="*60)
        
        if 'accuracy' in history_dict:
            acc_values = history_dict['accuracy']
            logger.info(f"Training Accuracy:")
            logger.info(f"  Initial: {acc_values[0]:.4f}")
            logger.info(f"  Final:   {acc_values[-1]:.4f}")
            logger.info(f"  Best:    {max(acc_values):.4f}")
            logger.info(f"  Improvement: {(acc_values[-1] - acc_values[0]):.4f}")
        
        if 'val_accuracy' in history_dict:
            val_acc = history_dict['val_accuracy']
            logger.info(f"\nValidation Accuracy:")
            logger.info(f"  Initial: {val_acc[0]:.4f}")
            logger.info(f"  Final:   {val_acc[-1]:.4f}")
            logger.info(f"  Best:    {max(val_acc):.4f}")
            logger.info(f"  Best Epoch: {val_acc.index(max(val_acc)) + 1}")
        
        if 'val_loss' in history_dict:
            val_loss = history_dict['val_loss']
            logger.info(f"\nValidation Loss:")
            logger.info(f"  Initial: {val_loss[0]:.4f}")
            logger.info(f"  Final:   {val_loss[-1]:.4f}")
            logger.info(f"  Best (Min): {min(val_loss):.4f}")
            logger.info(f"  Best Epoch: {val_loss.index(min(val_loss)) + 1}")
        
        logger.info("="*60 + "\n")
        
    except Exception as e:
        logger.warning(f"Could not print statistics: {e}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description='Visualize training curves for deepfake detection model',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Plot from saved JSON file
  python visualize_training.py --history training_history.json
  
  # Compare multiple training runs
  python visualize_training.py --compare history1.json history2.json history3.json
  
  # With custom labels
  python visualize_training.py --compare h1.json h2.json --labels "Run1" "Run2"
        """
    )
    
    parser.add_argument('--history', '-H', type=str, default='training_history.json',
                       help='Path to training_history.json file (default: training_history.json)')
    parser.add_argument('--compare', '-C', nargs='+', type=str,
                       help='Compare multiple training runs (provide multiple JSON files)')
    parser.add_argument('--labels', '-L', nargs='+', type=str,
                       help='Labels for comparison runs (must match number of files)')
    parser.add_argument('--output', '-O', type=str, default='training_curves.png',
                       help='Output path for figure (default: training_curves.png)')
    
    args = parser.parse_args()
    
    logger.info("🎯 Deepfake Detection - Training Visualization")
    logger.info("-" * 60)
    
    try:
        if args.compare:
            # Compare mode
            logger.info(f"Comparing {len(args.compare)} training runs...")
            plot_multiple_trainings(args.compare, labels=args.labels)
        else:
            # Single run mode
            if os.path.exists(args.history):
                logger.info(f"Plotting single training run...")
                plot_from_json_file(args.history)
                
                # Print statistics
                with open(args.history, 'r') as f:
                    hist_dict = json.load(f)
                    print_training_statistics(hist_dict)
            else:
                logger.error(f"✗ No training history found: {args.history}")
                logger.info("Please run training first or specify the correct path with --history")
    
    except Exception as e:
        logger.error(f"✗ Error: {e}")
