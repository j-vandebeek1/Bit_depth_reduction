# print("TOP OF FILE RAN")

# import os
# import cv2
# import numpy as np

# # -----------------------------
# # Paths (relative to project root)
# # -----------------------------
# INPUT_DIR = "dataset/original"
# OUTPUT_DIR = "dataset/quantized"

# # Bits per channel to generate
# BIT_DEPTHS = [8, 6, 4, 2]

# # Supported input extensions
# IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".bmp", ".tiff")


# # -----------------------------
# # Quantization Function
# # -----------------------------
# def quantize_image(img: np.ndarray, bits: int) -> np.ndarray:
#     """
#     Uniform bit-depth reduction for uint8 images.

#     img : np.ndarray (H, W) or (H, W, C), dtype uint8
#     bits: number of bits per channel (e.g., 8, 6, 4, 2)
#     """
#     if bits == 8:
#         return img.copy()

#     levels = 2 ** bits               # number of quantization levels
#     step = 256 // levels             # quantization step size (integer)
#     img_q = (img // step) * step     # quantize
#     return img_q.astype(np.uint8)


# # -----------------------------
# # Main Script
# # -----------------------------
# def main():
#     print("=== Bit-depth reduction script started ===")

#     # Print current working directory to avoid path confusion
#     cwd = os.getcwd()
#     print(f"Current working directory: {cwd}")

#     # Check input directory exists
#     if not os.path.isdir(INPUT_DIR):
#         print(f"ERROR: Input directory not found: '{INPUT_DIR}'")
#         print("Make sure your project has: dataset/original/")
#         return

#     # List input images
#     image_files = [
#         f for f in os.listdir(INPUT_DIR)
#         if f.lower().endswith(IMAGE_EXTENSIONS)
#     ]

#     print(f"Input directory: {INPUT_DIR}")
#     print(f"Files found ({len(image_files)}): {image_files}")

#     if len(image_files) == 0:
#         print("No images found in dataset/original/")
#         print("Put at least one image (jpg/png/bmp/tiff) into dataset/original/")
#         return

#     # Ensure output root exists
#     os.makedirs(OUTPUT_DIR, exist_ok=True)

#     # Process for each bit depth
#     for bits in BIT_DEPTHS:
#         out_dir = os.path.join(OUTPUT_DIR, f"{bits}bit")
#         os.makedirs(out_dir, exist_ok=True)

#         print(f"\n--- Processing {bits}-bit images -> {out_dir} ---")

#         for fname in image_files:
#             input_path = os.path.join(INPUT_DIR, fname)
#             output_path = os.path.join(out_dir, fname)

#             img = cv2.imread(input_path, cv2.IMREAD_UNCHANGED)

#             if img is None:
#                 print(f"WARNING: Could not read image: {input_path}")
#                 continue

#             # Ensure uint8 (most common). If not, we convert carefully.
#             if img.dtype != np.uint8:
#                 print(f"NOTE: {fname} dtype is {img.dtype}, converting to uint8 for quantization.")
#                 # Simple normalization (best for debugging). For medical 16-bit data,
#                 # you may want a different handling later.
#                 img = cv2.normalize(img, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

#             img_q = quantize_image(img, bits)

#             ok = cv2.imwrite(output_path, img_q)
#             if not ok:
#                 print(f"WARNING: Failed to write output image: {output_path}")

#     print("\n=== Done! Bit-depth reduction complete. ===")
#     print("Check outputs in: dataset/quantized/")


# if __name__ == "__main__":
#     main()



import os
import cv2
import numpy as np

# -----------------------------
# Paths (relative to project root)
# -----------------------------
INPUT_DIR = "dataset/original/Sample"
OUTPUT_DIR = "dataset/quantized"

# Bits per channel to generate
BIT_DEPTHS = [8, 6, 4, 2]

# Supported input extensions
IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".bmp", ".tiff")


# -----------------------------
# Quantization Function
# -----------------------------
def quantize_image(img: np.ndarray, bits: int) -> np.ndarray:
    """
    Uniform bit-depth reduction for uint8 images.

    img : np.ndarray (H, W) or (H, W, C), dtype uint8
    bits: number of bits per channel (e.g., 8, 6, 4, 2)
    """
    if bits == 8:
        return img.copy()

    levels = 2 ** bits               # number of quantization levels
    step = 256 // levels             # quantization step size (integer)
    img_q = (img // step) * step     # quantize
    return img_q.astype(np.uint8)


# -----------------------------
# Main Script
# -----------------------------
def main():
    print("=== Bit-depth reduction script started ===")
    print(f"Current working directory: {os.getcwd()}")

    # Check input directory exists
    if not os.path.isdir(INPUT_DIR):
        print(f"ERROR: Input directory not found: '{INPUT_DIR}'")
        print("Make sure your project has: dataset/original/")
        return

    # List input images
    image_files = [
        f for f in os.listdir(INPUT_DIR)
        if f.lower().endswith(IMAGE_EXTENSIONS)
    ]

    print(f"Input directory: {INPUT_DIR}")
    print(f"Files found ({len(image_files)}): {image_files}")

    if len(image_files) == 0:
        print("No images found in dataset/original/")
        print("Put at least one image (jpg/png/bmp/tiff) into dataset/original/")
        return

    # Ensure output root exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Process for each bit depth
    for bits in BIT_DEPTHS:
        out_dir = os.path.join(OUTPUT_DIR, f"{bits}bit")
        os.makedirs(out_dir, exist_ok=True)

        print(f"\n--- Processing {bits}-bit images -> {out_dir} ---")

        for fname in image_files:
            input_path = os.path.join(INPUT_DIR, fname)

            # Read
            img = cv2.imread(input_path, cv2.IMREAD_UNCHANGED)
            if img is None:
                print(f"WARNING: Could not read image: {input_path}")
                continue

            # Convert non-uint8 to uint8 for this pipeline (useful if TIFF etc.)
            if img.dtype != np.uint8:
                print(f"NOTE: {fname} dtype is {img.dtype}, converting to uint8 (0..255) for quantization.")
                img = cv2.normalize(img, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

            # Quantize
            img_q = quantize_image(img, bits)

            # IMPORTANT FIX:
            # Always save as PNG to avoid JPEG re-quantization introducing extra values.
            base = os.path.splitext(fname)[0]
            output_path = os.path.join(out_dir, base + ".png")

            ok = cv2.imwrite(output_path, img_q)
            if not ok:
                print(f"WARNING: Failed to write output image: {output_path}")

    print("\n=== Done! Bit-depth reduction complete. ===")
    print("Check outputs in: dataset/quantized/")
    print("Outputs are saved as PNG to preserve exact quantized pixel values.")


if __name__ == "__main__":
    main()

