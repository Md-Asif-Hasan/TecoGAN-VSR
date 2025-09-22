#!/usr/bin/env python3
"""
Test script to verify TecoGAN environment is working
"""

import sys
import os

# Add the codes directory to Python path
sys.path.append('codes')

def test_imports():
    """Test if all required modules can be imported"""
    print("Testing imports...")
    
    try:
        import torch
        print(f"✅ PyTorch {torch.__version__}")
        print(f"   CUDA available: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"   CUDA device count: {torch.cuda.device_count()}")
            print(f"   Current device: {torch.cuda.current_device()}")
    except ImportError as e:
        print(f"❌ PyTorch import failed: {e}")
        return False
    
    try:
        import numpy as np
        print(f"✅ NumPy {np.__version__}")
    except ImportError as e:
        print(f"❌ NumPy import failed: {e}")
        return False
    
    try:
        import cv2
        print(f"✅ OpenCV {cv2.__version__}")
    except ImportError as e:
        print(f"❌ OpenCV import failed: {e}")
        return False
    
    try:
        import yaml
        print("✅ PyYAML")
    except ImportError as e:
        print(f"❌ PyYAML import failed: {e}")
        return False
    
    try:
        import lmdb
        print("✅ LMDB")
    except ImportError as e:
        print(f"❌ LMDB import failed: {e}")
        return False
    
    try:
        import lpips
        # LPIPS doesn't have a __version__ attribute, so just check if it's imported
        print(f"✅ LPIPS")
    except ImportError as e:
        print(f"❌ LPIPS import failed: {e}")
        return False
    
    return True

def test_tecogan_imports():
    """Test if TecoGAN modules can be imported"""
    print("\nTesting TecoGAN imports...")
    
    try:
        from data import create_dataloader
        print("✅ Data module")
    except ImportError as e:
        print(f"❌ Data module import failed: {e}")
        return False
    
    try:
        from models import define_model
        print("✅ Models module")
    except ImportError as e:
        print(f"❌ Models module import failed: {e}")
        return False
    
    try:
        from metrics import create_metric_calculator
        print("✅ Metrics module")
    except ImportError as e:
        print(f"❌ Metrics module import failed: {e}")
        return False
    
    try:
        from utils import dist_utils, base_utils, data_utils
        print("✅ Utils module")
    except ImportError as e:
        print(f"❌ Utils module import failed: {e}")
        return False
    
    return True

def test_data_structure():
    """Test if data directories exist"""
    print("\nTesting data structure...")
    
    required_dirs = [
        'data/Vid4/GT',
        'data/Vid4/Gaussian4xLR',
        'data/ToS3/GT',
        'data/ToS3/Gaussian4xLR'
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ {dir_path}")
        else:
            print(f"❌ {dir_path} (missing)")
            all_exist = False
    
    return all_exist

def main():
    print("🔍 TecoGAN Environment Test")
    print("=" * 40)
    
    # Test basic imports
    if not test_imports():
        print("\n❌ Basic imports failed!")
        return False
    
    # Test TecoGAN imports
    if not test_tecogan_imports():
        print("\n❌ TecoGAN imports failed!")
        return False
    
    # Test data structure
    if not test_data_structure():
        print("\n❌ Data structure incomplete!")
        print("Please ensure all datasets are downloaded and extracted correctly.")
        return False
    
    print("\n🎉 All tests passed! TecoGAN environment is ready!")
    print("\nNext steps:")
    print("1. Download pre-trained models manually from Google Drive")
    print("2. Run: python codes/main.py --exp_dir experiments_BD/TecoGAN/TecoGAN_VimeoTecoGAN_4xSR_2GPU --mode test --opt test.yml")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
