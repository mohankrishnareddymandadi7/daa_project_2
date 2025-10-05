from framework.tsp import TSP
from framework.knapsack import Knapsack
from framework.graph_matching import GraphMatching
from framework.greedy import GreedyStrategy
from framework.dynamic_programming import DynamicProgrammingStrategy
from framework.backtracking import BacktrackingStrategy
from framework.branch_and_bound import BranchAndBoundStrategy
from framework.divide_and_conquer import DivideAndConquerStrategy
from framework.benchmark import Benchmark

# Example TSP instance
tsp = TSP(
    cities=['A', 'B', 'C', 'D'],
    distances={
        'A': {'B': 10, 'C': 15, 'D': 20},
        'B': {'A': 10, 'C': 35, 'D': 25},
        'C': {'A': 15, 'B': 35, 'D': 30},
        'D': {'A': 20, 'B': 25, 'C': 30}
    }
)

# Example Knapsack instance
knapsack = Knapsack(
    weights=[2, 3, 4, 5],
    values=[3, 4, 5, 6],
    capacity=5
)

# Example Graph Matching instance
class SimpleGraph:
    def edges(self):
        return [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')]
graph = SimpleGraph()
graph_matching = GraphMatching(graph)


# Define strategies per problem
tsp_strategies = {
    'Greedy': GreedyStrategy(),
    'Backtracking': BacktrackingStrategy(),
    'DivideAndConquer': DivideAndConquerStrategy()
}

knapsack_strategies = {
    'Greedy': GreedyStrategy(),
    'DynamicProgramming': DynamicProgrammingStrategy(),
    'Backtracking': BacktrackingStrategy(),
    'BranchAndBound': BranchAndBoundStrategy()
}

graph_matching_strategies = {
    'Greedy': GreedyStrategy()
}

print('--- TSP ---')
Benchmark(tsp, tsp_strategies).compare()
print('\n--- Knapsack ---')
Benchmark(knapsack, knapsack_strategies).compare()
print('\n--- Graph Matching ---')
Benchmark(graph_matching, graph_matching_strategies).compare()
