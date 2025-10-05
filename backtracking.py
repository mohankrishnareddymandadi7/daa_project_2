from framework.strategy_base import Strategy

class BacktrackingStrategy(Strategy):
    def solve(self, problem):
        if hasattr(problem, 'cities'):
            # TSP Backtracking (brute-force)
            best = None
            best_cost = float('inf')
            for perm in problem.get_possible_solutions():
                cost = problem.evaluate(perm)
                if cost < best_cost:
                    best = perm
                    best_cost = cost
            return list(best)
        elif hasattr(problem, 'weights'):
            # Knapsack Backtracking
            best = []
            best_value = 0
            for combo in problem.get_possible_solutions():
                value = problem.evaluate(combo)
                if value > best_value:
                    best = combo
                    best_value = value
            return list(best)
        else:
            raise NotImplementedError('Backtracking strategy implemented for TSP and Knapsack only.')
