import math


def foo(x):
    return 2 * math.log(x) + 2 * x - 3


def foo_deriv(x):
    return (2 / x) + 2


def Root(eps, x0, x1, m):
    delta = 1
    while (delta > eps):
        x_next = x1 - (x1 - x0) / (foo(x1) - foo(x0)) * foo(x1)
        delta = abs(foo(x_next)) / m
        x0 = x1
        x1 = x_next
    return x1


def main():
    eps = 0.001
    left_edge = 1.1
    right_edge = 2
    x0 = 1.6
    x1 = 1.5
    m = abs(foo_deriv(right_edge))
    print(f"x_1 = {Root(eps, x0, x1, m)}")


if __name__ == "__main__":
    main()

# x_1 = 1.2653934609257917
