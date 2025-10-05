from framework.strategy_base import Strategy

class GreedyStrategy(Strategy):
    def solve(self, problem):
        # Problem-specific greedy logic
        if hasattr(problem, 'cities'):
            # TSP Greedy: Nearest neighbor
            cities = problem.cities
            distances = problem.distances
            start = cities[0]
            unvisited = set(cities)
            path = [start]
            unvisited.remove(start)
            while unvisited:
                last = path[-1]
                next_city = min(unvisited, key=lambda c: distances[last][c])
                path.append(next_city)
                unvisited.remove(next_city)
            return path
        elif hasattr(problem, 'weights'):
            # Knapsack Greedy: Highest value/weight ratio
            items = list(range(len(problem.weights)))
            ratio = sorted(items, key=lambda i: problem.values[i]/problem.weights[i], reverse=True)
            total_weight = 0
            solution = []
            for i in ratio:
                if total_weight + problem.weights[i] <= problem.capacity:
                    solution.append(i)
                    total_weight += problem.weights[i]
            return solution
        elif hasattr(problem, 'graph'):
            # Graph Matching Greedy: Maximal matching
            edges = list(problem.graph.edges())
            matching = []
            used = set()
            for u, v in edges:
                if u not in used and v not in used:
                    matching.append((u, v))
                    used.add(u)
                    used.add(v)
            return matching
        else:
            raise NotImplementedError('Greedy strategy not implemented for this problem.')
