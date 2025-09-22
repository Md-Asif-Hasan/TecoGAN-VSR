#!/usr/bin/env python3
"""
Download TecoGAN datasets using gdown
Usage: python download_with_gdown.py [BD|BI]
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd):
    """Run a command and return success status"""
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ['BD', 'BI']:
        print("Usage: python download_with_gdown.py [BD|BI]")
        sys.exit(1)
    
    degradation_type = sys.argv[1]
    
    # Create data directory
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    # Dataset file IDs
    datasets = {
        'Vid4_GT': {
            'id': '1T8TuyyOxEUfXzCanH5kvNH2iA8nI06Wj',
            'path': 'data/Vid4/GT.zip'
        },
        'ToS3_GT': {
            'id': '1XoR_NVBR-LbZOA8fXh7d4oPV0M8fRi8a',
            'path': 'data/ToS3/GT.zip'
        }
    }
    
    if degradation_type == 'BD':
        datasets.update({
            'Vid4_LR_BD': {
                'id': '1-5NFW6fEPUczmRqKHtBVyhn2Wge6j3ma',
                'path': 'data/Vid4/Gaussian4xLR.zip'
            },
            'ToS3_LR_BD': {
                'id': '1rDCe61kR-OykLyCo2Ornd2YgPnul2ffM',
                'path': 'data/ToS3/Gaussian4xLR.zip'
            }
        })
    else:  # BI
        datasets.update({
            'Vid4_LR_BI': {
                'id': '1Kg0VBgk1r9I1c4f5ZVZ4sbfqtVRYub91',
                'path': 'data/Vid4/Bicubic4xLR.zip'
            },
            'ToS3_LR_BI': {
                'id': '1FNuC0jajEjH9ycqDkH4cZQ3_eUqjxzzf',
                'path': 'data/ToS3/Bicubic4xLR.zip'
            }
        })
    
    print(f"Starting download for {degradation_type} degradation using gdown...")
    
    for name, info in datasets.items():
        # Check if already exists
        if os.path.exists(info['path']):
            print(f"✅ {name} already exists, skipping...")
            continue
        
        print(f"📥 Downloading {name}...")
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(info['path']), exist_ok=True)
        
        # Download using gdown
        cmd = f"gdown {info['id']} -O {info['path']}"
        success, output = run_command(cmd)
        
        if success:
            print(f"✅ Downloaded {name}")
        else:
            print(f"❌ Failed to download {name}: {output}")
    
    print("\n🎉 Download process completed!")
    print("\nNext steps:")
    print("1. Extract the zip files to their respective directories")
    print("2. Run the TecoGAN test script")

if __name__ == "__main__":
    main()
