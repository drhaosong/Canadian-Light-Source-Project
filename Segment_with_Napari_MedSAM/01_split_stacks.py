import os
import tifffile as tiff


def split_tiff(path, index):
    """
    Split a TIFF stack into two overlapping parts at the given index.
    Part 1: slices 0 → index (inclusive), then reversed
    Part 2: slices index → end (inclusive)
    Also saves the index slice as a separate TIFF.
    """

    # Load full stack
    stack = tiff.imread(path)
    total_slices = stack.shape[0]

    if index < 0 or index >= total_slices:
        raise ValueError(f"Index {index} out of range (0 to {total_slices-1})")

    # Split
    part1 = stack[:index + 1]       # includes index
    part2 = stack[index:]           # includes index

    # Reverse part1
    part1_reversed = part1[::-1]

    # Prepare output paths
    base, ext = os.path.splitext(path)
    out_part1 = f"{base}_{index}_part1.tif"
    out_part2 = f"{base}_{index}_part2.tif"
    out_index = f"{base}_{index}.tif"

    # Save outputs
    tiff.imwrite(out_part1, part1_reversed)
    tiff.imwrite(out_part2, part2)
    tiff.imwrite(out_index, stack[index])

    print(f"Saved part1 → {out_part1}")
    print(f"Saved part2 → {out_part2}")
    print(f"Saved index slice → {out_index}")


if __name__ == "__main__":
    original_tif = r"C:\Dropbox\Annotation Test\NSI006-surgery-5um-d500-RR\NSI006-surgery-5um-d500-RR.tif"
    index = 230

    split_tiff(original_tif, index)
