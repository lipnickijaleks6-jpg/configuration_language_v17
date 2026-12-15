"""Тесты синтаксиса и преобразования конфигурационного языка."""

import unittest

from lark.exceptions import VisitError

from src.parser import ConfigParser
from src.transformer import ConfigTransformer


class ConfigLanguageTests(unittest.TestCase):
    """Проверяет конструкции учебного конфигурационного языка."""

    def setUp(self):
        self.parser = ConfigParser()

    def convert(self, source):
        """Разбирает текст и преобразует его в Python-объект."""
        tree = self.parser.parse(source)
        return ConfigTransformer().transform(tree)

    def test_number(self):
        self.assertEqual(self.convert("100"), 100)
        self.assertEqual(self.convert("-25"), -25)
        self.assertEqual(self.convert("+7"), 7)
        self.assertEqual(self.convert("0"), 0)

    def test_array(self):
        self.assertEqual(
            self.convert("(10, 20, 30)"),
            [10, 20, 30],
        )

    def test_nested_array(self):
        self.assertEqual(
            self.convert("(10, (20, 30), 40)"),
            [10, [20, 30], 40],
        )

    def test_dictionary(self):
        self.assertEqual(
            self.convert("@{ name = 100; age = 20; }"),
            {"name": 100, "age": 20},
        )

    def test_nested_dictionary(self):
        self.assertEqual(
            self.convert(
                "@{ server = @{ port = 8080; }; count = 5; }"
            ),
            {
                "server": {"port": 8080},
                "count": 5,
            },
        )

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

    def test_line_comment(self):
        self.assertEqual(
            self.convert('" комментарий\n100'),
            100,
        )

    def test_multiline_comment(self):
        self.assertEqual(
            self.convert("%{\nкомментарий\n%}\n100"),
            100,
        )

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
