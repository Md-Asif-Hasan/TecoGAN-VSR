"""
Compatibility module for different versions of scikit-image
"""

try:
    # New scikit-image version
    from skimage.metrics import structural_similarity as compare_ssim
except ImportError:
    # Old scikit-image version
    try:
        from skimage.measure import compare_ssim
    except ImportError:
        raise ImportError("Could not import compare_ssim from either skimage.metrics or skimage.measure")