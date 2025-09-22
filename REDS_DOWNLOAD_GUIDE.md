# REDS Dataset Download Guide

Since automated Google Drive downloads are not working, please manually download the REDS dataset:

## Required REDS Files

### 1. Training Data
- **Train Sharp**: [Download train_sharp.zip](https://drive.google.com/file/d/1YLksKtMhd2mWyVSkvhDaDLWSc1qYNCz-/view?usp=sharing)
- **Val Sharp**: [Download val_sharp.zip](https://drive.google.com/file/d/1MGeObVQ1-Z29f-myDP7-8c3u0_xECKXq/view?usp=sharing)

### 2. Optional (for testing)
- **Val Blur**: [Download val_blur.zip](https://drive.google.com/file/d/1N8z2yD0GDWmh6U4d4EADERtcUgDzGrHx/view?usp=sharing)

## Directory Structure

After downloading and extracting, create this structure:

```
data/
├── REDS/
│   ├── train_sharp/          # Extract train_sharp.zip here
│   │   ├── 000/
│   │   │   ├── 00000000.png
│   │   │   ├── 00000001.png
│   │   │   └── ...
│   │   ├── 001/
│   │   └── ...
│   ├── val_sharp/            # Extract val_sharp.zip here
│   │   ├── 000/
│   │   ├── 001/
│   │   └── ...
│   └── GT.lmdb/              # Will be created by conversion script
│       ├── data.mdb
│       ├── lock.mdb
│       └── meta_info.pkl
└── meta/
    └── REDS/
        ├── train_list.txt    # Already exists
        └── test_list.txt     # Already exists
```

## Steps to Set Up

1. **Download the files** from the Google Drive links above
2. **Extract train_sharp.zip** to `data/REDS/train_sharp/`
3. **Extract val_sharp.zip** to `data/REDS/val_sharp/`
4. **Run the conversion script**:
   ```bash
   python scripts/create_lmdb.py --dataset REDS --raw_dir data/REDS/train_sharp --lmdb_dir data/REDS/GT.lmdb --filter_file data/meta/REDS/train_list.txt
   ```

## Alternative: Use Existing Datasets

If REDS download is not possible, you can modify the training to use Vid4/ToS3:

1. **Use Vid4 for training** (smaller dataset, faster training)
2. **Use ToS3 for validation**
3. **Modify the training configuration** accordingly

## Training Commands

Once REDS is set up:

```bash
# Download FRVSR pre-trained model for initialization
python download_models.py BD FRVSR

# Start TecoGAN training
bash train.sh BD TecoGAN/TecoGAN_REDS_4xSR_2GPU

# Monitor training
python scripts/monitor_training.py -dg BD -m TecoGAN/TecoGAN_REDS_4xSR_2GPU -ds Vid4
```

## File Sizes (Approximate)

- train_sharp.zip: ~15GB
- val_sharp.zip: ~1GB
- Total space needed: ~20GB (including extracted files and LMDB)
