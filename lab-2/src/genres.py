"""Чтение списка исключенных жанров и фильтрация жанров"""


def load_excluded_genres(filename: str) -> list[str]:
    """
    Чтение названий исключенных жанров из txt файла

    Входные данные: путь к txt файлу с названиями жанров.
    Предполагается что каждый жанр в файле расположен в новой строке

    Результат: список названий жанров без пустых строк и пробелов по краям

    Возможные исключения: OSError, если файл невозможно открыть или прочитать.
    """
    with open(file=filename, mode='r', encoding='utf-8') as file:
        excluded_genres = [line.strip() for line in file if line.strip()]
    return excluded_genres


def filter_genres(genres_map: dict, excluded_genres: list[str]) -> dict[str, str]:
    """
    Исключает указанные жанры из словаря {'жанр': 'url'}.
    !Примечание!: сравнение жанров с исключенными происходит с учетом регистра.

    Входные данные: словарь вида {'жанр': 'url'}, список исключенных пользователем жанров.

    Результат: новый словарь, содержащий только разрешенные жанры.
    """
    excluded_set = set(excluded_genres)
    return {
        genre: url
        for genre, url in genres_map.items()
        if genre not in excluded_set
    }
