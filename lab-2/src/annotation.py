"""Создание CSV-аннотации с путями к обложкам."""


import csv
import os


def make_annotation(cover_paths: list[str], annotation_path: str) -> None:
    """
    Записывает абсолютные и относительные пути к скачанным обложкам в csv-файл.
    Относительные пути отсчитываются от директории, в которой находится файл
    аннотации. Существующая аннотация перезаписывается при повторном
    запуске программы.

    Входные данные: список абсолютных путей к обложкам и путь к создаваемому csv-файлу.

    Возможные исключения: OSError при ошибке открытия или записи файла,
    ValueError если относительный путь невозможно вычислить.
    """
    data = [
        [cover_paths[i], os.path.relpath(
            cover_paths[i], start=annotation_path)]
        for i in range(len(cover_paths))
    ]
    with open(annotation_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["absolute_path", "relative_path"])
        writer.writerows(data)
