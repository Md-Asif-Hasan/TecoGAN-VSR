#!/usr/bin/env python3
"""
Download REDS dataset and convert to LMDB for TecoGAN training
"""

import os
import sys
import requests
import zipfile
import argparse
from pathlib import Path

def download_file_from_google_drive(id, destination):
    def get_confirm_token(response):
        for key, value in response.cookies.items():
            if key.startswith('download_warning'):
                return value
        return None

    def save_response_content(response, destination):
        CHUNK_SIZE = 32768
        with open(destination, "wb") as f:
            for chunk in response.iter_content(CHUNK_SIZE):
                if chunk:
                    f.write(chunk)

    URL = "https://docs.google.com/uc?export=download"
    session = requests.Session()

    response = session.get(URL, params={'id': id}, stream=True)
    token = get_confirm_token(response)

    if token:
        params = {'id': id, 'confirm': token}
        response = session.get(URL, params=params, stream=True)

    save_response_content(response, destination)

def download_reds_dataset():
    """Download REDS dataset components"""
    print("📥 Downloading REDS dataset...")
    
    # REDS dataset file IDs
    reds_files = {
        'train_sharp': {
            'id': '1YLksKtMhd2mWyVSkvhDaDLWSc1qYNCz-',
            'filename': 'train_sharp.zip'
        },
        'val_sharp': {
            'id': '1MGeObVQ1-Z29f-myDP7-8c3u0_xECKXq',
            'filename': 'val_sharp.zip'
        }
    }
    
    data_dir = Path('data/REDS')
    data_dir.mkdir(parents=True, exist_ok=True)
    
    for name, info in reds_files.items():
        zip_path = data_dir / info['filename']
        
        if zip_path.exists():
            print(f"✅ {name} already exists, skipping...")
            continue
        
        print(f"📥 Downloading {name}...")
        try:
            download_file_from_google_drive(info['id'], str(zip_path))
            
            # Check file size
            file_size = os.path.getsize(zip_path)
            if file_size < 10000:
                print(f"❌ {name} download failed (file too small: {file_size} bytes)")
                os.remove(zip_path)
                continue
            
            print(f"✅ Downloaded {name} ({file_size} bytes)")
            
            # Extract the zip file
            print(f"📦 Extracting {name}...")
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(data_dir)
            
            # Remove zip file
            os.remove(zip_path)
            print(f"✅ Extracted {name}")
            
        except Exception as e:
            print(f"❌ Failed to download {name}: {e}")
            return False
    
    return True

def convert_to_lmdb():
    """Convert REDS dataset to LMDB format"""
    print("\n🔄 Converting REDS to LMDB format...")
    
    # Check if REDS data exists
    reds_raw_dir = Path('data/REDS/train_sharp')
    if not reds_raw_dir.exists():
        print(f"❌ REDS training data not found at {reds_raw_dir}")
        return False
    
    # Create LMDB directory
    lmdb_dir = Path('data/REDS/GT.lmdb')
    if lmdb_dir.exists():
        print(f"✅ LMDB already exists at {lmdb_dir}")
        return True
    
    # Run create_lmdb.py
    cmd = f"python scripts/create_lmdb.py --dataset REDS --raw_dir {reds_raw_dir} --lmdb_dir {lmdb_dir} --filter_file data/meta/REDS/train_list.txt"
    
    print(f"Running: {cmd}")
    result = os.system(cmd)
    
    if result == 0:
        print("✅ Successfully converted REDS to LMDB")
        return True
    else:
        print("❌ Failed to convert REDS to LMDB")
        return False

def create_reds_training_config():
    """Create training configuration for REDS"""
    print("\n⚙️ Creating REDS training configuration...")
    
    config = {
        'scale': 4,
        'manual_seed': 0,
        'verbose': True,
        
        'dataset': {
            'degradation': {
                'type': 'BD',
                'sigma': 1.5
            },
            'train': {
                'name': 'REDS',
                'seq_dir': 'data/REDS/GT.lmdb',
                'filter_file': 'data/meta/REDS/train_list.txt',
                'data_type': 'rgb',
                'crop_size': 128,
                'batch_size_per_gpu': 2,
                'num_worker_per_gpu': 3,
                'pin_memory': True
            },
            'test': {
                'name': 'Vid4',
                'gt_seq_dir': 'data/Vid4/GT',
                'lr_seq_dir': 'data/Vid4/Gaussian4xLR',
                'num_worker_per_gpu': 3,
                'pin_memory': True
            }
        },
        
        'model': {
            'name': 'TecoGAN',
            'generator': {
                'name': 'FRNet',
                'in_nc': 3,
                'out_nc': 3,
                'nf': 64,
                'nb': 10,
                'load_path': 'experiments_BD/FRVSR/FRVSR_REDS_4xSR_2GPU/train/ckpt/G_iter400000.pth'
            },
            'discriminator': {
                'name': 'STNet',
                'in_nc': 3,
                'tempo_range': 3,
                'load_path': None
            }
        },
        
        'train': {
            'tempo_extent': 10,
            'start_iter': 0,
            'total_iter': 500000,
            'generator': {
                'lr': 5e-5,
                'lr_schedule': {'type': 'FixedLR'},
                'betas': [0.9, 0.999]
            },
            'discriminator': {
                'update_policy': 'adaptive',
                'update_threshold': 0.4,
                'crop_border_ratio': 0.75,
                'lr': 5e-5,
                'lr_schedule': {'type': 'FixedLR'},
                'betas': [0.9, 0.999]
            },
            'moving_first_frame': True,
            'moving_factor': 0.7,
            'pixel_crit': {'type': 'CB', 'weight': 1, 'reduction': 'mean'},
            'warping_crit': {'type': 'CB', 'weight': 1, 'reduction': 'mean'},
            'feature_crit': {
                'type': 'CosineSimilarity',
                'weight': 0.2,
                'reduction': 'mean',
                'feature_layers': [8, 17, 26, 35]
            },
            'pingpong_crit': {'type': 'CB', 'weight': 0.5, 'reduction': 'mean'},
            'gan_crit': {'type': 'GAN', 'weight': 0.01, 'reduction': 'mean'}
        },
        
        'test': {
            'test_freq': 10000,
            'save_res': True,
            'res_dir': 'results',
            'save_json': True,
            'json_dir': None,
            'padding_mode': 'reflect',
            'num_pad_front': 5
        },
        
        'metric': {
            'PSNR': {'colorspace': 'y'},
            'LPIPS': {
                'model': 'net-lin',
                'net': 'alex',
                'colorspace': 'rgb',
                'spatial': False,
                'version': '0.1'
            },
            'tOF': {'colorspace': 'y'}
        },
        
        'logger': {
            'log_freq': 100,
            'decay': 0.99,
            'ckpt_freq': 20000
        }
    }
    
    # Save config
    import yaml
    exp_dir = Path('experiments_BD/TecoGAN/TecoGAN_REDS_4xSR_2GPU')
    exp_dir.mkdir(parents=True, exist_ok=True)
    
    config_path = exp_dir / 'train.yml'
    with open(config_path, 'w') as f:
        yaml.dump(config, f, default_flow_style=False)
    
    print(f"✅ Created training config: {config_path}")
    return True

def main():
    print("🚀 REDS Dataset Setup for TecoGAN Training")
    print("=" * 50)
    
    # Step 1: Download REDS dataset
    if not download_reds_dataset():
        print("❌ Failed to download REDS dataset")
        return False
    
    # Step 2: Convert to LMDB
    if not convert_to_lmdb():
        print("❌ Failed to convert REDS to LMDB")
        return False
    
    # Step 3: Create training config
    if not create_reds_training_config():
        print("❌ Failed to create training config")
        return False
    
    print("\n🎉 REDS setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Download FRVSR pre-trained model for initialization:")
    print("   python download_models.py BD FRVSR")
    print("\n2. Start training:")
    print("   bash train.sh BD TecoGAN/TecoGAN_REDS_4xSR_2GPU")
    print("\n3. Monitor training:")
    print("   python scripts/monitor_training.py -dg BD -m TecoGAN/TecoGAN_REDS_4xSR_2GPU -ds Vid4")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
