import numpy as np
import tifffile as tiff
import os
import cv2

def overlay_segmentation(original_path, mask_path, alpha):
    """
    Overlay a binary segmentation mask onto a grayscale TIFF stack.

    Parameters:
        original_path (str): Path to original grayscale TIFF stack.
        mask_path (str): Path to binary segmentation mask TIFF stack.
        alpha (float): Transparency for the red overlay (0–1).
    """

    # Load stacks
    original = tiff.imread(original_path)
    mask = tiff.imread(mask_path)

    # Check dimensions
    if original.shape != mask.shape:
        raise ValueError(
            f"Dimension mismatch: original {original.shape}, mask {mask.shape}"
        )

    # Normalize grayscale if needed
    if original.dtype != np.uint8:
        original_norm = (255 * (original - original.min()) /
                         (original.max() - original.min())).astype(np.uint8)
    else:
        original_norm = original

    # Prepare output stack
    overlay_stack = []

    for img, m in zip(original_norm, mask):
        # Ensure mask is binary 0/1
        m_bin = (m > 0).astype(np.uint8)

        # Convert grayscale to RGB
        rgb = np.stack([img, img, img], axis=-1).astype(np.float32)

        # Red overlay color
        red = np.array([255, 0, 0], dtype=np.float32)

        # Apply alpha blending where mask == 1
        rgb[m_bin == 1] = (
            (1 - alpha) * rgb[m_bin == 1] +
            alpha * red
        )

        overlay_stack.append(rgb.astype(np.uint8))

    overlay_stack = np.stack(overlay_stack, axis=0)

    # Save output
    base, ext = os.path.splitext(original_path)
    out_path = f"{base}_overlay.tif"
    tiff.imwrite(out_path, overlay_stack)

    print(f"Overlay saved to: {out_path}")
    tiff_to_video(out_path)

def tiff_to_video(tiff_path, fps=10):
    print(f"Loading TIFF: {tiff_path}")

    # Load TIFF
    images = tiff.imread(tiff_path)
    images = np.asarray(images)

    print("Original TIFF shape:", images.shape)

    # --- FIX 1: Detect and correct axis order for RGB stacks ---
    if images.ndim == 4:
        # Possible shapes:
        # (F, H, W, 3)
        # (H, W, 3, F)
        # (H, W, F, 3)

        if images.shape[-1] == 3:
            # (F, H, W, 3) or (H, W, F, 3)
            if images.shape[0] < 10:  # probably (H, W, F, 3)
                print("Detected (H, W, F, 3). Transposing to (F, H, W, 3).")
                images = np.transpose(images, (2, 0, 1, 3))
        elif images.shape[2] == 3:
            # (H, W, 3, F)
            print("Detected (H, W, 3, F). Transposing to (F, H, W, 3).")
            images = np.transpose(images, (3, 0, 1, 2))
        else:
            raise ValueError("Cannot determine RGB channel position.")

    else:
        raise ValueError("RGB TIFF stack must be 4D.")

    print("Corrected TIFF shape:", images.shape)

    frames, height, width, channels = images.shape
    if channels != 3:
        raise ValueError("RGB stack must have 3 channels.")

    # Output path
    base, ext = os.path.splitext(tiff_path)
    output_path = f"{base}_video.mp4"

    # Video writer
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    video = cv2.VideoWriter(output_path, fourcc, fps, (width, height), isColor=True)

    if not video.isOpened():
        raise RuntimeError("VideoWriter failed to open. Codec may be missing.")

    print("Writing video...")

    for i, frame in enumerate(images):
        # Normalize to uint8
        if frame.dtype != np.uint8:
            frame = cv2.normalize(frame, None, 0, 255, cv2.NORM_MINMAX).astype("uint8")

        # Convert RGB → BGR
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

        video.write(frame)

    video.release()
    print(f"Video saved: {output_path}")


if __name__ == "__main__":
    # Define paths and alpha here
    original_stack_path = r"C:\Dropbox\Annotation Test\NSI006-surgery-5um-d500-RR\NSI006-surgery-5um-d500-RR.tif"
    mask_stack_path = r"C:\Dropbox\Annotation Test\NSI006-surgery-5um-d500-RR\NSI006-surgery-5um-d500-RR_230_medsam_merged.tif"
    alpha_value = 0.4  # transparency for red overlay

    overlay_segmentation(original_stack_path, mask_stack_path, alpha_value)

