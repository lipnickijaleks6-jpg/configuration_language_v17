"""Модуль синтаксического разбора конфигурационного языка."""

from pathlib import Path

from lark import Lark, UnexpectedInput


class ConfigParser:
    """Выполняет синтаксический разбор входного текста."""

    def __init__(self):
        """Загружает грамматику языка."""
        grammar_path = Path(__file__).with_name("config.lark")
        self.parser = Lark.open(
            str(grammar_path),
            parser="lalr",
            start="start",
        )

    def parse(self, source):
        """Разбирает исходный текст и возвращает дерево разбора."""
        try:
            return self.parser.parse(source)
        except UnexpectedInput as error:
            message = (
                f"Синтаксическая ошибка: строка {error.line}, "
                f"столбец {error.column}"
            )
            raise ValueError(message) from error