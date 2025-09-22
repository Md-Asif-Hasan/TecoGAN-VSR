#!/usr/bin/env python3
"""
Python script to download TecoGAN datasets from Google Drive
Usage: python download_datasets.py [BD|BI]
"""

import os
import sys
import requests
import zipfile
from pathlib import Path

def download_file_from_google_drive(file_id, destination):
    """Download a file from Google Drive using the file ID"""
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

    response = session.get(URL, params={'id': file_id}, stream=True)
    token = get_confirm_token(response)

    if token:
        params = {'id': file_id, 'confirm': token}
        response = session.get(URL, params=params, stream=True)

    save_response_content(response, destination)

def extract_zip(zip_path, extract_to):
    """Extract zip file to directory"""
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        os.remove(zip_path)
        return True
    except Exception as e:
        print(f"Error extracting {zip_path}: {e}")
        return False

def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ['BD', 'BI']:
        print("Usage: python download_datasets.py [BD|BI]")
        sys.exit(1)
    
    degradation_type = sys.argv[1]
    
    # Create data directory
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    # Dataset file IDs and names
    datasets = {
        'Vid4_GT': {
            'id': '1T8TuyyOxEUfXzCanH5kvNH2iA8nI06Wj',
            'path': data_dir / 'Vid4' / 'GT.zip',
            'extract_to': data_dir / 'Vid4'
        },
        'ToS3_GT': {
            'id': '1XoR_NVBR-LbZOA8fXh7d4oPV0M8fRi8a',
            'path': data_dir / 'ToS3' / 'GT.zip',
            'extract_to': data_dir / 'ToS3'
        }
    }
    
    if degradation_type == 'BD':
        datasets.update({
            'Vid4_LR_BD': {
                'id': '1-5NFW6fEPUczmRqKHtBVyhn2Wge6j3ma',
                'path': data_dir / 'Vid4' / 'Gaussian4xLR.zip',
                'extract_to': data_dir / 'Vid4'
            },
            'ToS3_LR_BD': {
                'id': '1rDCe61kR-OykLyCo2Ornd2YgPnul2ffM',
                'path': data_dir / 'ToS3' / 'Gaussian4xLR.zip',
                'extract_to': data_dir / 'ToS3'
            }
        })
    else:  # BI
        datasets.update({
            'Vid4_LR_BI': {
                'id': '1Kg0VBgk1r9I1c4f5ZVZ4sbfqtVRYub91',
                'path': data_dir / 'Vid4' / 'Bicubic4xLR.zip',
                'extract_to': data_dir / 'Vid4'
            },
            'ToS3_LR_BI': {
                'id': '1FNuC0jajEjH9ycqDkH4cZQ3_eUqjxzzf',
                'path': data_dir / 'ToS3' / 'Bicubic4xLR.zip',
                'extract_to': data_dir / 'ToS3'
            }
        })
    
    print(f"Starting download for {degradation_type} degradation...")
    
    for name, info in datasets.items():
        # Check if already extracted
        if 'GT' in name:
            check_path = info['extract_to'] / 'GT'
        elif 'Vid4' in name:
            check_path = info['extract_to'] / ('Gaussian4xLR' if 'BD' in name else 'Bicubic4xLR')
        else:  # ToS3
            check_path = info['extract_to'] / ('Gaussian4xLR' if 'BD' in name else 'Bicubic4xLR')
        
        if check_path.exists():
            print(f"✅ {name} already exists, skipping...")
            continue
        
        print(f"📥 Downloading {name}...")
        
        # Create directory if it doesn't exist
        info['path'].parent.mkdir(parents=True, exist_ok=True)
        
        try:
            download_file_from_google_drive(info['id'], str(info['path']))
            print(f"✅ Downloaded {name}")
            
            # Extract the zip file
            if extract_zip(str(info['path']), str(info['extract_to'])):
                print(f"✅ Extracted {name}")
            else:
                print(f"❌ Failed to extract {name}")
                
        except Exception as e:
            print(f"❌ Failed to download {name}: {e}")
    
    print("\n🎉 Download process completed!")
    
    # Check final status
    print("\nFinal status:")
    for name, info in datasets.items():
        if 'GT' in name:
            check_path = info['extract_to'] / 'GT'
        elif 'Vid4' in name:
            check_path = info['extract_to'] / ('Gaussian4xLR' if 'BD' in name else 'Bicubic4xLR')
        else:  # ToS3
            check_path = info['extract_to'] / ('Gaussian4xLR' if 'BD' in name else 'Bicubic4xLR')
        
        if check_path.exists():
            print(f"✅ {name}")
        else:
            print(f"❌ {name}")

if __name__ == "__main__":
    main()

