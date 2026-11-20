import argparse
from pathlib import Path


def threshold_type(value: str) -> int:
    """
    Проверяет и преобразует значение порога бинаризации в целое число.

    ### Аргументы:
    - `value`: строковое значение порога из аргументов командной строки

    ### Возвращает:
    - `int`: порог бинаризации в диапазоне от 0 до 255

    ### Исключения:
    - `argparse.ArgumentTypeError`: если значение не является целым числом
    или выходит за пределы диапазона от 0 до 255
    """
    res = int(value)
    if not (0 <= res <= 255):
        raise argparse.ArgumentTypeError(
            f"threshold must be between 0 and 255, got {res}")
    return res


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """
    Разбирает аргументы командной строки для обработки изображения.

    ### Аргументы:
    - `argv`: необязательный список аргументов командной строки.
    Если не указан, используются аргументы из `sys.argv`

    ### Возвращает:
    - `argparse.Namespace`: разобранные аргументы с атрибутами
    `input`, `output`, `angle`, `flip` и `threshold`
    """
    parser = argparse.ArgumentParser(
        description="Rotate, reflect, and binarize an image, then display and save")

    parser.add_argument('input', type=Path, help="path to original image")
    parser.add_argument('output', type=Path, help="path to save result")
    parser.add_argument('-a', '--angle', type=float, default=180,
                        help="rotation angle in degrees (default: %(default)s)")
    parser.add_argument(
        '-f', '--flip', choices=['horizontal', 'vertical', 'both'], default='horizontal', help="flip direction (default: %(default)s)")
    parser.add_argument('-t', '--threshold', type=threshold_type, default=127,
                        help="binarization threshold from 0 to 255 (default: %(default)s)")

    return parser.parse_args(argv)
