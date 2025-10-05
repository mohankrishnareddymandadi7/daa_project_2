from framework.strategy_base import Strategy

class BranchAndBoundStrategy(Strategy):
    def solve(self, problem):
        if hasattr(problem, 'weights'):
            # Knapsack Branch & Bound (simple version)
            n = len(problem.weights)
            best_value = 0
            best_solution = []
            def dfs(i, current_weight, current_value, solution):
                nonlocal best_value, best_solution
                if current_weight > problem.capacity:
                    return
                if i == n:
                    if current_value > best_value:
                        best_value = current_value
                        best_solution = solution[:]
                    return
                # Branch: include item i
                solution.append(i)
                dfs(i+1, current_weight+problem.weights[i], current_value+problem.values[i], solution)
                solution.pop()
                # Branch: exclude item i
                dfs(i+1, current_weight, current_value, solution)
            dfs(0, 0, 0, [])
            return best_solution
        else:
            raise NotImplementedError('Branch & Bound implemented for Knapsack only.')
