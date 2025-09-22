#!/usr/bin/env python3
"""
Evaluate pre-trained TecoGAN model on Vid4 and ToS3 datasets
"""

import os
import sys
import subprocess
import time
from pathlib import Path

# Add codes directory to path
sys.path.append('codes')

def run_evaluation(exp_dir, test_config, dataset_name):
    """Run evaluation on a specific dataset"""
    print(f"\n🔍 Evaluating on {dataset_name} dataset...")
    print("=" * 50)
    
    # Check if the experiment directory exists
    if not Path(exp_dir).exists():
        print(f"❌ Experiment directory not found: {exp_dir}")
        return False
    
    # Check if test config exists
    test_config_path = Path(exp_dir) / test_config
    if not test_config_path.exists():
        print(f"❌ Test config not found: {test_config_path}")
        return False
    
    print(f"✅ Found experiment: {exp_dir}")
    print(f"✅ Using config: {test_config}")
    
    # Run evaluation
    cmd = [
        sys.executable, 'codes/main.py',
        '--exp_dir', exp_dir,
        '--mode', 'test',
        '--opt', test_config,
        '--gpu_ids', '-1'
    ]
    
    print(f"🚀 Running: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print(f"✅ {dataset_name} evaluation completed successfully!")
            if result.stdout:
                print("Output:")
                print(result.stdout)
        else:
            print(f"❌ {dataset_name} evaluation failed!")
            if result.stderr:
                print("Error:")
                print(result.stderr)
            return False
            
    except subprocess.TimeoutExpired:
        print(f"⏰ {dataset_name} evaluation timed out after 5 minutes")
        return False
    except Exception as e:
        print(f"❌ Error running {dataset_name} evaluation: {e}")
        return False
    
    return True

def main():
    print("🎯 TecoGAN Pre-trained Model Evaluation")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path('codes/main.py').exists():
        print("❌ Please run this script from the TecoGAN-PyTorch-master directory")
        return False
    
    # Evaluation configurations
    evaluations = [
        {
            'name': 'Vid4',
            'exp_dir': 'experiments_BD/TecoGAN/TecoGAN_VimeoTecoGAN_4xSR_2GPU',
            'test_config': 'test.yml',
            'description': 'Vid4 dataset with Gaussian 4x degradation'
        },
        {
            'name': 'ToS3',
            'exp_dir': 'experiments_BD/TecoGAN/TecoGAN_VimeoTecoGAN_4xSR_2GPU', 
            'test_config': 'test.yml',
            'description': 'ToS3 dataset with Gaussian 4x degradation'
        }
    ]
    
    # Check if pre-trained model exists
    pretrained_model = Path('pretrained_models/TecoGAN_4x_BD_Vimeo_iter500K.pth')
    if not pretrained_model.exists():
        print(f"❌ Pre-trained model not found: {pretrained_model}")
        print("Please ensure the pre-trained model is downloaded.")
        return False
    
    print(f"✅ Found pre-trained model: {pretrained_model}")
    
    # Run evaluations
    success_count = 0
    total_evaluations = len(evaluations)
    
    for eval_config in evaluations:
        print(f"\n📊 {eval_config['description']}")
        if run_evaluation(eval_config['exp_dir'], eval_config['test_config'], eval_config['name']):
            success_count += 1
        time.sleep(2)  # Brief pause between evaluations
    
    # Summary
    print(f"\n📈 Evaluation Summary")
    print("=" * 30)
    print(f"Completed: {success_count}/{total_evaluations} evaluations")
    
    if success_count == total_evaluations:
        print("🎉 All evaluations completed successfully!")
        print("\n📁 Check the 'results' directory for generated super-resolution videos")
    else:
        print("⚠️  Some evaluations failed. Check the error messages above.")
    
    return success_count == total_evaluations

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
