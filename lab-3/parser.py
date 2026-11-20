import argparse
from pathlib import Path


def threshold_type(value: str) -> int:
    res = int(value)
    if not (0 <= res <= 255):
        raise argparse.ArgumentTypeError(
            f"threshold must be between 0 and 255, got {res}")
    return res


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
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
