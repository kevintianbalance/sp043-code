"""Named counters in groups."""


class Counters:
    def __init__(self):
        self._groups = {}

    def add(self, group: str, name: str, value: int = 0) -> None:
        self._groups.setdefault(group, {})[name] = value

    def get(self, group: str, name: str) -> int:
        return self._groups[group][name]
