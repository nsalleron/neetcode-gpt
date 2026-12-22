class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        x = init
        gradiant = 0

        for _ in range(0, iterations):
            derivative = 2 * x
            x = x - learning_rate * derivative

        return round(x, 5)
