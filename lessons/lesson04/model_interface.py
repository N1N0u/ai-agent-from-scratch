from abc import ABC, abstractmethod


class ModelInterface(ABC):

    @abstractmethod
    def generate(self, messages: list) -> str:
        pass