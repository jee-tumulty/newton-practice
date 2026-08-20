def derivative (function_given, x0, eps = 0.01):
    return (function_given (x0 + eps) - function_given(x0)) / eps

#hi 