import cv2
import parser
import image_processing as ip
import image_viewer as iv


def main(argv: list[str] | None = None) -> int:
    try:
        args = parser.parse_args(argv)

        img = cv2.imread(args.input)
        shape = img.shape

        print(f"Image size: {shape[0]} x {shape[1]} px")
        print(f"RGB channels: {shape[2]}")

        cv2.imwrite(args.output / 'rotated.png',
                    ip.rotate_image(img, args.angle))
        cv2.imwrite(args.output / 'binarized.png',
                    ip.binarize_image(img, args.threshold))
        cv2.imwrite(args.output / 'flipped.png',
                    ip.flip_image(img, args.flip))

        images = [args.input, args.output / 'rotated.png',
                  args.output / 'binarized.png', args.output / 'flipped.png']
        titles = ["Original", "Rotated", "Binarized", "Flipped"]

        iv.show_images(images, titles, suptitle="Processed images")
    except Exception as exc:
        print(f"Error: {exc}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
