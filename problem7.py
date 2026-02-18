#matrix multipllication
import numpy as np

a = np.random.randint(0,50,(3,3)) 
b = np.random.randint(0,50,(3,3))
results = np.matmul(a,b)
print(results)
print(np.linalg.det(a))
print(np.linalg.det(b))