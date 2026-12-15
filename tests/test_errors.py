"""Тесты обработки ошибок конфигурационного языка."""

import unittest

from lark.exceptions import VisitError

from src.parser import ConfigParser
from src.transformer import ConfigTransformer


class ErrorTests(unittest.TestCase):
    """Проверяет обработку некорректных конструкций."""

    def convert(self, source):
        """Разбирает и преобразует исходный текст."""
        tree = ConfigParser().parse(source)
        return ConfigTransformer().transform(tree)

    def test_invalid_syntax(self):
        with self.assertRaises(ValueError):
            self.convert("(10, 20")

    def test_invalid_number(self):
        with self.assertRaises(ValueError):
            self.convert("01")

    def test_undefined_constant(self):
        with self.assertRaises(VisitError):
            self.convert("$UNKNOWN$")

    def test_duplicate_constant(self):
        with self.assertRaises(VisitError):
            self.convert(
                "(def PORT 80); (def PORT 8080); $PORT$"
            )


if __name__ == "__main__":
    unittest.main()