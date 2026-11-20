import matplotlib.pyplot as plt
from pathlib import Path
import math


def show_images(images: list[Path], titles: list[str], suptitle: str = "", cols: int = 2) -> None:
    if not images:
        return

    n = len(images)
    ncols = min(cols, n)
    nrows = math.ceil(n / ncols)

    fig, axes = plt.subplots(nrows, ncols, squeeze=False)

    for ax, img_path, title in zip(axes.flat, images, titles):
        ax.imshow(plt.imread(img_path))
        ax.set_title(title)
        ax.axis("off")

    fig.suptitle(suptitle)
    fig.tight_layout()
    plt.show()
