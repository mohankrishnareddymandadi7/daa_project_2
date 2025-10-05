from abc import ABC, abstractmethod

class Problem(ABC):
    @abstractmethod
    def get_instance(self):
        pass

    @abstractmethod
    def evaluate(self, solution):
        pass

    @abstractmethod
    def get_possible_solutions(self):
        pass
