# reference: https://stackoverflow.com/questions/25010369/wget-curl-large-file-from-google-drive

import os
import requests
import argparse
import zipfile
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
                if chunk: # filter out keep-alive new chunks
                    f.write(chunk)

    URL = "https://docs.google.com/uc?export=download"
    session = requests.Session()

    response = session.get(URL, params={'id': id}, stream=True)
    token = get_confirm_token(response)

    if token:
        params = {'id': id, 'confirm': token}
        response = session.get(URL, params=params, stream=True)

    save_response_content(response, destination)

def extract_zip(zip_path, extract_to):
    """Extract zip file to directory"""
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        os.remove(zip_path)  # Remove zip file after extraction
        return True
    except Exception as e:
        print(f"Error extracting {zip_path}: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description='Download TecoGAN datasets from Google Drive', allow_abbrev=False)
    parser.add_argument('--degradation', type=str, default='BD', choices=('BD', 'BI'), help='degradation type: BD or BI')
    parser.add_argument('--vid4_gt', action='store_true', help='download Vid4 Ground Truth')
    parser.add_argument('--tos3_gt', action='store_true', help='download ToS3 Ground Truth')
    parser.add_argument('--vid4_lr', action='store_true', help='download Vid4 Low Resolution')
    parser.add_argument('--tos3_lr', action='store_true', help='download ToS3 Low Resolution')
    parser.add_argument('--all', action='store_true', help='download all datasets for specified degradation')
    
    args = parser.parse_args()

    # TecoGAN dataset file IDs
    ids = {
        'vid4_gt': '1T8TuyyOxEUfXzCanH5kvNH2iA8nI06Wj',
        'tos3_gt': '1XoR_NVBR-LbZOA8fXh7d4oPV0M8fRi8a',
        'vid4_lr_bd': '1-5NFW6fEPUczmRqKHtBVyhn2Wge6j3ma',
        'tos3_lr_bd': '1rDCe61kR-OykLyCo2Ornd2YgPnul2ffM',
        'vid4_lr_bi': '1Kg0VBgk1r9I1c4f5ZVZ4sbfqtVRYub91',
        'tos3_lr_bi': '1FNuC0jajEjH9ycqDkH4cZQ3_eUqjxzzf',
    }

    # Create data directory structure
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)
    
    # Determine which datasets to download
    datasets_to_download = []
    
    if args.all:
        datasets_to_download = ['vid4_gt', 'tos3_gt']
        if args.degradation == 'BD':
            datasets_to_download.extend(['vid4_lr_bd', 'tos3_lr_bd'])
        else:  # BI
            datasets_to_download.extend(['vid4_lr_bi', 'tos3_lr_bi'])
    else:
        if args.vid4_gt:
            datasets_to_download.append('vid4_gt')
        if args.tos3_gt:
            datasets_to_download.append('tos3_gt')
        if args.vid4_lr:
            if args.degradation == 'BD':
                datasets_to_download.append('vid4_lr_bd')
            else:
                datasets_to_download.append('vid4_lr_bi')
        if args.tos3_lr:
            if args.degradation == 'BD':
                datasets_to_download.append('tos3_lr_bd')
            else:
                datasets_to_download.append('tos3_lr_bi')

    # If no specific datasets selected, download all for the degradation type
    if not datasets_to_download:
        datasets_to_download = ['vid4_gt', 'tos3_gt']
        if args.degradation == 'BD':
            datasets_to_download.extend(['vid4_lr_bd', 'tos3_lr_bd'])
        else:
            datasets_to_download.extend(['vid4_lr_bi', 'tos3_lr_bi'])

    print(f"Downloading TecoGAN datasets for {args.degradation} degradation...")
    print(f"Selected datasets: {', '.join(datasets_to_download)}")

    for dataset in datasets_to_download:
        if dataset not in ids:
            print(f"Unknown dataset: {dataset}")
            continue
            
        # Determine file paths
        if 'vid4' in dataset:
            if 'gt' in dataset:
                zip_path = data_dir / 'Vid4' / 'GT.zip'
                extract_to = data_dir / 'Vid4'
                check_path = data_dir / 'Vid4' / 'GT'
            else:  # lr
                if 'bd' in dataset:
                    zip_path = data_dir / 'Vid4' / 'Gaussian4xLR.zip'
                    extract_to = data_dir / 'Vid4'
                    check_path = data_dir / 'Vid4' / 'Gaussian4xLR'
                else:  # bi
                    zip_path = data_dir / 'Vid4' / 'Bicubic4xLR.zip'
                    extract_to = data_dir / 'Vid4'
                    check_path = data_dir / 'Vid4' / 'Bicubic4xLR'
        else:  # tos3
            if 'gt' in dataset:
                zip_path = data_dir / 'ToS3' / 'GT.zip'
                extract_to = data_dir / 'ToS3'
                check_path = data_dir / 'ToS3' / 'GT'
            else:  # lr
                if 'bd' in dataset:
                    zip_path = data_dir / 'ToS3' / 'Gaussian4xLR.zip'
                    extract_to = data_dir / 'ToS3'
                    check_path = data_dir / 'ToS3' / 'Gaussian4xLR'
                else:  # bi
                    zip_path = data_dir / 'ToS3' / 'Bicubic4xLR.zip'
                    extract_to = data_dir / 'ToS3'
                    check_path = data_dir / 'ToS3' / 'Bicubic4xLR'

        # Check if already extracted
        if check_path.exists():
            print(f"✅ {dataset} already exists, skipping...")
            continue

        # Create directory if it doesn't exist
        extract_to.mkdir(parents=True, exist_ok=True)

        print(f"📥 Downloading {dataset}...")
        try:
            download_file_from_google_drive(ids[dataset], str(zip_path))
            
            # Check file size to ensure it's not an HTML error page
            file_size = os.path.getsize(zip_path)
            if file_size < 10000:  # Less than 10KB is likely an error page
                print(f"❌ {dataset} download failed (file too small: {file_size} bytes)")
                os.remove(zip_path)
                continue
            
            print(f"✅ Downloaded {dataset} ({file_size} bytes)")
            
            # Extract the zip file
            if extract_zip(str(zip_path), str(extract_to)):
                print(f"✅ Extracted {dataset}")
            else:
                print(f"❌ Failed to extract {dataset}")
                
        except Exception as e:
            print(f"❌ Failed to download {dataset}: {e}")

    print("\n🎉 Download process completed!")
    
    # Check final status
    print("\nFinal status:")
    for dataset in datasets_to_download:
        if 'vid4' in dataset:
            if 'gt' in dataset:
                check_path = data_dir / 'Vid4' / 'GT'
            else:
                if 'bd' in dataset:
                    check_path = data_dir / 'Vid4' / 'Gaussian4xLR'
                else:
                    check_path = data_dir / 'Vid4' / 'Bicubic4xLR'
        else:  # tos3
            if 'gt' in dataset:
                check_path = data_dir / 'ToS3' / 'GT'
            else:
                if 'bd' in dataset:
                    check_path = data_dir / 'ToS3' / 'Gaussian4xLR'
                else:
                    check_path = data_dir / 'ToS3' / 'Bicubic4xLR'
        
        if check_path.exists():
            print(f"✅ {dataset}")
        else:
            print(f"❌ {dataset}")

if __name__ == "__main__":
    main()
