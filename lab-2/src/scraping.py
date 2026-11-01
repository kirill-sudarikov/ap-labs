"""Получение жанров, страниц книг и ссылок на обложки"""


import urllib.parse
import requests
from bs4 import BeautifulSoup


def get_genres_map(url: str) -> dict[str, str]:
    """
    Получение названия жанров и ссылки на их страницы.

    Входные данные: url главной страницы сайта.

    Результат: словарь вида {'жанр': 'абсолютный url к странице жанра'}.

    Возможные исключения: requests.exceptions.RequestException при ошибке http-запроса.
    """
    html = requests.get(url).text
    soup = BeautifulSoup(html, 'html.parser')
    genres_block = soup.select_one("ul.nav.nav-list ul")
    result = {}
    if genres_block:
        links = genres_block.find_all('a')
        for link in links:
            result[link.get_text().strip()] = urllib.parse.urljoin(
                url, link.get('href'))
    return result


def get_books_from_genre(genre_url: str) -> list[str]:
    """
    Собирает ссылки на книги со всех существующих страниц данного жанра.
    Обход начинается со страницы жанра и продолжается по ссылкам из pager'a на
    следующую страницу, пока такие ссылки существуют.

    Входные данные: url первой страницы данного жанра

    Результат: список абсолютных url страниц книг.

    Возможные исключения: requests.exceptions.RequestException при ошибке http-запроса.
    """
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
    """
    Получает абсолютный url обложки со страницы книги.

    Входные данные: абсолютный url страницы книги

    Результат: абсолютный url обложки данной книги

    Возможные исключения: requests.exceptions.RequestException при ошибке http-запроса.
    """
    html = requests.get(book_url).text
    soup = BeautifulSoup(html, 'html.parser')
    img_src = soup.select_one('div.item.active img').get('src')
    return urllib.parse.urljoin(book_url, img_src)
