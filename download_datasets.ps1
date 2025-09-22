# PowerShell script to download TecoGAN datasets
# Usage: .\download_datasets.ps1 [BD|BI]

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
        # Download using Invoke-WebRequest
        $url = "https://drive.google.com/uc?export=download&id=$FileId"
        Invoke-WebRequest -Uri $url -OutFile $OutputPath -UseBasicParsing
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
        Expand-Archive -Path $ZipPath -DestinationPath $ExtractPath -Force
        Remove-Item $ZipPath
        Write-Host "Successfully extracted $ZipPath" -ForegroundColor Green
    }
    catch {
        Write-Host "Failed to extract $ZipPath`: $($_.Exception.Message)" -ForegroundColor Red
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
        Extract-ZipFile -ZipPath $vid4GtPath -ExtractPath ".\data\Vid4"
    }
}

# Download ToS3 GT dataset
if (!(Test-Path ".\data\ToS3\GT")) {
    Write-Host ">>> Downloading ToS3 Ground Truth dataset" -ForegroundColor Yellow
    $tos3GtId = "1XoR_NVBR-LbZOA8fXh7d4oPV0M8fRi8a"
    $tos3GtPath = ".\data\ToS3\GT.zip"
    if (Download-GoogleDriveFile -FileId $tos3GtId -OutputPath $tos3GtPath -FileName "ToS3 GT") {
        Extract-ZipFile -ZipPath $tos3GtPath -ExtractPath ".\data\ToS3"
    }
}

if ($DegradationType -eq "BD") {
    # Download Vid4 LR BD dataset
    if (!(Test-Path ".\data\Vid4\Gaussian4xLR")) {
        Write-Host ">>> Downloading Vid4 Low Resolution dataset (BD degradation)" -ForegroundColor Yellow
        $vid4LrId = "1-5NFW6fEPUczmRqKHtBVyhn2Wge6j3ma"
        $vid4LrPath = ".\data\Vid4\Gaussian4xLR.zip"
        if (Download-GoogleDriveFile -FileId $vid4LrId -OutputPath $vid4LrPath -FileName "Vid4 LR BD") {
            Extract-ZipFile -ZipPath $vid4LrPath -ExtractPath ".\data\Vid4"
        }
    }
    
    # Download ToS3 LR BD dataset
    if (!(Test-Path ".\data\ToS3\Gaussian4xLR")) {
        Write-Host ">>> Downloading ToS3 Low Resolution dataset (BD degradation)" -ForegroundColor Yellow
        $tos3LrId = "1rDCe61kR-OykLyCo2Ornd2YgPnul2ffM"
        $tos3LrPath = ".\data\ToS3\Gaussian4xLR.zip"
        if (Download-GoogleDriveFile -FileId $tos3LrId -OutputPath $tos3LrPath -FileName "ToS3 LR BD") {
            Extract-ZipFile -ZipPath $tos3LrPath -ExtractPath ".\data\ToS3"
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
            Extract-ZipFile -ZipPath $vid4LrPath -ExtractPath ".\data\Vid4"
        }
    }
    
    # Download ToS3 LR BI dataset
    if (!(Test-Path ".\data\ToS3\Bicubic4xLR")) {
        Write-Host ">>> Downloading ToS3 Low Resolution dataset (BI degradation)" -ForegroundColor Yellow
        $tos3LrId = "1FNuC0jajEjH9ycqDkH4cZQ3_eUqjxzzf"
        $tos3LrPath = ".\data\ToS3\Bicubic4xLR.zip"
        if (Download-GoogleDriveFile -FileId $tos3LrId -OutputPath $tos3LrPath -FileName "ToS3 LR BI") {
            Extract-ZipFile -ZipPath $tos3LrPath -ExtractPath ".\data\ToS3"
        }
    }
}

Write-Host "Dataset download completed!" -ForegroundColor Cyan
Write-Host "Downloaded datasets:" -ForegroundColor Green
Write-Host "- Vid4 Ground Truth" -ForegroundColor White
Write-Host "- ToS3 Ground Truth" -ForegroundColor White
if ($DegradationType -eq "BD") {
    Write-Host "- Vid4 Low Resolution (BD degradation)" -ForegroundColor White
    Write-Host "- ToS3 Low Resolution (BD degradation)" -ForegroundColor White
} else {
    Write-Host "- Vid4 Low Resolution (BI degradation)" -ForegroundColor White
    Write-Host "- ToS3 Low Resolution (BI degradation)" -ForegroundColor White
}

