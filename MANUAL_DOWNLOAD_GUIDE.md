# Manual Dataset Download Guide

Since automated downloads from Google Drive are having issues, here's how to manually download the datasets:

## Required Datasets for TecoGAN-PyTorch

### 1. Vid4 Dataset
- **Ground Truth**: [Download Vid4 GT](https://drive.google.com/file/d/1T8TuyyOxEUfXzCanH5kvNH2iA8nI06Wj/view?usp=sharing)
- **Low Resolution (BD)**: [Download Vid4 LR BD](https://drive.google.com/file/d/1-5NFW6fEPUczmRqKHtBVyhn2Wge6j3ma/view?usp=sharing)
- **Low Resolution (BI)**: [Download Vid4 LR BI](https://drive.google.com/file/d/1Kg0VBgk1r9I1c4f5ZVZ4sbfqtVRYub91/view?usp=sharing)

### 2. ToS3 Dataset
- **Ground Truth**: [Download ToS3 GT](https://drive.google.com/file/d/1XoR_NVBR-LbZOA8fXh7d4oPV0M8fRi8a/view?usp=sharing)
- **Low Resolution (BD)**: [Download ToS3 LR BD](https://drive.google.com/file/d/1rDCe61kR-OykLyCo2Ornd2YgPnul2ffM/view?usp=sharing)
- **Low Resolution (BI)**: [Download ToS3 LR BI](https://drive.google.com/file/d/1FNuC0jajEjH9ycqDkH4cZQ3_eUqjxzzf/view?usp=sharing)

## Directory Structure

After downloading, extract the files to create this structure:

```
data/
├── Vid4/
│   ├── GT/                    # Ground Truth sequences
│   │   └── calendar/
│   │       └── *.png
│   ├── Gaussian4xLR/          # Low Resolution (BD degradation)
│   │   └── calendar/
│   │       └── *.png
│   └── Bicubic4xLR/           # Low Resolution (BI degradation)
│       └── calendar/
│           └── *.png
└── ToS3/
    ├── GT/
    ├── Gaussian4xLR/
    └── Bicubic4xLR/
```

## Download Instructions

1. **Click on each link above** to open the Google Drive file
2. **Click the download button** (⬇️) in the top-right corner of the Google Drive interface
3. **Extract the zip files** to the appropriate directories:
   - Vid4 GT → `data/Vid4/GT/`
   - Vid4 LR BD → `data/Vid4/Gaussian4xLR/`
   - Vid4 LR BI → `data/Vid4/Bicubic4xLR/`
   - ToS3 GT → `data/ToS3/GT/`
   - ToS3 LR BD → `data/ToS3/Gaussian4xLR/`
   - ToS3 LR BI → `data/ToS3/Bicubic4xLR/`

## Alternative: Use gdown (if available)

If you have `gdown` installed, you can use these commands:

```bash
# Install gdown
pip install gdown

# Download Vid4 datasets
gdown 1T8TuyyOxEUfXzCanH5kvNH2iA8nI06Wj -O data/Vid4/GT.zip
gdown 1-5NFW6fEPUczmRqKHtBVyhn2Wge6j3ma -O data/Vid4/Gaussian4xLR.zip

# Download ToS3 datasets
gdown 1XoR_NVBR-LbZOA8fXh7d4oPV0M8fRi8a -O data/ToS3/GT.zip
gdown 1rDCe61kR-OykLyCo2Ornd2YgPnul2ffM -O data/ToS3/Gaussian4xLR.zip

# Extract all zip files
cd data/Vid4 && unzip GT.zip && unzip Gaussian4xLR.zip && cd ../..
cd data/ToS3 && unzip GT.zip && unzip Gaussian4xLR.zip && cd ../..
```

## Verification

After downloading, verify the structure with:
```bash
ls data/Vid4/
ls data/ToS3/
```

You should see the GT and Gaussian4xLR (or Bicubic4xLR) directories with video sequences inside.
