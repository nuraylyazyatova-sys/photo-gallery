class Photo:
    """Фотосуретті сипаттайтын класс."""
    def __init__(self, file, size_kb, author):
        if not file:
            raise ValueError("file бос болмауы керек")
        self._file = file
        self._size_kb = size_kb
        self._author = author

    def __str__(self):
        return f"{self._file} ({self._size_kb} КБ) - {self._author}"

    def is_large(self):
        return self._size_kb > 2048
