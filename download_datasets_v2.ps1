# PowerShell script to download TecoGAN datasets with proper Google Drive handling
# Usage: .\download_datasets_v2.ps1 [BD|BI]

param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("BD", "BI")]
    [string]$DegradationType
)

function Download-GoogleDriveFile {
    param(
        [string]$FileId,
        [string]$OutputPath,
        [string]$FileName
    )
    
    Write-Host "Downloading $FileName..." -ForegroundColor Green
    
    # Create directory if it doesn't exist
    $dir = Split-Path $OutputPath -Parent
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force
    }
    
    try {
        # First, get the confirmation token
        $confirmUrl = "https://drive.google.com/uc?export=download&id=$FileId"
        $response = Invoke-WebRequest -Uri $confirmUrl -UseBasicParsing -SessionVariable session
        
        # Check if we need to confirm the download
        if ($response.Content -match "confirm=([^&]+)") {
            $confirmToken = $matches[1]
            $downloadUrl = "https://drive.google.com/uc?export=download&confirm=$confirmToken&id=$FileId"
            Write-Host "Using confirmation token for large file download..." -ForegroundColor Yellow
        } else {
            $downloadUrl = $confirmUrl
        }
        
        # Download the file
        Invoke-WebRequest -Uri $downloadUrl -OutFile $OutputPath -UseBasicParsing -WebSession $session
        Write-Host "Successfully downloaded $FileName" -ForegroundColor Green
    }
    catch {
        Write-Host "Failed to download $FileName`: $($_.Exception.Message)" -ForegroundColor Red
        return $false
    }
    return $true
}

function Extract-ZipFile {
    param(
        [string]$ZipPath,
        [string]$ExtractPath
    )
    
    try {
        # Check if the file is actually a zip file
        $fileSize = (Get-Item $ZipPath).Length
        if ($fileSize -lt 10000) {  # If file is too small, it's probably an HTML error page
            Write-Host "File appears to be corrupted or too small. Trying alternative download method..." -ForegroundColor Yellow
            return $false
        }
        
        Expand-Archive -Path $ZipPath -DestinationPath $ExtractPath -Force
        Remove-Item $ZipPath
        Write-Host "Successfully extracted $ZipPath" -ForegroundColor Green
        return $true
    }
    catch {
        Write-Host "Failed to extract $ZipPath`: $($_.Exception.Message)" -ForegroundColor Red
        return $false
    }
}

# Create data directory structure
$dataDir = ".\data"
if (!(Test-Path $dataDir)) {
    New-Item -ItemType Directory -Path $dataDir -Force
}

Write-Host "Starting dataset download for $DegradationType degradation..." -ForegroundColor Cyan

# Download Vid4 GT dataset
if (!(Test-Path ".\data\Vid4\GT")) {
    Write-Host ">>> Downloading Vid4 Ground Truth dataset" -ForegroundColor Yellow
    $vid4GtId = "1T8TuyyOxEUfXzCanH5kvNH2iA8nI06Wj"
    $vid4GtPath = ".\data\Vid4\GT.zip"
    if (Download-GoogleDriveFile -FileId $vid4GtId -OutputPath $vid4GtPath -FileName "Vid4 GT") {
        if (Extract-ZipFile -ZipPath $vid4GtPath -ExtractPath ".\data\Vid4") {
            Write-Host "Vid4 GT dataset ready!" -ForegroundColor Green
        }
    }
}

# Download ToS3 GT dataset
if (!(Test-Path ".\data\ToS3\GT")) {
    Write-Host ">>> Downloading ToS3 Ground Truth dataset" -ForegroundColor Yellow
    $tos3GtId = "1XoR_NVBR-LbZOA8fXh7d4oPV0M8fRi8a"
    $tos3GtPath = ".\data\ToS3\GT.zip"
    if (Download-GoogleDriveFile -FileId $tos3GtId -OutputPath $tos3GtPath -FileName "ToS3 GT") {
        if (Extract-ZipFile -ZipPath $tos3GtPath -ExtractPath ".\data\ToS3") {
            Write-Host "ToS3 GT dataset ready!" -ForegroundColor Green
        }
    }
}

if ($DegradationType -eq "BD") {
    # Download Vid4 LR BD dataset
    if (!(Test-Path ".\data\Vid4\Gaussian4xLR")) {
        Write-Host ">>> Downloading Vid4 Low Resolution dataset (BD degradation)" -ForegroundColor Yellow
        $vid4LrId = "1-5NFW6fEPUczmRqKHtBVyhn2Wge6j3ma"
        $vid4LrPath = ".\data\Vid4\Gaussian4xLR.zip"
        if (Download-GoogleDriveFile -FileId $vid4LrId -OutputPath $vid4LrPath -FileName "Vid4 LR BD") {
            if (Extract-ZipFile -ZipPath $vid4LrPath -ExtractPath ".\data\Vid4") {
                Write-Host "Vid4 LR BD dataset ready!" -ForegroundColor Green
            }
        }
    }
    
    # Download ToS3 LR BD dataset
    if (!(Test-Path ".\data\ToS3\Gaussian4xLR")) {
        Write-Host ">>> Downloading ToS3 Low Resolution dataset (BD degradation)" -ForegroundColor Yellow
        $tos3LrId = "1rDCe61kR-OykLyCo2Ornd2YgPnul2ffM"
        $tos3LrPath = ".\data\ToS3\Gaussian4xLR.zip"
        if (Download-GoogleDriveFile -FileId $tos3LrId -OutputPath $tos3LrPath -FileName "ToS3 LR BD") {
            if (Extract-ZipFile -ZipPath $tos3LrPath -ExtractPath ".\data\ToS3") {
                Write-Host "ToS3 LR BD dataset ready!" -ForegroundColor Green
            }
        }
    }
}
elseif ($DegradationType -eq "BI") {
    # Download Vid4 LR BI dataset
    if (!(Test-Path ".\data\Vid4\Bicubic4xLR")) {
        Write-Host ">>> Downloading Vid4 Low Resolution dataset (BI degradation)" -ForegroundColor Yellow
        $vid4LrId = "1Kg0VBgk1r9I1c4f5ZVZ4sbfqtVRYub91"
        $vid4LrPath = ".\data\Vid4\Bicubic4xLR.zip"
        if (Download-GoogleDriveFile -FileId $vid4LrId -OutputPath $vid4LrPath -FileName "Vid4 LR BI") {
            if (Extract-ZipFile -ZipPath $vid4LrPath -ExtractPath ".\data\Vid4") {
                Write-Host "Vid4 LR BI dataset ready!" -ForegroundColor Green
            }
        }
    }
    
    # Download ToS3 LR BI dataset
    if (!(Test-Path ".\data\ToS3\Bicubic4xLR")) {
        Write-Host ">>> Downloading ToS3 Low Resolution dataset (BI degradation)" -ForegroundColor Yellow
        $tos3LrId = "1FNuC0jajEjH9ycqDkH4cZQ3_eUqjxzzf"
        $tos3LrPath = ".\data\ToS3\Bicubic4xLR.zip"
        if (Download-GoogleDriveFile -FileId $tos3LrId -OutputPath $tos3LrPath -FileName "ToS3 LR BI") {
            if (Extract-ZipFile -ZipPath $tos3LrPath -ExtractPath ".\data\ToS3") {
                Write-Host "ToS3 LR BI dataset ready!" -ForegroundColor Green
            }
        }
    }
}

Write-Host "`nDataset download process completed!" -ForegroundColor Cyan
Write-Host "Checking downloaded datasets:" -ForegroundColor Green

# Check what was successfully downloaded
if (Test-Path ".\data\Vid4\GT") {
    Write-Host "✅ Vid4 Ground Truth" -ForegroundColor Green
} else {
    Write-Host "❌ Vid4 Ground Truth (failed)" -ForegroundColor Red
}

if (Test-Path ".\data\ToS3\GT") {
    Write-Host "✅ ToS3 Ground Truth" -ForegroundColor Green
} else {
    Write-Host "❌ ToS3 Ground Truth (failed)" -ForegroundColor Red
}

if ($DegradationType -eq "BD") {
    if (Test-Path ".\data\Vid4\Gaussian4xLR") {
        Write-Host "✅ Vid4 Low Resolution (BD degradation)" -ForegroundColor Green
    } else {
        Write-Host "❌ Vid4 Low Resolution (BD degradation) (failed)" -ForegroundColor Red
    }
    
    if (Test-Path ".\data\ToS3\Gaussian4xLR") {
        Write-Host "✅ ToS3 Low Resolution (BD degradation)" -ForegroundColor Green
    } else {
        Write-Host "❌ ToS3 Low Resolution (BD degradation) (failed)" -ForegroundColor Red
    }
} else {
    if (Test-Path ".\data\Vid4\Bicubic4xLR") {
        Write-Host "✅ Vid4 Low Resolution (BI degradation)" -ForegroundColor Green
    } else {
        Write-Host "❌ Vid4 Low Resolution (BI degradation) (failed)" -ForegroundColor Red
    }
    
    if (Test-Path ".\data\ToS3\Bicubic4xLR") {
        Write-Host "✅ ToS3 Low Resolution (BI degradation)" -ForegroundColor Green
    } else {
        Write-Host "❌ ToS3 Low Resolution (BI degradation) (failed)" -ForegroundColor Red
    }
}


