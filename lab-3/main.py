import argparse
import cv2
from pathlib import Path
import numpy as np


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


def rotate_image(img: np.ndarray, angle: float) -> np.ndarray:
    theta = np.radians(angle)
    cos_t = np.cos(theta)
    sin_t = np.sin(theta)

    h, w, c = img.shape
    cx, cy = w / 2.0, h / 2.0

    new_w = int(np.ceil(w * abs(cos_t) + h * abs(sin_t)))
    new_h = int(np.ceil(w * abs(sin_t) + h * abs(cos_t)))
    new_cx, new_cy = new_w / 2.0, new_h / 2.0

    y_prime, x_prime = np.indices((new_h, new_w))
    x_shifted = x_prime - new_cx
    y_shifted = y_prime - new_cy

    x_orig = x_shifted * cos_t + y_shifted * sin_t + cx
    y_orig = -x_shifted * sin_t + y_shifted * cos_t + cy

    x0 = np.floor(x_orig).astype(int)
    x1 = x0 + 1
    y0 = np.floor(y_orig).astype(int)
    y1 = y0 + 1

    dx = x_orig - x0
    dy = y_orig - y0
    dx = dx[..., np.newaxis]
    dy = dy[..., np.newaxis]

    valid_mask = (x0 >= 0) & (x1 < w) & (y0 >= 0) & (y1 < h)

    x0_c = np.clip(x0, 0, w - 1)
    x1_c = np.clip(x1, 0, w - 1)
    y0_c = np.clip(y0, 0, h - 1)
    y1_c = np.clip(y1, 0, h - 1)

    Ia = img[y0_c, x0_c]
    Ib = img[y1_c, x0_c]
    Ic = img[y0_c, x1_c]
    Id = img[y1_c, x1_c]

    interpolated = (
        Ia * (1 - dx) * (1 - dy)
        + Ib * (1 - dx) * dy
        + Ic * dx * (1 - dy)
        + Id * dx * dy
    )

    output = np.zeros((new_h, new_w, c), dtype=np.uint8)
    output[valid_mask] = interpolated[valid_mask].astype(np.uint8)

    return output


def binarize_image(img: np.ndarray, threshold: int) -> np.ndarray:
    r = img[:, :, 0]
    g = img[:, :, 1]
    b = img[:, :, 2]

    brightness = 0.299 * r + 0.587 * g + 0.114 * b
    mask = brightness > threshold

    binary_img = np.zeros_like(img)
    binary_img[mask] = 255

    return binary_img


def flip_image(img: np.ndarray, mode: str) -> np.ndarray:
    if mode == 'horizontal':
        return img[:, ::-1, :]
    elif mode == 'vertical':
        return img[::-1, :, :]
    elif mode == 'both':
        return img[::-1, ::-1, :]
    else:
        raise ValueError(
            f"Unknown mode: {mode}. Use 'horizontal', 'vertical' or 'both'."
        )


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    img = cv2.imread(args.input)
    shape = img.shape

    print(f"Image size: {shape[0]} x {shape[1]} px")
    print(f"RGB channels: {shape[2]}")

    cv2.imwrite(args.output / 'rotated.png', rotate_image(img, args.angle))
    cv2.imwrite(args.output / 'binarized.png',
                binarize_image(img, args.threshold))
    cv2.imwrite(args.output / 'flipped.png',
                flip_image(img, args.flip))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
