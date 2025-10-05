from framework.problem_base import Problem

class TSP(Problem):
    def __init__(self, cities, distances):
        self.cities = cities
        self.distances = distances

    def get_instance(self):
        return self.cities, self.distances

    def evaluate(self, solution):
        total = 0
        for i in range(len(solution) - 1):
            total += self.distances[solution[i]][solution[i+1]]
        total += self.distances[solution[-1]][solution[0]]
        return total

    def get_possible_solutions(self):
        from itertools import permutations
        return permutations(self.cities)
