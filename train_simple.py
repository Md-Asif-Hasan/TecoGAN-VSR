#!/usr/bin/env python3
"""
Simple training script for TecoGAN with available datasets
"""

import os
import sys
import argparse
import yaml
from pathlib import Path

# Add codes directory to path
sys.path.append('codes')

def create_training_config():
    """Create a simple training configuration"""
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
                'name': 'Vid4',
                'gt_seq_dir': 'data/Vid4/GT',
                'lr_seq_dir': 'data/Vid4/Gaussian4xLR',
                'data_type': 'rgb',
                'crop_size': 64,  # Smaller for limited data
                'batch_size_per_gpu': 1,
                'num_worker_per_gpu': 1,
                'pin_memory': True
            },
            'test': {
                'name': 'Vid4',
                'gt_seq_dir': 'data/Vid4/GT',
                'lr_seq_dir': 'data/Vid4/Gaussian4xLR',
                'num_worker_per_gpu': 1,
                'pin_memory': True
            }
        },
        
        'model': {
            'name': 'TecoGAN',
            'generator': {
                'name': 'FRNet',
                'in_nc': 3,
                'out_nc': 3,
                'nf': 32,  # Smaller network
                'nb': 5,   # Fewer blocks
                'load_path': None
            },
            'discriminator': {
                'name': 'STNet',
                'in_nc': 3,
                'tempo_range': 3,
                'load_path': None
            }
        },
        
        'train': {
            'tempo_extent': 5,  # Shorter sequences
            'start_iter': 0,
            'total_iter': 10000,  # Much shorter training
            'generator': {
                'lr': 1e-4,
                'lr_schedule': {'type': 'FixedLR'},
                'betas': [0.9, 0.999]
            },
            'discriminator': {
                'update_policy': 'adaptive',
                'update_threshold': 0.4,
                'crop_border_ratio': 0.75,
                'lr': 1e-4,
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
            'test_freq': 1000,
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
            'log_freq': 50,
            'decay': 0.99,
            'ckpt_freq': 2000
        }
    }
    
    return config

def main():
    parser = argparse.ArgumentParser(description='Simple TecoGAN Training')
    parser.add_argument('--exp_dir', type=str, default='experiments_BD/TecoGAN/TecoGAN_Vid4_4xSR_2GPU', help='experiment directory')
    parser.add_argument('--gpu_ids', type=str, default='0', help='GPU IDs')
    parser.add_argument('--debug', action='store_true', help='debug mode')
    
    args = parser.parse_args()
    
    print("🚀 Starting TecoGAN Training")
    print("=" * 50)
    
    # Create experiment directory
    exp_dir = Path(args.exp_dir)
    train_dir = exp_dir / 'train'
    train_dir.mkdir(parents=True, exist_ok=True)
    
    # Create config file
    config = create_training_config()
    config_path = exp_dir / 'train.yml'
    
    with open(config_path, 'w') as f:
        yaml.dump(config, f, default_flow_style=False)
    
    print(f"✅ Created training config: {config_path}")
    
    # Check if datasets exist
    gt_dir = Path('data/Vid4/GT')
    lr_dir = Path('data/Vid4/Gaussian4xLR')
    
    if not gt_dir.exists():
        print(f"❌ Ground truth directory not found: {gt_dir}")
        return False
    
    if not lr_dir.exists():
        print(f"❌ Low resolution directory not found: {lr_dir}")
        return False
    
    print(f"✅ Found datasets:")
    print(f"   GT: {gt_dir}")
    print(f"   LR: {lr_dir}")
    
    # Count available sequences
    gt_sequences = list(gt_dir.glob('*'))
    lr_sequences = list(lr_dir.glob('*'))
    
    print(f"   GT sequences: {len(gt_sequences)}")
    print(f"   LR sequences: {len(lr_sequences)}")
    
    if len(gt_sequences) == 0 or len(lr_sequences) == 0:
        print("❌ No sequences found in dataset directories")
        return False
    
    print("\n📝 Training Configuration:")
    print(f"   Scale: {config['scale']}x")
    print(f"   Total iterations: {config['train']['total_iter']}")
    print(f"   Batch size: {config['dataset']['train']['batch_size_per_gpu']}")
    print(f"   Crop size: {config['dataset']['train']['crop_size']}")
    print(f"   GPU IDs: {args.gpu_ids}")
    
    print("\n⚠️  Note: This is a simplified training setup using Vid4 dataset.")
    print("   For better results, consider using a larger training dataset like REDS.")
    
    print("\n🎯 To start training, run:")
    print(f"   python codes/main.py --exp_dir {args.exp_dir} --mode train --opt train.yml --gpu_ids {args.gpu_ids}")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
