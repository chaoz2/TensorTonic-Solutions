def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    x: float = x0

    def f_deriv(x):
        return 2 * a * x + b
    # Write code here
    for step in range(steps):
        grad = f_deriv(x)
        x -= lr * grad
        
    return x