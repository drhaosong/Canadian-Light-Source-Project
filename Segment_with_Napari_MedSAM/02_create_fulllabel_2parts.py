import os
import tifffile as tiff
import numpy as np


def create_label_stacks(label_path, part1_path, part2_path, index):
    """
    Create binary segmentation label stacks for part1 and part2 TIFF stacks.

    Parameters:
        label_path  : path to the single-slice label TIFF (binary mask)
        part1_path  : path to part1 TIFF stack (already reversed)
        part2_path  : path to part2 TIFF stack
        index       : index slice used during splitting

    Output:
        Saves:
            part1_labels.tif
            part2_labels.tif
        Each stack has:
            - same number of slices as the corresponding part
            - label slice placed as the FIRST slice
            - remaining slices are zeros
    """

    # Load label image (single slice)
    label_slice = tiff.imread(label_path)

    # Load part stacks
    part1 = tiff.imread(part1_path)
    part2 = tiff.imread(part2_path)

    # Determine stack sizes
    n1 = part1.shape[0]
    n2 = part2.shape[0]

    # Create empty stacks
    part1_labels = np.zeros((n1, *label_slice.shape), dtype=label_slice.dtype)
    part2_labels = np.zeros((n2, *label_slice.shape), dtype=label_slice.dtype)

    # Place label slice at the top of each stack
    part1_labels[0] = label_slice
    part2_labels[0] = label_slice

    # Build output paths
    base1, ext1 = os.path.splitext(part1_path)
    base2, ext2 = os.path.splitext(part2_path)

    out1 = f"{base1}_labels.tif"
    out2 = f"{base2}_labels.tif"

    # Save
    tiff.imwrite(out1, part1_labels)
    tiff.imwrite(out2, part2_labels)

    print(f"Saved part1 label stack → {out1}")
    print(f"Saved part2 label stack → {out2}")


if __name__ == "__main__":
    """
    Driver function for generating label stacks for part1 and part2.
    Edit the paths below to match your environment.
    """

    # -------------------------
    # USER SETTINGS
    # -------------------------

    # Path to the single-slice binary label TIFF
    label_path = r"C:\Dropbox\Annotation Test\NSI006-surgery-5um-d500-RR\NSI006-surgery-5um-d500-RR_230_layer.tif"

    # Paths to the split TIFF stacks
    part1_path = r"C:\Dropbox\Annotation Test\NSI006-surgery-5um-d500-RR\NSI006-surgery-5um-d500-RR_230_part1.tif"
    part2_path = r"C:\Dropbox\Annotation Test\NSI006-surgery-5um-d500-RR\NSI006-surgery-5um-d500-RR_230_part2.tif"

    # Index used during splitting
    index = 40

    # -------------------------
    # EXECUTION
    # -------------------------

    create_label_stacks(
        label_path=label_path,
        part1_path=part1_path,
        part2_path=part2_path,
        index=index
    )

    print("Label stack creation completed.")