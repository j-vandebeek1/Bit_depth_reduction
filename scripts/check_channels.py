import cv2
import numpy as np

IMAGE_PATH = "dataset/quantized/2bit/000000.png"  # <-- update this

img = cv2.imread(IMAGE_PATH)

if img is None:
    raise FileNotFoundError(f"Could not read image at: {IMAGE_PATH}")

# OpenCV uses BGR order
channels = {
    "Blue": img[:, :, 0],
    "Green": img[:, :, 1],
    "Red": img[:, :, 2],
}

for name, channel in channels.items():
    unique_vals = np.unique(channel)
    print(f"{name} channel:")
    print(f"  Number of unique values: {len(unique_vals)}")
    print(f"  Values: {unique_vals}\n")

