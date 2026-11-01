"""Точка входа в программу скачивания обложек."""


import argparse
import requests
from annotation import make_annotation
from downloader import download_covers
from file_path_iterator import FilePathIterator
from genres import filter_genres, load_excluded_genres
from scraping import get_genres_map


def main() -> None:
    parser = argparse.ArgumentParser(
        prog='DownloadBookCovers',
        description='Downloads book covers from the https://books.toscrape.com/ across random genres, excluding those specified by the user'
    )
    parser.add_argument('filename', type=str,
                        help='txt file with excluded genres')
    parser.add_argument('save_folder', type=str,
                        help='path to the folder for saving covers')
    parser.add_argument('annotation_path', type=str,
                        help='path to the annotation file')
    parser.add_argument('-c', '--count', type=int,
                        help='number of covers for download')
    args = parser.parse_args()
    args.count = max(30, args.count or 0)
    try:
        excluded_genres = load_excluded_genres(args.filename)
        url = 'https://books.toscrape.com/'
        all_genres_map = get_genres_map(url)
        included_genres_map = filter_genres(all_genres_map, excluded_genres)
        cover_paths = download_covers(
            included_genres_map, args.count, args.save_folder)
        make_annotation(cover_paths, args.annotation_path)
        iterator = FilePathIterator(args.annotation_path)
        if iterator.limit != 0:
            print(
                f"{iterator.limit} book covers have been successfully downloaded to {args.save_folder}")
            print(f"The annotation file is located in {args.annotation_path}")
            print("Contents of the annotation file:")
            print("absolute_path,relative_path")
            for path in iterator:
                print(path)

    except OSError as exc:
        print(f"OS error: {exc}")
    except requests.exceptions.RequestException as exc:
        print(f"Network error: {exc}")
    except Exception as exc:
        print(f"Error: {exc}")


if __name__ == '__main__':
    main()
