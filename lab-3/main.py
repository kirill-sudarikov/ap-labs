import cv2
import matplotlib.pyplot as plt
import parser
import image_processing as ip


def main(argv: list[str] | None = None) -> int:
    args = parser.parse_args(argv)

    img = cv2.imread(args.input)
    shape = img.shape

    print(f"Image size: {shape[0]} x {shape[1]} px")
    print(f"RGB channels: {shape[2]}")

    cv2.imwrite(args.output / 'rotated.png', ip.rotate_image(img, args.angle))
    cv2.imwrite(args.output / 'binarized.png',
                ip.binarize_image(img, args.threshold))
    cv2.imwrite(args.output / 'flipped.png',
                ip.flip_image(img, args.flip))

    images = [args.input, args.output / 'rotated.png',
              args.output / 'binarized.png', args.output / 'flipped.png']
    titles = ["Original", "Rotated", "Binarized", "Flipped"]

    fig, axes = plt.subplots(2, 2)

    for ax, img_path, title in zip(axes.flat, images, titles):
        ax.imshow(plt.imread(img_path))
        ax.set_title(title)
        ax.axis("off")

    fig.suptitle("Processed images")
    fig.tight_layout()
    plt.show()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
