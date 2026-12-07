"""Problem 3: animate a color image fading to black and white and back."""

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np


def image_load(filename):
    """Load an image file into an ndarray."""
    return plt.imread(filename)


def convert_bw(img):
    """Return the B/W version of img.

    img is an (h, w, 3) uint8 array; the result has the same shape and dtype.
    """
    avg = np.mean(img, axis=2).astype(np.uint8)
    # broadcasting (h, w, 1) * (3,) copies the average into red, green, and blue
    return avg[:, :, np.newaxis] * np.ones(3, dtype=np.uint8)


def image_gen(filename, steps=30):
    """Yield images going from color to B/W and back, forever."""
    img1 = image_load(filename)
    img2 = convert_bw(img1)
    svalues = np.hstack([np.linspace(0.0, 1.0, steps),
                         np.linspace(1.0, 0.0, steps)])
    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svalues]
    while True:
        for img in images:
            yield img


def main():
    filename = "florida-keys-800-480.jpg"
    fig = plt.figure()
    im = plt.imshow(image_load(filename), interpolation="none", animated=True)
    imggen = image_gen(filename, steps=30)

    def updatefig(*args):
        im.set_array(next(imggen))
        return (im,)

    # keep a reference to the animation so it is not deleted before plt.show()
    ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False,
                                  cache_frame_data=False)
    plt.title("Image transformation to B/W")
    plt.show()


if __name__ == "__main__":
    main()
