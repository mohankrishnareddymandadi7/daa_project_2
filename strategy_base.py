from abc import ABC, abstractmethod

class Strategy(ABC):
    @abstractmethod
    def solve(self, problem):
        pass
