from framework.strategy_base import Strategy

class DynamicProgrammingStrategy(Strategy):
    def solve(self, problem):
        if hasattr(problem, 'weights'):
            # Knapsack DP
            n = len(problem.weights)
            W = problem.capacity
            dp = [[0]*(W+1) for _ in range(n+1)]
            for i in range(n):
                for w in range(W+1):
                    if problem.weights[i] <= w:
                        dp[i+1][w] = max(dp[i][w], dp[i][w-problem.weights[i]] + problem.values[i])
                    else:
                        dp[i+1][w] = dp[i][w]
            # reconstruct solution
            w = W
            solution = []
            for i in range(n, 0, -1):
                if dp[i][w] != dp[i-1][w]:
                    solution.append(i-1)
                    w -= problem.weights[i-1]
            return solution[::-1]
        else:
            raise NotImplementedError('DP strategy implemented for Knapsack only.')
