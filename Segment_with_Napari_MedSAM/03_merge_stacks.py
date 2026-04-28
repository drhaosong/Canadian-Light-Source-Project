import os
import tifffile as tiff

def merge_tiff(path_part1, path_part2, index):
    """
    Reverse the splitting process:
    - Load part1 and part2
    - Reverse part1 back to original order
    - Combine with part2
    - Remove duplicate index slice
    """

    import numpy as np
    import tifffile as tiff

    # Load stacks
    part1 = tiff.imread(path_part1)
    part2 = tiff.imread(path_part2)

    # Reverse part1 back to original orientation
    part1_original = part1[::-1]

    # Remove duplicate index slice:
    # part1_original ends with index slice
    # part2 begins with index slice
    merged_list = list(part1_original[:-1]) + list(part2)

    # Convert list → numpy array
    merged = np.asarray(merged_list)

    # Output path
    base, ext = os.path.splitext(path_part1)
    base = base.replace("_part1", "")
    out_path = f"{base}_merged.tif"

    tiff.imwrite(out_path, merged)

    print(f"Merged TIFF saved → {out_path}")



if __name__ == "__main__":
    ''' Define the path to part1 and part 2 labels'''

    part1_path = r"C:\Dropbox\Annotation Test\NSI006-surgery-5um-d500-RR\NSI006-surgery-5um-d500-RR_230_part1_medsam.tif"
    part2_path = r"C:\Dropbox\Annotation Test\NSI006-surgery-5um-d500-RR\NSI006-surgery-5um-d500-RR_230_part2_medsam.tif"

    ''' Define the index of slice that was annotated'''
    index = 40

    ''' Involke the merge function'''
    merge_tiff(part1_path, part2_path, index)