import time

class Benchmark:
    def __init__(self, problem, strategies):
        self.problem = problem
        self.strategies = strategies

    def run(self):
        results = {}
        for name, strategy in self.strategies.items():
            start = time.time()
            solution = strategy.solve(self.problem)
            elapsed = time.time() - start
            score = self.problem.evaluate(solution)
            results[name] = {'solution': solution, 'score': score, 'time': elapsed}
        return results

    def compare(self):
        results = self.run()
        print(f"Benchmarking {self.problem.__class__.__name__}")
        for name, res in results.items():
            print(f"{name}: Score={res['score']}, Time={res['time']:.4f}s")
        return results
