from framework.problem_base import Problem

class GraphMatching(Problem):
    def __init__(self, graph):
        self.graph = graph

    def get_instance(self):
        return self.graph

    def evaluate(self, solution):
        # solution: list of edges
        return len(solution)

    def get_possible_solutions(self):
        # For simplicity, yield all possible matchings (not efficient for large graphs)
        from itertools import combinations
        edges = list(self.graph.edges())
        n = len(edges)
        for r in range(n+1):
            for combo in combinations(edges, r):
                yield combo
