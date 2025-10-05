from framework.problem_base import Problem

class Knapsack(Problem):
    def __init__(self, weights, values, capacity):
        self.weights = weights
        self.values = values
        self.capacity = capacity

    def get_instance(self):
        return self.weights, self.values, self.capacity

    def evaluate(self, solution):
        total_weight = sum(self.weights[i] for i in solution)
        total_value = sum(self.values[i] for i in solution)
        if total_weight > self.capacity:
            return 0
        return total_value

    def get_possible_solutions(self):
        from itertools import combinations
        n = len(self.weights)
        for r in range(n+1):
            for combo in combinations(range(n), r):
                yield combo
