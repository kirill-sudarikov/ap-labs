import argparse
import requests
from bs4 import BeautifulSoup
import urllib.parse


def load_excluded_genres(filename: str) -> list[str]:
    with open(file=filename, mode='r', encoding='utf-8') as file:
        return file.readlines()


def get_genres_map(url: str) -> dict:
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
        genres_map = get_genres_map(url)
        # get_books_from_genre(genre_url) — зайти в жанр, отдать список ссылок на книги.
        # download_book_cover(book_url) — зайти в книгу, найти обложку, сохранить на диск.
    except OSError as exc:
        print(f"Error: {exc}")


if __name__ == '__main__':
    main()
