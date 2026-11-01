"""Выбор обложек из разрешенных жанров и их скачивание"""


import os
import random
import warnings
from icrawler.builtin import UrlListCrawler
from scraping import get_books_from_genre, get_image_url_from_book


def download_covers(genres: dict[str, str], count: int, save_folder: str) -> list[str]:
    """
    Собирает ссылки на обложки и скачивает их.
    Жанры обходятся в случайном порядке. Ссылки на обложки
    собираются до достижения запрошенного количества или
    исчерпания доступных книг.

    Входные данные: словарь разрешенных жанров и их url, запрошенное пользователем
    количество обложек и путь для сохранения изображений.

    Результат: список абсолютных путей к содержимому папки сохранения
    после скачивания. Список может включать ранее существовавшие
    файлы. Если запрошено отрицательное или нулевое количество обложек,
    а также если ссылки не найдены, то вернёт пустой список.

    Предупреждения: вызывает предупреждение UserWarning, если
    найдено меньше ссылок, чем запрошено.

    Возможные исключения: OSError при ошибке создания или чтения папки сохранения,
    requests.exceptions.RequestException при ошибке http-запроса
    во время сбора ссылок на страницы книг и обложки.
    """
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
