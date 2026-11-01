"""Итератор по путям к файлам"""


import csv


class FilePathIterator:
    """
    Итератор по записям csv-аннотации.

    Загружает записи при создании объекта и последовательно возвращает
    строки с абсолютным и относительным путями к файлам.
    """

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
