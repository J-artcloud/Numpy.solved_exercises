#Linear Algebra
import numpy as np

a = np.array([[2,1],[1,-1]])
b = np.array([5,1])
x,y = np.linalg.solve(a,b)
print(f'x = {x} and y = {y}')
