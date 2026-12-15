
"""Тесты объявлений и использования констант."""

import unittest

from src.parser import ConfigParser
from src.transformer import ConfigTransformer


class ConstantTests(unittest.TestCase):
    """Проверяет работу констант."""

    def convert(self, source):
        """Преобразует исходный текст в Python-объект."""
        tree = ConfigParser().parse(source)
        return ConfigTransformer().transform(tree)

    def test_constant(self):
        self.assertEqual(
            self.convert("(def PORT 8080); $PORT$"),
            8080,
        )

    def test_constant_inside_array(self):
        self.assertEqual(
            self.convert("(def PORT 8080); ($PORT$, 80)"),
            [8080, 80],
        )

    def test_constant_inside_dictionary(self):
        self.assertEqual(
            self.convert(
                "(def PORT 8080); @{ server = $PORT$; }"
            ),
            {"server": 8080},
        )


if __name__ == "__main__":
    unittest.main()
