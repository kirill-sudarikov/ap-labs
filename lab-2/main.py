import argparse
import requests
from bs4 import BeautifulSoup
import urllib.parse
import random
from icrawler.builtin import UrlListCrawler
import os
import csv
import warnings


def load_excluded_genres(filename: str) -> list[str]:
    with open(file=filename, mode='r', encoding='utf-8') as file:
        excluded_genres = [line.strip() for line in file if line.strip()]
    return excluded_genres


def get_genres_map(url: str) -> dict[str, str]:
    html = requests.get(url).text
    soup = BeautifulSoup(html, 'html.parser')
    genres_block = soup.find('ul', class_='nav nav-list').find('ul')
    result = {}
    if genres_block:
        links = genres_block.find_all('a')
        for link in links:
            result[link.get_text().strip()] = urllib.parse.urljoin(
                url, link.get('href'))
    return result


def filter_genres(genres_map: dict, excluded_genres: list[str]) -> dict:
    excluded_set = set(excluded_genres)
    return {
        genre: url
        for genre, url in genres_map.items()
        if genre not in excluded_genres
    }


def get_books_from_genre(genre_url: str) -> list[str]:
    books_links = []
    url = genre_url
    while True:
        html = requests.get(url).text
        soup = BeautifulSoup(html, 'html.parser')

        for link in soup.select('.image_container a'):
            books_links.append(urllib.parse.urljoin(
                genre_url, link.get('href')))

        next_link = soup.select_one('ul.pager li.next a')

        if next_link is None:
            break

        url = urllib.parse.urljoin(genre_url, next_link.get('href'))

    return books_links


def get_image_url_from_book(book_url: str) -> str:
    html = requests.get(book_url).text
    soup = BeautifulSoup(html, 'html.parser')
    img_src = soup.select_one('div.item.active img').get('src')
    return urllib.parse.urljoin(book_url, img_src)


def download_covers(genres: dict[str, str], count: int, save_folder: str) -> list[str]:
    if count <= 0:
        return []
    genre_urls = list(genres.values())
    random.shuffle(genre_urls)

    image_urls_to_download = []

    for genre_url in genre_urls:
        if len(image_urls_to_download) >= count:
            break

        book_urls = get_books_from_genre(genre_url)
        for book_url in book_urls:
            if len(image_urls_to_download) >= count:
                break
            img_url = get_image_url_from_book(book_url)
            image_urls_to_download.append(img_url)

    if not image_urls_to_download:
        return []
    elif len(image_urls_to_download) < count:
        warnings.warn(
            f"{count} covers requested, but only {len(image_urls_to_download)} are available on the website. "
            f"Work will continue with the available count.", UserWarning
        )

    os.makedirs(save_folder, exist_ok=True)

    crawler = UrlListCrawler(
        downloader_threads=4,
        storage={'root_dir': save_folder}
    )
    crawler.crawl(url_list=image_urls_to_download, file_idx_offset="auto")

    abs_save_path = os.path.abspath(save_folder)

    return [os.path.join(
        abs_save_path, f) for f in os.listdir(save_folder)]


def make_annotation(cover_paths: list[str], annotation_path: str) -> None:
    data = [
        [cover_paths[i], os.path.relpath(cover_paths[i], start='./lab-2')]
        for i in range(len(cover_paths))
    ]
    with open(annotation_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["absolute_path", "relative_path"])
        writer.writerows(data)


class FilePathIterator:
    def __init__(self, annotation_path: str):
        self.paths = []
        self.index = 0
        with open(annotation_path, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.paths.append(
                    f"{row['absolute_path']}, {row['relative_path']}")
        self.limit = len(self.paths)

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < self.limit:
            res = self.paths[self.index]
            self.index += 1
            return res
        else:
            raise StopIteration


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
