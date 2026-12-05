# Abstract base class for report exporters

from abc import ABC, abstractmethod


class Exporter(ABC):
    @abstractmethod
    def export(self, rows: list[dict[str, object]]) -> str:
        pass
