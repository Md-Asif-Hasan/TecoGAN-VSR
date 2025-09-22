#!/usr/bin/env python3
"""
Download TecoGAN pre-trained models from Google Drive
Usage: python download_models.py [BD|BI] [TecoGAN|FRVSR]
"""

import os
import sys
import requests
import argparse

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

def main():
    parser = argparse.ArgumentParser(description='Download TecoGAN pre-trained models', allow_abbrev=False)
    parser.add_argument('degradation', type=str, choices=('BD', 'BI'), help='degradation type: BD or BI')
    parser.add_argument('model', type=str, choices=('TecoGAN', 'FRVSR'), help='model type: TecoGAN or FRVSR')
    
    args = parser.parse_args()

    # Model file IDs and names
    models = {
        ('BD', 'TecoGAN'): {
            'id': '13FPxKE6q7tuRrfhTE7GB040jBeURBj58',
            'filename': 'TecoGAN_BD_iter500000.pth'
        },
        ('BD', 'FRVSR'): {
            'id': '11kPVS04a3B3k0SD-mKEpY_Q8WL7KrTIA',
            'filename': 'FRVSR_BD_iter400000.pth'
        },
        ('BI', 'TecoGAN'): {
            'id': '1ie1F7wJcO4mhNWK8nPX7F0LgOoPzCwEu',
            'filename': 'TecoGAN_BI_iter500000.pth'
        },
        ('BI', 'FRVSR'): {
            'id': '1wejMAFwIBde_7sz-H7zwlOCbCvjt3G9L',
            'filename': 'FRVSR_BI_iter400000.pth'
        }
    }

    # Create pretrained_models directory
    os.makedirs('pretrained_models', exist_ok=True)

    # Get model info
    model_info = models.get((args.degradation, args.model))
    if not model_info:
        print(f"Unknown combination: {args.degradation}, {args.model}")
        sys.exit(1)

    file_path = f"pretrained_models/{model_info['filename']}"
    
    # Check if model already exists
    if os.path.exists(file_path):
        print(f"✅ {args.model} {args.degradation} model already exists")
        return

    print(f"📥 Downloading {args.model} {args.degradation} model...")
    
    try:
        download_file_from_google_drive(model_info['id'], file_path)
        
        # Check file size
        file_size = os.path.getsize(file_path)
        if file_size < 10000:  # Less than 10KB is likely an error page
            print(f"❌ Download failed (file too small: {file_size} bytes)")
            os.remove(file_path)
            return
        
        print(f"✅ Successfully downloaded {args.model} {args.degradation} model ({file_size} bytes)")
        
    except Exception as e:
        print(f"❌ Failed to download {args.model} {args.degradation} model: {e}")

if __name__ == "__main__":
    main()
