import numpy as np

# تابع هدف: f(x) = x^2


def f(x): return x**2
def grad(x): return 2*x


x = 10
lr = 0.1
for i in range(20):
    x = x - lr * grad(x)
print("Minimum at x≈", x)
