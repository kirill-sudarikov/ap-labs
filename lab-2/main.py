import argparse
import requests
from bs4 import BeautifulSoup

def parse_args():
    parser = argparse.ArgumentParser()
     
    parser.add_argument('excluded_genres', type=str, help='.txt file with genres')
    parser.add_argument('save_path', type=str, help='path for saving files')
    parser.add_argument('annotation_path', type=str, help='path for annotation file')
    parser.add_argument('-c', '--count', type=int, help='number of files for download (30 by default)')
     
    args = parser.parse_args()

    if args.count == None:
        args.count = 30

    if args.count < 30:
        raise ValueError('number of files must be greater than or equal to 30')

    return args

def read_txt(file: str) -> str:
    with open(file, 'r', encoding='utf-8') as file:
        text = file.read()
    return text

def find_genres(soup: BeautifulSoup) -> list[str]:
    genres_links = soup.select('ul.nav.nav-list > li > ul > li > a')
    genres = [a.get_text(strip=True) for a in genres_links]
    
    return genres

def main() -> None:
    try:
        args = parse_args()

        print("Arguments:")
        print(f"1) excluded genres: {args.excluded_genres}")
        print(f"2) save path: {args.save_path}")
        print(f"3) annotation path: {args.annotation_path}")
        print(f"4) files count: {args.count}")
        print()

        text = read_txt(args.excluded_genres)
        excluded_genres = text.split('\n')

        print(f"Excluded genres: {excluded_genres}")
        print()
    except (ValueError, FileNotFoundError) as exc:
            print(f"Error: {exc}")

    url = "https://books.toscrape.com"
    response = requests.get(url)
    html = response.text
        
    soup = BeautifulSoup(html, 'html.parser')
    genres = find_genres(soup)

    print(f"All genres: {genres}")
    print()

if __name__ == '__main__':
    main()