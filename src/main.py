"""Точка входа CLI-инструмента."""

import json
import sys

from lark.exceptions import VisitError

from parser import ConfigParser
from transformer import ConfigTransformer


def main():
    """Читает конфигурацию и выводит результат в JSON."""
    source = sys.stdin.read()

    if not source.strip():
        print("Ошибка: входной текст пуст", file=sys.stderr)
        sys.exit(1)

    try:
        parser = ConfigParser()
        tree = parser.parse(source)

        transformer = ConfigTransformer()
        result = transformer.transform(tree)

        print(json.dumps(result, indent=4, ensure_ascii=False))

    except (ValueError, VisitError) as error:
        if isinstance(error, VisitError):
            error = error.orig_exc

        print(f"Ошибка: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()