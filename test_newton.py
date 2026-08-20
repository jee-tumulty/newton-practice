def derivative (function_given, x0, eps = 0.01):
    return (function_given (x0 + eps) - function_given(x0)) / eps

def deriv(f, x, eps = 1e-5):
    return (f(x+eps) - f(x)) / eps

def deriv2(f, x, eps = 1e-5):
    return (deriv(f, x+eps, eps) - deriv(f, x, eps)) / eps

def test_optimize(x0, f, tol =1e-4):
    x = x0
    x_new = x - deriv(f, x) / deriv2(f, x)
    while abs(x_new - x) > tol:
        x = x_new
        x_new = x - deriv(f, x) / deriv2(f, x)
    return {"x": x_new,
            'value': f(x_new)}

def function_2 (x):
    return (x**4) / 4 - x**3 - x

test_optimize(2, function_2)