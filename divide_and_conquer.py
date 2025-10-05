from framework.strategy_base import Strategy

class DivideAndConquerStrategy(Strategy):
    def solve(self, problem):
        if hasattr(problem, 'cities'):
            # TSP Divide & Conquer (not practical, but placeholder)
            # Usually D&C is not used for TSP, but we can split cities and solve recursively
            def tsp_dc(cities, distances):
                if len(cities) <= 3:
                    # Brute-force for small
                    from itertools import permutations
                    best = None
                    best_cost = float('inf')
                    for perm in permutations(cities):
                        cost = 0
                        for i in range(len(perm)-1):
                            cost += distances[perm[i]][perm[i+1]]
                        cost += distances[perm[-1]][perm[0]]
                        if cost < best_cost:
                            best = perm
                            best_cost = cost
                    return list(best)
                else:
                    mid = len(cities)//2
                    left = tsp_dc(cities[:mid], distances)
                    right = tsp_dc(cities[mid:], distances)
                    # Combine (simple join)
                    return left + right
            return tsp_dc(problem.cities, problem.distances)
        else:
            raise NotImplementedError('Divide & Conquer implemented for TSP only.')
