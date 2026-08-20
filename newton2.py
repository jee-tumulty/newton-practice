import numpy as np

x = np.array([1.0, 1.0]) 

for _ in range(30):
    g = np.array([2*x[0] + 0.5*x[1], 4*x[1] + 0.5*x[0]])  
    H = np.array([[2.0, 0.5], [0.5, 4.0]])               
    step = np.linalg.solve(H, g)  
    x = x - step                 

print(x)