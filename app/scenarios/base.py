from abc import ABC, abstractmethod


class ScenarioBase(ABC):
    def __init__(self, context):
        self.context = context

    @abstractmethod
    def execute(self):
        pass
