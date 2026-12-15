"""Преобразование дерева разбора в Python-объекты."""

from lark import Transformer


class ConfigTransformer(Transformer):
    """Преобразует конструкции языка в Python-объекты."""

    def __init__(self):
        super().__init__()
        self.constants = {}

    def start(self, items):
        """Возвращает итоговое значение конфигурации."""
        return items[-1]

    def number(self, items):
        """Преобразует число."""
        return int(items[0])

    def array(self, items):
        """Преобразует массив."""
        return list(items)

    def pair(self, items):
        """Преобразует пару словаря."""
        return str(items[0]), items[1]

    def dictionary(self, items):
        """Преобразует словарь."""
        return dict(items)

    def definition(self, items):
        """Сохраняет объявленную константу."""
        name = str(items[1])

        if name in self.constants:
            raise ValueError(f"Константа {name} объявлена повторно")

        self.constants[name] = items[2]
        return None

    def constant_ref(self, items):
        """Возвращает значение константы."""
        name = str(items[0])

        if name not in self.constants:
            raise ValueError(f"Неизвестная константа: {name}")

        return self.constants[name]
        