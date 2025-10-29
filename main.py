from sympy import symbols, sympify


class FibonacciSearch:
    def __init__(self, boundary_a, boundary_b, uncertainty_interval, number_of_iterations):
        self.boundary_a = boundary_a
        self.boundary_b = boundary_b
        self.uncertainty_interval = uncertainty_interval
        self.number_of_iterations = number_of_iterations

    def fibonacci_sum(self, number):
        summation = 0
        if number == 0:
            return summation + 0
        elif number == 1 or number == 2:
            return summation + 1
        summation =  self.fibonacci_sum(number - 1) + self.fibonacci_sum(number - 2)
        return summation


    @staticmethod
    def evaluate_equation(expression_string, symbol, symbol_value):
        expression_string = expression_string.replace('−', '-')
        expression_string = expression_string.replace('x', '*x')
        expression_string = expression_string.replace('**x', 'x')
        expression_string = expression_string.replace(' ', '')
        expression_string = expression_string.replace('x4', 'x**4')
        expression_string = expression_string.replace('x3', 'x**3')
        expression_string = expression_string.replace('x2', 'x**2')

        x = symbols(symbol)
        expression = sympify(expression_string)
        x_value = symbol_value
        result = expression.subs(x, x_value)
        return result

    def calculate(self, expression_string, symbol):
        for k in range(1, self.number_of_iterations + 1):
            print("=" * 50)
            print("The iteration count is", k)
            border_difference_l = self.boundary_b - self.boundary_a
            x_1 = self.boundary_a + (self.fibonacci_sum(self.number_of_iterations - k) / self.fibonacci_sum(
                self.number_of_iterations - k + 2)) * border_difference_l
            print(f"The x_1 value is: {x_1:.4f}")
            x_2 = self.boundary_a + (self.fibonacci_sum(self.number_of_iterations - k + 1) / self.fibonacci_sum(
                self.number_of_iterations - k + 2)) * border_difference_l
            print(f"The x_2 value is: {x_2:.4f}")
            func_x_1 = self.evaluate_equation(expression_string, symbol, x_1)
            print(f"The function value f(x_1): {func_x_1:.4f}")
            func_x_2 = self.evaluate_equation("(1/ 4)x4 − (5/ 3)x3 − 6x2 + 19x − 7", 'x', x_2)
            print(f"The function value f(x_2): {func_x_2:.4f}")
            if func_x_1 < func_x_2:
                print("func_x_1 < func_x_2")
                self.boundary_b = x_2
                x_2 = x_1
            else:
                self.boundary_a = x_1
                print("func_x_1 > func_x_2")
                x_1 = x_2
            print(f"The boundary lies in between[a, b]:[{self.boundary_a:.4f}, {self.boundary_b:.4f}]")
            if k == self.number_of_iterations:
                if border_difference_l < self.uncertainty_interval:
                    print('Stopping criterion is satisfied')
                    print(f"The boundary difference is: {(self.boundary_b - self.boundary_a):.4f}")
        result = self.boundary_a, self.boundary_b
        return result



a = -4.0
b = 0
level_of_uncertainty = 0.2
number_of_iteration = 7
expression_equation = "(1/ 4)x4 − (5/ 3)x3 − 6x2 + 19x − 7"
print("=" * 50)
print(f"The initial decision boundary is: [{a}, {b}]")
fibSearch = FibonacciSearch(a, b, level_of_uncertainty, number_of_iteration)
final_boundary = fibSearch.calculate(expression_equation, 'x')
print(f"The final boundary [a, b] = [{final_boundary[0]:.4f}, {final_boundary[1]:.4f}] ", )
estimated_minimizer_x = (final_boundary[0] + final_boundary[1]) / 2
evaluated_function = fibSearch.evaluate_equation(expression_equation, 'x', estimated_minimizer_x)
print("=" * 50)
print(f"Estimated minimizer x*: {estimated_minimizer_x:.4f}")
print("=" * 50)
print(f"Estimated function value f(x*): {evaluated_function:.4f}")