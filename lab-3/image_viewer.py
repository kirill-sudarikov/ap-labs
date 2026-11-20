import matplotlib.pyplot as plt
from pathlib import Path
import math


def show_images(images: list[Path], titles: list[str], suptitle: str = "", cols: int = 2) -> None:
    """
    Отображает изображения в виде сетки с помощью `matplotlib`.

    Изображения располагаются по строкам и колонкам. Если `images` пуст,
    функция ничего не делает.

    ### Аргументы:
    - `images`: список путей к изображениям. Если он пуст, функция ничего не делает.
    - `titles`: список подписей к изображениям
    - `suptitle`: общий заголовок изображений, по умолчанию пуст
    - `cols`: количество колонок в итоговой сетке изображений, по умолчанию располагает в две колонки

    ### Возвращает:
    - `None`
    """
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
