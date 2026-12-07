"""Problem 4: miniature effect with the blur functions from image_blur.py."""

import numpy as np

from image_blur import image_load, image_save, img_blur


def img_miniature(img, sizes):
    """Return a copy of img with the miniature effect.

    The image is cut into len(sizes) equal horizontal slices, top to bottom.
    Slice i is blurred with a sizes[i] x sizes[i] kernel of ones (1 = no blur).
    """
    if len(set(sizes)) < 3:
        raise ValueError("sizes needs at least three different blur levels")
    out = img.copy()
    rows = np.linspace(0, img.shape[0], len(sizes) + 1).astype(int)
    for i, size in enumerate(sizes):
        if size > 1:
            # pad with edge pixels so img_blur does not darken the borders
            p = size // 2
            padded = np.pad(img, ((p, p), (p, p), (0, 0)), mode="edge")
            blurred = img_blur(padded, np.ones((size, size)))[p:-p, p:-p]
            out[rows[i]:rows[i + 1]] = blurred[rows[i]:rows[i + 1]]
    return out


def main():
    img = image_load("Grand_Teton-800-480.jpg")
    sizes = [25, 21, 17, 13, 9, 5, 1, 1, 5, 9, 13, 17]
    image_save("Grand_Teton-800-480_miniature.png", img_miniature(img, sizes))


if __name__ == "__main__":
    main()
